# Series 4, Lab 05. Compare three search methods

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

**[Open the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md) · [Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides and speaker notes](instructor.pptx)

**Time** 90–120 minutes  
**Preparation** Fractions, ranked lists and Lab 04  
**Live task** Qwen3 embeddings through SIU

**Will a search for a video workstation find a policy about an editing suite?** Three students phrase their requests in different ways. Compare the same three questions against the same sources before choosing a search method.

Keyword search rewards shared terms. Dense search compares embeddings. Hybrid search combines ranks. Recall at k is the fraction of relevant IDs found in the first k results.

## Objectives

- Compare the same queries under three retrieval methods.
- Compute reciprocal rank fusion using one-based ranks.
- Distinguish a miss at position one from missing evidence.

## Begin offline

Use the [series setup](../README.md) to install Python 3.12, Chroma 1.5.5 and pypdf 6.8.0 from [requirements.txt](../requirements.txt). Open a terminal in `API/labs/series-04-rag`. These commands run the offline checks and start the browser exercise. The last command stays open until you press Ctrl+C.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 05 --test
.\.venv\Scripts\python.exe run.py 05 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 05 --test
.venv/bin/python run.py 05 --web
```

1. **Predict.** Read questions A, B and C in campus/dev.json and underline words they share with their source. Predict which one has the least literal overlap. Give each method the same three questions.
2. **Run.** Open the printed URL. Select **Run example**. Read across each question and mark where its trusted ID appears. At k equal to 1, count a hit only when that ID is first. Divide the number of hits by three and compare the displayed scores.
3. **Change.** Select **Try the change**. Increase k to 2 without adding a source or changing the query wording. Find the previous miss and check whether the expected ID is now in the first two positions.
4. **Verify.** At k equal to 2 all three methods find the reference IDs. One extra candidate can change recall even though the ranked lists themselves stay fixed. Open **Inspect the trace** and check the fields `retrieved`, `hits`, `keyword_rank`, `dense_rank`, `fusion`, `hybrid_rank`.
5. **Explain.** Would you send both passages to an answer writer if the first one is already correct? Discuss extra reading cost and possible distraction.

## Your code

Open [`05-hybrid/starter.py`](starter.py) and find `rule(keyword_rank, dense_rank)`. Sum reciprocal ranks, adding 60 to each positive rank before taking its reciprocal. Raise ValueError if either rank is below 1. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[1, 1]`. Each item is a separate argument. Predict the return value on paper, then check it against `0.03278688524590164`. [tests.py](tests.py) checks 5 cases before the web examples run.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 05 --student --test
.\.venv\Scripts\python.exe run.py 05 --student
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 05 --student --test
.venv/bin/python run.py 05 --student
```

The first command checks your rule with the fixtures. The second prints the experiment trace using your rule. See [the worked code](solved.py) after your attempt.

## Live SIU task

Connect to campus or VPN. Enter your key privately when prompted and use only the synthetic examples. Embed the same passages and questions with Qwen3. Record one keyword ranking and one dense ranking for the same question. Recompute the winning hybrid score and compare with the trace. Check `/v1/embeddings` under `calls`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 05 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 05 --live
```

## Challenge

Compare a passage at ranks 1 and 4 with one at ranks 2 and 2. Compute both sums by hand before using your rule. What does the result tell you about agreement between searches?

**If you get stuck.** If every method seems to tie, check k first. If your fusion scores look too large, use one-based positions and add 60 inside each denominator.

**Cleanup.** Stop the server, save your work and remove only this lab’s generated `.s04/05` directory when you finish. See the [walkthrough](walkthrough.md) for setup, trace examples and full cleanup steps.

## What to submit

- A prediction, first result and changed result. Include **Keyword, Dense and Hybrid**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Keyword, Dense and Hybrid using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen3 embeddings result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Lesson data](lesson.json) · [Starting evidence](../campus/dev.json) · [Launcher](../run.py) · [Implementation](../engine.py) · [All illustrated labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip)
