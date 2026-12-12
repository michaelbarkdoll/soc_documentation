import unittest
from pathlib import Path
from unittest.mock import patch

from langchain_core.language_models.fake_chat_models import FakeListChatModel

import solved


class GraphTests(unittest.TestCase):
    def test_normalized_before_lookup(self):
        out = solved.run("normal", False, Path("."))
        self.assertEqual(out["Node order"], "read → check → explain")
        self.assertEqual((out["Course"], out["Decision"]), ("CS201", "eligible"))
        self.assertEqual(out["Missing"], "none")

    def test_missing_course(self):
        out = solved.run("change", False, Path("."))
        self.assertEqual((out["Decision"], out["Missing"]), ("blocked", "CS201"))

    def test_unknown_skips_chat(self):
        with patch("planner.gateway.chat") as connect:
            out = solved.run("error", True, Path("."))
        self.assertEqual(out["Decision"], "unknown")
        self.assertIn("Error", out)
        connect.assert_not_called()

    def test_misleading_draft_has_no_authority(self):
        fake = FakeListChatModel(responses=["CS301 is eligible."])
        with patch("planner.gateway.chat", return_value=fake) as connect:
            out = solved.run("change", True, Path("."))
        connect.assert_called_once()
        self.assertEqual(out["Decision"], "blocked")
        self.assertEqual(out["Draft"], "CS301 is eligible.")

    def test_missing_check_never_implies_eligible(self):
        def shortcut(builder):
            builder.add_edge("read", "explain")

        with patch.object(solved, "connect", shortcut):
            out = solved.run("normal", False, Path("."))
        self.assertEqual(out["Decision"], "unchecked")
        self.assertIn("Error", out)
