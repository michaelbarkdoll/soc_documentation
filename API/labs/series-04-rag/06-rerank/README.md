# Series 4, Lab 06. Trace a reranked passage

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

**[Open the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md) · [Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides and speaker notes](instructor.pptx)

**Time** 75–105 minutes  
**Preparation** List indexing and Lab 05  
**Live task** Qwen3 reranker through SIU

**Can you explain why the first result changed without losing its source?** A tutor needs an answer and a page to verify it. A second model reads the question alongside three candidates and returns a new order. An off-by-one error here could cite the wrong policy.

A reranker scores a question and a passage together. Its index points to the original input list, starting at zero. A displayed rank starts at one.

## Objectives

- Keep the original candidate list in order.
- Map each returned position back to the right source.
- Follow a winning passage to its text and locator.

## Begin offline

Use the [series setup](../README.md) to install Python 3.12, Chroma 1.5.5 and pypdf 6.8.0 from [requirements.txt](../requirements.txt). Open a terminal in `API/labs/series-04-rag`. These commands run the offline checks and start the browser exercise. The last command stays open until you press Ctrl+C.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 06 --test
.\.venv\Scripts\python.exe run.py 06 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 06 --test
.venv/bin/python run.py 06 --web
```

1. **Predict.** Write three candidate IDs down in input order. Put 0, 1 and 2 beside them. If the reranker returns position 2 first, which ID moves to the front?
2. **Run.** Open the printed URL. Select **Run example**. Read the first ranked row for the camera question. Expand Inspect the trace. Use the original position to recover the ID in the input list. Look up that ID in the manifest and open the source.
3. **Change.** Select **Try the change**. Ask about reserving an editing space. Before running the new case, find the booking record in the manifest and write down its page number.
4. **Verify.** ROOM@1 leads the changed ranking. Open campus/sources/rooms.pdf and check the first page for Alder desk. The winning result has a different source and locator. Open **Inspect the trace** and check the fields `position`, `final_rank`, `id`, `path`, `locator`, `rerank`.
5. **Explain.** If a needed passage never enters the three candidates, what could you change before the reranker runs?

## Your code

Open [`06-rerank/starter.py`](starter.py) and find `rule(index, ids)`. Map a zero-based reranker index back to the original ID list. Raise ValueError on an out-of-range or negative position. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[0, ['A', 'B']]`. Each item is a separate argument. Predict the return value on paper, then check it against `'A'`. [tests.py](tests.py) checks 4 cases before the web examples run.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 06 --student --test
.\.venv\Scripts\python.exe run.py 06 --student
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 06 --student --test
.venv/bin/python run.py 06 --student
```

The first command checks your rule with the fixtures. The second prints the experiment trace using your rule. See [the worked code](solved.py) after your attempt.

## Live SIU task

Connect to campus or VPN. Enter your key privately when prompted and use only the synthetic examples. Send the three public candidate texts and a question to the SIU Qwen3 reranker. Record the leading original position and compare its source ID with the fixture. Use relative ordering even when decimal scores vary. Check `/v1/embeddings`, `/v1/rerank` under `calls`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 06 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 06 --live
```

## Challenge

Make a copy of the ID list on paper. Swap the first and last IDs, then map the original positions again. Show a plausible but wrong citation and a check that would catch it.

**If you get stuck.** If an index of -1 selects the last item, add an explicit lower bound to your rule. Python accepts negative list positions but the reranker contract excludes them.

**Cleanup.** Stop the server, save your work and remove only this lab’s generated `.s04/06` directory when you finish. See the [walkthrough](walkthrough.md) for setup, trace examples and full cleanup steps.

## What to submit

- A prediction, first result and changed result. Include **Top source**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Top source using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen3 reranker result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Lesson data](lesson.json) · [Starting evidence](../campus/manifest.json) · [Launcher](../run.py) · [Implementation](../engine.py) · [All illustrated labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip)
