# Series 4, Lab 09. Replace and retire policies

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

**[Open the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md) · [Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides and speaker notes](instructor.pptx)

**Time** 90–120 minutes  
**Preparation** Set difference and Lab 08  
**Live task** Qwen3 embeddings through SIU

**Does the assistant still repeat a withdrawn policy after an update?** Juniper Ridge extends camera loans and retires the evening shuttle notice. A student asking tomorrow should see the new duration and no obsolete boarding instructions.

An upsert adds or replaces a record by ID. A stale hit is a result from a superseded or withdrawn version. A manifest lists the files that belong to each handbook revision.

## Objectives

- Compare active IDs before and after a revision.
- Remove old vectors and insert the replacement.
- Reopen the collection and check for stale results.

## Begin offline

Use the [series setup](../README.md) to install Python 3.12, Chroma 1.5.5 and pypdf 6.8.0 from [requirements.txt](../requirements.txt). Open a terminal in `API/labs/series-04-rag`. These commands run the offline checks and start the browser exercise. The last command stays open until you press Ctrl+C.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 09 --test
.\.venv\Scripts\python.exe run.py 09 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 09 --test
.venv/bin/python run.py 09 --web
```

1. **Predict.** Compare loans.html with loans-v2.html and check the revisions list for BUS in campus/manifest.json. List the IDs that must disappear before you read the result.
2. **Run.** Open the printed URL. Select **Run example**. Read the revision and count of public records. Follow the camera and shuttle results to their IDs. Save the original duration and boarding place in your notebook.
3. **Change.** Select **Try the change**. Switch to revision 2. Inspect the removed IDs in the trace. Separate the old loan ID from the withdrawn service and find the replacement loan record.
4. **Verify.** The update removes LOAN@1 and BUS@1, adds LOAN@2 and leaves three active public records. The duration is now 72 hours. No current source supplies a boarding point. Stale hits stay at zero. Open **Inspect the trace** and check the fields `removed`, `retrieved`, `citation`, `answer`.
5. **Explain.** Why is searching for 48 hours alone a weak test for a withdrawn shuttle policy? Describe the two independent checks you need.

## Your code

Open [`09-updates/starter.py`](starter.py) and find `rule(stored, active)`. Return a sorted list of unique stored IDs missing from the active revision. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[['B', 'A', 'C'], ['C']]`. Each item is a separate argument. Predict the return value on paper, then check it against `['A', 'B']`. [tests.py](tests.py) checks 4 cases before the web examples run.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 09 --student --test
.\.venv\Scripts\python.exe run.py 09 --student --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 09 --student --test
.venv/bin/python run.py 09 --student --change
```

The first command checks your rule with the fixtures. The second prints the experiment trace using your rule. See [the worked code](solved.py) after your attempt.

## Live SIU task

Connect to campus or VPN. Enter your key privately when prompted and use only the synthetic examples. Build and update the local collection with SIU Qwen3 embeddings. Check the reopened IDs and compare both questions. Repeat the same revision offline to check that no deleted passage returns. Check `/v1/embeddings`, `/v1/chat/completions` under `calls`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 09 --live --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 09 --live --change
```

## Challenge

Sketch a third revision that restores the shuttle at a new location. List its new ID and active revisions. State how you would prove that no old location remains retrievable.

**If you get stuck.** If you still see the first policy, confirm the Changed run heading, revision and working folder. Stop any old server before starting a new one. Verify the removed ID set rather than relying on a count.

**Cleanup.** Stop the server, save your work and remove only this lab’s generated `.s04/09` directory when you finish. See the [walkthrough](walkthrough.md) for setup, trace examples and full cleanup steps.

## What to submit

- A prediction, first result and changed result. Include **Active, Removed and Stale hits**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Active, Removed and Stale hits using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen3 embeddings result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Lesson data](lesson.json) · [Starting evidence](../campus/manifest.json) · [Launcher](../run.py) · [Implementation](../engine.py) · [All illustrated labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip)
