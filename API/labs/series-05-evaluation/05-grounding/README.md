# Series 5 · Lab 05. Audit citations, support and refusals

[Series 5](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [PowerPoint with speaker notes](instructor.pptx) · [Full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip)

**65 minutes** · AI Testing and Evaluation · SIU School of Computing

A student sees a precise number followed by a real citation. They trust the answer and size their project around it. Your audit must detect a wrong number, a misplaced citation and a needlessly refused question as different problems.

**Can a real citation support an answer to the wrong question?** You will produce an evidence audit showing which answers have a valid citation, a supported quote, a relevant source and the correct refusal behavior.

## What you will learn

1. Check whether a cited ID was available for the question.
2. Compare the quoted first sentence with the exact supplied evidence.
3. Distinguish unsupported claims, wrong topics and needless refusals.

**Before you start.** Python strings, dictionaries and the answerable and unknown labels from Lab 02. Use a text editor, a terminal and a browser. The practice data is included. For the live comparison you need access to SIU’s network or VPN and an individual gateway key.

## Start here

1. Extract the full ZIP. Open `START-HERE.html` and choose Lab 05. If working in a Git checkout, open `API/labs/series-05-evaluation`. Keep the numbered folders together.
2. Follow the [illustrated walkthrough](walkthrough.md) for platform-specific setup, predictions and screenshots. Use Python 3.12 when available. The series pins `pytest==9.2.0` and `mlflow==3.18.1` in [requirements.txt](../requirements.txt). Install them once in a local virtual environment. The offline experiment then runs without gateway access.
3. Use the commands below from the folder containing `runner.py` after setup. The first builds a reference report. The second changes the experiment in memory. The third compares your edited `05-grounding/starter.py` with the reference. An initial **Review** is intentional.
4. Complete the live comparison separately. One chat request. The live task uses Qwen4-35B-A3B-128K. Check [SIU gateway access](https://soc.siu.edu/resources/ai-api-gateway.php) and the [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides). Enter a key only at the hidden terminal prompt or supply it privately through `SIU_AI_KEY`. Never include it in a submission.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 05 --report
.\.venv\Scripts\python.exe runner.py 05 --change --report
.\.venv\Scripts\python.exe runner.py 05 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 05 --report
python runner.py 05 --change --report
python runner.py 05 --check
```

Open `reports/05-original-solved.html` and `reports/05-change-solved.html`. Use different tabs. Both pages summarize local results. The [walkthrough](walkthrough.md) shows what to compare, how to test your own code with pytest and how to run the SIU model task.

## Files for this exercise

| File | Purpose |
| --- | --- |
| [starter.py](starter.py) | Edit the `supported` function here |
| [solved.py](solved.py) | Working reference used by the supplied reports |
| [data/answers.json](data/answers.json) | Six synthetic answers with reference IDs and allowed candidates |
| [../01-baseline/baseline/corpus.md](../01-baseline/baseline/corpus.md) | Source text for comparing the cited first sentence |
| [tests/test_05.py](tests/test_05.py) | Reference tests and edge cases |
| [lesson.json](lesson.json) | Learning goals, checkpoints and assessment criteria |

## Terms you will use

- **Citation.** A passage ID such as [C2] placed after the answer.
- **Support.** Here a quote must match the first sentence of the cited passage exactly.
- **Relevance.** The cited passage must answer this question.
- **Correct refusal.** An explicit NONE when the collection has no answer.

## Challenge and submission

Repair G5 with NONE. Predict the new denominator for citation checks and explain why the number of supported quotes can fall.

Classify G2, G3, G5 and G6. Record the four fractions before and after the edit and discuss one limitation of exact matching. Include your edited `starter.py` and one test you wrote. Label local and live evidence separately. If a request failed, give the attempt count and the safe error category. If no live request was made, mark it **not run**.

### Grading rubric

| Points out of 10 | Evidence |
| --- | --- |
| 4 | Distinguish a valid ID from an exact supporting quotation. |
| 3 | Use separate denominators for answers and refusals. |
| 3 | Explain the misleading citation and test a second repair. |

[Check your reasoning against the solution](solution.md) after completing your own attempt.

[Previous · 04. Measure retrieval before and after reranking](../04-retrieval/README.md) · [Next · 06. Calibrate a Qwen4 judge](../06-judge/README.md)
