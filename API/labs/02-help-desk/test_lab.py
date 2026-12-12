"""One fictional queue, three decisions and two distinct kinds of review."""

import unittest
from unittest.mock import Mock

from lab import ARTICLES, DEFAULT, PROMPTS, prediction, route, run


def fake_service(clarity=0.95, outage=0.02, topic="network"):
    api = Mock()
    api.decide.return_value = {"answers": [
        {"name": "outage", "probability": outage},
        {"name": "clear", "probability": clarity},
        {"name": "topic", "choice": topic},
    ]}
    api.chat.return_value = "Select Lab Access in the practice VPN client."
    return api


class RoutingTests(unittest.TestCase):
    def test_default_queue_and_denominator(self):
        report = run(None, DEFAULT)
        self.assertEqual(report["Ticket"], 9)
        self.assertEqual(report["Source"], "N-07")
        self.assertEqual(report["Final queue"], "network")
        self.assertEqual(sum(r["Open"] for r in report["Open queue including new ticket"]), 9)
        self.assertEqual(len(report["Labeled examples with keyword routing"]), 8)
        self.assertTrue(report["Keyword baseline on labeled tickets"].startswith("6/8"))

    def test_threshold_equality_and_precedence(self):
        self.assertEqual(route("library", 0.8, 0.69, 0.8)[0], "library")
        self.assertEqual(route("network", 0.799, 0.0, 0.8)[0], "review")
        self.assertEqual(route("network", 0.8, 0.7, 0.8)[:2], ("review", "High"))
        self.assertEqual(route("printing", 0.3, 0.7, 0.8)[:2], ("review", "High"))

    def test_examples_and_isolation(self):
        expected = ["review", "review", "review", "library"]
        for text, destination in zip(PROMPTS, expected):
            record = run(None, text)
            self.assertEqual(record["Final queue"], destination)
            self.assertEqual(record["Ticket"], 9)
        self.assertTrue(run(None, PROMPTS[2])["Keyword baseline on labeled tickets"].startswith("2/8"))

    def test_d3_answer_order_and_evidence(self):
        api = fake_service()
        result = run(api, DEFAULT)
        request = api.decide.call_args.args[0]
        self.assertEqual(request["model"], "D3-Nano")
        self.assertEqual(request["input"], DEFAULT)
        self.assertEqual(len(request["questions"]), 3)
        self.assertEqual(result["Draft for staff review"], api.chat.return_value)
        self.assertIn(ARTICLES["network"][2], api.chat.call_args.args[0])
        self.assertNotIn(ARTICLES["printing"][2], api.chat.call_args.args[0])

    def test_group_and_ambiguous_requests_skip_chat(self):
        for api in (fake_service(outage=0.82), fake_service(clarity=0.2)):
            with self.subTest(api=api):
                self.assertEqual(run(api, DEFAULT)["Final queue"], "review")
                api.chat.assert_not_called()

    def test_malformed_answers_do_not_draft(self):
        missing = fake_service()
        missing.decide.return_value = {"answers": []}
        for api in (missing, fake_service(topic="other"), fake_service(clarity=float("nan")),
                    fake_service(outage=-0.1)):
            with self.assertRaises(ValueError):
                prediction(api, DEFAULT)
            api.chat.assert_not_called()

    def test_invalid_thresholds(self):
        for threshold in ("bad", "-1", "2", "nan"):
            with self.assertRaises(ValueError):
                run(None, f"# threshold: {threshold}\nMy print job is stuck.")


if __name__ == "__main__":
    unittest.main()
