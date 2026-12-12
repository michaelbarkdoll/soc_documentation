# Series 5 · Lab 08. Trace a decision in MLflow

[Series 5](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [PowerPoint with speaker notes](instructor.pptx) · [Full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip)

**75 minutes** · AI Testing and Evaluation · SIU School of Computing

A reviewer asks why a selection improved. A screenshot of a private conversation would reveal far more than the reviewer needs. Use a local experiment record with only the small set of approved evaluation fields.

**Can you reconstruct a selection without saving the question or a key?** You will produce two versioned runs, a verified trace for each and a test showing that a new private note stays out of the record.

## What you will learn

1. Project a raw case into a fixed set of allowed fields.
2. Reopen a run and verify its linked trace in a local SQLite database.
3. Distinguish a change in selector settings from a change in the test question.

**Before you start.** Lab 07, the pinned MLflow installation and permission to write to the extracted lab folder. Use a text editor, a terminal and a browser. The practice data is included. For the live comparison you need access to SIU’s network or VPN and an individual gateway key.

## Start here

1. Extract the full ZIP. Open `START-HERE.html` and choose Lab 08. If working in a Git checkout, open `API/labs/series-05-evaluation`. Keep the numbered folders together.
2. Follow the [illustrated walkthrough](walkthrough.md) for platform-specific setup, predictions and screenshots. Use Python 3.12 when available. The series pins `pytest==9.2.0` and `mlflow==3.18.1` in [requirements.txt](../requirements.txt). Install them once in a local virtual environment. The offline experiment then runs without gateway access.
3. Use the commands below from the folder containing `runner.py` after setup. The first builds a reference report. The second changes the experiment in memory. The third compares your edited `08-tracking/starter.py` with the reference. An initial **Review** is intentional.
4. Complete the live comparison separately. One chat request. The live task uses Qwen4-35B-A3B-128K. Check [SIU gateway access](https://soc.siu.edu/resources/ai-api-gateway.php) and the [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides). Enter a key only at the hidden terminal prompt or supply it privately through `SIU_AI_KEY`. Never include it in a submission.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 08 --report
.\.venv\Scripts\python.exe runner.py 08 --change --report
.\.venv\Scripts\python.exe runner.py 08 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 08 --report
python runner.py 08 --change --report
python runner.py 08 --check
```

Open `reports/08-original-solved.html` and `reports/08-change-solved.html`. Use different tabs. Both pages summarize local results. The [walkthrough](walkthrough.md) shows what to compare, how to test your own code with pytest and how to run the SIU model task.

## Files for this exercise

| File | Purpose |
| --- | --- |
| [starter.py](starter.py) | Edit the `project` function here |
| [solved.py](solved.py) | Working reference used by the supplied reports |
| [data/example.json](data/example.json) | T1 with two synthetic selections and a fictional review note |
| [tracker.py](tracker.py) | Local run, span and read-back operations |
| [view.py](view.py) | Loopback-only MLflow viewer on port 5055 |
| [../09-gate/data/versions.json](../09-gate/data/versions.json) | The two selector configurations used to generate version fingerprints |
| [tests/test_08.py](tests/test_08.py) | Reference tests and edge cases |
| [lesson.json](lesson.json) | Learning goals, checkpoints and assessment criteria |

## Terms you will use

- **Run.** A record of one experiment with settings and measurements.
- **Trace.** An ordered account of operations. A span records one operation.
- **Projection.** A new record containing only explicitly chosen fields.
- **Hash.** A fingerprint of the exact selector settings.

## Challenge and submission

Add a fictional private note to a copy of the input row. Write a test that proves it cannot reach the projected record.

Submit the two version hashes, selection changes, seven allowed fields and redaction test. Leave the database on your computer. Include your edited `starter.py` and one test you wrote. Label local and live evidence separately. If a request failed, give the attempt count and the safe error category. If no live request was made, mark it **not run**.

### Grading rubric

| Points out of 10 | Evidence |
| --- | --- |
| 4 | Read back two runs and their traces. |
| 3 | Verify the projection and test a rejected field. |
| 3 | Explain what the one-case result can establish. |

[Check your reasoning against the solution](solution.md) after completing your own attempt.

[Previous · 07. Compare reasoning efforts](../07-trials/README.md) · [Next · 09. Catch a regression in CI](../09-gate/README.md)
