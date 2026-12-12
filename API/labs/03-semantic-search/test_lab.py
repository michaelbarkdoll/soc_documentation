"""Unit tests for vector math, ingestion, batch order and retrieval scoring."""

import unittest
from unittest.mock import Mock

from lab import DEFAULT, GOLD, cosine, ingest, rank, rank_of, run, tfidf


class SearchTests(unittest.TestCase):
    def test_cosine_geometry(self):
        self.assertAlmostEqual(cosine([3, 4], [6, 8]), 1)
        self.assertEqual(cosine([1, 0], [0, 1]), 0)
        self.assertEqual(cosine([1, 0], [-1, 0]), -1)
        self.assertEqual(cosine([0, 0], [2, 7]), 0)
        with self.assertRaises(ValueError):
            cosine([1], [1, 0])

    def test_ingestion_keeps_source_ids(self):
        chunks = ingest()
        self.assertEqual(len(chunks), 10)
        self.assertEqual(len({c["id"] for c in chunks}), 10)
        self.assertEqual({c["document"] for c in chunks}, set(GOLD.values()))
        self.assertEqual(chunks[0]["id"], "vpn.1")

    def test_zero_overlap_and_repeat_terms(self):
        vector, doc_a, doc_b = tfidf(["missing"], ["tile tile floor", "tile wall"])
        self.assertEqual(len(vector), 3)
        self.assertTrue(all(v == 0 for v in vector))
        self.assertIn(2.0, doc_a)
        self.assertIn(1.0, doc_b)
        self.assertEqual(run(None, "quasar")["Keyword results"], "No term overlap.")

    def test_ties_and_rank_are_deterministic(self):
        chunks = [{"id": "b.1", "document": "b"}, {"id": "a.1", "document": "a"}]
        ranked = rank(chunks, [1], [[2], [3]], True)
        self.assertEqual(rank_of(ranked, "a"), 1)
        self.assertEqual(rank_of(ranked, "b"), 2)
        self.assertIsNone(rank_of(ranked, "c"))
        self.assertEqual(rank(chunks, [1], [[0], [0]], True), [])

    def test_label_metrics_exclude_custom_query(self):
        report = run(None, "Is there a VPN?")
        lexical, concepts = report["Five labeled questions"]
        self.assertEqual(lexical["First place"], "1/5")
        self.assertEqual(lexical["Mean reciprocal rank"], 0.2)
        self.assertEqual(concepts["First place"], "5/5")
        self.assertEqual(len(report["First relevant chunk positions"]), len(GOLD))

    def test_batch_uses_instruction_only_on_questions(self):
        api = Mock()
        api.embed.return_value = [[1.0, 0.0]] * len(GOLD) + [[1.0, 0.0], *([[0.0, 1.0]] * 9)]
        report = run(api, DEFAULT)
        self.assertEqual(report["Qwen3-Embedding-4B results"][0]["Chunk"], "vpn.1")
        api.embed.assert_called_once()
        inputs = api.embed.call_args.args[0]
        self.assertEqual(len(inputs), 15)
        self.assertTrue(all(q.startswith("Instruct:") for q in inputs[:len(GOLD)]))
        self.assertTrue(all(not p.startswith("Instruct:") for p in inputs[len(GOLD):]))

    def test_invalid_response_shape_raises(self):
        api = Mock()
        for result in ([], [[1]] * 14 + [[1, 0]], [[float("inf")]] * 15):
            api.embed.return_value = result
            with self.assertRaises(ValueError):
                run(api, DEFAULT)


if __name__ == "__main__":
    unittest.main()
