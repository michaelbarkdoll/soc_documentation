# Lab 12 solution · Enterprise AI service platform

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**What happens when a worker disappears after it starts a request?** We give each worker a short period of exclusive ownership, then allow one replacement to take over. The crucial test is whether the old worker can still change the answer. This example uses synthetic prompts, a temporary SQLite database and an injected clock so that you can reproduce a timeout without waiting.

[Service](lab.py) · [Tests](test_lab.py) · [Container](Dockerfile)

Make a copy of `API/labs`. From that copy run `python3 run.py 12 --test` or `py -3 run.py 12 --test` on Windows. Start with nine passing tests. Put the changes below in the copied `12-platform` directory. Only use fictional records because the example stores the text of each question and answer.

## Design and expected observations

```text
Student session -> principal -> parse whole batch -> atomic quota check and insert
                                      |
                                      v
                            SQLite FIFO job table <--- owner-filtered student history
                                      |         \---- role-checked aggregate view
                                      v
                  claim and commit -> route -> context -> provider
                                      |
                         conditional completion or redacted failure
                                      |
                   expired claim -> retry once or terminal failure
```

The trusted host creates student and operator accounts. Only digests of local tokens persist. Every history query derives the owner from the authenticated session. A name in a question cannot select another person’s history. The administrator gets aggregate metrics. Deny a student’s dashboard request, deny an invalid session and return an empty list to a peer without submissions. The gateway credential is separate and stays with the service.

The default search moves job 1 from queued to completed and returns D1, the VPN passage. The local result has no token figure. In `chat Define latency. | chat Give an example of it.` the worker processes 1 then 2. The first offline answer reports zero earlier turns. The second reports one. Here “it” refers to latency. A fresh submission starts a new in-memory database and again reports zero. Context includes up to two earlier completed rows for that owner and resolved route, in chronological order.

| Job type | Expected offline result | Typical successful live requests | Model |
| --- | --- | ---: | --- |
| search | Best lexical overlap, D1 for default | 1 | Qwen3-Reranker-4B |
| chat | Number of earlier turns | 1 | Qwen4-35B-A3B-128K |
| code | Programming fixture, no code execution | 1 | Qwen4-35B-A3B-128K |
| vision | Cancel, Save | 1 | Holo4-27B with the fixed image |
| auto | “Python” selects code locally | 2 | D3-Nano then the chosen chat, code or search service |

Only explicit vision may send the fixed image. An unrecognized classifier result fails the job. Live choices and counts can vary. An early failure can avoid a second call. Retries can add attempts. Use the calls recorded by the client as observations of responses. A local fixture uses no gateway calls. A missing provider count is unknown.

For the supplied `Fake` and batch `auto Write a test. | search Where? | vision Read the buttons.`, the first job records D3-Nano with missing usage then code with 40 tokens. Search adds 30 and vision adds 40. Three jobs generate four recorded responses, three numeric counts totaling 110 tokens and one missing count. This is a mock calculation, independent of billing.

## A. Atomic admission

Use one service instance and the injected clock from `test_atomic_admission_and_quota_expiry`. Keep the worker paused while inserting. The query counts all states with `queued > now - 60`. Validation precedes insertion. The quota check and inserts share a single write transaction.

| Clock | Operation | Decision | Pending A / B | FIFO IDs |
| ---: | --- | --- | --- | --- |
| 100.0 | A submits two | Accept both | 2 / 0 | 1, 2 |
| 100.0 | A submits two more | Reject entire batch | 2 / 0 | 1, 2 |
| 100.0 | A submits one | Accept | 3 / 0 | 1, 2, 3 |
| 159.9 | A requests a fourth | Reject | 3 / 0 | 1, 2, 3 |
| 159.9 | B submits one | Accept | 3 / 1 | 1, 2, 3, 4 |
| 160.0 | A retries | Accept | 4 / 1 | 1, 2, 3, 4, 5 |

A’s first three jobs are still pending at 160, but they have aged out of the quota window. To check pending counts, add these assertions immediately after the last enqueue in that test.

```python
        self.assertEqual([len(self.s.history(t)) for t in (self.a, self.b)], [4, 1])
        self.assertEqual(self.s.dashboard(self.admin)["Jobs by state"], {"queued": 5})
        self.assertEqual([self.s.process_one() for _ in range(6)], [1, 2, 3, 4, 5, None])
```

## B. Bounded recovery

Use a clean temporary database for this example. In `lab.py` replace the last row of the jobs table definition inside `SCHEMA` with these rows. For an existing database use a migration. `CREATE TABLE IF NOT EXISTS` leaves an older table unchanged.

```sql
    answer TEXT, duration REAL, usage TEXT,
    claimed REAL, attempts INTEGER NOT NULL DEFAULT 0, claim_id TEXT);
```

Replace `Platform.process_one` with the three methods and two constants below. Keep the existing imports. The example uses one synchronous worker and a dedicated provider client per worker. A claim lasts 30 seconds. At expiry an older result is rejected even if the replacement has yet to run. Reap expired claims whenever the next worker polls. End the job after two exhausted attempts. A handled provider error ends immediately.

