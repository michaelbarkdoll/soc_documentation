# Series 4, Lab 04. Reopen a local Chroma index

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

**[Open the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md) · [Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides and speaker notes](instructor.pptx)

**Time** 90–120 minutes  
**Preparation** Tuple comparison and Lab 03  
**Live task** Qwen3 embeddings through SIU

**How can a second session know whether yesterday’s saved vectors still fit?** The help desk closes its app overnight. Tomorrow it must recover four records, their locations and the model settings needed to compare them.

A persistent index stores vectors and metadata on disk. Dimensions count the coordinates in each vector. A collection groups records that use the same representation.

## Objectives

- Build a local Chroma collection using supplied vectors.
- Reopen it and check IDs, metadata and count.
- Reject an incompatible model, dimension or revision.

## Begin offline

Use the [series setup](../README.md) to install Python 3.12, Chroma 1.5.5 and pypdf 6.8.0 from [requirements.txt](../requirements.txt). Open a terminal in `API/labs/series-04-rag`. These commands run the offline checks and start the browser exercise. The last command stays open until you press Ctrl+C.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 04 --test
.\.venv\Scripts\python.exe run.py 04 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 04 --test
.venv/bin/python run.py 04 --web
```

1. **Predict.** Write a three-part description containing the embedding model, 2,560 coordinates and handbook revision 1. Predict whether a record count alone would detect a change of embedding model.
2. **Run.** Open the printed URL. Select **Run example**. Find .s04/04/offline/chroma after the run. Look at filenames without editing them. Compare the reopened count and dimensions with your prediction. Inspect the trace for source IDs.
3. **Change.** Select **Try the change**. Simulate a dimension mismatch. Watch Rebuilt as the application checks compatibility. Compare the final count with the first count and look for duplicate IDs.
4. **Verify.** The mismatch triggers a rebuild. The valid index again holds four records at the expected width. A correct count alone would have hidden the intervening incompatibility. Open **Inspect the trace** and check the fields `stored`, `current`, `collection`, `retrieved`.
5. **Explain.** Which stored field prevents a model change from silently reusing old vectors even if the width is identical?

## Your code

Open [`04-persistence/starter.py`](starter.py) and find `rule(stored, current)`. Compare complete index descriptions. Return True only if model, dimension and revision are identical. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[['a', 3, 1], ['a', 3, 1]]`. Each item is a separate argument. Predict the return value on paper, then check it against `True`. [tests.py](tests.py) checks 4 cases before the web examples run.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 04 --student --test
.\.venv\Scripts\python.exe run.py 04 --student
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 04 --student --test
.venv/bin/python run.py 04 --student
```

The first command checks your rule with the fixtures. The second prints the experiment trace using your rule. See [the worked code](solved.py) after your attempt.

## Live SIU task

Connect to campus or VPN. Enter your key privately when prompted and use only the synthetic examples. Generate fresh SIU Qwen3 vectors, write them to the live folder, reopen the collection and inspect one source locator. Confirm that the input width agrees with the reopened dimensions. Check `/v1/embeddings` under `calls`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 04 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 04 --live
```

## Challenge

Change only the revision in a new test case. Show that your rule rejects the old settings. Outline how you would keep the last good index available until its replacement has been verified.

**If you get stuck.** If Chroma cannot open the directory, stop other copies of this lab and check write access. Use the bundled index cleanup steps after closing the process. Avoid editing database files.

**Cleanup.** Stop the server, save your work and remove only this lab’s generated `.s04/04` directory when you finish. See the [walkthrough](walkthrough.md) for setup, trace examples and full cleanup steps.

## What to submit

- A prediction, first result and changed result. Include **Rebuilt**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Rebuilt using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen3 embeddings result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Lesson data](lesson.json) · [Starting evidence](../campus/search.py) · [Launcher](../run.py) · [Implementation](../engine.py) · [All illustrated labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip)
