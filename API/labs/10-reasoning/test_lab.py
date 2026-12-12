"""Validate measurement and grading independently of generated responses."""

from collections import Counter
import json
import unittest

import lab


class Fake:
    def __init__(self, answers):
        self.calls, self.requests = [], []
        self.answers = iter(answers)

    def chat(self, prompt, **kw):
        self.requests.append((prompt, kw))
        answer = next(self.answers)
        if isinstance(answer, Exception):
            raise answer
        self.calls.append({"seconds": 0.25 * len(self.requests),
                           "tokens": 20 if len(self.requests) % 2 else None})
        return answer


class BenchmarkTests(unittest.TestCase):
    def test_reference_answers_and_grammars(self):
        for task, (_, reference) in lab.BANK.items():
            self.assertTrue(lab.grade(task, reference)["correct"])
        self.assertFalse(lab.grade("search", "The answer is 3.")["format_ok"])
        self.assertTrue(lab.grade("search", "2")["format_ok"])
        self.assertFalse(lab.grade("search", "2")["correct"])
        self.assertEqual(lab.grade("code", "n+n")["checks"], 2)
        self.assertTrue(lab.grade("code", "(n + 0)*n")["correct"])

    def test_rejects_out_of_grammar_code(self):
        for expression in ["call()", "n ** 2", "n * n + 0.0", "x", "True", "n +", "n " * 99]:
            with self.subTest(expression=expression):
                self.assertFalse(lab.grade("code", expression)["format_ok"])

    def test_fixtures_are_measurement_free(self):
        data = lab.run(None, "all 1")
        self.assertEqual(len(data["Observations"]), 18)
        for s in data["Summary"]:
            self.assertEqual((s["accuracy_pct"], s["checks_passed"]), (66.7, 6))
            self.assertIsNone(s["mean_s"])
            self.assertIsNone(s["mean_tokens"])
        json.dumps(data, allow_nan=False)

    def test_three_trials_rotate_order(self):
        roles = list(lab.plan(*lab.design("all 3")))
        self.assertEqual(len(roles), 54)
        self.assertEqual(len(set(roles)), 54)
        for task in lab.BANK:
            for position in range(3):
                self.assertCountEqual([s for name, trial, s in roles[position::3] if name == task],
                                      lab.LEVELS)

    def test_identical_prompts_with_varying_effort(self):
        fake = Fake(["3", "4", "3"])
        summary = lab.run(fake, lab.DEFAULT)["Summary"]
        self.assertEqual(len(Counter(p for p, _ in fake.requests)), 1)
        self.assertEqual([opts["effort"] for _, opts in fake.requests], list(lab.LEVELS))
        self.assertEqual([opts["max_tokens"] for _, opts in fake.requests], [1024] * 3)
        self.assertEqual([s["correct"] for s in summary], [1, 0, 1])
        self.assertIsNone(summary[1]["mean_tokens"])
        self.assertEqual(summary[2]["mean_s"], 0.75)

    def test_gaps_are_distinct_from_losses(self):
        api = Fake(["4", RuntimeError("private diagnostics"), "3"])
        result = lab.run(api, lab.DEFAULT)
        self.assertNotIn("private diagnostics", json.dumps(result))
        high, extra = result["Paired comparisons"]
        self.assertEqual((high["incomplete"], high["losses"]), (1, 0))
        self.assertEqual((extra["wins"], extra["sign_test_p"]), (1, 1.0))

    def test_sign_test_and_ties(self):
        rows = [{"task": "search", "trial": t, "effort": level, "status": "reply",
                 "correct": level == "high"} for t in range(6) for level in lab.LEVELS]
        high, extra = lab.paired_results(rows)
        self.assertEqual(high["sign_test_p"], 0.03125)
        self.assertEqual(extra["ties"], 6)
        self.assertIsNone(extra["sign_test_p"])

    def test_request_guards(self):
        for payload in ["", "search 0", "all 4", "all -2", "search 3 x", "unknown"]:
            with self.assertRaises(ValueError):
                lab.run(None, payload)
        fake = Fake([RuntimeError("fail")] * 3)
        with self.assertRaisesRegex(ValueError, "Three consecutive"):
            lab.run(fake, "all 3")
        self.assertEqual(len(fake.requests), 3)


if __name__ == "__main__":
    unittest.main()
