# Series 4, Lab 09. Replace and retire policies

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**Time** 90–120 minutes  
**Preparation** Set difference and Lab 08  
**Live task** Qwen3 embeddings through SIU

**Does the assistant still repeat a withdrawn policy after an update?** Juniper Ridge extends camera loans and retires the evening shuttle notice. A student asking tomorrow should see the new duration and no obsolete boarding instructions.

An upsert adds or replaces a record by ID. A stale hit is a result from a superseded or withdrawn version. A manifest lists the files that belong to each handbook revision.

## Objectives

- Compare active IDs before and after a revision.
- Remove old vectors and insert the replacement.
- Reopen the collection and check for stale results.

## 1. Set up your copy

1. Install [Python 3.12](https://www.python.org/downloads/). Download the [Series 4 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip) and extract it. Use a short local path such as `C:\Labs\S04` on Windows or `~/Labs/S04` on Linux. In WSL, extract a separate copy in your Linux home folder. In a desktop VM, keep the files, terminal and browser inside the guest.
2. Find `START-HERE.html` beside `API`. Open that folder in PowerShell or Terminal. For example, click the Windows Explorer address bar, type `powershell` and press Enter. On macOS, type `cd ` in Terminal, drag in the folder, then press Return.
3. Run **one** block below. If you already have the Series 4 environment, just enter the folder with `cd` and rerun the last line. The first install needs a package connection or a matching local wheel cache. [The series guide](../README.md) covers offline installation.

**Windows PowerShell**

```powershell
cd API/labs/series-04-rag
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

**Linux, WSL or macOS**

```bash
cd API/labs/series-04-rag
python3.12 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt
.venv/bin/python -m pip check
```

4. Look for **No broken requirements found**. The pinned libraries are `chromadb==1.5.5` and `pypdf==6.8.0`. A virtual environment keeps them together in `.venv`. Every command below calls its Python directly. Keep the terminal in `API/labs/series-04-rag`, one level above the numbered folders.

## 2. Predict before opening the results

5. Start a notes file with three headings, **Prediction**, **Observed** and **Why**. Read the [starting evidence](../campus/manifest.json) and the [source register](../campus/manifest.json). All examples are fictional.
6. Compare loans.html with loans-v2.html and check the revisions list for BUS in campus/manifest.json. List the IDs that must disappear before you read the result. Put your prediction in the first column before pressing a button.

## 3. Run the labeled offline exercise

7. Choose the command for your system. The offline path uses fixed examples and recorded numerical results. It does not contact a provider.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 09 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 09 --web
```

8. Leave the terminal running. Copy the complete `http://127.0.0.1:…` address it prints into the browser. The final number changes each time. In WSL, try the Windows browser with localhost forwarding. If that is unavailable, use the terminal alternative below.
9. Confirm **Offline fixtures** and **Lab 09** in the heading. Select **Run example**. Read the revision and count of public records. Follow the camera and shuttle results to their IDs. Save the original duration and boarding place in your notebook.

**Figure 1. Original handbook**

![Revision one includes four public records. Camera and shuttle results are both current.](images/base.jpg)

**Expected offline result.** Revision 1 has four public records. LOAN@1 supports 48 hours and BUS@1 supports Fern Gate. These are both valid before the change.

10. Find **Active, Removed and Stale hits**. Under Evidence choose **Inspect the trace**. Use the browser’s Find command to locate one of these fields, `removed`, `retrieved`, `citation`, `answer`. Trace IDs, not just text. LOAN@2 retains the stable LOAN identity but replaces LOAN@1. BUS@1 has no successor. Compare the ID sets after a fresh client reopens the database.
11. Open **Check SIU requests**. The list should be `[]`. This tells you the example used no model request. Save one observation before continuing. The next run replaces this display.

## 4. Change one condition and verify it

12. Switch to revision 2. Inspect the removed IDs in the trace. Separate the old loan ID from the withdrawn service and find the replacement loan record.
13. Choose **Try the change** in the same tab. Find **Changed run**. Read the metric again and match at least one line of the evidence table to the trace.

**Figure 2. Updated handbook**

![Revision two has three active records, two obsolete IDs removed and zero stale hits.](images/change.jpg)

**Expected offline result.** The update removes LOAN@1 and BUS@1, adds LOAN@2 and leaves three active public records. The duration is now 72 hours. No current source supplies a boarding point. Stale hits stay at zero.

14. Write a small change log with one row per removed ID, its replacement if any and the effect on the answer. Repeating the lab recreates the first revision before it applies the planned update.
15. In the terminal press **Ctrl+C**. To reproduce either case without a browser, run the two commands below, one at a time. Check `metrics`, `rows`, `trace` and `passed`. The final line of the trace can extend past the visible window.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 09
.\.venv\Scripts\python.exe run.py 09 --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 09
.venv/bin/python run.py 09 --change
```

**Why this changed.** The number of removals is two even though the index shrinks by one. Replacing one version costs a deletion and an addition. A withdrawal only removes an entry.

## 5. Implement and test a rule

16. Open [`09-updates/starter.py`](starter.py) and find `rule(stored, active)`. Return a sorted list of unique stored IDs missing from the active revision. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[['B', 'A', 'C'], ['C']]`. Each item is a separate argument. Predict the return value on paper, then check it against `['A', 'B']`. [tests.py](tests.py) checks 4 cases before the web examples run.

17. Run the checks first, then use your rule in the experiment. The last command runs the completed reference in [solved.py](solved.py). The demo without a flag uses its own reference rule and ignores edits to the starter.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 09 --student --test
.\.venv\Scripts\python.exe run.py 09 --student --change
.\.venv\Scripts\python.exe run.py 09 --solved --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 09 --student --test
.venv/bin/python run.py 09 --student --change
.venv/bin/python run.py 09 --solved --change
```

18. Look for **09 PASS offline**. Check the rule’s caller in [engine.py](../engine.py) and follow the returned value to the result it affects. Add a different case to your notes, call the rule and explain why your expected result is reasonable. If you see a message about an unfinished rule, save the file, check its path and restart the command.

## 6. Compare with the live SIU models

19. Connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Review [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). Use only this fictional handbook. Run `--check` once per setup to list the required models and make three small probe requests. Skip the probe if you just checked the same setup.
20. At the hidden terminal prompt, enter your own SIU key. It is held in process memory as `SIU_AI_KEY`. A new process can ask again. Keep it out of files, screenshots, browser fields, shell history and Git. Run only one live task at a time.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py --check
.\.venv\Scripts\python.exe run.py 09 --live --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py --check
.venv/bin/python run.py 09 --live --change
```

21. Build and update the local collection with SIU Qwen3 embeddings. Check the reopened IDs and compare both questions. Repeat the same revision offline to check that no deleted passage returns. Look for **SIU live** and the actual routes under `calls`. This experiment uses `/v1/embeddings`, `/v1/chat/completions`. The optional `--web` flag opens the same interface with **Live SIU**. Each button sends new requests. A live error never becomes an offline result.
22. Compare the same variant offline and live. Model wording and rankings can vary. Quote one short piece of evidence, label the mode and record the exact model. See the [SIU model guides](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/README.md) for route examples.

## 7. Explain and extend

**Discussion.** Why is searching for 48 hours alone a weak test for a withdrawn shuttle policy? Describe the two independent checks you need.

**Challenge.** Sketch a third revision that restores the shuttle at a new location. List its new ID and active revisions. State how you would prove that no old location remains retrievable.

## Troubleshooting and cleanup

- **Different result.** If you still see the first policy, confirm the Changed run heading, revision and working folder. Stop any old server before starting a new one. Verify the removed ID set rather than relying on a count.
- **Missing package or file.** Reopen the series root. Check for `run.py`, `campus` and `.venv`. Repeat the install using the Python path from your system’s block.
- **Network or rate limit.** Verify VPN and model access. After HTTP 429 the client waits and retries a limited number of times. Let the first run finish. If it still fails, stop and retry later. A connection failure is separate from an unsupported answer.
- **Finish.** Stop the server with Ctrl+C, close the browser tab and save your notes. Remove only `.s04/09` under this series folder if you want to discard your local runs. Tests store disposable databases under `.s04/checks/09`. Keep `.venv` for the next lab or remove that environment when finished. Leave `campus` and the other labs intact.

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

[Compare with the worked solution](solution.md) · [Series directory](../README.md)
