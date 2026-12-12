import unittest
from pathlib import Path
from unittest.mock import patch

from langchain_core.messages import AIMessage
from pydantic import ValidationError

from planner.catalog import check_prerequisite
import solved


class ToolTests(unittest.TestCase):
    def setUp(self):
        self.args = {"course": "CS301", "completed": ["CS101"]}
        self.call = {"name": "check_prerequisite", "args": self.args, "id": "request"}

    def test_prerequisite(self):
        for case, decision, missing in [("normal", "Blocked", "CS201"), ("change", "Eligible", "None")]:
            out = solved.run(case, False, Path("."))
            self.assertEqual((out["Decision"], out["Missing"]), (decision, missing))

    def test_bad_type_stops(self):
        out = solved.run("error", False, Path("."))
        self.assertIn("Invalid arguments", out["Error"])
        self.assertNotIn("Decision", out)

    def test_extra_and_missing_fields(self):
        for proposal in ({"course": "CS301"}, {**self.args, "override": True}):
            with self.assertRaises(ValidationError):
                solved.matches_request(proposal, self.args)

    def test_refuse_changed_request(self):
        self.assertFalse(solved.matches_request({**self.args, "completed": ["CS201"]}, self.args))

    def test_reject_unexpected_calls(self):
        for calls in ([], [self.call, self.call], [{**self.call, "name": "enroll"}],
                      [{**self.call, "args": {**self.args, "course": "CS101"}}]):
            message = AIMessage(content="", tool_calls=calls)
            with self.assertRaises(ValueError):
                solved.dispatch(message, self.args)

    def test_unknown_and_duplicate(self):
        for codes in (["CS999"], ["CS101", "CS101"]):
            with self.assertRaises(ValueError):
                check_prerequisite.invoke({"course": "CS301", "completed": codes})

    def test_binding(self):
        with patch("solved.chat") as chat:
            chat.return_value.bind_tools.return_value.invoke.return_value = AIMessage(
                content="", tool_calls=[self.call])
            out = solved.run("normal", True, Path("."))
            chat.return_value.bind_tools.assert_called_once_with(
                [check_prerequisite], tool_choice="check_prerequisite")
        self.assertEqual(out["Decision"], "Blocked")
