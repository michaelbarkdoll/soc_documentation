"""No network required. The fake provider deliberately changes the retrieval order."""

import json
from pathlib import Path
import tempfile
import unittest

import lab


class Fake:
    def __init__(self, final="[S2] Freshness. [S3] Cold cache. [S1] Warm cache."):
        self.calls = []
        self.final = final

    def embed(self, texts):
        self.calls.append("embed")
        return [[1, 0]] + [[len(texts) - i, 1] for i in range(1, len(texts))]

    def rerank(self, question, docs):
        self.calls.append("rerank")
        return [(i, 0.9 - pos / 10) for pos, i in enumerate((1, 2, 0, 3, 4))]

    def chat(self, prompt, **kw):
        self.calls.append("chat")
        if len(self.calls) == 3:
            return "Consider workload temperature."
        assert "Consider workload temperature." in prompt
        return self.final


class WorkflowTests(unittest.TestCase):
    def test_fixture_prompts(self):
        ids = [["S1", "S2", "S3"], ["S1", "S3"], ["S4", "S5"], ["S6", "S7"], []]
        for text, expected in zip([lab.DEFAULT, *lab.PROMPTS], ids):
            with self.subTest(question=text):
                result = lab.run(None, text)
                self.assertEqual(result["Plan"], expected)
                self.assertCountEqual([e["ID"] for e in result["Evidence"]], expected)
                json.dumps(result, allow_nan=False)

    def test_expansion_is_bounded(self):
        result = lab.run(None, lab.DEFAULT)
        checks = result["Coverage checks"]
        self.assertEqual([c["width"] for c in checks], [2, 8])
        self.assertFalse(checks[0]["accepted"])
        self.assertTrue(checks[1]["accepted"])

    def test_abstention_skips_all_network(self):
        api = Fake()
        for query in ("Does a cache improve grades?", "What is the storage cost of caching?",
                      "What is a cache?", "Compare index and cache latency."):
            self.assertEqual(lab.run(api, query)["Report"], lab.INSUFFICIENT)
        self.assertEqual(api.calls, [])

    def test_changed_or_duplicate_quotes_fail(self):
        card = lab.load_cards()[0]
        data = {"ID": "S1", "finding": card["finding"], "limitation": card["limit"]}
        for proof in ([dict(data, finding="Altered")], [data, data], [], [dict(data, ID="S5")]):
            self.assertFalse(lab.verifier(proof, ["S1"], {"S1": card})["accepted"])
        self.assertTrue(lab.verifier([data], ["S1"], {"S1": card})["accepted"])

    def test_live_contract(self):
        api = Fake()
        result = lab.run(api, lab.DEFAULT)
        self.assertEqual(api.calls, ["embed", "rerank", "chat", "chat"])
        self.assertEqual(result["Report"], api.final)
        self.assertEqual([e["ID"] for e in result["Evidence"]], ["S2", "S3", "S1"])

    def test_unseen_number_or_bad_reference_triggers_quote_fallback(self):
        bad = "[S1] Estimated 777 ms. [S2] Different outcome. [S9] Unsupported."
        r = lab.run(Fake(bad), lab.DEFAULT)
        self.assertEqual(r["Draft audit"]["missing citations"], ["S3"])
        self.assertEqual(r["Draft audit"]["unknown citations"], ["S9"])
        self.assertIn("777", r["Draft audit"]["unseen numbers"])
        self.assertIn("840 ms", r["Report"])
        self.assertNotIn("777", r["Report"])

    def test_draft_checker_requires_human_semantic_review(self):
        wrong_direction = "[S1] Latency rose from 260 ms to 840 ms."
        card = lab.load_cards()[0]
        audit = lab.audit_draft(wrong_direction, [{"ID": "S1", "finding": card["finding"],
                                                   "limitation": card["limit"]}])
        self.assertFalse(any(audit.values()))

    def test_rejects_malformed_vectors_and_repeat_ids(self):
        for a, b in [([1], [2, 3]), ([0], [1]), ([float("nan")], [1])]:
            with self.assertRaises(ValueError):
                lab.cosine(a, b)
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder, "duplicate.json")
            p.write_text(json.dumps([lab.load_cards()[0]] * 2), encoding="utf-8")
            with self.assertRaises(ValueError):
                lab.load_cards(p)


if __name__ == "__main__":
    unittest.main()
