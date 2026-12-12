import unittest
from pathlib import Path
from unittest.mock import patch

from langchain_core.language_models.fake_chat_models import FakeListChatModel

import solved


class StreamTests(unittest.TestCase):
    def test_template_roles(self):
        self.assertEqual(solved.run("normal", False, Path("."))["Roles"], "system then human")

    def test_keep_question_fixed(self):
        a = solved.run("normal", False, Path("."))
        b = solved.run("change", False, Path("."))
        self.assertEqual(a["Question"], b["Question"])
        self.assertNotEqual(a["Style"], b["Style"])
        self.assertTrue(b["Stream"].endswith("?"))
        for out in (a, b):
            self.assertEqual(out["Comparison"], "Same as invoke")
            self.assertEqual(int(out["Text pieces"]), len(out["Stream"]))

    def test_chunks_are_not_words(self):
        self.assertEqual(solved.collect(["", "My", " course", "!", ""]), (3, "My course!"))
        self.assertEqual(solved.collect(["a", " ", "b"]), (3, "a b"))
        self.assertEqual(solved.collect([]), (0, ""))

    def test_empty_stream(self):
        result = solved.run("error", False, Path("."))
        self.assertIn("Error", result)
        self.assertEqual(result["Comparison"], "Review")

    def test_live_branch_consumes_only_one_replay(self):
        fake = FakeListChatModel(responses=["First answer", "Another answer"])
        with patch("planner.gateway.chat", return_value=fake):
            self.assertEqual(solved.run("normal", True, Path("."))["Stream"], "First answer")
        self.assertEqual(fake.i, 1)
