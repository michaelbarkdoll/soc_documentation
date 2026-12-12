# Series 5 · Lab 09. Catch a regression in CI

[Series 5](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [PowerPoint with speaker notes](instructor.pptx) · [Full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip)

**65 minutes** · AI Testing and Evaluation · SIU School of Computing

A change restores the old campus parking mistake. Its overall score still clears the numerical target. Decide whether an automated check catches the regression before the team promotes the candidate.

**Should six correct answers out of seven let a dangerous bug through?** You will produce a release policy, a healthy automated check and an injected failure that returns the expected process exit code.

## What you will learn

1. Translate an agreed policy into five separate conditions.
2. Verify that an injected false answer fails even above the average score threshold.
3. Distinguish a deliberate gate failure from a broken test command.

**Before you start.** Labs 01 and 05, Python comparisons and an understanding of unknown questions. Use a text editor, a terminal and a browser. The practice data is included. For the live comparison you need access to SIU’s network or VPN and an individual gateway key.

## Start here

1. Extract the full ZIP. Open `START-HERE.html` and choose Lab 09. If working in a Git checkout, open `API/labs/series-05-evaluation`. Keep the numbered folders together.
2. Follow the [illustrated walkthrough](walkthrough.md) for platform-specific setup, predictions and screenshots. Use Python 3.12 when available. The series pins `pytest==9.2.0` and `mlflow==3.18.1` in [requirements.txt](../requirements.txt). Install them once in a local virtual environment. The offline experiment then runs without gateway access.
3. Use the commands below from the folder containing `runner.py` after setup. The first builds a reference report. The second changes the experiment in memory. The third compares your edited `09-gate/starter.py` with the reference. An initial **Review** is intentional.
4. Complete the live comparison separately. One chat request. The live task uses Qwen4-35B-A3B-128K. Check [SIU gateway access](https://soc.siu.edu/resources/ai-api-gateway.php) and the [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides). Enter a key only at the hidden terminal prompt or supply it privately through `SIU_AI_KEY`. Never include it in a submission.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 09 --report
.\.venv\Scripts\python.exe runner.py 09 --change --report
.\.venv\Scripts\python.exe runner.py 09 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 09 --report
python runner.py 09 --change --report
python runner.py 09 --check
```

Open `reports/09-original-solved.html` and `reports/09-change-solved.html`. Use different tabs. Both pages summarize local results. The [walkthrough](walkthrough.md) shows what to compare, how to test your own code with pytest and how to run the SIU model task.

## Files for this exercise

| File | Purpose |
| --- | --- |
| [starter.py](starter.py) | Edit the `decide` function here |
| [solved.py](solved.py) | Working reference used by the supplied reports |
| [data/development.json](data/development.json) | Seven known questions, including both added development cases |
| [data/versions.json](data/versions.json) | The baseline and the revised two-term selector |
| [data/policy.json](data/policy.json) | Fixed coverage, accuracy, refusal and availability limits |
| [tests/test_09.py](tests/test_09.py) | Reference tests and edge cases |
| [lesson.json](lesson.json) | Learning goals, checkpoints and assessment criteria |

## Terms you will use

- **Release gate.** A set of checks that must all pass before a change advances.
- **Regression.** A new failure in behavior that previously worked.
- **CI.** Continuous integration. A service runs the checks whenever code changes.
- **Exit code.** The number a process returns to its caller. Zero means success here.

## Challenge and submission

Simulate a missing unknown and a gateway error in separate pytest cases. Explain why neither reduced sample should pass.

Provide the policy, clean and injected scores, both exit codes and a short note explaining the failed criterion. Include your edited `starter.py` and one test you wrote. Label local and live evidence separately. If a request failed, give the attempt count and the safe error category. If no live request was made, mark it **not run**.

### Grading rubric

| Points out of 10 | Evidence |
| --- | --- |
| 4 | Apply the five limits to completed cases. |
| 3 | Show a passing gate and a blocked regression. |
| 3 | Explain why coverage and refusal checks matter. |

[Check your reasoning against the solution](solution.md) after completing your own attempt.

[Previous · 08. Trace a decision in MLflow](../08-tracking/README.md) · [Next · 10. Decide whether to release](../10-capstone/README.md)
