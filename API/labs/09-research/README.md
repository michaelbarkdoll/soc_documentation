# Lab 09. Multi-agent research assistant

[All labs](../README.md) · [Workflow code](lab.py) · [Study cards](studies.json) · [Tests](test_lab.py)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**Advanced undergraduate · 12–18 hours · Individual or pairs**

A department considering a response cache asks whether caching always saves time. The first paper you read reports faster answers. The next one reports slower answers. Your job is to explain when each finding applies and to show which evidence the assistant might overlook.

Build on a working Python workflow that separates planning, retrieval, evidence selection, review, writing and verification. You will implement a stronger claim checker and evaluate it against misleading drafts. The supplied collection consists of eight fictional study summaries. None reports actual SIU research.

You should be comfortable with Python dictionaries, unit tests, vectors and basic information retrieval. The [semantic search lab](../03-semantic-search/README.md) is useful preparation.

## Learning objectives

- Trace a source ID from a retrieved vector through reranking to a cited sentence.
- Implement a bounded retry that distinguishes missing evidence from a poor draft.
- Compare an extractive baseline with an AI summary using reproducible checks.
- Identify unsupported claims even when every cited ID exists.

## Setup

1. Download the full [labs directory](../README.md). Open a terminal in `API/labs`. Use Python 3.10 or newer. No external packages are required.
2. Run the offline workflow and tests with the commands for your operating system.
3. Keep [studies.json](studies.json) open beside the output. Record the ID, experimental condition and sample size of each cache study.

**Windows PowerShell**

```powershell
py -3 run.py 09
py -3 run.py 09 --test
py -3 run.py 09 --web
```

**macOS or Linux**

```bash
python3 run.py 09
python3 run.py 09 --test
python3 run.py 09 --web
```

Open the local address printed by the web command. Press Ctrl+C in the terminal to stop the server. For subsequent commands on Windows, replace `python3` with `py -3`. The same questions also work in the local interface.

To use the gateway, connect to the SIU campus network or VPN and run `python3 run.py 09 --live`. Enter your assigned key at the hidden prompt. Keep keys out of questions, source files and submissions. A supported request normally makes four sequential calls. The gateway receives the question and synthetic cards. Keep your own test material fictional.

## Walkthrough

### 1. Establish the evidence requirements

Start with the question “How does caching affect latency and freshness?” The planner maps recognized terms to one topic and one or more facets. Here it requires all of S1, S2 and S3. The metadata supplies an explicit teaching reference for coverage. Real research collections rarely provide such a complete answer key.

| Study | Condition | What to check |
| --- | --- | --- |
| S1 | Warm cache, repeated queries | Median response time falls from 840 to 260 ms. |
| S2 | A simulated update | Nine of 100 cached requests return stale answers. Direct lookup has zero. |
| S3 | Cold cache, distinct queries | Median response time rises from 810 to 860 ms. |

Write one sentence that reconciles S1 and S3. Two different workloads cannot establish how often a new workload will benefit.

### 2. Follow the retrieval trace

In [lab.py](lab.py), inspect `retriever`. Offline mode counts terms and compares vectors by cosine similarity. Live mode embeds the query and cards with [Qwen3-Embedding-4B](../../model-guides/qwen3-embedding-4b.md), then passes the top five to [Qwen3-Reranker-4B](../../model-guides/qwen3-reranker-4b.md).

A returned index of zero identifies the first item in the shortlist. Follow `shortlist[local]` back to the original card. Record the ID at each rank. Compare order, since cosine similarity and the reranker's score have different scales.

### 3. Trace the bounded expansion

The analyst first inspects the top two results. A two-card set cannot cover three required studies. The verifier checks exact findings, limitations and IDs. If any are missing, the analyst expands once to the cached full ranking. That step requires no extra model call.

Find both entries in **Coverage checks**. Write down the missing IDs before expansion. After the second check, the accepted evidence must include all three cache studies. A failed final check withholds the report.

### 4. Audit a report

Offline mode quotes the source cards directly. In live mode, one [Qwen4](../../model-guides/qwen4-35b-a3b-128k.md) call reviews the study conditions. A separate call drafts a summary using that review. The audit detects unknown references, missing citations and numbers absent from the evidence. A failed audit replaces the draft with verbatim evidence.

Read the reviewer note and the summary independently. For each sentence, locate the source passage and classify the sentence as supported, contradicted or unverified. An automated audit cannot certify the meaning of the sentence.

## Experiments

### A. Test abstention and coverage

Run these questions offline first. Predict the result before each run.

```bash
python3 run.py 09 --text "Does a cache always reduce latency?"
python3 run.py 09 --text "How does reranking affect speed and quality?"
python3 run.py 09 --text "Does caching improve student grades?"
```

The first requires S1 and S3. The second requires S4 and S5. The last should abstain before accessing the gateway. Add two questions of your own, including one outside the planner's vocabulary. Record false matches as well as missed questions.

### B. Build a claim-level check

Start with this intentionally wrong sentence.

> [S1] Median latency rose from 260 ms to 840 ms.

Both quantities appear in S1. The current audit passes it. Open `test_draft_checker_requires_human_semantic_review` in [test_lab.py](test_lab.py) to reproduce the problem.

1. Implement `check_direction(sentence, finding)` in your copy of `lab.py`. For claims containing “from X to Y”, extract both values and units in order.
2. Compare the sentence only with its cited card. Flag a reversal, changed units or an unknown citation. Return a separate “needs review” result when the comparison cannot be parsed.
3. Add at least four tests covering an accurate quote, reversed values, an unrelated source and a paraphrase without numbers.
4. Keep the existing baseline test. Add a new test showing that your stronger checker catches the reversal. Explain one claim it still cannot verify.

### C. Measure retrieval quality

For each supported question, count the required studies present among the first two results. Divide by the number of required studies to calculate recall at two. Compare the initial score with full evidence coverage after expansion. Report unsupported questions separately to avoid dividing by zero.

Run the default question live once if access is available. Compare the order and the fidelity of the report with the offline baseline. Keep any live excerpt separate from your synthetic test drafts.

## Check your work

- The default plan includes S1, S2 and S3. The first coverage check fails and the second passes.
- An unsupported question about grades returns no evidence. It makes no model calls.
- The report preserves the sign of each latency change and its experimental condition.
- The supplied tests pass. Your new direction tests isolate at least one failure the baseline missed.

## Deliverables

Submit your revised code, the added tests, a five-question evaluation table and a short cited report answering the original caching question. Include a trace of one retry or abstention. Label offline and live observations clearly.

## Rubric

| Evidence | Points |
| --- | ---: |
| Correct source mapping and a trace of bounded retrieval | 20 |
| Claim checker with clear treatment of unsupported cases | 30 |
| Four or more targeted tests and a reproducible evaluation | 25 |
| Cited report with workload distinctions and limitations | 25 |
| **Total** | **100** |

## Extension

Add two fictional cards with conflicting findings under matching conditions. Define a second independent grading key outside the planner. Compare a fixed top-two search with a budget of one expansion. Explain when a human review is preferable to additional retrieval.

## Troubleshooting

- **No evidence** — Check the planner's controlled vocabulary in `TOPICS` and `FACETS`. Try the original question before extending the vocabulary.
- **Unexpected ranking** — Inspect the original ID associated with each shortlist position. A new first result alone does not establish a retrieval error.
- **Only source quotations appear** — Check the run mode, the final workflow transition and **Draft audit**.
- **Gateway error** — Test a single [Qwen4 example](../../model-guides/qwen4-35b-a3b-128k.md), confirm access to all three models and let any previous generation finish before retrying.
