import unittest
from pathlib import Path
from unittest.mock import patch

from langchain_core.tools import ToolException

import solved


class TraceTests(unittest.TestCase):
    def test_one_retry(self):
        out = solved.run("normal", False, Path("."))
        self.assertEqual(out["Trace"], "1 timeout → 2 eligible")
        self.assertEqual(out["Missing"], "none")

    def test_unknown_never_retried(self):
        out = solved.run("change", False, Path("."))
        self.assertEqual(out["Trace"], "1 unknown")
        self.assertEqual(out["Missing"], "unverified")

    def test_exhaustion_skips_model(self):
        with patch("planner.gateway.chat") as connect:
            out = solved.run("error", True, Path("."))
        connect.assert_not_called()
        self.assertEqual(out["Trace"], "1 timeout → 2 timeout")
        self.assertIn("Error", out)
        self.assertEqual(out["Missing"], "unverified")

    def test_tool_exception(self):
        with self.assertRaises(ToolException):
            solved.probe.invoke({"course": "CS201", "completed": [], "simulate_timeout": True})

    def test_blocked_is_not_a_timeout(self):
        sample = {"course": "CS301", "completed": ["CS101"], "timeouts": 0, "reply": "Check CS201."}
        with patch.object(solved, "fixture", return_value=sample):
            out = solved.run("normal", False, Path("."))
        self.assertEqual((out["Trace"], out["Missing"]), ("1 blocked", "CS201"))
