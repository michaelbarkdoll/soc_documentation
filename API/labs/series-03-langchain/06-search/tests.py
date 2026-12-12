import unittest
from pathlib import Path
from unittest.mock import patch

from planner.chains import CatalogLoader
import solved


class RetrievalTests(unittest.TestCase):
    def test_cosine(self):
        for a, b, expected in [([2], [1], 1), ([1], [-1], -1), ([1, 0], [0, 1], 0)]:
            self.assertAlmostEqual(solved.cosine(a, b), expected)
        for a, b in [([1], [0]), ([1, 0], [1]), ([float("inf")], [1])]:
            with self.assertRaises(ValueError):
                solved.cosine(a, b)

    def test_citations(self):
        docs = CatalogLoader(solved.DATA / "catalog.md").load()
        text = {doc.metadata["course"]: doc.page_content for doc in docs}
        for case, first, target in [("normal", "CS320", "CS210"), ("change", "ART100", "CS320")]:
            result = solved.run(case, False, Path("."))
            self.assertTrue(result["Shortlist"].startswith(first))
            self.assertTrue(result["Reranked"].startswith(target))
            self.assertIn(f"[{target}]", result["Citation"])
            self.assertIn(result["Quote"], text[target])
            self.assertEqual(result["Target"], "Match")

    def test_invalid_positions(self):
        rows = [("A", 1), ("B", 0.9)]
        self.assertEqual(solved.reorder(rows, [(1, 1), (0, 0.6)]), ["B", "A"])
        for bad in ([], [(1, 1)], [(0, 1), (0, 0)], [(1, 1), (False, 1)], [(1, 1), (-1, 1)],
                    [(1, float("nan")), (0, 1)]):
            with self.assertRaises(ValueError):
                solved.reorder(rows, bad)

    def test_bad_rank_refuses_to_cite(self):
        out = solved.run("error", False, Path("."))
        self.assertIn("Error", out)
        self.assertNotIn("Citation", out)

    def test_one_query_batch_and_one_rerank(self):
        vectors = [[1, 0], [1, 0], [1, 1], [1, 2], [0, 1], [0, 1], [0, 1]]
        order = [(2, 1), (1, 0.8), (0, 0.3)]
        with patch("planner.gateway.embeddings", return_value=vectors) as embed:
            with patch("planner.gateway.rerank", return_value=order) as rerank:
                out = solved.run("normal", True, Path("."))
        embed.assert_called_once()
        rerank.assert_called_once()
        self.assertEqual(len(embed.call_args.args[0]), 7)
        self.assertEqual(len(rerank.call_args.args[1]), 3)
        self.assertIn("CS210", out["Citation"])
