# Series 5 · Lab 03. Score structured replies and routing

[Series 5](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [PowerPoint with speaker notes](instructor.pptx) · [Full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip)

**60 minutes** · AI Testing and Evaluation · SIU School of Computing

A campus support dashboard shows that most replies are readable. A student still receives the wrong troubleshooting code. You need separate evidence for formatting, factual accuracy and the queue that received the request.

**What can go wrong after a JSON reply parses successfully?** You will produce a scorecard with independent counts for JSON syntax, the status contract, numeric accuracy and routing.

## What you will learn

1. Identify invalid syntax, invalid value types and wrong facts.
2. Count missing chat replies separately from available route decisions.
3. Write a strict comparison for an integer or a deliberately absent code.

**Before you start.** Python dictionaries, conditional statements and Lab 01’s passage IDs. Use a text editor, a terminal and a browser. The practice data is included. For the live comparison you need access to SIU’s network or VPN and an individual gateway key.

## Start here

1. Extract the full ZIP. Open `START-HERE.html` and choose Lab 03. If working in a Git checkout, open `API/labs/series-05-evaluation`. Keep the numbered folders together.
2. Follow the [illustrated walkthrough](walkthrough.md) for platform-specific setup, predictions and screenshots. Use Python 3.12 when available. The series pins `pytest==9.2.0` and `mlflow==3.18.1` in [requirements.txt](../requirements.txt). Install them once in a local virtual environment. The offline experiment then runs without gateway access.
3. Use the commands below from the folder containing `runner.py` after setup. The first builds a reference report. The second changes the experiment in memory. The third compares your edited `03-routing/starter.py` with the reference. An initial **Review** is intentional.
4. Complete the live comparison separately. One routing request and one chat request. The live task uses D3-Nano and Qwen4-35B-A3B-128K. Check [SIU gateway access](https://soc.siu.edu/resources/ai-api-gateway.php) and the [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides). Enter a key only at the hidden terminal prompt or supply it privately through `SIU_AI_KEY`. Never include it in a submission.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 03 --report
.\.venv\Scripts\python.exe runner.py 03 --change --report
.\.venv\Scripts\python.exe runner.py 03 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 03 --report
python runner.py 03 --change --report
python runner.py 03 --check
```

Open `reports/03-original-solved.html` and `reports/03-change-solved.html`. Use different tabs. Both pages summarize local results. The [walkthrough](walkthrough.md) shows what to compare, how to test your own code with pytest and how to run the SIU model task.

## Files for this exercise

| File | Purpose |
| --- | --- |
| [starter.py](starter.py) | Edit the `status_ok` function here |
| [solved.py](solved.py) | Working reference used by the supplied reports |
| [data/cases.json](data/cases.json) | Seven cases with expected codes, target queues, synthetic replies and one outage |
| [../01-baseline/baseline/corpus.md](../01-baseline/baseline/corpus.md) | Check C1 for reasoning effort errors and E1 for request limits |
| [tests/test_03.py](tests/test_03.py) | Reference tests and edge cases |
| [lesson.json](lesson.json) | Learning goals, checkpoints and assessment criteria |

## Terms you will use

- **JSON.** A text format for data. The number 429 differs from the string “429”.
- **Contract.** The required fields and types. Here the only key is status, with an HTTP integer or null.
- **Routing.** Choosing which service queue should handle a question.
- **Denominator.** The number of eligible examples in a fraction.

## Challenge and submission

Replace Q4 with a duplicate status key. Can a syntactically readable object violate the contract even when the last number is correct?

Provide four fractions, a short explanation of Q4 and Q7, and a new test for a misleading number. Include your edited `starter.py` and one test you wrote. Label local and live evidence separately. If a request failed, give the attempt count and the safe error category. If no live request was made, mark it **not run**.

### Grading rubric

| Points out of 10 | Evidence |
| --- | --- |
| 4 | Separate parsing, contract and numeric correctness. |
| 3 | Use the correct denominator for each route and answer. |
| 3 | Explain the changed result and supply an edge case. |

[Check your reasoning against the solution](solution.md) after completing your own attempt.

[Previous · 02. Label questions and protect the split](../02-labels/README.md) · [Next · 04. Measure retrieval before and after reranking](../04-retrieval/README.md)
