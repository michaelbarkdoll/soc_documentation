# Lab 07. Automated code review and testing

[All labs](../README.md) | [Source](lab.py) | [Tests](test_lab.py) | [Qwen4 guide](../../model-guides/qwen4-35b-a3b-128k.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**Time** 8–12 hours · **Level** Intermediate · **Prerequisites** Python functions, unit tests, basic complexity analysis and familiarity with diffs

A short revision to an assignment grader changes one comparison operator. Another revision rewrites a catalog lookup. Which changes break the documented behavior? Build a reviewer that compares deterministic checks with Qwen4 and tests whether combining the two reviewers improves coverage.

The samples are Python source saved as plain text. The application parses them into abstract syntax trees (ASTs). It never imports or executes the submissions, model output or suggested tests. Use the supplied synthetic examples throughout.

## Learning objectives

- Trace a source change to a specific line and a behavioral contract.
- Build checks for numeric boundaries, shared default state and nested loops.
- Score model and static findings against a reference set without double-counting.

## Setup

Run one line at a time. The web server stays open until you press Ctrl+C. Reserve the last command in each block for the optional live phase.

1. Download the complete `API/labs` directory. From the repository root run `cd API/labs`. Use Python 3.10 or newer. No additional packages are required.
2. Run the offline case and its tests. Use `--web` to inspect the diff and switch examples. Open the local address printed by the server and stop it with Ctrl+C.
3. For the live review, connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Enter your assigned API key at the hidden prompt or use the existing `SIU_AI_KEY` variable. A live run sends the synthetic diff and numbered source to Qwen4 once.

**Windows PowerShell**

```powershell
py -3 run.py 07
py -3 run.py 07 --test
py -3 run.py 07 --web
py -3 run.py 07 --live
```

**macOS or Linux**

```bash
python3 run.py 07
python3 run.py 07 --test
python3 run.py 07 --web
python3 run.py 07 --live
```

## Walkthrough

1. **Read the contract.** Compare [grades.before.txt](grades.before.txt) with [grades.after.txt](grades.after.txt). Write down the expected result for 69, 70 and 71 before looking at the report. Predict what happens if two callers omit the optional feedback log.
2. **Inspect the diff.** Run the default case and find the changed line in `Changes`. In `Current source` locate the comparison on line 3. Only the input 70 distinguishes the old threshold from the new one.
3. **Follow the checker.** Open `threshold_tests` in [lab.py](lab.py). It accepts a simple return expression comparing a named argument to an integer. It maps the operator to a known comparison function. A complex expression falls outside this checker. An empty list of probes means no evidence was collected.
4. **Review the catalog.** Append `--text "catalog"` to the offline command. Compare [catalog.before.txt](catalog.before.txt) and [catalog.after.txt](catalog.after.txt). Trace `left = [7]` and `right = [7, 7]` by hand. The contract permits one result for that left entry. Count how many times the append line runs.
5. **Compare against the model.** Repeat both cases with `--live`. Inspect `Model review` and `Rejected model records`. The parser checks rule IDs, function names, line bounds and test descriptions. Check each accepted finding against the actual function. A valid line number alone does not establish a defect.

## Experiments

The application scores one finding per unique pair of rule and function. Precision is the fraction of reported pairs that match the reference. Recall is the fraction of reference pairs found. A missing denominator is shown as `N/A`.

| Input | Labeled findings | Static hits | Expected observation |
| --- | ---: | ---: | --- |
| `grades` | 2 | 2 | The passing threshold and mutable log changed. |
| `catalog` | 3 | 2 | Static checks miss the duplicated output. |
| `grades clean` | 0 | 0 | The original grade functions are the control. |
| `catalog clean` | 0 | 0 | The original catalog functions are the control. |

**Experiment A — Compare reviewers.** For each row record static hits, model hits, combined hits, false positives and rejected records. In the combined score, count overlapping findings once. For clean controls report false positives directly. Keep the original prompts fixed and note the number of repetitions.

**Experiment B — Explain complexity.** With lists of lengths `n` and `m`, count comparisons for the nested loops. Compare the result with building a set of the right IDs and testing membership. Describe the time and memory trade-off. The reported branch estimate counts selected control-flow nodes and adds one. It is a teaching approximation, not a run-time cost estimate.

**Build requirement.** Implement a focused check for a repeated append inside nested equality tests. Name the rule `duplicates`. Make the warning conditional on a plausible repeated-match pattern. Write positive and negative fixtures, including an inner loop that stops after the first match. Explain why this rule still cannot infer every programmer's intended treatment of duplicate IDs.

## Check your work

- The revised grade threshold evaluates to false for 70. The clean function returns true.
- In the catalog case, static recall starts at 2/3. A valid additional finding for `duplicates/common` can raise the combined recall to 1.
- Repeating the same model finding must leave the hit count unchanged.
- Run the original suite before modifying the checker. Update the catalog expectation in your working copy after implementing the new rule and justify the changed assertion. Keep the original baseline for comparison.

## Deliverables

Submit a line-specific review, one minimal example for each defect, the checker change and tests, and a four-case comparison table. Recommend which findings should be automatic warnings and which need human review.

## Rubric

| Criterion | Points |
| --- | ---: |
| Accurate contracts and minimal examples | 25 |
| Correct diff, AST and complexity reasoning | 20 |
| New check with positive and negative tests | 30 |
| Fair comparison of both reviewers and control cases | 25 |

## Extension

Implement a static HTML report for a local project. Escape every source line and model-provided string, include function names and line numbers, and test that punctuation displays as text. Review only code you have permission to process.

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| Empty diff | A `clean` run compares the baseline with itself. |
| No threshold tests | Check for a supported, single comparison against an integer literal. |
| Rejected records | Check whether line numbers fall inside the named function and the rule is allowed. |
| Markdown or malformed JSON instead of a review | Retry with the original short example and record the formatting failure. |

[Gateway troubleshooting](../../README.md#16-troubleshooting)
