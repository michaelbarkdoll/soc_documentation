"""Regression cases for provenance, refusal and malformed ranking responses."""

import json
import math
import tempfile
import unittest
from pathlib import Path

import lab


class Gateway:
    """Force A1 into second place so reranker-index bugs are visible."""

    def __init__(self):
        self.calls = []
        self.choice = "[A1]"

    def embed(self, texts):
        self.calls.append("embed")
        self.query = texts[0]
        return [[1, 0], [3, 1], [1, 0]] + [[0, 1]] * (len(texts) - 3)

    def rerank(self, query, documents):
        self.calls.append("rerank")
        self.subset = documents
        return [(1, .96), (0, .07), (3, .02), (2, .01)]

    def chat(self, prompt, **options):
        self.calls.append("chat")
        self.prompt = prompt
        return self.choice


class Retrieval(unittest.TestCase):
    def test_ingestion(self):
        rows = lab.read_passages()
        self.assertEqual(len(rows), 12)
        self.assertEqual(len({p["ID"] for p in rows}), 12)
        self.assertEqual(rows[0]["ID"], "A1")
        self.assertIn("get-ready-and-discover-the-model", rows[0]["Source"])

    def test_duplicate_id_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = Path(directory) / "repeat.md"
            fixture.write_text(lab.CORPUS.read_text(encoding="utf-8") * 2, encoding="utf-8")
            with self.assertRaises(ValueError):
                lab.read_passages(fixture)

    def test_offline_cases(self):
        for question, expected in lab.CASES.items():
            with self.subTest(question=question):
                result = lab.run(None, question)
                self.assertEqual(result["Selected ID"], expected)
                self.assertTrue(result["Evaluation"]["Matches reference"])
                self.assertEqual(len(result["Evidence"]), lab.TOP_K)
                json.dumps(result, allow_nan=False)

    def test_abstain(self):
        result = lab.run(None, "Baseball parking?")
        self.assertEqual(result["Selected ID"], "NONE")
        self.assertNotIn("https", result["Source"])

    def test_angular_distance(self):
        self.assertAlmostEqual(lab.cosine([1, 2], [2, 4]), 1)
        self.assertEqual(lab.cosine([1, 0], [0, 1]), 0)
        self.assertEqual(lab.cosine([1, 0], [-1, 0]), -1)
        self.assertEqual(lab.cosine([1, 0], [0, 0]), 0)

    def test_invalid_vectors(self):
        for bad in [[1], [math.nan, 2], [], [math.inf, 1]]:
            with self.assertRaises(ValueError):
                lab.cosine([1, 2], bad)

    def test_query_does_not_change_dictionary(self):
        a = lab.tf_idf(["connect", "home access", "campus"])
        b = lab.tf_idf(["extra words", "home access", "campus"])
        self.assertEqual(a[1:], b[1:])
        self.assertEqual(len(a[0]), 3)

    def test_reorder_by_candidate_index(self):
        api = Gateway()
        result = lab.run(api, lab.DEFAULT)
        self.assertEqual(api.calls, ["embed", "rerank", "chat"])
        self.assertIn(lab.DEFAULT, api.query)
        self.assertEqual(result["Initial order"][:2], ["A2", "A1"])
        self.assertEqual(result["Evidence"][0]["ID"], "A1")
        self.assertEqual(result["Evidence"][0]["Text"], api.subset[1])
        self.assertIn("VPN", result["Answer"])
        self.assertEqual(result["Source"], result["Evidence"][0]["Source"])
        self.assertNotIn("[F2]", api.prompt)

    def test_model_cannot_invent_citations(self):
        api = Gateway()
        for invalid in ["F2", "A1 and B9", "NONE", "", "A1, go elsewhere"]:
            api.choice = invalid
            self.assertEqual(lab.run(api, lab.DEFAULT)["Selected ID"], "NONE")

    def test_missing_embeddings(self):
        api = Gateway()
        api.embed = lambda texts: [[1, 0]]
        with self.assertRaises(ValueError):
            lab.run(api, lab.DEFAULT)

    def test_bad_rerank(self):
        api = Gateway()
        for ranking in [[], [(0, .1), (0, .2)], [(5, 0)], [(-1, .4)], [(0, math.nan)]]:
            api.rerank = lambda q, docs: ranking
            with self.assertRaises(ValueError):
                lab.run(api, lab.DEFAULT)

    def test_blank(self):
        with self.assertRaises(ValueError):
            lab.run(None, " ")


if __name__ == "__main__":
    unittest.main()
