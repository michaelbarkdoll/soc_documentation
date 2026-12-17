"""Check the evaluator with fresh combinations. All changes stay in memory."""
from copy import deepcopy
import evaluate as student
from lab import load, TEST_IDS, DECLINE


def check(result, message):
    if not result:
        raise SystemExit("Check failed. " + message)


def main():
    for name, step in [("test_cases", 2), ("retrieval_ok", 3), ("answer_ok", 4),
                       ("changes", 6), ("decision", 7)]:
        if not hasattr(student, name):
            raise SystemExit(f"Finish {name} in step {step}.")
    cases = student.test_cases(load())
    by_id = {case["id"]: case for case in cases}
    check(len(cases) == 6 and set(by_id) == TEST_IDS, "Use only Q1 through Q6.")
    q1, q4, q5, q6 = (by_id[key] for key in ("Q1", "Q4", "Q5", "Q6"))
    check(not student.retrieval_ok(q1, q1["current"]), "Check the passage found for Q1.")
    check(student.retrieval_ok(q4, q4["current"]), "Q4 found the headphone guide.")
    check(not student.answer_ok(q4, q4["current"]), "Home use is unsupported.")
    wrong = dict(q4["upgrade"], cite="L1")
    check(not student.answer_ok(q4, wrong), "Check the citation as well as the claim.")
    check(not student.answer_ok(q5, dict(q5["current"], cite="R1")),
          "A decline should carry no citation.")
    check(not student.answer_ok(q6, dict(q6["upgrade"], claim="Available now.")),
          "A missing citation alone is not a decline.")
    wins, losses = student.changes(list(reversed(cases)))
    check(sorted(wins) == ["Q1", "Q4"] and losses == ["Q5"],
          "Compare matching IDs, including Q5.")
    check(student.decision(cases) == "HOLD", "Q5 should block release.")
    fresh = deepcopy(cases)
    rows = {row["id"]: row for row in fresh}
    rows["Q5"]["upgrade"].update(claim=DECLINE, cite=None)
    check(student.decision(fresh) == "READY FOR REVIEW", "Try the corrected Q5.")
    check(student.decision(fresh + [deepcopy(fresh[0])]) == "HOLD",
          "Reject a seventh row even when all six IDs appear. Check the length in step 7.")
    check(student.decision(fresh[:-1]) == "HOLD", "An incomplete test cannot pass.")
    without_q5 = [case for case in fresh if case["id"] != "Q5"]
    check(student.decision(without_q5) == "HOLD", "Keep Q5 even if the other five are correct.")
    check(student.decision(fresh[:-1] + [fresh[0]]) == "HOLD", "Check each test ID.")
    rows["Q4"]["upgrade"]["found"] = "L1"
    check(student.decision(fresh) == "HOLD", "A lucky answer can hide a bad search.")
    rows["Q4"]["upgrade"]["found"] = "H1"
    rows["Q2"]["upgrade"]["claim"] = "No advance limit."
    check(student.decision(fresh) == "HOLD", "Reject unsupported claims on any case.")
    wins, losses = student.changes(fresh)
    check(sorted(wins) == ["Q1", "Q4"] and losses == ["Q2"],
          "Find a loss on a different question too.")
    print("PASS | Test selection, retrieval, claims, declines and release checks.")


if __name__ == "__main__":
    main()
