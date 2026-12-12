# Series 5 · Lab 06. Calibrate a Qwen4 judge

[Series 5](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [PowerPoint with speaker notes](instructor.pptx) · [Full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip)

**60 minutes** · AI Testing and Evaluation · SIU School of Computing

The team wants Qwen4 to grade assistant answers before deployment. A model that prizes literal quotations might pass irrelevant text and reject a faithful paraphrase. Your job is to compare its decisions with a reviewer’s judgment.

**Can a judge approve a true sentence that answers the wrong question?** You will produce a six-case comparison with human labels, an error list in each direction and a recommendation for when a reviewer should intervene.

## What you will learn

1. Collect independent judgments before showing the supplied key.
2. Measure agreement, false approvals, false rejections and invalid decisions.
3. Use evidence to resolve a disagreement without changing the original votes.

**Before you start.** Lab 05, Python dictionaries and the distinction between a supported claim and a relevant answer. Use a text editor, a terminal and a browser. The practice data is included. For the live comparison you need access to SIU’s network or VPN and an individual gateway key.

## Start here

**Collect independent labels first.** The walkthrough includes a blind review table. Record your decisions before opening the teaching key or replay outputs.

1. Extract the full ZIP. Open `START-HERE.html` and choose Lab 06. If working in a Git checkout, open `API/labs/series-05-evaluation`. Keep the numbered folders together.
2. Follow the [illustrated walkthrough](walkthrough.md) for platform-specific setup, predictions and screenshots. Use Python 3.12 when available. The series pins `pytest==9.2.0` and `mlflow==3.18.1` in [requirements.txt](../requirements.txt). Install them once in a local virtual environment. The offline experiment then runs without gateway access.
3. Use the commands below from the folder containing `runner.py` after setup. The first builds a reference report. The second changes the experiment in memory. The third compares your edited `06-judge/starter.py` with the reference. An initial **Review** is intentional.
4. Complete the live comparison separately. One chat request. The live task uses Qwen4-35B-A3B-128K. Check [SIU gateway access](https://soc.siu.edu/resources/ai-api-gateway.php) and the [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides). Enter a key only at the hidden terminal prompt or supply it privately through `SIU_AI_KEY`. Never include it in a submission.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 06 --report
.\.venv\Scripts\python.exe runner.py 06 --change --report
.\.venv\Scripts\python.exe runner.py 06 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 06 --report
python runner.py 06 --change --report
python runner.py 06 --check
```

Open `reports/06-original-solved.html` and `reports/06-change-solved.html`. Use different tabs. Both pages summarize local results. The [walkthrough](walkthrough.md) shows what to compare, how to test your own code with pytest and how to run the SIU model task.

## Files for this exercise

| File | Purpose |
| --- | --- |
| [starter.py](starter.py) | Edit the `compare` function here |
| [solved.py](solved.py) | Working reference used by the supplied reports |
| [data/reviews.json](data/reviews.json) | Case text, evidence IDs and the classroom marking key. Keep the labels covered while grading. |
| [data/judgments.json](data/judgments.json) | Two synthetic judge outputs with different instructions |
| [../01-baseline/baseline/corpus.md](../01-baseline/baseline/corpus.md) | Source paragraphs for reviewers |
| [tests/test_06.py](tests/test_06.py) | Reference tests and edge cases |
| [lesson.json](lesson.json) | Learning goals, checkpoints and assessment criteria |

## Terms you will use

- **Judge.** A model asked to evaluate another answer against a rule.
- **Agreement.** The number of matching decisions divided by all assigned examples.
- **False approval.** Passing an answer a reviewer rejected.
- **False rejection.** Failing an answer a reviewer accepted.

## Challenge and submission

Write a tie-breaking rule for J5. Compare two independent student votes and document how you resolve a disagreement.

Include your six decisions, agreement fraction, a review of J2 and J5 and one proposed rubric change. Include your edited `starter.py` and one test you wrote. Label local and live evidence separately. If a request failed, give the attempt count and the safe error category. If no live request was made, mark it **not run**.

### Grading rubric

| Points out of 10 | Evidence |
| --- | --- |
| 4 | Count all six decisions, including missing votes. |
| 3 | Explain both error types using the evidence. |
| 3 | Justify a rubric revision and its limits. |

[Check your reasoning against the solution](solution.md) after completing your own attempt.

[Previous · 05. Audit citations, support and refusals](../05-grounding/README.md) · [Next · 07. Compare reasoning efforts](../07-trials/README.md)