```python
    LEASE = 30.0
    MAX_ATTEMPTS = 2

    def claim(self):
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            cutoff = self.clock() - self.LEASE
            self.db.execute(
                """UPDATE jobs SET state='failed', answer='Worker timed out.',
                   claimed=NULL, claim_id=NULL
                   WHERE state='running' AND claimed<=? AND attempts>=?""",
                (cutoff, self.MAX_ATTEMPTS))
            row = self.db.execute(
                """SELECT id FROM jobs WHERE attempts < ? AND
                   (state='queued' OR (state='running' AND claimed<=?))
                   ORDER BY id LIMIT 1""", (self.MAX_ATTEMPTS, cutoff)
            ).fetchone()
            if row is None:
                return None
            self.db.execute(
                """UPDATE jobs SET state='running', claimed=?, claim_id=?,
                   attempts=attempts+1 WHERE id=?""",
                (self.clock(), secrets.token_hex(16), row["id"]))
            return dict(self.db.execute(
                "SELECT * FROM jobs WHERE id=?", (row["id"],)).fetchone())

    def finish(self, job, route, state, answer, usage, duration):
        if state not in ("completed", "failed"):
            raise ValueError("Invalid terminal state.")
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            result = self.db.execute(
                """UPDATE jobs SET route=?, state=?, answer=?, usage=?, duration=?,
                   claimed=NULL, claim_id=NULL
                   WHERE id=? AND state='running' AND claim_id=? AND claimed>?""",
                (route, state, answer, json.dumps(usage), duration,
                 job["id"], job["claim_id"], self.clock() - self.LEASE))
            return result.rowcount == 1

    def process_one(self):
        job = self.claim()
        if job is None:
            return None
        route = job["route"]
        start = time.monotonic()
        before = len(self.api.calls) if self.api is not None else 0
        try:
            if route == "auto":
                route = route_request(self.api, job["prompt"])
            rows = self.db.execute(
                """SELECT prompt,answer FROM jobs WHERE owner=? AND route=?
                   AND state='completed' AND id<? ORDER BY id DESC LIMIT 2""",
                (job["owner"], route, job["id"])).fetchall()
            prior = [{"question": r["prompt"], "answer": r["answer"][:500]}
                     for r in reversed(rows)]
            answer = execute(self.api, route, job["prompt"], prior)
            state = "completed"
        except (RuntimeError, KeyError, IndexError, ValueError, OSError, TypeError):
            state, answer = "failed", "Service unavailable."
        usage = [] if self.api is None else [
            {"model": c["model"], "tokens": c.get("tokens")}
            for c in self.api.calls[before:]]
        elapsed = None if self.api is None else round(time.monotonic() - start, 3)
        if not self.finish(job, route, state, answer, usage, elapsed):
            return "Discarded stale result for job " + str(job["id"])
        return job["id"]
```

A replacement may send the same request after the first provider accepted it. The provider could charge twice even though the application stores one final answer. Here the usage table includes only the accepted attempt. Expose retry counts separately. For deployment, store attempt-level events, reconcile provider records and use idempotency support when available. Bound the upstream deadline below the lease or implement renewal. Keep transactions short so another student can submit during inference.

## C. Local status view and tests

Add these methods inside `Platform`. The authenticated student action returns only that student’s rows. The operator action calls the existing administrator check before querying aggregate retry data. Both actions render text with column headings. JSON quoting keeps a newline in a reply from creating a false row.

```python
    def student_view(self, token):
        lines = ["Job | Service | State | Question | Answer"]
        for r in self.history(token):
            lines.append(" | ".join([str(r["id"]), r["route"], r["state"],
                                     json.dumps(r["prompt"]), json.dumps(r["answer"])]))
        return "\n".join(lines)

    def operator_view(self, token):
        metrics = self.dashboard(token)
        counts = metrics["Jobs by state"]
        retries = self.db.execute(
            "SELECT coalesce(sum(max(attempts-1,0)),0) FROM jobs").fetchone()[0]
        observed = metrics["Reported tokens"]
        lines = ["Metric | Count"]
        for state in ("queued", "running", "completed", "failed"):
            lines.append(f"{state} | {counts.get(state, 0)}")
        lines.append(f"Extra attempts | {retries}")
        lines.append(f"Observed tokens | {'unknown' if observed is None else observed}")
        lines.append(f"Missing counts | {metrics['Responses without token counts']}")
        return "\n".join(lines)
```

Save this short demonstration as `show_status.py` beside `lab.py`. Run `python3 show_status.py` there, or `py -3 show_status.py` on Windows. The example switches between two synthetic accounts in one local session. On a shared service, use the authenticated user’s session for each action.

```python
from lab import Platform

service = Platform()
try:
    student = service.provision("student")
    operator = service.provision("operator", "admin")
    service.enqueue(student, "chat Define latency. | chat Give an example of it.")
    print(service.operator_view(operator))
    while service.process_one() is not None:
        print(service.student_view(student))
    print(service.operator_view(operator))
finally:
    service.close()
```

The first view should show two queued jobs. After each worker step the student sees the updated rows. The final operator view should read as follows.

