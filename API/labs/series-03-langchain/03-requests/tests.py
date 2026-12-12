import json
import unittest
from pathlib import Path
from unittest.mock import patch

from langchain_core.language_models.fake_chat_models import FakeListChatModel
from pydantic import ValidationError

import solved


class ValidationTests(unittest.TestCase):
    def test_values(self):
        for case, term, cap in [("normal", "fall", "12"), ("change", "spring", "9")]:
            out = solved.run(case, False, Path("."))
            self.assertEqual((out["Term"], out["Credit limit"]), (term, cap))
            self.assertNotIn("Error", out)

    def test_type_failure(self):
        self.assertIn("max_credits failed int_type", solved.run("error", False, Path("."))["Error"])

    def test_boundaries(self):
        good = dict(course="CS101", term="spring", max_credits=1)
        for limit in (1, 18):
            self.assertEqual(solved.parse_request(json.dumps({**good, "max_credits": limit})).max_credits, limit)
        for value in (0, 19, 1.0, True, "9", None):
            with self.assertRaises(ValidationError):
                solved.parse_request(json.dumps({**good, "max_credits": value}))

    def test_bad_fields(self):
        good = dict(course="CS101", term="fall", max_credits=9)
        for bad in ({"term": "autumn"}, {"course": "cs1"}, {"enroll": True}):
            with self.assertRaises(ValidationError):
                solved.parse_request(json.dumps({**good, **bad}))

    def test_semantic_failure(self):
        reply = json.dumps(dict(course="CS301", term="spring", max_credits=12))
        with patch("planner.gateway.chat", return_value=FakeListChatModel(responses=[reply])):
            out = solved.run("normal", True, Path("."))
        self.assertEqual(out["Validation"], "Accepted")
        self.assertIn("disagrees", out["Error"])
