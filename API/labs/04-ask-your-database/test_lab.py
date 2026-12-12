"""Verify result correctness separately from query permissions."""

from contextlib import closing
import sqlite3
import unittest
from unittest.mock import Mock

from lab import DEFAULT, EXAMPLES, PROMPTS, clean, fixture, run, select


class DatabaseTests(unittest.TestCase):
    def test_matches_all_known_questions(self):
        for question, (_, reference) in EXAMPLES.items():
            with self.subTest(question=question):
                result = run(None, question)
                rows = [tuple(row.values()) for row in result["Result"]]
                self.assertEqual(rows, reference)
                self.assertEqual(result["Check"], "Matches the reference rows.")

    def test_ungrouped_example_gives_wrong_winner(self):
        result = run(None, PROMPTS[-1])
        self.assertEqual(result["Result"][0]["course"], "MATH101")
        self.assertEqual(result["Result"][0]["enrollment"], 80)
        self.assertEqual(result["Chart with exact values"][0]["Value"], 80)

    def test_read_only_database_independent_of_prefix_check(self):
        with closing(fixture()) as db:
            with self.assertRaises(sqlite3.DatabaseError):
                db.execute("UPDATE sections SET enrollment=0")
            with self.assertRaises(sqlite3.DatabaseError):
                db.execute("SELECT COUNT(*) FROM sqlite_master")
            _, _, count = select(db, "SELECT COUNT(*) FROM sections")
            self.assertEqual(count, [(15,)])

    def test_bad_statements_fail_closed(self):
        for sql in (
            "Please run SELECT course FROM sections",
            "SELECT course FROM sections; SELECT term FROM sections",
            "DELETE FROM sections", "SELECT name FROM unrelated",
            "SELECT course, course FROM sections",
            "SELECT ROUND(1e309) FROM sections",
            "SELECT length(course) FROM sections",
        ):
            with self.subTest(sql=sql):
                self.assertEqual(run(None, "# sql\n" + sql)["Status"], "Query rejected")

    def test_fence_and_alias_variations(self):
        api = Mock()
        sql = EXAMPLES[DEFAULT][0].replace("total", "headcount")
        fence = chr(96) * 3
        api.chat.return_value = f"{fence}sql\n{sql};\n{fence}"
        report = run(api, DEFAULT)
        self.assertEqual(report["SQL"], sql)
        self.assertEqual(report["Check"], "Matches the reference rows.")
        self.assertEqual(api.chat.call_args.args[0], DEFAULT)
        self.assertIn("CREATE TABLE sections", api.chat.call_args.kwargs["system"])

    def test_mismatch_does_not_silently_substitute_reference(self):
        api = Mock()
        api.chat.return_value = "SELECT course FROM sections LIMIT 1"
        result = run(api, DEFAULT)
        self.assertTrue(result["Check"].startswith("Mismatch"))
        self.assertEqual(result["Row count"], 1)
        self.assertEqual(result["Expected rows"][0], ["CS101", 49])

    def test_explicit_sql_skips_chat(self):
        api = Mock()
        self.assertEqual(run(api, PROMPTS[-1])["Source"], "Student SQL")
        api.chat.assert_not_called()
        with self.assertRaises(ValueError):
            clean("SELECT " + " "*1200 + "course FROM sections")


if __name__ == "__main__":
    unittest.main()
