"""Exercise ownership, quota, queue and failure boundaries with an in-memory provider."""

import json
from pathlib import Path
import tempfile
import unittest

import lab


class Fake:
    def __init__(self):
        self.calls, self.prompts, self.images = [], [], []

    def chat(self, prompt, **kw):
        self.prompts.append(prompt)
        if "INTERRUPT" in prompt:
            raise RuntimeError("sensitive diagnostics")
        if "image" in kw:
            self.images.append(kw["image"])
        self.calls.append({"model": kw.get("model", "Qwen4"), "tokens": 40})
        return "Simulated response."

    def decide(self, data):
        self.calls.append({"model": "D3-Nano", "tokens": None})
        return {"answers": [{"name": "route", "choice": "code"}]}

    def rerank(self, query, docs):
        self.calls.append({"model": "Reranker", "tokens": 30})
        return [(0, 0.95)]


class PlatformTests(unittest.TestCase):
    def setUp(self):
        self.now = 100.0
        self.api = Fake()
        self.s = lab.Platform(self.api, clock=lambda: self.now)
        self.addCleanup(self.s.close)
        self.a, self.b = self.s.provision("alice"), self.s.provision("bob")
        self.admin = self.s.provision("operator", "admin")

    def test_auth_and_ownership(self):
        with self.assertRaises(PermissionError):
            self.s.enqueue("invalid", lab.DEFAULT)
        with self.assertRaises(PermissionError):
            self.s.dashboard(self.a)
        self.s.enqueue(self.a, "chat first student")
        self.assertEqual(self.s.history(self.b), [])
        self.assertNotIn("first student", json.dumps(self.s.dashboard(self.admin)))
        self.assertNotIn(self.a, "\n".join(self.s.db.iterdump()))

    def test_atomic_admission_and_quota_expiry(self):
        self.s.enqueue(self.a, "chat one | chat two")
        with self.assertRaises(ValueError):
            self.s.enqueue(self.a, "chat three | chat four")
        self.assertEqual(len(self.s.history(self.a)), 2)
        self.s.enqueue(self.a, "chat three")
        self.now += 59.9
        with self.assertRaises(ValueError):
            self.s.enqueue(self.a, "chat four")
        self.s.enqueue(self.b, "chat independent")
        self.now = 160
        self.assertEqual(self.s.enqueue(self.a, "chat four"), [5])

    def test_bad_batch_never_partially_accepted(self):
        for bad in ["", "chat Hello | unknown service", "chat 1|chat 2|chat 3|chat 4",
                    "auto", "search " + "x" * 351]:
            with self.subTest(prompt=bad), self.assertRaises(ValueError):
                self.s.enqueue(self.a, bad)
        self.assertEqual(self.s.history(self.a), [])

    def test_context_is_private_and_worker_is_fifo(self):
        self.s.enqueue(self.a, "chat First user")
        self.s.enqueue(self.b, "chat Second user")
        self.s.enqueue(self.a, "chat Continue")
        self.assertEqual([self.s.process_one() for _ in range(4)], [1, 2, 3, None])
        self.assertNotIn("First user", self.api.prompts[1])
        self.assertIn("First user", self.api.prompts[2])
        self.assertNotIn("Second user", self.api.prompts[2])

    def test_failure_does_not_block_next_job(self):
        with self.assertRaisesRegex(ValueError, "All service requests failed"):
            lab.run(self.api, "chat INTERRUPT")
        self.s.enqueue(self.a, "chat INTERRUPT | chat follow up")
        self.s.process_one()
        self.s.process_one()
        rows = self.s.history(self.a)
        self.assertEqual([r["state"] for r in rows], ["failed", "completed"])
        self.assertNotIn("sensitive diagnostics", json.dumps(rows))
        self.assertNotIn("INTERRUPT", self.api.prompts[-1])
        self.assertEqual(self.s.dashboard(self.admin)["Reported tokens"], 40)

    def test_model_selection_and_usage(self):
        self.s.enqueue(self.a, "auto Write a test. | search Where? | vision Read the buttons.")
        for _ in range(3):
            self.s.process_one()
        dashboard = self.s.dashboard(self.admin)
        self.assertEqual(dashboard["Jobs by service"], {"code": 1, "search": 1, "vision": 1})
        self.assertEqual(dashboard["Reported tokens"], 110)
        self.assertEqual(dashboard["Responses without token counts"], 1)
        self.assertEqual(dashboard["Successful gateway responses by model"]["Holo4-27B"], 1)
        self.assertTrue(self.api.images[0].startswith(b"\x89PNG"))

    def test_restart_with_pending_work_in_temporary_database(self):
        with tempfile.TemporaryDirectory() as folder:
            db = Path(folder) / "jobs.sqlite"
            app = lab.Platform(db=db)
            try:
                token = app.provision("alice")
                app.enqueue(token, lab.DEFAULT)
            finally:
                app.close()
            reopened = lab.Platform(db=db)
            try:
                reopened.process_one()
                self.assertTrue(reopened.history(token)[0]["answer"].startswith("[D1]"))
            finally:
                reopened.close()

    def test_rejects_unapproved_auto_route(self):
        self.api.decide = lambda payload: {"answers": [{"name": "route", "choice": "vision"}]}
        self.s.enqueue(self.a, "auto Browse a diagram")
        self.s.process_one()
        self.assertFalse(self.api.images)
        self.assertEqual(self.s.history(self.a)[0]["state"], "failed")

    def test_all_fixtures(self):
        for text in [lab.DEFAULT, *lab.PROMPTS]:
            with self.subTest(text=text):
                data = lab.run(None, text)
                self.assertIsNone(data["Administrator metrics"]["Reported tokens"])
                self.assertEqual(data["Initial queue"]["queued"], len(data["Worker order"]))
                json.dumps(data, allow_nan=False)


if __name__ == "__main__":
    unittest.main()
