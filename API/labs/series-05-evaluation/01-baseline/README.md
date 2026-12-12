# Series 5 · Lab 01. Reproduce the knowledge assistant

[Series 5](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [PowerPoint with speaker notes](instructor.pptx) · [Full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip)

**55 minutes** · AI Testing and Evaluation · SIU School of Computing

A student reports that the help site told them how to connect to the campus network when they asked where to buy a parking pass. The assistant cites a real page and passes every familiar test. You need to show both facts in the same report.

**Can five correct answers hide a costly mistake?** You will produce a risk scorecard that distinguishes a needless refusal from a confident answer on the wrong topic.

## What you will learn

1. Recover the original five results from an unchanged copy of Lab 05.
2. Trace two new failures to specific words in the search query.
3. Implement a penalty function and justify which failure costs most.

**Before you start.** Python functions, dictionaries and basic comparisons. The original lab is bundled. Use a text editor, a terminal and a browser. The practice data is included. For the live comparison you need access to SIU’s network or VPN and an individual gateway key.

## Start here

1. Extract the full ZIP. Open `START-HERE.html` and choose Lab 01. If working in a Git checkout, open `API/labs/series-05-evaluation`. Keep the numbered folders together.
2. Follow the [illustrated walkthrough](walkthrough.md) for platform-specific setup, predictions and screenshots. Use Python 3.12 when available. The series pins `pytest==9.2.0` and `mlflow==3.18.1` in [requirements.txt](../requirements.txt). Install them once in a local virtual environment. The offline experiment then runs without gateway access.
3. Use the commands below from the folder containing `runner.py` after setup. The first builds a reference report. The second changes the experiment in memory. The third compares your edited `01-baseline/starter.py` with the reference. An initial **Review** is intentional.
4. Complete the live comparison separately. Three model requests for one question. The live task uses Qwen3-Embedding-4B, Qwen3-Reranker-4B and Qwen4-35B-A3B-128K. Check [SIU gateway access](https://soc.siu.edu/resources/ai-api-gateway.php) and the [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides). Enter a key only at the hidden terminal prompt or supply it privately through `SIU_AI_KEY`. Never include it in a submission.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 01 --report
.\.venv\Scripts\python.exe runner.py 01 --change --report
.\.venv\Scripts\python.exe runner.py 01 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 01 --report
python runner.py 01 --change --report
python runner.py 01 --check
```

Open `reports/01-original-solved.html` and `reports/01-change-solved.html`. Use different tabs. Both pages summarize local results. The [walkthrough](walkthrough.md) shows what to compare, how to test your own code with pytest and how to run the SIU model task.

## Files for this exercise

| File | Purpose |
| --- | --- |
| [starter.py](starter.py) | Edit the `cost` function here |
| [solved.py](solved.py) | Working reference used by the supplied reports |
| [baseline/lab.py](baseline/lab.py) | Frozen Lab 05 program with its original questions |
| [baseline/corpus.md](baseline/corpus.md) | Twelve source paragraphs in sections A through F |
| [data/development.json](data/development.json) | The two additional questions and their reference labels |
| [tests/test_01.py](tests/test_01.py) | Reference tests and edge cases |
| [lesson.json](lesson.json) | Learning goals, checkpoints and assessment criteria |

## Terms you will use

- **Baseline.** A fixed version used for comparison.
- **Passage ID.** A short label for a source paragraph. A1 means section A, paragraph one.
- **Refusal.** An explicit NONE when the collection cannot answer.
- **Risk points.** A penalty chosen before testing. Larger numbers represent more harmful mistakes.

## Challenge and submission

Give an unnecessary refusal 2 points. Explain why the seven-case total stays fixed and add a case that would expose the change.

Turn in the risk rule, the two totals and an explanation of how campus and access each led to a wrong passage. Include your edited `starter.py` and one test you wrote. Label local and live evidence separately. If a request failed, give the attempt count and the safe error category. If no live request was made, mark it **not run**.

### Grading rubric

| Points out of 10 | Evidence |
| --- | --- |
| 4 | Reproduce all five original cases and both added errors. |
| 3 | Apply all four penalties and justify the order. |
| 3 | Explain each failure and test a new example. |

[Check your reasoning against the solution](solution.md) after completing your own attempt.

[Next · 02. Label questions and protect the split](../02-labels/README.md)
