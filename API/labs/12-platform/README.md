# Lab 12. Enterprise AI service platform

[All labs](../README.md) · [Platform code](lab.py) · [Service tests](test_lab.py) · [Container recipe](Dockerfile)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**Capstone · 20–40 hours · Teams of two to four**

A student submits a chat question while a classmate queues a document search. The first model call fails. Which job runs next, who can inspect the conversation and what should the administrator see? Build a service that can answer all three questions using its queue, ownership rules and accounting records.

The starter implements a local Python service with SQLite, short-lived demo accounts, four application routes, a classifier and one worker. The supplied web interface runs a fresh scenario per submission. It does not provide a production sign-in system or persistent shared hosting. Your project adds a durable queue, recovery rules and a user-facing status view.

Prerequisites include relational databases, Python classes, transactions, unit tests and the request-response model used by web applications.

## Learning objectives

- Enforce ownership and privilege checks before reading or queuing data.
- Route work through an explicit service list and a single FIFO worker.
- Recover interrupted jobs while keeping duplicate processing visible.
- Present usage totals without exposing private conversations or access tokens.

## Setup

1. Download the complete [labs directory](../README.md). Open a terminal in `API/labs`. Use Python 3.10 or newer with its standard SQLite module. The desktop exercises require no additional packages.
2. Run the tests and the default search. Open the local browser interface for the examples below.
3. Use only synthetic prompts and the provided [mock screenshot](../shared/dialog.png). No real accounts, student records or confidential conversations are required.

**Windows PowerShell**

```powershell
py -3 run.py 12 --test
py -3 run.py 12
py -3 run.py 12 --web
```

**macOS or Linux**

```bash
python3 run.py 12 --test
python3 run.py 12
python3 run.py 12 --web
```

Follow the local address printed by the web command. Press Ctrl+C in the terminal to stop it. Replace `python3` with `py -3` in later Windows commands. Keep each command's double quotes around the text. The vertical bar separates jobs inside the application.

For live mode, connect to campus or the SIU VPN and run `python3 run.py 12 --live`. Enter your own SIU key at the hidden prompt. The gateway client holds that credential separately from local session tokens. Neither credential belongs in a prompt, repository, container image or submission.

## Walkthrough

### 1. Inspect the service boundary

The default run asks how to reach a campus application from home. The expected top result is document D1 about campus VPN access. Search returns the selected document directly. Each direct service normally uses one gateway request in live mode.

| Prefix | Work performed | Live model |
| --- | --- | --- |
| `search` | Rank four synthetic passages and return the leading passage | [Qwen3-Reranker-4B](../../model-guides/qwen3-reranker-4b.md) |
| `chat` | Answer a short CS question with recent context | [Qwen4-35B-A3B-128K](../../model-guides/qwen4-35b-a3b-128k.md) |
| `code` | Explain a programming concept or suggest a test without executing generated code | [Qwen4-35B-A3B-128K](../../model-guides/qwen4-35b-a3b-128k.md) |
| `vision` | Read the fixed dialog image supplied with this lab | [Holo4-27B](../../model-guides/holo4-27b.md) |
| `auto` | Choose chat, code or search, then run the selected service | [D3-Nano](../../model-guides/d3-nano.md) plus the selected model |

An automatic job can use two model calls. The classifier cannot select an image upload. The vision route requires an explicit request and can read only the fixed classroom fixture.

### 2. Trace two jobs

```bash
python3 run.py 12 --text "chat Define latency. | chat Give an example of it."
```

Read **Initial queue**, **Worker order**, **Student history** and **Administrator metrics**. In offline mode, the first response reports zero earlier turns. The second reports one. Check `process_one` to see how the worker selects up to two completed turns from the same owner and service. Explain why a different student's answer must never enter this context.

The worker claims the oldest pending row inside a short transaction. It commits the transition to `running` before waiting for a model. A later transaction records `completed` or `failed`. This lets SQLite accept new work while a request is in progress.

### 3. Compare routes

```bash
python3 run.py 12 --text "auto What is a Python list comprehension?"
python3 run.py 12 --text "vision Read the two button labels from left to right."
python3 run.py 12 --text "code Suggest a boundary test for a queue of capacity three."
```

The offline classifier uses keywords. The other offline services use term overlap or labeled responses. Repeat a selected case with `--live` if available. Record the final route, model calls and usage fields. Expect the mock dialog to read “Cancel” then “Save”. A blank token total means the provider supplied no count.

### 4. Check account isolation

