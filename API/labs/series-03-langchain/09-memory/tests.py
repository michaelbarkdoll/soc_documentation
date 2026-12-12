import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from langgraph.checkpoint.sqlite import SqliteSaver

from planner.graphs import memory_graph, thread
from planner.restart import seed
import solved


class MemoryTests(unittest.TestCase):
    def test_resume_after_process_exit(self):
        with TemporaryDirectory() as temp:
            out = solved.run("normal", False, Path(temp))
            self.assertEqual(list(Path(temp).iterdir()), [])
        self.assertEqual(out["Thread"], "A")
        self.assertEqual(out["Restored"], "CS101")
        self.assertEqual(out["History"], "saved → CS201 eligible")
        self.assertEqual(out["Other thread"], "B has 1 event")

    def test_empty_list_has_a_saved_record(self):
        with TemporaryDirectory() as temp:
            out = solved.run("change", False, Path(temp))
        self.assertEqual(out["Restored"], "none")
        self.assertEqual(out["Missing"], "CS101")
        self.assertEqual(out["History"], "saved → CS201 blocked")

    def test_absent_record_skips_chat(self):
        with TemporaryDirectory() as temp, patch("planner.gateway.chat") as connect:
            out = solved.run("error", True, Path(temp))
        connect.assert_not_called()
        self.assertIn("Error", out)
        self.assertNotIn("History", out)

    def test_a_and_b_reopen_in_one_database(self):
        with TemporaryDirectory() as temp:
            db = Path(temp) / "records.sqlite"
            seed(db, "09", {"A": ["CS101"], "B": []})
            with SqliteSaver.from_conn_string(str(db)) as saver:
                graph = memory_graph(saver)
                graph.invoke({"course": "CS201"}, config=solved.config_for("B"))
                a = graph.get_state(thread("A")).values
                b = graph.get_state(thread("B")).values
                self.assertEqual(a, {"completed": ["CS101"], "history": ["saved"]})
                self.assertEqual(b["decision"], "blocked")
                self.assertEqual(b["completed"], [])

    def test_exact_ids(self):
        for name in ["A", "B", "C"]:
            self.assertEqual(solved.config_for(name)["configurable"]["thread_id"], name)
