"""Contract, trace, syntax and tutor tests. No gateway credentials required."""

import unittest
from unittest.mock import Mock

from lab import CASES, DEFAULT, PROMPTS, check, evaluate, inspect_function, run


class TutorTests(unittest.TestCase):
    def test_starter_fails_at_equality(self):
        result = run(None, DEFAULT)
        self.assertEqual(result["Tests passed"], "3/6")
        self.assertEqual(result["Trace for"], "At cutoff")
        self.assertEqual(result["Trace"], [
            {"Score": 70, "Before": 0, "Condition true": False, "After": 0}])

    def test_corrected_loop_passes_boundaries_and_permutations(self):
        plan = inspect_function(DEFAULT.replace("> 70", ">= 70"))
        rows, _ = check(plan, CASES)
        self.assertTrue(all(r["Result"] == "Pass" for r in rows))
        for scores in ([0, 70, 100], [70, 70, 69], [100, 40, 70, 10]):
            self.assertEqual(evaluate(plan, scores)[0], 2)
            self.assertEqual(evaluate(plan, scores[::-1])[0], 2)
            self.assertEqual(evaluate(plan, [*scores, 70])[0], 3)

    def test_empty_case_has_zero_steps(self):
        result = run(None, PROMPTS[1])
        self.assertEqual(result["Trace for"], "No scores")
        self.assertIn("Zero loop iterations", result["Trace"][0]["Note"])

    def test_syntax_error_before_calling_tutor(self):
        client = Mock()
        result = run(client, PROMPTS[2])
        self.assertEqual(result["Status"], "Syntax error")
        self.assertGreater(result["Line"], 0)
        client.chat.assert_not_called()

    def test_other_python_forms_are_never_executed(self):
        client = Mock()
        for source in [
            DEFAULT.replace("total = 0", "total = int('5')"),
            DEFAULT.replace("return total", "return total + 1"),
            DEFAULT.replace("+= 1", "+= True"),
            DEFAULT.replace("if score > 70:", "if score > 70 and score < 100:"),
            DEFAULT + "\nprint('unexpected')",
            DEFAULT.replace("hint: 1", "hint: 4"),
            DEFAULT.replace("effort: low", "effort: medium"),
        ]:
            with self.subTest(source=source):
                self.assertEqual(run(client, source)["Status"], "Check the exercise format")
        client.chat.assert_not_called()

    def test_only_evidence_and_coaching_notes_sent(self):
        client = Mock()
        client.chat.return_value = "Which value causes equality?"
        result = run(client, PROMPTS[0].replace("effort: low", "effort: high"))
        self.assertEqual(result["Hint"], client.chat.return_value)
        self.assertEqual(len(result["Conversation"]), 2)
        self.assertEqual(result["Hint level"], 2)
        call = client.chat.call_args
        self.assertEqual(call.kwargs["effort"], "high")
        self.assertIn("already checked", call.args[0])
        self.assertNotIn("def count_passes", call.args[0])

    def test_solution_like_hint_falls_back(self):
        client = Mock()
        client.chat.return_value = "Did you try score >= 70?"
        result = run(client, DEFAULT)
        self.assertIn("format check", result["Tutor"])
        self.assertEqual(result["Hint"], run(None, DEFAULT)["Hint"])


if __name__ == "__main__":
    unittest.main()
