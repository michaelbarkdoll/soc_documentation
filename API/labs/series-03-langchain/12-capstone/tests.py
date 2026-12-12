import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from langgraph.checkpoint.sqlite import SqliteSaver

from planner.graphs import thread
from planner.restart import seed
from planner.review import apply_choices, build_review
import solved


class CapstoneTests(unittest.TestCase):
    def test_restarted_approval_only_sees_a(self):
        with TemporaryDirectory() as temp, patch.object(solved, "draft", return_value="Review") as note:
            out = solved.run("normal", True, Path(temp))
            self.assertEqual(list(Path(temp).iterdir()), [])
        self.assertEqual(out["A before review"], "CS301 blocked → CS201 eligible")
        self.assertEqual(out["B before review"], "CS999 unknown")
        self.assertEqual(out["B after review"], "unchanged")
        self.assertEqual(out["Approved plan"], "CS201")
        self.assertNotIn("CS999", note.call_args.args[-1])

    def test_rejection(self):
        with TemporaryDirectory() as temp:
            out = solved.run("change", False, Path(temp))
        self.assertEqual(out["Approved plan"], "none")
        self.assertIn("rejected", out["Review"])
        self.assertEqual(out["B after review"], "unchanged")

    def test_no_command_for_wrong_thread(self):
        with TemporaryDirectory() as temp, patch.object(solved, "apply_choices") as resume:
            out = solved.run("error", False, Path(temp))
        resume.assert_not_called()
        self.assertEqual(out["Resume"], "B")
        self.assertIn("Error", out)

    def test_both_guard_conditions(self):
        for node, pending in [((), (1,)), (("review",), ()), (("other",), (1,))]:
            self.assertFalse(solved.can_resume(SimpleNamespace(next=node, interrupts=pending)))

    def test_no_second_approval_after_completion(self):
        data = solved.fixture(solved.__file__, "normal")
        with TemporaryDirectory() as temp:
            db = Path(temp) / "saved.sqlite"
            seed(db, "12", data["records"])
            with SqliteSaver.from_conn_string(str(db)) as saver:
                graph = build_review(saver)
                self.assertTrue(solved.can_resume(graph.get_state(thread("A"))))
                self.assertFalse(solved.can_resume(graph.get_state(thread("B"))))
                apply_choices(graph, thread("A"), data["choices"], False)
                self.assertFalse(solved.can_resume(graph.get_state(thread("A"))))
                _, count = apply_choices(graph, thread("A"), data["choices"], False)
                self.assertEqual(count, 0)
