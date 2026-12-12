# Lab 10. AI reasoning benchmark

[All labs](../README.md) · [Benchmark code](lab.py) · [Scoring tests](test_lab.py) · [Qwen4 guide](../../model-guides/qwen4-35b-a3b-128k.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**Advanced undergraduate · 8–12 hours · Individual or pairs**

A team wants to set every model request to the highest reasoning effort. Can you justify the extra waiting time? Design an experiment in which the same question goes to the same Qwen4 deployment with only the reasoning effort changed. Compare task accuracy, format compliance, latency and reported tokens.

You will work with a six-question practice set, then add new questions whose answers you check by hand. The included offline responses are deliberately imperfect fixtures. They let you test the scoring code without contacting SIU. They provide no evidence about model performance.

Prerequisites include Python, elementary statistics, unit testing and basic algorithms.

## Learning objectives

- Define the unit of analysis and vary one request parameter at a time.
- Implement deterministic grading for exact answers and a small code exercise.
- Compare paired outcomes while distinguishing missing replies from incorrect answers.
- Explain what the data can and cannot establish about reasoning effort.

## Setup

1. Download the full [labs directory](../README.md). Open your terminal in `API/labs` with Python 3.10 or newer. No external packages are required.
2. Run the tests, then inspect the offline sample and the local interface.
3. Copy your hypothesis into a lab notebook before making any live requests.

**Windows PowerShell**

```powershell
py -3 run.py 10 --test
py -3 run.py 10 --text "all 1"
py -3 run.py 10 --web
```

**macOS or Linux**

```bash
python3 run.py 10 --test
python3 run.py 10 --text "all 1"
python3 run.py 10 --web
```

Open the local address printed in the terminal. Press Ctrl+C to stop the server. In later commands, Windows users can replace `python3` with `py -3`.

**Live access.** Connect to campus or the SIU VPN. Use your own assigned key at the hidden prompt. Leave the key out of notebooks and submissions. Each live task invokes `Qwen4-35B-A3B-128K` with `low`, `high` and `xhigh`, one request at a time. A gateway retry can add an HTTP attempt. Each generation has a 1,024-token output budget.

| Input | Tasks | Repetitions | Planned live generations |
| --- | ---: | ---: | ---: |
| `search 1` | 1 | 1 | 3 |
| `search 3` | 1 | 3 | 9 |
| `all 1` | 6 | 1 | 18 |
| `all 3` | 6 | 3 | 54 |

The table assumes the original six-task bank. Start with one task. Check the class allocation before larger runs. Offline mode is sufficient for developing the scorer and testing request order.

## Walkthrough

### 1. Trace the search task

Read `BANK["search"]` in [lab.py](lab.py). Binary search uses inclusive indices 0 through 14. The array stores twice each index. Find 18 using a midpoint rounded down.

| Probe | Bounds | Midpoint | Value |
| ---: | --- | ---: | ---: |
| 1 | 0 through 14 | 7 | 14 |
| 2 | 8 through 14 | 11 | 22 |
| 3 | 8 through 10 | 9 | 18 |

The answer is `3` probes. A reply of `9` is a correctly formatted but wrong response. A reply of `3 probes` violates the strict format. Record which type of error occurred.

### 2. Inspect the remaining tasks

- `math` asks how a fixed serial fraction limits parallel speedup.
- `logic` counts valid task orders under precedence constraints.
- `queue` follows a sequence of FIFO operations.
- `debug` identifies a Python loop's final state.
- `code` requests an arithmetic expression for the sum of the first n odd integers.

The code exercise parses an expression with Python's abstract syntax tree module. Only integer literals, `n`, addition, subtraction and multiplication are accepted. The evaluator checks six values. It never evaluates generated source as a Python program. Keep that boundary when extending the lab.

### 3. Verify the offline baseline

Under `all 1`, each effort sees the same six fixture answers. Four are entirely correct. The incorrect `n+n` expression passes only two of six code checks. That yields 66.7% task accuracy and six of eleven total checks. A partially correct code task is still a failed task. Time and token fields stay empty offline.

Inspect `plan` with three trials. The orders for a single task are low, high, xhigh on the first trial, high, xhigh, low on the second and xhigh, low, high on the third. Each effort occupies every position once. Other tasks start at different offsets.

### 4. Collect one live comparison

```bash
python3 run.py 10 --live --text "search 1"
```

Record the model ID, date, task, effort, return status, answer, score, seconds and reported tokens. Responses may vary. A successful HTTP response does not guarantee a correct answer. A missing token count is unknown. Keep your raw observations separate from hand-entered predictions.

To review one task with the local interface, run `python3 run.py 10 --web --live`. Every submission starts a new set of requests. Avoid repeated clicks while a run is in progress.

## Experiments

### A. Extend the task bank

1. Add a seventh numeric task to `BANK` and an offline sample answer to `FIXTURE`. Derive its correct answer without asking the model. Choose a nonnegative integer with at most six digits.
2. Keep references out of the request prompt. Add tests for a correct response, a plausible mistake and a malformed response.
3. Update any tests tied to the original task count. Confirm that the request budget has grown to 21 generations per complete live trial.
4. Design a second task version with different numbers. Reserve it until after your scoring decisions are fixed.

### B. Compare paired outcomes

For each task and trial, compare high with low and xhigh with low. In each pair, a win means only the higher effort succeeded. A loss means only low succeeded. Two correct answers and two incorrect answers both count as ties.

Failed or empty replies count against overall task accuracy. The paired comparison marks these pairs incomplete. Report both counts. Explain how excluding incomplete pairs could change the conclusion if one effort fails more often.

The two-sided sign test uses only wins and losses. With no discordant pairs, the result is undefined and the program reports a missing value. The test assumes independent pairs. Repeating a small set of prompts violates that assumption, so treat the example as a statistical exercise.

### C. Build a decision chart

Using the summary table, plot mean latency against task accuracy with one labeled point per effort. Include a text table with the same values. Mark units, sample sizes and missing data. If you only have fixtures, sketch the chart structure and identify the observations you would still need.

Write a recommendation for a live programming tutor. State how much additional delay you would tolerate for an improvement in correctness. If your observations do not distinguish the levels, explain which experiment you would run next.

## Check your work

- A single search trial has exactly three observation rows. Each uses the same prompt.
- The offline fixture gives identical scores across all levels and reports no live replies.
- Your test suite rejects function calls and out-of-grammar expressions.
- Each paired comparison accounts for every task and trial as a win, loss, tie or incomplete pair.

## Deliverables

Submit your added task, tests, run log, accessible chart and a one-page decision memo. Include the planned and actual sample sizes, a description of failures and one limitation of your grading method.

## Rubric

| Evidence | Points |
| --- | ---: |
| Controlled design, hypothesis and request budget | 20 |
| New task, correct answer derivation and scoring tests | 30 |
| Paired analysis with transparent missing-data handling | 25 |
| Readable chart, data table and appropriately limited recommendation | 25 |
| **Total** | **100** |

## Extension

Create an adaptive policy that tries low effort first and escalates only when a deterministic check fails. Compare its total calls and accuracy with always selecting high on a separate set of questions. Count every retry in the operational cost.

## Troubleshooting

- **Unexpected zero accuracy** — Inspect the exact output, including additional words or formatting. Check the answer key independently before changing a rule.
- **Three consecutive failed requests** — The runner stops to prevent waste. Test one [Qwen4 request](../../model-guides/qwen4-35b-a3b-128k.md), confirm access and wait for other generations to finish.
- **Longer replies hit the limit** — Keep the cap fixed within one comparison. If you increase it, label the next run as a separate experiment.
- **Slow first request** — Record its position. A rotation helps distribute startup effects, while simultaneous requests may trigger HTTP 429.
