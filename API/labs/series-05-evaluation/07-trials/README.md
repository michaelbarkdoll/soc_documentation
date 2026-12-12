# Series 5 · Lab 07. Compare reasoning efforts

[Series 5](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [PowerPoint with speaker notes](instructor.pptx) · [Full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip)

**75 minutes** · AI Testing and Evaluation · SIU School of Computing

A teammate recommends the most intensive reasoning effort after one successful call. To compare fairly, give every setting the same two questions in the same trial blocks and account for missing responses.

**Does a slower reasoning setting improve the same answers every time?** You will produce a table of matched accuracy, total tokens and median seconds for low, high and xhigh, plus an availability record.

## What you will learn

1. Group repeated observations by block and reasoning effort.
2. Separate call completion, answer correctness and reported resource use.
3. Explain how an interrupted trial changes the evidence for every setting.

**Before you start.** Lab 06, Python loops, fractions and the ability to group records by an ID. Use a text editor, a terminal and a browser. The practice data is included. For the live comparison you need access to SIU’s network or VPN and an individual gateway key.

## Start here

1. Extract the full ZIP. Open `START-HERE.html` and choose Lab 07. If working in a Git checkout, open `API/labs/series-05-evaluation`. Keep the numbered folders together.
2. Follow the [illustrated walkthrough](walkthrough.md) for platform-specific setup, predictions and screenshots. Use Python 3.12 when available. The series pins `pytest==9.2.0` and `mlflow==3.18.1` in [requirements.txt](../requirements.txt). Install them once in a local virtual environment. The offline experiment then runs without gateway access.
3. Use the commands below from the folder containing `runner.py` after setup. The first builds a reference report. The second changes the experiment in memory. The third compares your edited `07-trials/starter.py` with the reference. An initial **Review** is intentional.
4. Complete the live comparison separately. Six chat requests, in sequence. The live task uses Qwen4-35B-A3B-128K. Check [SIU gateway access](https://soc.siu.edu/resources/ai-api-gateway.php) and the [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides). Enter a key only at the hidden terminal prompt or supply it privately through `SIU_AI_KEY`. Never include it in a submission.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 07 --report
.\.venv\Scripts\python.exe runner.py 07 --change --report
.\.venv\Scripts\python.exe runner.py 07 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 07 --report
python runner.py 07 --change --report
python runner.py 07 --check
```

Open `reports/07-original-solved.html` and `reports/07-change-solved.html`. Use different tabs. Both pages summarize local results. The [walkthrough](walkthrough.md) shows what to compare, how to test your own code with pytest and how to run the SIU model task.

## Files for this exercise

| File | Purpose |
| --- | --- |
| [starter.py](starter.py) | Edit the `paired` function here |
| [solved.py](solved.py) | Working reference used by the supplied reports |
| [data/questions.json](data/questions.json) | T1 requires the home-access passage and T2 requires refusal |
| [data/trials.json](data/trials.json) | Six synthetic calls in forward and reverse order |
| [tests/test_07.py](tests/test_07.py) | Reference tests and edge cases |
| [lesson.json](lesson.json) | Learning goals, checkpoints and assessment criteria |

## Terms you will use

- **Block.** One repetition using all three settings on the same two questions.
- **Token.** A text unit counted by the model. The report totals tokens across paired calls.
- **Latency.** Elapsed seconds per request, summarized here by the median.
- **Pairing.** Comparing settings on identical completed blocks.

## Challenge and submission

Compute the high versus low gain per 100 additional tokens and explain why two repeated prompts cannot establish a general winner.

Submit both paired tables, availability, one hand calculation and a cautious recommendation for the next trial. Include your edited `starter.py` and one test you wrote. Label local and live evidence separately. If a request failed, give the attempt count and the safe error category. If no live request was made, mark it **not run**.

### Grading rubric

| Points out of 10 | Evidence |
| --- | --- |
| 4 | Keep complete blocks and account for failures. |
| 3 | Reproduce one accuracy, token and time calculation. |
| 3 | Explain uncertainty and the cost tradeoff. |

[Check your reasoning against the solution](solution.md) after completing your own attempt.

[Previous · 06. Calibrate a Qwen4 judge](../06-judge/README.md) · [Next · 08. Trace a decision in MLflow](../08-tracking/README.md)
