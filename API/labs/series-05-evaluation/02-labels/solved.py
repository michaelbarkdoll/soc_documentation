"""Check label agreement and prevent paraphrases leaking across splits."""

import json
from pathlib import Path

from runner import load_lab

DATA = Path(__file__).resolve().parent / "data"


def shared_families(dev, held):
    """Return the set of question families found in both groups."""
    return {r["family"] for r in dev} & {r["family"] for r in held}


def read(change):
    rows = json.loads((DATA / "questions.json").read_text(encoding="utf-8"))
    labels = json.loads((DATA / "labels.json").read_text(encoding="utf-8"))
    if len(rows) != len(labels) or {r["id"] for r in rows} != set(labels):
        raise ValueError("Use a unique ID for every question and one label per ID.")
    ids = {p["ID"] for p in load_lab("01").baseline.read_passages()} | {"NONE"}
    for row in rows:
        label = labels[row["id"]]
        if any(label[key] not in ids for key in ("first", "second", "final")):
            raise ValueError("Check passage IDs against the frozen collection.")
        if not row["family"].strip() or row["split"] not in ("dev", "practice"):
            raise ValueError("Assign a family and a known split to every question.")
        if change and row["id"] == "D2":
            row["split"] = "practice"
    return rows, labels


def evaluate(api, change, audit):
    rows, labels = read(change)
    dev = [r for r in rows if r["split"] == "dev"]
    held = [r for r in rows if r["split"] == "practice"]
    shared = audit(dev, held)
    if api is not None:
        # Always use a development item. Never send the practice answer key.
        item = next(r for r in dev if r["id"] == ("D4" if change else "D2"))
        options = [p for p in load_lab("01").baseline.read_passages()
                   if p["ID"] in {"A1", "A2", "B1"}]
        passages = "\n".join(f"{p['ID']} {p['Text']}" for p in options)
        answer = api.chat(
            "Choose the one passage answering the question, or NONE if unsupported. "
            "Output A1, A2, B1 or NONE only. The speaker already has a key. "
            "Apartment means their off-campus home.\n" + passages +
            "\nQuestion: " + item["question"], max_tokens=768,
        ).strip()
        allowed = {"A1", "A2", "B1", "NONE"}
        reference = labels[item["id"]]["final"]
        return {
            "Development ID": item["id"],
            "Frozen label": reference,
            "Model suggestion": answer if answer in allowed else "Malformed output",
            "Model agreement": "1/1" if answer == reference else "0/1",
            "Label changed": "No",
        }
    disputes = [i for i, v in labels.items() if v["first"] != v["second"]]
    return {
        "Shared families": ", ".join(sorted(shared)) or "None",
        "Split status": "Block" if shared else "Ready for practice",
        "Development / held": f"{len(dev)} / {len(held)}",
        "Initial agreement": f"{len(labels) - len(disputes)}/{len(labels)}",
        "Review IDs": ", ".join(disputes) or "None",
        "Unknown labels": sum(v["final"] == "NONE" for v in labels.values()),
    }


def run(api=None, change=False):
    return evaluate(api, change, shared_families)
