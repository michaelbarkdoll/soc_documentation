import unittest
from pathlib import Path
from unittest.mock import patch

from langchain_core.language_models.fake_chat_models import FakeListChatModel

import solved


class RouteTests(unittest.TestCase):
    def test_final_reply_counts(self):
        out = solved.run("normal", False, Path("."))
        self.assertEqual((out["Decision"], out["Attempts"]), ("eligible", "2"))
        self.assertEqual(out["Route"], "inspect → ask → inspect → ask → inspect → check")

    def test_question_reused(self):
        fake = FakeListChatModel(responses=["Which code?"])
        with patch("planner.gateway.chat", return_value=fake) as connect:
            result = solved.run("normal", True, Path("."))
        connect.assert_called_once()
        self.assertEqual(result["Question"], "Which code?")

    def test_complete_request_skips_chat(self):
        with patch("planner.gateway.chat") as connect:
            out = solved.run("change", True, Path("."))
        connect.assert_not_called()
        self.assertEqual(out["Attempts"], "0")
        self.assertEqual(out["Missing"], "CS201")

    def test_two_blanks_stop_before_tool(self):
        with patch.object(solved, "evaluate") as checker:
            out = solved.run("error", False, Path("."))
        checker.assert_not_called()
        self.assertEqual((out["Attempts"], out["Decision"]), ("2", "unresolved"))
        self.assertIn("Error", out)

    def test_whitespace_and_case(self):
        sample = {"course": " ", "completed": ["CS101"], "question": "Code?",
                  "replies": ["  cs210  "]}
        with patch.object(solved, "fixture", return_value=sample):
            out = solved.run("normal", False, Path("."))
        self.assertEqual((out["Decision"], out["Attempts"]), ("eligible", "1"))
