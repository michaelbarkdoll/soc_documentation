# Series 5 · Lab 04. Measure retrieval before and after reranking

[Series 5](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [PowerPoint with speaker notes](instructor.pptx) · [Full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip)

**65 minutes** · AI Testing and Evaluation · SIU School of Computing

The search team proposes a second model that sorts the initial shortlist. You must decide whether it moves a useful passage closer to the top and whether it can repair a miss from the first search.

**Can a second ranking stage recover evidence that never reached it?** You will produce a paired ranking worksheet with recall at two cutoffs and mean reciprocal rank over the same four candidates.

## What you will learn

1. Translate a reranker’s zero-based positions into passage IDs.
2. Use identical answerable cases before and after reordering.
3. Separate a change in the reporting cutoff from a change in list order.

**Before you start.** Python lists, indexing, fractions and the passage IDs from Lab 01. Use a text editor, a terminal and a browser. The practice data is included. For the live comparison you need access to SIU’s network or VPN and an individual gateway key.

## Start here

1. Extract the full ZIP. Open `START-HERE.html` and choose Lab 04. If working in a Git checkout, open `API/labs/series-05-evaluation`. Keep the numbered folders together.
2. Follow the [illustrated walkthrough](walkthrough.md) for platform-specific setup, predictions and screenshots. Use Python 3.12 when available. The series pins `pytest==9.2.0` and `mlflow==3.18.1` in [requirements.txt](../requirements.txt). Install them once in a local virtual environment. The offline experiment then runs without gateway access.
3. Use the commands below from the folder containing `runner.py` after setup. The first builds a reference report. The second changes the experiment in memory. The third compares your edited `04-retrieval/starter.py` with the reference. An initial **Review** is intentional.
4. Complete the live comparison separately. One embedding request and one reranking request. The live task uses Qwen3-Embedding-4B and Qwen3-Reranker-4B. Check [SIU gateway access](https://soc.siu.edu/resources/ai-api-gateway.php) and the [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides). Enter a key only at the hidden terminal prompt or supply it privately through `SIU_AI_KEY`. Never include it in a submission.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 04 --report
.\.venv\Scripts\python.exe runner.py 04 --change --report
.\.venv\Scripts\python.exe runner.py 04 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 04 --report
python runner.py 04 --change --report
python runner.py 04 --check
```

Open `reports/04-original-solved.html` and `reports/04-change-solved.html`. Use different tabs. Both pages summarize local results. The [walkthrough](walkthrough.md) shows what to compare, how to test your own code with pytest and how to run the SIU model task.

## Files for this exercise

| File | Purpose |
| --- | --- |
| [starter.py](starter.py) | Edit the `reciprocal_rank` function here |
| [solved.py](solved.py) | Working reference used by the supplied reports |
| [data/rankings.json](data/rankings.json) | Five synthetic shortlists, reference IDs and reranking indices |
| [../01-baseline/baseline/lab.py](../01-baseline/baseline/lab.py) | Original retrieval and reranking functions used by the live comparison |
| [tests/test_04.py](tests/test_04.py) | Reference tests and edge cases |
| [lesson.json](lesson.json) | Learning goals, checkpoints and assessment criteria |

## Terms you will use

- **Shortlist.** The four passages retained after initial retrieval.
- **Reranking.** Sorting those same candidates again for relevance.
- **Recall at k.** With one target per question, the share of answerable questions whose target appears in the first k positions.
- **Mean reciprocal rank (MRR).** Average of 1 divided by the correct position, using zero for a miss.

## Challenge and submission

Compute recall at four on both orders. Explain which stage would need to change to recover R4.

Report both recall comparisons, the four reciprocal ranks at each stage and one example where reranking hurt. Include your edited `starter.py` and one test you wrote. Label local and live evidence separately. If a request failed, give the attempt count and the safe error category. If no live request was made, mark it **not run**.

### Grading rubric

| Points out of 10 | Evidence |
| --- | --- |
| 4 | Use the same four answerable questions and map returned indices correctly. |
| 3 | Compute recall and MRR with misses included. |
| 3 | Explain one gain, one loss and the missing-candidate limit. |

[Check your reasoning against the solution](solution.md) after completing your own attempt.

[Previous · 03. Score structured replies and routing](../03-routing/README.md) · [Next · 05. Audit citations, support and refusals](../05-grounding/README.md)
