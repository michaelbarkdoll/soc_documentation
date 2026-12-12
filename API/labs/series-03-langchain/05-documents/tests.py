import unittest
from pathlib import Path
from unittest.mock import patch

from langchain_core.language_models.fake_chat_models import FakeListChatModel

from planner.chains import CatalogLoader
import solved


class DocumentTests(unittest.TestCase):
    def test_sizes(self):
        a = solved.run("normal", False, Path("."))
        b = solved.run("change", False, Path("."))
        self.assertEqual(a["Documents"], "6")
        self.assertEqual(a["Course chunks"], "2")
        self.assertEqual(b["Course chunks"], "3")
        self.assertEqual(a["Topic"], "SQL")
        self.assertEqual(a["Source"], "data/catalog.md")

    def test_ids_allow_source_recovery(self):
        path = Path(__file__).with_name("data") / "catalog.md"
        docs = CatalogLoader(path).load()
        originals = {doc.metadata["course"]: doc.page_content for doc in docs}
        for size in (90, 55):
            chunks = solved.split_sources(docs, size)
            self.assertEqual(len({c.metadata["id"] for c in chunks}), len(chunks))
            for chunk in chunks:
                course, offset = chunk.metadata["id"].split("@")
                self.assertLessEqual(len(chunk.page_content), size)
                self.assertTrue(originals[course][int(offset):].startswith(chunk.page_content))

    def test_duplicate_stops_before_chat(self):
        with patch("planner.gateway.chat") as connect:
            out = solved.run("error", True, Path("."))
        self.assertIn("unique", out["Error"])
        connect.assert_not_called()

    def test_unknown_label(self):
        with patch("planner.gateway.chat", return_value=FakeListChatModel(responses=["SEMINAR"])):
            out = solved.run("normal", True, Path("."))
        self.assertEqual(out["Topic"], "Review")
        self.assertIn("Error", out)
