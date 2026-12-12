"""Exercise the review logic without importing submissions or sending requests."""

import json
import unittest

import lab


class Gateway:
    def __init__(self, *records):
        self.answer = json.dumps(records)
        self.prompts = []

    def chat(self, prompt, **options):
        self.prompts.append(prompt)
        return self.answer


FINDING = {"rule": "boundary", "function": "passed", "line": 3, "test": "Try exactly 70."}


class Review(unittest.TestCase):
    def test_presets(self):
        for sample in [lab.DEFAULT, *lab.PROMPTS]:
            json.dumps(lab.run(None, sample), allow_nan=False)

    def test_grades(self):
        report = lab.run(None, "grades")
        self.assertEqual([row["Pass"] for row in report["Boundary tests"]], [True, False, True])
        self.assertEqual(report["Static evaluation"]["Recall"], 1)
        self.assertIn("+    return score > 70", report["Changes"])
        self.assertIn("-    return score >= 70", report["Changes"])

    def test_no_clean_false_positive(self):
        for request in ("grades clean", "catalog clean"):
            result = lab.run(None, request)
            self.assertTrue(all(test["Pass"] for test in result["Boundary tests"]))
            self.assertEqual(result["Static findings"], [])
            self.assertEqual(result["Static evaluation"]["Recall"], "N/A")
            self.assertEqual(result["Changes"], "Unchanged baseline.")

    def test_catalog(self):
        out = lab.run(None, "catalog")
        self.assertEqual(out["Static evaluation"]["Missed"], ["duplicates/common"])
        self.assertEqual(out["Static evaluation"]["Recall"], .667)
        self.assertEqual(out["Boundary tests"][1]["Input"], 0)
        self.assertFalse(out["Boundary tests"][1]["Pass"])

    def test_paths_rejected(self):
        for invalid in ["grades.py", "../data", "grades before", "", "catalog dirty"]:
            with self.assertRaises(ValueError):
                lab.run(None, invalid)

    def test_only_literal_comparisons(self):
        for value in ["int('70')", "threshold", "score", "True"]:
            fn = lab.functions(f"def passed(score):\n    return score > {value}")["passed"]
            self.assertEqual(lab.threshold_tests(fn), [])

    def test_input_never_executes(self):
        code = "raise RuntimeError('never execute')\ndef passed(score):\n    return other() > 70"
        rows, tests, _ = lab.static_checks(lab.functions(code))
        self.assertEqual((rows, tests), ([], []))

    def test_model_and_static_deduplication(self):
        api = Gateway(FINDING, FINDING)
        report = lab.run(api, "grades")
        self.assertEqual(report["Model evaluation"]["True positives"], 1)
        self.assertEqual(report["Combined evaluation"]["True positives"], 2)
        self.assertEqual(len(api.prompts), 1)
        self.assertIn("return score > 70", api.prompts[0])

    def test_extra_rule_can_lower_precision(self):
        api = Gateway(dict(FINDING, rule="empty"))
        result = lab.run(api, "grades")
        self.assertEqual(result["Combined evaluation"]["False positives"], 1)
        self.assertEqual(result["Combined evaluation"]["Precision"], .667)

    def test_combination_recovers_missing_rule(self):
        api = Gateway({"rule": "duplicates", "function": "common", "line": 7,
                       "test": "Compare [1] with [1, 1]."})
        report = lab.run(api, "catalog")
        self.assertEqual(report["Combined evaluation"]["Recall"], 1)

    def test_bad_records_are_counted(self):
        api = Gateway(None, {}, dict(FINDING, function="extra"), dict(FINDING, line=-1),
                      dict(FINDING, line=True), dict(FINDING, line=6), dict(FINDING, test=""),
                      dict(FINDING, rule="made-up"))
        report = lab.run(api, "grades")
        self.assertEqual(report["Rejected model records"], 8)
        self.assertEqual(report["Model review"], [])

    def test_unusable_response(self):
        for raw in ["word salad", "{}", "42", json.dumps([{}] * 17)]:
            api = Gateway()
            api.answer = raw
            with self.assertRaises(ValueError):
                lab.run(api, "grades")


if __name__ == "__main__":
    unittest.main()