Read `provision`, `principal`, `history` and `dashboard`. The trusted host provisions two students and one administrator. A random local session token identifies each principal. Only a digest is kept in the database. The service checks the student's own identity for history and requires an administrator role for aggregate metrics.

Find the automated tests that attempt a dashboard read with a student token and a history read from a peer account. Explain what would happen if the history query used a name supplied in the question. Keep client identities separate from model output.

## Experiments

### A. Test admission and backpressure

The local policy admits three jobs per user in a rolling 60-second window within one instance. All jobs count, including failures. This rule is separate from the gateway's own request limits. A new demonstration starts a new database.

1. In [test_lab.py](test_lab.py), locate the fake clock and the atomic admission test.
2. Enqueue two jobs. Try to enqueue another two as a batch. Confirm that neither new job entered the queue.
3. Submit a third job and advance the clock to 59.9 seconds. Check the fourth job's rejection, then advance to exactly 60 seconds and retry.
4. Add a case where a peer submits work during the first user's cooldown. Report both queue order and pending counts.

### B. Recover a worker interruption

Run the existing temporary-database test to understand how `Platform(db=path)` preserves pending work across restarts. The current worker can leave a job in `running` if the process exits after claiming it. Develop a recovery strategy.

1. Add a claim timestamp, attempt count and a short-lived claim identifier. Use the injected clock in tests.
2. Create a test that stops after claiming a job, advances time past a documented timeout, then starts a replacement worker.
3. Require a matching claim identifier when the worker writes a result. Show that a late response cannot overwrite a replacement's result.
4. Cap attempts and surface a terminal failure. Discuss the possibility of paying twice for a request whose first response was lost.

Use a temporary database in tests. For any persistent copy, use a private directory outside the Git checkout. The starter stores prompts and replies in plain text. Use synthetic examples only.

### C. Build a status dashboard

Create a local status view with separate student and administrator actions. Support history lookup by authenticated identity and an aggregate display with queue depth, completion counts, failures and observed token totals. Show a count of missing usage values. Provide a text table alongside any chart.

Keep the service on the local machine. Use a mock provider for repeated load experiments. Have the mock fail one job and succeed on the next. Confirm that a failure produces a redacted status, releases the worker and never enters later chat context.

### D. Package a reproducible command-line run

If you have a Linux container runtime, run the following from `API/labs` on Windows, macOS or Linux. The [Dockerfile](Dockerfile) uses a non-root account and the [build filter](Dockerfile.dockerignore) includes only the required scripts and mock image. The first build needs access to the Python base image.

```bash
docker build -f 12-platform/Dockerfile -t siu-platform-lab .
docker run --rm --network none siu-platform-lab --test
docker run --rm --network none siu-platform-lab --text "search What is a FIFO worker?"
```

These examples run offline. Compare the output with the native command. If the runtime is unavailable, provide the native test report and a review of which files the container copies. Record which environment you used.

## Check your work

- The default case queues one job and returns D1. Two related chat jobs finish in submission order.
- A peer sees no history from the first student. A student cannot read the administrator dashboard.
- A fourth immediate job fails within one account's active window. Other accounts retain their own quota.
- The mocked failure test leaves one failed job and one completed job. No private provider diagnostics appear.
- Your recovery test demonstrates that a stale claim cannot overwrite a newer result.

## Deliverables

Submit a design diagram, the revised service and dashboard, an offline test suite, run instructions and a failure analysis. Include a table of model calls per job, one interrupted-worker trace and a brief explanation of what would need to change before deployment beyond a classroom.

## Rubric

| Evidence | Points |
| --- | ---: |
| Account isolation, role checks and redacted failure handling | 20 |
| Transactional admission and bounded worker recovery | 30 |
| Multi-service routing and correct usage accounting | 20 |
| Accessible dashboard and reproducible native or container run | 15 |
| Tests, design rationale and honest operational limits | 15 |
| **Total** | **100** |

## Extension

Compare FIFO with round-robin service across users. Use synthetic bursts of jobs with fixed delays and identical service times. Measure each user's median wait and longest wait separately. Explain the trade-off between aggregate throughput and fairness.

## Troubleshooting

- **History disappears between runs** — The starter creates a new in-memory database for each scenario. Use one batch for related turns or the temporary-database test for restart behavior.
- **Local limit reached** — Inspect timestamps in the same instance. A local admission failure and a gateway HTTP 429 have different causes.
- **A live job fails** — Run one direct service first. Check that your key has access to the selected model and let other requests finish.
- **Image missing** — Restore `API/labs/shared/dialog.png` and run from the full lab checkout.
- **Docker cannot find a source file** — Run the build from `API/labs` with the final dot as the build context.
