"""Freeze a development policy, then show that the tests can block a defect."""
import json
import re
from pathlib import Path

from runner import load_lab

DATA = Path(__file__).resolve().parent / "data"


def read(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def decide(rows, policy):
    """Require adequate coverage, good accuracy and no unsupported answers."""
    completed = [row for row in rows if not row.get("error")]
    hits = sum(r["selected"] == r["reference"] for r in completed)
    unknowns = [r for r in completed if r["reference"] == "NONE"]
    bad = sum(r["selected"] != "NONE" for r in unknowns)
    failures = len(rows) - len(completed)
    ok = (len(completed) >= policy["minimum_rows"]
          and len(unknowns) >= policy["minimum_unknowns"]
          and hits >= policy["accuracy_floor"] * len(completed)
          and bad <= policy["max_bad_refusals"]
          and failures <= policy["max_api_errors"])
    return ok, hits, bad, failures


def query_for(question, version):
    for word, replacement in version["replace"].items():
        question = re.sub(r"\b" + re.escape(word) + r"\b", replacement, question, flags=re.I)
    return question


def offline(cases, version):
    """Use the real Lab 05 engine. Only the query rewrite and support rule change."""
    lab = load_lab("01").baseline
    selected = {}
    for case in cases:
        query = query_for(case["question"], version)
        result = lab.run(None, query)
        passage = result["Evidence"][0]["Text"]
        shared = set(lab.terms(query)) & set(lab.terms(passage))
        selected[case["id"]] = (result["Selected ID"]
                                if len(shared) >= version["minimum_terms"] else "NONE")
    return selected


def live(api, cases, version):
    """Evaluate a companion selector prompt with the same full evidence for both arms."""
    passages = {p["ID"]: p["Text"] for p in load_lab("01").baseline.read_passages()}
    questions = {c["id"]: query_for(c["question"], version) for c in cases}
    prompt = (version["prompt"] + " Use only the evidence. Return only a JSON object "
              "mapping each question ID to its answer ID or NONE as a quoted string."
              "\nEvidence: " + json.dumps(passages) + "\nQuestions: " + json.dumps(questions))
    reply = api.chat(prompt, effort="low", max_tokens=3072)
    votes = load_lab("06").parse(reply, cases)
    return {c["id"]: (votes[c["id"]] if votes.get(c["id"]) in [*passages, "NONE"]
                      else "INVALID") for c in cases}


def evaluate(cases, version, api=None):
    if not cases or len({c["id"] for c in cases}) != len(cases):
        raise ValueError("Supply at least one case and give each a unique ID.")
    choices = offline(cases, version) if api is None else live(api, cases, version)
    return [dict(c, selected=choices[c["id"]]) for c in cases]


def check(api=None, regression=False, score=decide):
    version = read("versions.json")["B"]
    cases = read("development.json")
    rows = evaluate(cases, version, api)
    if regression:
        if api is not None:
            raise ValueError("Inject the regression in replay only.")
        # Simulate a fallback that overrides a refusal with the first lexical hit.
        target = next(row for row in rows if row["id"] == "G6")
        target["selected"] = offline([target], read("versions.json")["A"])["G6"]
    return rows, score(rows, read("policy.json"))


def gate_check(regression=False):
    return check(regression=regression)[1][0]


def run(api=None, change=False, score=decide):
    if api is not None and change:
        raise ValueError("Use replay for fault injection.")
    rows, (passed, hits, bad, errors) = check(api, change, score)
    return {
        "Decision": "PASS" if passed else "HOLD",
        "Exact selections": f"{hits}/{len(rows) - errors}",
        "Failed refusals": f"{bad}/2",
        "G6 campus parking": rows[5]["selected"],
        "G7 apartment": rows[6]["selected"],
        "API errors": errors,
        "Source": "Qwen4 live" if api is not None else "Lab 05 local + revision B",
    }
