# Lab 06. Computer vision and accessibility

[All labs](../README.md) | [Sample image](dialog.png) | [Reference labels](reference.json) | [Source](lab.py) | [Tests](test_lab.py)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**Time** 6–10 hours · **Level** Intermediate · **Prerequisites** Python dictionaries, JSON and elementary precision and recall

A user asks what a dialog says before deciding whether to save a draft. A vision model can identify both controls yet describe them in the wrong order. In this lab, you will measure that failure and improve the description a user receives.

The application reads a synthetic image. It has no access to your desktop or its controls. Its observations are a starting point for a human review. A static image cannot establish how a working interface behaves with a keyboard or screen reader.

![A dialog titled Save changes? says Your draft has unsaved changes. The buttons read Cancel on the left and Save on the right.](dialog.png)

## Learning objectives

- Distinguish transcription errors from errors introduced when summarizing observations.
- Measure label precision, recall, F1 and exact left-to-right order.
- Draft an informative text alternative and identify what requires manual testing.

## Setup

Run one line at a time. The web server stays open until you press Ctrl+C. Reserve the last command in each block for the optional live phase.

1. Download the full `API/labs` directory. From the repository root run `cd API/labs`. Use Python 3.10 or newer. Keep `dialog.png` and `reference.json` together in `06-vision`.
2. Run the offline demonstration and tests. Use `--web` for interactive comparisons. Open the local address printed in the terminal. Stop the server with Ctrl+C.
3. For live analysis, connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use the last command for your operating system. Enter your own API key at the hidden prompt or use `SIU_AI_KEY`. Use only the provided synthetic image.

**Windows PowerShell**

```powershell
py -3 run.py 06
py -3 run.py 06 --test
py -3 run.py 06 --web
py -3 run.py 06 --live
```

**macOS or Linux**

```bash
python3 run.py 06
python3 run.py 06 --test
python3 run.py 06 --web
python3 run.py 06 --live
```

The offline example uses a fixed sample transcription and a sentence template. A live `audit` or `alt` uses [Holo4-27B](../../model-guides/holo4-27b.md) for the image and [Qwen4](../../model-guides/qwen4-35b-a3b-128k.md) for the written description. `compare` bypasses both models even when live mode is selected.

## Walkthrough

1. **Create a reference.** Inspect the image or its text alternative. Record the title, message and buttons in visual order. Check your transcription against [reference.json](reference.json). This file also gives the image dimensions, 720 by 316 pixels.
2. **Run a controlled comparison.** In the web interface enter `compare Save, Cancel`. The same labels appear in reverse order. Explain how the F1 score can equal 1 while `Exact order` is false.
3. **Run live transcription.** Use `--live` with the default `audit` input. In `read_image`, Holo4 receives a PNG and a transcription request without the reference answers. Inspect `Observed title`, `Observed message` and `Observed buttons` before reading the generated description.
4. **Evaluate the writing stage.** In `describe`, Qwen4 receives the observations as text. Read `Draft for review`. Underline each claim supported by the image. Mark any new or missing information. Record whether each defect first appeared in the observations or the draft.
5. **Try a second purpose.** Append `--text "alt"` to your live command. Review the shorter draft. If the observed labels changed between the two runs, you cannot attribute a difference in the drafts solely to the writing prompt.

## Experiments

A true positive is a correctly named control. The scorer normalizes spacing and letter case, then matches each expected label at most once. Precision divides true positives by predicted controls. Recall divides them by reference controls. F1 is twice the number of true positives divided by the total number of predicted and reference controls.

| Input | Precision | Recall | F1 | Exact order |
| --- | ---: | ---: | ---: | --- |
| `compare Cancel, Save` | 1.000 | 1.000 | 1.000 | Yes |
| `compare Save, Cancel` | 1.000 | 1.000 | 1.000 | No |
| `compare Save` | 1.000 | 0.500 | 0.667 | No |
| `compare Cancel, Save, Help` | 0.667 | 1.000 | 0.800 | No |
| `compare Save, Save` | 0.500 | 0.500 | 0.500 | No |

**Experiment A — Audit the metrics.** Run all five rows. For each, explain the specific user-facing error. Check the repeated Save case by hand. Using an ordinary set would hide the extra occurrence, so `measure` uses a multiset.

**Experiment B — Separate detection from writing.** Run the live audit and compare the model's wording with your own alternative. Identify which details a person needs to understand the dialog. Avoid inventing an outcome for Cancel, keyboard shortcuts or current focus.

**Build requirement.** Implement an ordered-label score in `lab.py`. One approach is the length of the longest common subsequence divided by the number of reference labels. For reversed controls that score is 0.5. Explain what happens when a correct pair has an extra label. Add tests for a reversal, a duplicate and an empty prediction. Keep precision and recall visible alongside your new metric.

## Check your work

- A single missing button lowers recall. A spurious button lowers precision. Reversing the complete list changes only the order test among the four metrics.
- A valid live run reports a Holo4 call followed by a Qwen4 call. A malformed transcription prevents the second request.
- The message similarity is a character-sequence comparison. It does not prove equivalent meaning. A sentence can be very similar yet reverse the user's choices.
- A reviewer can read the corrected draft without seeing the original image and still name both buttons in order.

## Deliverables

Submit a scored comparison table, a corrected text alternative, your new metric with tests and a manual review plan. Include how you would check keyboard focus order, activation and accessible names in a running interface. Label unperformed checks as pending.

## Rubric

| Criterion | Points |
| --- | ---: |
| Accurate reference and reproducible measurements | 25 |
| Explanation of observation and writing errors | 20 |
| Working order metric and three regression tests | 30 |
| Useful description and defensible manual review plan | 25 |

## Extension

Create a second mock dialog with three controls and no real account information. Annotate it independently with a classmate. Compare the two annotation sets before comparing either with the model. Keep this new fixture in a separate local working copy.

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| Image or dimension error | Restore the original `dialog.png` and `reference.json` together. |
| Missing vision model | Confirm that your key lists `Holo4-27B`. Continue with the offline comparisons while access is resolved. |
| Unexpected response format | Retry with the original prompt. Keep the schema check in place and record the failure. |
| An extra label appears in the prose | Compare the labels with the transcription to identify the stage responsible. |

[Gateway troubleshooting](../../README.md#16-troubleshooting)
