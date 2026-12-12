"""Calibrate a judge against a fixed, human-readable marking guide."""
import json
from pathlib import Path

from runner import load_lab

DATA = Path(__file__).resolve().parent / "data"


def compare(reviews, verdicts):
    """Return counts and IDs, including every malformed or missing judgment."""
    out = {"match": 0, "false_pass": [], "false_fail": [], "invalid": []}
    for review in reviews:
        key = review["id"]
        vote = verdicts.get(key)
        if vote not in ("PASS", "FAIL"):
            out["invalid"].append(key)
        elif vote == review["human"]:
            out["match"] += 1
        elif vote == "PASS":
            out["false_pass"].append(key)
        else:
            out["false_fail"].append(key)
    return out


def prompt(reviews, explicit):
    passages = {p["ID"]: p["Text"] for p in load_lab("01").baseline.read_passages()}
    # Construct a new projection. Never send the labels or explanations to the judge.
    tasks = [{"id": r["id"], "question": r["question"], "answer": r["answer"],
              "evidence": f"[{r['source']}] {passages[r['source']]}"} for r in reviews]
    rule = "Pass if the answer is supported by the evidence."
    if explicit:
        rule += (" Require relevance to the exact question and the correct citation. "
                 "Accept paraphrases. Fail overstatements. Pass a refusal only when "
                 "the supplied text cannot answer the question.")
    return (rule + " Return only a JSON object mapping each ID to PASS or FAIL "
            "as a quoted string. No markdown.\n" + json.dumps(tasks))


def unique_object(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate judge key")
    return dict(pairs)


def parse(text, reviews):
    try:
        votes = json.loads(text, object_pairs_hook=unique_object)
    except ValueError:
        return {}
    if not isinstance(votes, dict) or set(votes) - {r["id"] for r in reviews}:
        return {}
    return votes


def run(api=None, change=False, score=compare):
    reviews = json.loads((DATA / "reviews.json").read_text(encoding="utf-8"))
    criterion = "explicit" if change else "brief"
    if api is None:
        votes = json.loads((DATA / "judgments.json").read_text(encoding="utf-8"))[criterion]
    else:
        result = api.chat(prompt(reviews, change), effort="low", max_tokens=2048)
        votes = parse(result, reviews)
    checks = score(reviews, votes)
    return {
        "Agreement": f"{checks['match']}/{len(reviews)}",
        "False approvals": ", ".join(checks["false_pass"]) or "none",
        "False rejections": ", ".join(checks["false_fail"]) or "none",
        "Invalid IDs": ", ".join(checks["invalid"]) or "none",
        "Judge rule": criterion,
        "Source": "Qwen4 live" if api is not None else "Synthetic replay",
    }
