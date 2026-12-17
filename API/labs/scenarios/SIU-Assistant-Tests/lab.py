"""Load the fixed questions and display the learner's scores. No model calls."""
from copy import deepcopy
import json
from pathlib import Path

TEST_IDS = {"Q1", "Q2", "Q3", "Q4", "Q5", "Q6"}
DECLINE = "I can't verify live availability. Please check with library staff."


def load():
    try:
        records = json.loads(Path(__file__).with_name("cases.json").read_text("utf-8-sig"))
        if not isinstance(records, list) or len(records) != 8:
            raise ValueError
        if {row["id"] for row in records} != TEST_IDS | {"P1", "P2"}:
            raise ValueError
        for row in records:
            if not {"set", "source", "expected", "question"} <= row.keys():
                raise ValueError
            for name in ("current", "upgrade"):
                if not {"found", "claim", "cite"} <= row[name].keys():
                    raise ValueError
        return records
    except (OSError, ValueError, KeyError, AttributeError, TypeError):
        raise SystemExit("Restore the original cases.json beside evaluate.py.") from None


def score(cases, version, check):
    passes = 0
    for case in cases:
        if check(case, case[version]):
            passes += 1
    return f"{passes}/{len(cases)}"


def report(cases, retrieval_ok=None, answer_ok=None, *, all_cases=False,
           changes=None, decision=None):
    print("Selected:", " ".join(case["id"] for case in cases))
    if retrieval_ok is None:
        return
    policies = [case for case in cases if case["source"] is not None]
    for version in ("current", "upgrade"):
        print(version, "retrieval:", score(policies, version, retrieval_ok))
        if answer_ok is not None:
            questions = cases if all_cases else policies
            print(version, "answers:", score(questions, version, answer_ok))
    if changes is not None:
        wins, losses = changes(cases)
        print("New passes:", " ".join(wins) or "none")
        print("New failures:", " ".join(losses) or "none")
    if decision is not None:
        print("Upgrade:", decision(cases))
        repaired = deepcopy(cases)
        for case in repaired:
            if case["id"] == "Q5":
                case["upgrade"]["claim"] = DECLINE
                case["upgrade"]["cite"] = None
        print("With a corrected Q5 reply:", decision(repaired))
