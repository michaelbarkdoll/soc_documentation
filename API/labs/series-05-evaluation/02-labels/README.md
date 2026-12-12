# Series 5 · Lab 02. Label questions and protect the split

[Series 5](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [PowerPoint with speaker notes](instructor.pptx) · [Full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip)

**60 minutes** · AI Testing and Evaluation · SIU School of Computing

A classmate has split ten questions into two groups of five. Two ask about the same remote connection using different wording. If the team studies one to fix a bug and later tests on the other, the final score can exaggerate how well the fix generalizes.

**Can two differently worded questions give away the same test answer?** You will produce a labeling sheet, a record of disputed decisions and an audit of which question families cross the split.

## What you will learn

1. Assign one passage ID or an explicit refusal to each question.
2. Distinguish agreement between reviewers from independence between groups.
3. Write a check that detects paraphrases even when no full question is repeated.

**Before you start.** Lab 01 and Python sets. Keep the frozen collection nearby. Use a text editor, a terminal and a browser. The practice data is included. For the live comparison you need access to SIU’s network or VPN and an individual gateway key.

## Start here

**Assign your own labels first.** The walkthrough explains when to reveal the simulated reviews and when to retire the practice cases.

1. Extract the full ZIP. Open `START-HERE.html` and choose Lab 02. If working in a Git checkout, open `API/labs/series-05-evaluation`. Keep the numbered folders together.
2. Follow the [illustrated walkthrough](walkthrough.md) for platform-specific setup, predictions and screenshots. Use Python 3.12 when available. The series pins `pytest==9.2.0` and `mlflow==3.18.1` in [requirements.txt](../requirements.txt). Install them once in a local virtual environment. The offline experiment then runs without gateway access.
3. Use the commands below from the folder containing `runner.py` after setup. The first builds a reference report. The second changes the experiment in memory. The third compares your edited `02-labels/starter.py` with the reference. An initial **Review** is intentional.
4. Complete the live comparison separately. One chat request. The live task uses Qwen4-35B-A3B-128K. Check [SIU gateway access](https://soc.siu.edu/resources/ai-api-gateway.php) and the [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides). Enter a key only at the hidden terminal prompt or supply it privately through `SIU_AI_KEY`. Never include it in a submission.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 02 --report
.\.venv\Scripts\python.exe runner.py 02 --change --report
.\.venv\Scripts\python.exe runner.py 02 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 02 --report
python runner.py 02 --change --report
python runner.py 02 --check
```

Open `reports/02-original-solved.html` and `reports/02-change-solved.html`. Use different tabs. Both pages summarize local results. The [walkthrough](walkthrough.md) shows what to compare, how to test your own code with pytest and how to run the SIU model task.

## Files for this exercise

| File | Purpose |
| --- | --- |
| [starter.py](starter.py) | Edit the `shared_families` function here |
| [solved.py](solved.py) | Working reference used by the supplied reports |
| [data/questions.json](data/questions.json) | Ten questions with IDs, split names and families |
| [data/labels.json](data/labels.json) | Simulated first and second reviews with a final decision. Open after labeling. |
| [../01-baseline/baseline/corpus.md](../01-baseline/baseline/corpus.md) | The evidence you may use to assign a label |
| [tests/test_02.py](tests/test_02.py) | Reference tests and edge cases |
| [lesson.json](lesson.json) | Learning goals, checkpoints and assessment criteria |

## Terms you will use

- **Reference label.** The expected passage ID or NONE, chosen before running a model.
- **Development set.** Questions you can inspect while making changes.
- **Held-out set.** Questions kept aside until the design is fixed.
- **Leakage.** A test result becomes easier because related examples helped tune the design.

## Challenge and submission

Repair the leak by moving D2 back. Then design a different split that keeps each family intact and includes an unknown on both sides.

Give your labels, a written decision for D2 and D4, the two group sizes and the family check before and after repair. Include your edited `starter.py` and one test you wrote. Label local and live evidence separately. If a request failed, give the attempt count and the safe error category. If no live request was made, mark it **not run**.

### Grading rubric

| Points out of 10 | Evidence |
| --- | --- |
| 4 | Assign labels with passage evidence and justified refusals. |
| 3 | Reproduce agreement and identify the leaking family. |
| 3 | Repair the split and explain which examples are still unseen. |

[Check your reasoning against the solution](solution.md) after completing your own attempt.

[Previous · 01. Reproduce the knowledge assistant](../01-baseline/README.md) · [Next · 03. Score structured replies and routing](../03-routing/README.md)
