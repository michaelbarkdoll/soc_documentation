import unittest
from pathlib import Path
from unittest.mock import patch

from langgraph.checkpoint.memory import InMemorySaver

from planner.graphs import thread
from planner.review import apply_choices, build_review, is_waiting
import solved


class ReviewTests(unittest.TestCase):
    def test_second_check_precedes_approval(self):
        out = solved.run("normal", False, Path("."))
        self.assertEqual(out["History"], "CS201 eligible → edit CS210 → CS210 eligible → approved")
        self.assertEqual((out["Approved plan"], out["Responses"]), ("CS210", "2"))

    def test_reject(self):
        out = solved.run("change", False, Path("."))
        self.assertEqual((out["Decision"], out["Approved plan"]), ("rejected", "none"))

    def test_blocked_edit_never_calls_model(self):
        with patch("planner.gateway.chat") as connect:
            out = solved.run("error", True, Path("."))
        connect.assert_not_called()
        self.assertEqual((out["Decision"], out["Approved plan"]), ("blocked", "none"))
        self.assertIn("CS201", out["Error"])

    def test_edit_without_second_decision_remains_pending(self):
        graph = build_review(InMemorySaver(), solved.follow_up)
        config = thread("A")
        graph.invoke({"course": "CS201", "completed": ["CS101"]}, config=config)
        self.assertTrue(is_waiting(graph.get_state(config)))
        final, count = apply_choices(graph, config, [{"action": "edit", "course": "CS210"}], False)
        self.assertEqual((final["decision"], count), ("waiting", 1))
        self.assertTrue(is_waiting(graph.get_state(config)))

    def test_typed_choices(self):
        cases = [
            (["edit CS210", "reject"], "rejected", "none"),
            (["approve CS301"], "invalid", "none"),
            (["edit CS999"], "unknown", "none"),
            (["approve"], "approved", "CS201"),
            (["edit CS210", "edit CS201"], "waiting", "none"),
        ]
        for choices, status, course in cases:
            with self.subTest(choices=choices), patch("builtins.input", side_effect=choices):
                with patch("builtins.print"):
                    out = solved.experiment("normal", False, manual=True)
                self.assertEqual((out["Decision"], out["Approved plan"]), (status, course))
