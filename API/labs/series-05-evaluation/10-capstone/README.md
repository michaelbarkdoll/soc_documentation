# Series 5 · Lab 10. Decide whether to release

[Series 5](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [PowerPoint with speaker notes](instructor.pptx) · [Full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip)

**100 minutes** · AI Testing and Evaluation · SIU School of Computing

The team has a candidate change and one opportunity to evaluate it on unseen question families. You are responsible for the release memo. Even an encouraging improvement needs denominators, failure examples and an explanation of uncertainty.

**Can a revision improve accuracy and still deserve a hold?** You will produce a signed-off recommendation to release or hold version B, including a paired audit, uncertainty interval and an independent next test.

## What you will learn

1. Verify that the two selector versions and policy were fixed before seeing the reserved questions.
2. Separate paired gains and losses from missing results and overall accuracy.
3. Compute an interval for one success proportion and defend a release decision using concrete examples.

**Before you start.** Labs 01–09, paired counts and fractions. Preserve the held-out cases until the policy is frozen. Use a text editor, a terminal and a browser. The practice data is included. For the live comparison you need access to SIU’s network or VPN and an individual gateway key.

## Start here

**Keep the holdout closed.** Read the policy and write your decision rule before opening the tests, solution or reserved questions.

1. Extract the full ZIP. Open `START-HERE.html` and choose Lab 10. If working in a Git checkout, open `API/labs/series-05-evaluation`. Keep the numbered folders together.
2. Follow the [illustrated walkthrough](walkthrough.md) for platform-specific setup, predictions and screenshots. Use Python 3.12 when available. The series pins `pytest==9.2.0` and `mlflow==3.18.1` in [requirements.txt](../requirements.txt). Install them once in a local virtual environment. The offline experiment then runs without gateway access.
3. Use the commands below from the folder containing `runner.py` after setup. The first builds a reference report. The second changes the experiment in memory. The third compares your edited `10-capstone/starter.py` with the reference. An initial **Review** is intentional.
4. Complete the live comparison separately. Two chat requests, one per version. The live task uses Qwen4-35B-A3B-128K. Check [SIU gateway access](https://soc.siu.edu/resources/ai-api-gateway.php) and the [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides). Enter a key only at the hidden terminal prompt or supply it privately through `SIU_AI_KEY`. Never include it in a submission.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 10 --report
.\.venv\Scripts\python.exe runner.py 10 --change --report
.\.venv\Scripts\python.exe runner.py 10 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 10 --report
python runner.py 10 --change --report
python runner.py 10 --check
```

Open `reports/10-original-solved.html` and `reports/10-change-solved.html`. Use different tabs. Both pages summarize local results. The [walkthrough](walkthrough.md) shows what to compare, how to test your own code with pytest and how to run the SIU model task.

## Files for this exercise

| File | Purpose |
| --- | --- |
| [starter.py](starter.py) | Edit the `interval` function here |
| [solved.py](solved.py) | Working reference used by the supplied reports |
| [data/freeze.json](data/freeze.json) | Fingerprints checked before either selector runs |
| [../09-gate/data/versions.json](../09-gate/data/versions.json) | Frozen version names, rewrites and live prompts |
| [../09-gate/data/policy.json](../09-gate/data/policy.json) | Decision thresholds established in the preceding lab |
| [data/held-out.json](data/held-out.json) | Open only after recording the policy and making the first evaluation |
| [tests/test_10.py](tests/test_10.py) | Reference tests and edge cases |
| [lesson.json](lesson.json) | Learning goals, checkpoints and assessment criteria |

## Terms you will use

- **Freeze.** A record of exact files and settings made before looking at test results.
- **Held-out case.** A question reserved for final evaluation and never used for tuning.
- **Wilson interval.** A range showing sampling uncertainty for a proportion under a binomial model.
- **Tie.** A paired case where both versions are right or both are wrong.

## Challenge and submission

Draft a new question family for a future independent test. Explain why tuning on H7 would use up the current holdout.

Write a release or hold memo with counts, paired changes, two examples, missing results, uncertainty, limitations and a next test. Include your edited `starter.py` and one test you wrote. Label local and live evidence separately. If a request failed, give the attempt count and the safe error category. If no live request was made, mark it **not run**.

### Grading rubric

| Points out of 10 | Evidence |
| --- | --- |
| 4 | Reproduce the frozen pair with honest denominators. |
| 3 | Explain two cases, paired changes and uncertainty. |
| 3 | Apply the policy and justify a follow-up test. |

[Check your reasoning against the solution](solution.md) after completing your own attempt.

[Previous · 09. Catch a regression in CI](../09-gate/README.md)
