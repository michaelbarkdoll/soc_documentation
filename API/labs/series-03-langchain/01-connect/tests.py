import unittest
from pathlib import Path
from unittest.mock import patch

from langchain_core.language_models.fake_chat_models import FakeListChatModel

import solved


class ChatTests(unittest.TestCase):
    def test_known_course(self):
        out = solved.run("normal", False, Path("."))
        self.assertEqual(out["Course"], "CS101")
        self.assertEqual(out["Client"], "FakeListChatModel")
        self.assertEqual(out["Code check"], "Match")

    def test_other_course(self):
        out = solved.run("change", False, Path("."))
        self.assertEqual(out["Course"], "CS210")
        self.assertEqual(out["Code check"], "Match")

    def test_unknown_never_contacts_siu(self):
        with patch("planner.gateway.chat") as connect:
            self.assertIn("Error", solved.run("error", True, Path(".")))
            connect.assert_not_called()

    def test_full_codes(self):
        self.assertTrue(solved.names_course("cs101 and CS101.", "CS101"))
        for text in ("No code", "CS1010", "CS101 or CS301"):
            self.assertFalse(solved.names_course(text, "CS101"))

    def test_wrong_code_is_visible(self):
        fake = FakeListChatModel(responses=["CS301 is the first course."])
        with patch("planner.gateway.chat", return_value=fake):
            result = solved.run("normal", True, Path("."))
        self.assertEqual(result["Code check"], "Review")
        self.assertIn("Error", result)
