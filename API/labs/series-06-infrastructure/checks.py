"""Shared offline assertions. The tests never send a request to SIU."""
from contextlib import redirect_stdout
import http.client
import io
import threading
import unittest
from unittest.mock import patch

from gateway import ProbeError, chat, live
from lab import practice
from operations import experiment, fixture, metrics, schedule, queue_job
from web import server

# One observable field per lab, checked independently of student code.
READINGS = {
    "01": ("Elapsed", "360 ms", "720 ms"),
    "02": ("HTTP status", 200, 503),
    "03": ("Upstream model", "Qwen4-35B-A3B-128K", "unmapped"),
    "04": ("Contains Paris", True, False),
    "05": ("Output", "vector", "text"),
    "06": ("Job", "complete", "parked"),
    "07": ("Finished", 3, 5),
    "08": ("p95", "680 ms", "260 ms"),
    "09": ("Ready", False, True),
    "10": ("Selected", "blue", "green"),
}


def checks_for(n):
    class Exercise(unittest.TestCase):
        def test_solution(self):
            with redirect_stdout(io.StringIO()) as capture:
                practice(n)
            self.assertIn("3/3", capture.getvalue())

        def test_base_and_change(self):
            name, base, change = READINGS[n]
            for mode, expected in [("run", base), ("change", change)]:
                data, values, reason = experiment(n, mode)
                self.assertEqual(values[name], expected)
                self.assertGreater(len(reason), 24)
                if n == "01":
                    self.assertEqual(values["Total tokens"], 42)
                if n == "06":
                    self.assertEqual(queue_job(data)[0][-1][0], 3 if mode == "run" else 1)
                if n == "07":
                    waves, jobs, left = schedule(data)
                    self.assertLessEqual(max(map(len, waves)), data["slots"])
                    self.assertEqual(sum(map(len, waves)) + left, data["budget"])
                    self.assertEqual(len(set(jobs)), expected)
                if n == "08":
                    self.assertNotIn("omit", str(metrics([{"ms": 100, "private": "omit"}])))

        def test_fault(self):
            data, fields, why = experiment(n, "error")
            self.assertEqual(fields, {"Status": "Stopped safely", "Remote calls": 0})
            self.assertTrue(why)
            self.assertTrue(data)

        def test_live_contract_with_stub(self):
            answer = fixture(n)["answer"]
            reply = {"choices": [{"message": {"content": answer}}],
                     "usage": {"prompt_tokens": 10, "completion_tokens": 8, "total_tokens": 18}}
            vectors = {"data": [{"index": i, "embedding": v}
                                for i, v in [(2, [0, 1]), (0, [1, 0]), (1, [1, 0])]]}
            with patch("gateway.call", side_effect=[(reply, 310), (vectors, 145)]) as send:
                result = live(n, "fictional")
                self.assertEqual(result["direct"]["answer"], answer)
                self.assertEqual(send.call_count, 2 if n == "05" else 1)
                first = send.call_args_list[0].args
                self.assertEqual(first[:2], (443, "/v1/chat/completions"))
                self.assertEqual(first[3]["reasoning_effort"], "low")
                if n == "05":
                    self.assertEqual(send.call_args_list[1].args[1], "/v1/embeddings")
                    self.assertEqual(result["ranking"]["rollback"], 1)
                self.assertNotIn("fictional", str(result))

        def test_no_remote_retry(self):
            with patch("gateway.call", side_effect=ProbeError("local 429")) as send:
                with self.assertRaises(ProbeError):
                    chat(n, "fictional")
                send.assert_called_once()

        def test_browser(self):
            if n == "08":
                self._check_dashboard()
            with server(n, 0) as app:
                thread = threading.Thread(target=app.serve_forever, args=(0.02,), daemon=True)
                thread.start()
                try:
                    for path, expected in [("/", "Predict the outcome"), ("/?view=run", "Fixture result"),
                                           ("/?view=change", "Changed input"), ("/?view=error", "Local fault"),
                                           ("/health", '"ready"'), ("/?view=live", None)]:
                        conn = http.client.HTTPConnection("127.0.0.1", app.server_port, timeout=6)
                        try:
                            conn.request("GET", path)
                            response = conn.getresponse()
                            self.assertEqual(response.status, 200 if expected else 404)
                            text = response.read().decode()
                            if expected:
                                self.assertIn(expected, text)
                            if "view=" in path and expected:
                                _, values, _ = experiment(n, path.split("=")[1])
                                for value in values.values():
                                    self.assertIn(str(value), text)
                            self.assertNotIn("Authorization", text)
                            self.assertNotIn("SIU_AI_KEY", text)
                        finally:
                            conn.close()
                finally:
                    app.shutdown()
                    thread.join(4)

        def _check_dashboard(self):
            from web import dashboard
            sample = {"client": {"http": 200, "ms": 2, "sensitive": "omit-me"},
                      "proxy": {"http": 200, "ms": 3},
                      "local client checks": {"Samples": 5, "Median": "3 ms",
                                              "p95": "500 ms", "Health": "OK"}}
            for stub, code in [(sample, 200), ({"client": {}}, 503)]:
                with patch("gateway.stack", return_value=stub) as once, dashboard(0) as app:
                    thread = threading.Thread(target=app.serve_forever, args=(0.02,), daemon=True)
                    thread.start()
                    try:
                        for _ in range(2):
                            conn = http.client.HTTPConnection(*app.server_address, timeout=4)
                            conn.request("GET", "/")
                            res = conn.getresponse()
                            text = res.read().decode()
                            conn.close()
                            self.assertEqual(res.status, code)
                            self.assertNotIn("omit-me", text)
                            self.assertIn(">OK<" if code == 200 else "Snapshot unavailable", text)
                        once.assert_called_once_with("08")
                    finally:
                        app.shutdown()
                        thread.join(4)

    Exercise.__name__ = f"Lab{n}"
    Exercise.__qualname__ = Exercise.__name__
    return Exercise


def run_tests(numbers):
    for n in numbers:
        tests = unittest.defaultTestLoader.loadTestsFromTestCase(checks_for(n))
        report = unittest.TextTestRunner(verbosity=0).run(tests)
        if not report.wasSuccessful() or report.skipped or report.testsRun != 6:
            raise SystemExit(f"Lab {n} needs review.")
        print(f"Lab {n}: {report.testsRun} tests passed including six local HTTP requests.", flush=True)
