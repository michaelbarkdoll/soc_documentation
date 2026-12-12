# Lab 02. Intelligent IT help desk

[All labs](../README.md) | [Source](lab.py) | [Tests](test_lab.py) | [D3-Nano](../../model-guides/d3-nano.md) | [Qwen4](../../model-guides/qwen4-35b-a3b-128k.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**4 to 6 hours.** You should know Python dictionaries, conditionals and basic SQL.

A fictional campus help desk needs to distinguish one person's routine question from a classroom outage. Build and evaluate a routing policy that considers both the clarity of a request and its impact. Review a draft grounded in a short handbook entry before a staff member sees it.

The dashboard uses a temporary SQLite database with eight labeled examples and one new request. The lab sends no messages and creates no real tickets.

## Learning objectives

- Interpret a topic choice separately from two probability estimates.
- Apply a policy that escalates group outages before checking clarity.
- Evaluate routing errors and compare a proposed reply against its source.

## Setup

1. Download the complete [labs directory](../README.md), including the shared runner. Open a terminal at the repository root. Run `cd API/labs`.
2. Check Python 3.10 or newer with `py -3 --version` on Windows or `python3 --version` on macOS or Linux. The lab uses only the Python standard library.
3. Start offline. The local web interface gives you an editable input and a report. Open the address printed in your terminal. Press Ctrl+C there to stop the server before switching modes.

| Action | Windows PowerShell | macOS or Linux terminal |
| --- | --- | --- |
| Run the sample | `py -3 run.py 02` | `python3 run.py 02` |
| Run the tests | `py -3 run.py 02 --test` | `python3 run.py 02 --test` |
| Open the offline lab | `py -3 run.py 02 --web` | `python3 run.py 02 --web` |
| Open the live lab | `py -3 run.py 02 --web --live` | `python3 run.py 02 --web --live` |

For live requests, connect to the SIU network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Enter your assigned key at the hidden terminal prompt, or use the [gateway setup instructions](../../README.md#22-set-temporary-environment-variables) to set `SIU_AI_KEY`. Keep keys and personal information out of the form. Use synthetic examples throughout.

## Walkthrough

### 1. Predict a route

Start with the sample request.

> I am working from home. Which VPN connection should I use to reach the lab network?

Choose a team among network, printing and library. Decide whether the request identifies a single clear issue. Decide separately whether a group has lost access.

### 2. Trace the classification

In [lab.py](lab.py), `baseline` counts topic words and assigns illustrative scores. These local scores exercise the routing logic. Live mode calls `D3-Nano` once through `/v1/decisions`. The response contains a choice named `topic` and two predicates named `clear` and `outage`.

The clarity score estimates whether the request names a single recognizable issue. It does not tell you the probability that the chosen topic is correct. The outage score estimates whether the problem affects a group.

### 3. Apply the policy in order

Read `route` and compare its order with this table. Stop at the first matching row.

| Condition | Final queue | Priority | Reply |
| --- | --- | --- | --- |
| Outage score at least 0.70 | Staff review | High | Withhold |
| Clarity below the chosen threshold | Staff review | Normal | Withhold |
| Remaining cases | Proposed team | Normal | Draft for review |

The initial clarity threshold is 0.80. Determine what happens when clarity is exactly 0.80 and the outage score is 0.69. Then increase the outage score to 0.70 without changing clarity.

### 4. Check the evidence

For a routine request, `draft` retrieves one handbook entry by team. In live mode `Qwen4-35B-A3B-128K` receives the fictional ticket and that entry. Highlight every factual instruction in the draft and locate it in the **Evidence** field. Mark any extra unsupported instruction for removal. Escalations skip this model call.

### 5. Audit the queue

`queue` creates a temporary table and inserts the eight examples using bound SQL parameters. It adds the new request as ticket 9, then groups the queue by team and counts urgent items. Sum the **Open** values and confirm the total is nine.

Only the original eight tickets have labels. They always use the keyword baseline, even in live mode. The last table compares their final queues with their labels. The new request has no label and stays out of the accuracy calculation. Each submission starts from the same eight examples.

## Experiments

1. **Group outage.** Submit `Every computer in the classroom is offline. Our whole class cannot use the Wi-Fi.` Predict the queue before looking at the result. Compare it with `I need help.` Explain why both might need staff for different reasons.
2. **Threshold sensitivity.** Repeat the ticket below using thresholds 0.50, 0.80 and 0.98. Put the threshold on its own first line. At each value record the number sent to review and how many of the eight labels match. Exclude ticket 9 from both counts.
3. **Independent evaluation.** Write four new synthetic tickets and label them before making requests. Include one message with two equally plausible topics. Submit them one at a time offline and live. Compare the queues with your labels, name one difficult example and explain which error would cost the most staff time.

```text
# threshold: 0.98
My print job is stuck in the queue. What should I do?
```

## Check your work

| Observation | Offline result |
| --- | --- |
| Default request | Network, normal priority, handbook entry `N-07` |
| Classroom outage | Staff review with high priority |
| Vague request | Staff review with normal priority |
| Eight labels at threshold 0.80 | 6 matches |
| Eight labels at threshold 0.98 | 2 matches |

Scores in a live response can vary. If the top-level queue surprises you, explain which rule fired using the returned values. The baseline results remain reproducible because the thresholds and fixture labels are explicit.

## Deliverables

Submit a three-row threshold comparison, four new labeled tickets, a review of one generated draft with its article ID and a paragraph recommending a threshold. Explain the consequence of a missed outage and the cost of unnecessary staff review.

## Rubric

| Criterion | Points |
| --- | ---: |
| Correct routing and precedence at the two boundaries | 25 |
| Queue totals and threshold analysis with the right denominator | 25 |
| Four independently labeled examples and error analysis | 25 |
| Source check and justified policy recommendation | 25 |

## Extension

Add a fourth team for classroom projection equipment. Supply a distinct article, keywords and three labeled cases. Update `baseline` so it accepts any number of teams, then rerun the old cases and explain any regressions.

## Troubleshooting

- **Only one gateway call appears.** An escalated ticket deliberately bypasses drafting.
- **The score barely changes after a live request.** Check the classifier label for ticket 9. The eight-row baseline uses the same local rules on every run.
- **Review receives every request.** Check for a high threshold. Try 0.80 and compare the clarity and outage values with the policy table.