```text
Metric | Count
queued | 0
running | 0
completed | 2
failed | 0
Extra attempts | 0
Observed tokens | unknown
Missing counts | 0
```

An offline request has no provider response, so zero provider responses are missing token counts. That is different from calling a provider that returns a result with no token total. The mock classifier in the three-job example demonstrates that second case.

Add the following before the main guard in `test_lab.py`. Stop after claim to simulate an interruption without killing a real process. In the trace, IDs A and B stand for different opaque claims for job 1. At t=0 claim A commits. At 29.9 the replacement sees no available work. At 30.1 claim B succeeds. A’s update fails while B owns the job and again after B has committed. B’s answer remains. The second case verifies terminal timeout and release of the next job.

```python
class RecoveryTests(unittest.TestCase):
    def test_late_write_after_reopen(self):
        now = [0.0]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "work.sqlite"
            first = lab.Platform(db=path, clock=lambda: now[0])
            try:
                a = first.provision("alice")
                first.enqueue(a, "chat original")
                old = first.claim()
                self.assertEqual(old["attempts"], 1)
            finally:
                first.close()
            other = lab.Platform(db=path, clock=lambda: now[0])
            try:
                now[0] = 29.9
                self.assertIsNone(other.claim())
                now[0] = 30.1
                new = other.claim()
                self.assertEqual(new["id"], old["id"])
                self.assertNotEqual(new["claim_id"], old["claim_id"])
                self.assertEqual(new["attempts"], 2)
                def save(job, text):
                    return other.finish(job, "chat", "completed", text, [], None)
                self.assertFalse(save(old, "stale"))
                self.assertTrue(save(new, "fresh"))
                self.assertFalse(save(old, "stale"))
                self.assertEqual(other.history(a)[0]["answer"], "fresh")
            finally:
                other.close()

    def test_timeout_cap_does_not_block_peer(self):
        now = [0.0]
        app = lab.Platform(clock=lambda: now[0])
        self.addCleanup(app.close)
        a, b = app.provision("alice"), app.provision("bob")
        op = app.provision("operator", "admin")
        app.enqueue(a, "chat stalled")
        app.enqueue(b, "chat next")
        self.assertEqual(app.claim()["attempts"], 1)
        now[0] = 30.0
        self.assertEqual(app.claim()["attempts"], 2)
        now[0] = 60.0
        self.assertEqual(app.process_one(), 2)
        self.assertIsNone(app.process_one())
        self.assertEqual(app.history(a)[0]["state"], "failed")
        self.assertEqual(app.history(b)[0]["state"], "completed")
        self.assertIn("Extra attempts | 1", app.operator_view(op))

    def test_views_and_redaction(self):
        api = Fake()
        app = lab.Platform(api)
        self.addCleanup(app.close)
        a, b = app.provision("alice"), app.provision("bob")
        op = app.provision("operator", "admin")
        app.enqueue(a, "chat INTERRUPT | chat follow up")
        self.assertIn("queued | 2", app.operator_view(op))
        self.assertEqual([app.process_one(), app.process_one()], [1, 2])
        self.assertNotIn("INTERRUPT", api.prompts[-1])
        self.assertIn("Service unavailable.", app.student_view(a))
        self.assertNotIn("sensitive diagnostics", app.student_view(a))
        self.assertNotIn("follow up", app.student_view(b))
        with self.assertRaises(PermissionError):
            app.operator_view(a)
        view = app.operator_view(op)
        self.assertNotIn("follow up", view)
        for line in ["failed | 1", "completed | 1", "Observed tokens | 40",
                     "Missing counts | 0", "queued | 0"]:
            self.assertIn(line, view)
```

## D. Reproducibility and evaluation

From `API/labs` run `python3 run.py 12 --test` and `python3 run.py 12 --text "search What is a FIFO worker?"`. Use `py -3` on Windows. With the modifications above expect twelve tests and passage D2. With a Linux container runtime available, compare the same output in the image.

```bash
docker build -f 12-platform/Dockerfile -t siu-platform-lab .
docker run --rm --network none siu-platform-lab --test
docker run --rm --network none siu-platform-lab --text "search What is a FIFO worker?"
```

The first build may download Python 3.12 slim. The recipe copies `run.py`, `gateway.py`, the dialog PNG, `lab.py` and `test_lab.py`. It switches to 65534:65534. The optional demonstration script stays outside the image. If you do not have a container runtime, document the native result and review those copies. Mark the container trial as untested.

Production concerns include real session expiry and revocation, protected retention of plaintext prompts and replies, provider deadlines, independent usage accounting, monitoring and fair queuing. The example uses a single worker with a synchronized clock and synthetic data.

## Optional extension. Compare fairness across accounts

For the fairness comparison use three jobs from each user arriving together, IDs A1, A2, A3, B1, B2, B3. Each takes 2 seconds. FIFO waits are A [0,2,4] and B [6,8,10], giving median/max 2/4 and 8/10. Alternation gives A [0,4,8] and B [2,6,10], giving 4/8 and 6/10. Both finish six jobs in 12 seconds. The median gap shrinks from 6 to 2 seconds while the longest wait remains 10.
