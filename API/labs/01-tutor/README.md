# Lab 01. AI programming tutor

[All labs](../README.md) | [Source](lab.py) | [Tests](test_lab.py) | [Qwen4 model guide](../../model-guides/qwen4-35b-a3b-128k.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

**Start here to debug a grade counter.** When you can explain what happens at the cutoff, continue to [Lab 1A to build your own tutor](../01a-build-a-tutor/walkthrough.md).

## Overview

**3 to 5 hours.** You should know Python functions, loops and conditionals.

Your task is to help another student fix a grading program. A score of 70 earns a pass, but some students disappeared from the count. Trace the failure, build a sequence of hints and show that your coaching leads to a correct revision.

The tutor checks six cases locally. In live mode, it asks `Qwen4-35B-A3B-128K` for one coaching question using the results. You decide whether that question helps.

## Learning objectives

- Trace a branch that mishandles an inclusive threshold.
- Explain how a syntax tree differs from the result of running a program.
- Evaluate a generated hint using evidence from a failing test.

## Setup

1. Download the complete [labs directory](../README.md), including the shared runner. Open a terminal at the repository root. Run `cd API/labs`.
2. Check Python 3.10 or newer with `py -3 --version` on Windows or `python3 --version` on macOS or Linux. The lab uses only the Python standard library.
3. Start offline. The local web interface gives you an editable input and a report. Open the address printed in your terminal. Press Ctrl+C there to stop the server before switching modes.

| Action | Windows PowerShell | macOS or Linux terminal |
| --- | --- | --- |
| Run the sample | `py -3 run.py 01` | `python3 run.py 01` |
| Run the tests | `py -3 run.py 01 --test` | `python3 run.py 01 --test` |
| Open the offline lab | `py -3 run.py 01 --web` | `python3 run.py 01 --web` |
| Open the live lab | `py -3 run.py 01 --web --live` | `python3 run.py 01 --web --live` |

For live requests, connect to the SIU network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Enter your assigned key at the hidden terminal prompt, or use the [gateway setup instructions](../../README.md#22-set-temporary-environment-variables) to set `SIU_AI_KEY`. Keep keys and personal information out of the form. Use synthetic examples throughout.

## Walkthrough

### 1. Write the contract

The function receives a list of integer scores from 0 to 100. It returns the number of scores of at least 70. Decide what to return for an empty class and for repeated scores. Hand-trace `[69, 70, 71]` before opening the report.

### 2. Run the starter

The web editor begins with this exercise.

```python
# hint: 1
# effort: low
# ask: Which input should I investigate first?
def count_passes(scores):
    total = 0
    for score in scores:
        if score > 70:
            total += 1
    return total
```

Read **Tests** from the top. Record the first failure, its expected count and the observed count. Then inspect **Trace**. It reports the incoming score, the counter before the condition, the condition result and the counter afterward.

### 3. Inspect the interpreter

In [lab.py](lab.py), follow `inspect_function`, `evaluate` and `check`. The first uses `ast.parse` to read the structure of your text. The second applies a fixed set of comparisons and counter updates to the sample lists. The last compares results with manually specified expectations.

The editor accepts the function structure above. You can change whole-number literals from 0 to 100, comparison operators and the `+=` or `-=` update. Additional functions, imports and arbitrary Python calls fall outside this small language. The tutor never executes the submitted program.

### 4. Hold a second conversation turn

Before editing the condition, try another level of help. Keep the function in the editor and replace the initial comments with these lines.

```python
# prior: The first test passes for an empty class.
# hint: 2
# effort: low
# ask: How can I trace one score?
```

Level 1 asks about a test input. Level 2 focuses on the execution trace. Level 3 directs attention to the condition or initial value. Keep up to three short `# prior:` notes in the editor to carry context into the next run. Each run builds its conversation from those notes and the current question. Closing the page clears that working history.

In live mode the gateway receives your explicit notes, question and selected test evidence. The Python function stays local. A format check substitutes a local hint when the draft is too long, lacks a question mark or contains common code fragments. Inspect the **Tutor** field to see which path ran.

### 5. Repair and verify

Make one change to the function in the editor. Run again and compare all six counts. Explain why the change affects a score of 70 while preserving the other boundary cases. Leave the original `DEFAULT` in the source intact for the regression tests.

## Experiments

1. **Separate syntax from logic.** Remove the colon after the condition. Record the syntax error and line number. Restore the colon and explain why the original logic error reached the tests.
2. **Design an independent test.** In a copy of [test_lab.py](test_lab.py), add a case where rearranging the same four scores must preserve the count. Use `evaluate` and assert the expected count on both orders. Run the test suite again.
3. **Compare coaching.** Use the same failing function and question at `low` and `high`. Try `xhigh` if your budget permits. Change only `# effort:`. For each question, award one point each for factual accuracy, a useful next step and preserving the student's opportunity to fix the program. Keep the evidence for every score.

## Check your work

| Checkpoint | Expected observation |
| --- | --- |
| Starter | 3 of 6 tests pass. |
| First failure | For `[70]` the expected count is 1 and the observed count is 0. |
| Trace | The condition is false. The counter starts and ends at zero. |
| Correct revision | 6 of 6 tests pass. |
| Stronger test | Reordering the scores preserves the count. |

The runner’s `--test` suite checks the tutor implementation, including the intentionally flawed starter. It can succeed while the starter still fails three exercise cases.

## Deliverables

Submit the original and revised functions, an annotated trace, your added test and a short comparison of two coaching attempts. Label offline results clearly. Include the revised test output.

## Rubric

| Criterion | Points |
| --- | ---: |
| Contract and correct hand trace | 20 |
| One justified fix that passes the six cases | 30 |
| Independent test with a stated expectation | 25 |
| Coaching comparison with evidence and limitations | 25 |

## Extension

Design a second exercise that counts scores in an inclusive interval. Sketch the extra syntax tree nodes it requires. Add tests for both endpoints before extending the interpreter.

## Troubleshooting

- **Exercise format warning.** Restore the starter and modify one supported token at a time. Keep the original variable names and indentation.
- **A local hint appears during a live run.** Inspect the tutor label and the gateway call record. A response can arrive successfully and still fail the hint format check.
- **The model rejects the effort.** Use `low`, `high` or `xhigh`. Hint level and reasoning effort control separate things.
