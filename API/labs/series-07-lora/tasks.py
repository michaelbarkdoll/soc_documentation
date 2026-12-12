"""Data contracts and fixed synthetic SIU exercises. No gateway output goes directly to training."""
from pathlib import Path
import json
import hashlib
import re
from difflib import SequenceMatcher
from collections import Counter
from siu import LABELS

ROOT = Path(__file__).resolve().parent
NAMES = "01-baselines 02-split 03-augment 04-tokenize 05-train 06-select 07-reload 08-capstone".split()
SEAL = "6d356cd1370139f546a9736fef4febb7f733080e8694cdfdb228ef943c35abee"


def folder(n):
    return ROOT / NAMES[int(n) - 1]


def read(n, name="data.json"):
    return json.loads((folder(n) / name).read_text(encoding="utf-8"))


def digest(item):
    return hashlib.sha256(json.dumps(item, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def normalize(text):
    return " ".join(re.findall("[a-z0-9]+", text.lower()))


def match(a, b):
    a, b = normalize(a), normalize(b)
    return a == b or SequenceMatcher(None, a, b).ratio() >= 0.88


def check_seal(rows):
    if digest(rows) != SEAL or read(2, "seal.json")["sha256"] != SEAL:
        raise ValueError("Test checksum changed. Restore the reviewed copy.")
    return rows


def heldout():
    return check_seal(read(2, "heldout.json"))


def partition(rows, groups):
    a, b = set(groups["train"]), set(groups["validation"])
    if a & b or a | b != {r["group"] for r in rows}:
        raise ValueError("Group overlap or missing group.")
    train, val = [[r for r in rows if r["group"] in g] for g in (a, b)]
    if len(set(r["id"] for r in rows)) != len(rows):
        raise ValueError("Repeated ticket ID.")
    if any(r["label"] not in LABELS for r in rows):
        raise ValueError("Unknown class.")
    return train, val


def split():
    return partition(read(2, "development.json"), read(2, "groups.json"))


def audit(train, val, test):
    for a, b in [(train, val), (train, test), (val, test)]:
        if set(r["group"] for r in a) & set(r["group"] for r in b):
            raise ValueError("Group leakage.")
        if any(match(x["text"], y["text"]) for x in a for y in b):
            raise ValueError("Text leakage.")
    return True


def review(proposals, train, val, test):
    kept, decisions = [], []
    sources = {r["id"]: r for r in train}
    for p in proposals:
        src = sources.get(p["source"])
        if not src or p["label"] not in LABELS or p["label"] != src["label"]:
            why = "label or source mismatch"
        elif not 12 <= len(p["text"]) <= 120:
            why = "length"
        elif any(match(p["text"], x["text"]) for x in val + test):
            why = "protected overlap"
        elif any(match(p["text"], x["text"]) for x in train + kept):
            why = "duplicate"
        elif p.get("review") != "accept":
            why = "needs review"
        else:
            kept.append(dict(id=p["id"], group=src["group"], text=p["text"], label=p["label"]))
            why = "accepted"
        decisions.append(why)
    audit(train + kept, val, test)
    return kept, decisions


def approved():
    train, val = split()
    return train + review(read(3), train, val, heldout())[0]


def closest(text, train):
    words = set(normalize(text).split())
    def score(r):
        other = set(normalize(r["text"]).split())
        return len(words & other) / len(words | other)
    return max(train, key=score)


def baselines(api, rows, train):
    hints = [closest(r["text"], train) for r in rows]
    plain = api.classify(rows)
    retrieval = api.classify(rows, "Here are training examples:\n" +
                             "\n".join(r["text"] + " -> " + r["label"] for r in hints))
    return {"Qwen4": plain, "retrieval": retrieval, "D3-Nano": [api.d3(r["text"]) for r in rows]}


def group_task(api, train):
    sample = [next(r for r in train if r["group"] == key) for key in ("mail", "wall", "toner")]
    other = [next(r for r in train if r["group"] == x["group"] and r != x) for x in sample]
    query = {r["id"]: r["text"] for r in sample + list(reversed(other))}
    found = api.qwen("Find paraphrases from the same original scenario. For each of the first three IDs, give the matching ID in the last three. Return a mapping of three IDs to IDs.\n" + json.dumps(query))
    if set(found) != {r["id"] for r in sample} or not set(found.values()) <= {r["id"] for r in other}:
        raise ValueError("Unexpected grouping response.")
    return found


def propose(api, train):
    sources = [next(r for r in train if r["group"] == g) for g in ("mail", "account", "wall", "router", "queue", "toner")]
    prompts = {x["id"]: [x["text"], x["label"]] for x in sources}
    result = api.qwen("For each fictional training ticket write one distinct paraphrase in simple English, 35 to 90 characters. Preserve the issue. No personal data, numbers, names or URLs. Return one object with the six same ID keys and each value an object with only text and label. Copy the label exactly.\n" + json.dumps(prompts))
    if set(result) != set(prompts):
        raise ValueError("Unexpected proposal IDs.")
    out = []
    for i, key in enumerate(prompts, 1):
        p = result[key]
        if not isinstance(p, dict) or p.get("label") not in LABELS or not isinstance(p.get("text"), str) or not re.fullmatch(r"[A-Za-z .,!?'-]{12,120}", p["text"]):
            raise ValueError("Proposal format withheld. Inspect the reviewed examples instead.")
        out.append({"id": f"A0{i}", "source": key, "label": p["label"], "text": p["text"]})
    return out


def advice(api, rows, predictions):
    examples = [{"id": r["id"], "ticket": r["text"], "expected": r["label"], "predicted": p}
                for r, p in zip(rows, predictions) if r["label"] != p]
    prompt = ("Identify an error pattern and suggest one new validation probe. " if examples else
              "No validation errors. Identify a blind spot and propose a harder validation probe. ")
    result = api.qwen(prompt + 'Return {"pattern":"one short sentence","probe":"one fictional ticket"}. No contact details or URLs.\n' + json.dumps(examples or rows))
    if not all(isinstance(result.get(k), str) and 0 < len(result[k]) <= 500 for k in ["pattern", "probe"]):
        raise ValueError("Unexpected error analysis.")
    return {k: result[k] for k in ("pattern", "probe")}


def metrics(rows, outputs):
    if not rows or len(rows) != len(outputs) or any(x not in LABELS for x in outputs):
        raise ValueError("Need one valid prediction per ticket.")
    actual = [r["label"] for r in rows]
    counts = Counter(zip(actual, outputs))
    classes = {}
    for k in LABELS:
        tp = counts[k, k]
        n, p = actual.count(k), outputs.count(k)
        classes[k] = dict(support=n, precision=tp / p if p else 0, recall=tp / n if n else 0,
                          f1=2 * tp / (p + n) if p + n else 0)
    return {"correct": sum(a == b for a, b in zip(actual, outputs)),
            "macro_f1": sum(v["f1"] for v in classes.values()) / len(LABELS), "classes": classes}
