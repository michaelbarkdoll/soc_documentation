# Series 4, Lab 04. Reopen a local Chroma index

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**Time** 90–120 minutes  
**Preparation** Tuple comparison and Lab 03  
**Live task** Qwen3 embeddings through SIU

**How can a second session know whether yesterday’s saved vectors still fit?** The help desk closes its app overnight. Tomorrow it must recover four records, their locations and the model settings needed to compare them.

A persistent index stores vectors and metadata on disk. Dimensions count the coordinates in each vector. A collection groups records that use the same representation.

## Objectives

- Build a local Chroma collection using supplied vectors.
- Reopen it and check IDs, metadata and count.
- Reject an incompatible model, dimension or revision.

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

5. Start a notes file with three headings, **Prediction**, **Observed** and **Why**. Read the [starting evidence](../campus/search.py) and the [source register](../campus/manifest.json). All examples are fictional.
6. Write a three-part description containing the embedding model, 2,560 coordinates and handbook revision 1. Predict whether a record count alone would detect a change of embedding model. Put your prediction in the first column before pressing a button.

## 3. Run the labeled offline exercise

7. Choose the command for your system. The offline path uses fixed examples and recorded numerical results. It does not contact a provider.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 04 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 04 --web
```

8. Leave the terminal running. Copy the complete `http://127.0.0.1:…` address it prints into the browser. The final number changes each time. In WSL, try the Windows browser with localhost forwarding. If that is unavailable, use the terminal alternative below.
9. Confirm **Offline fixtures** and **Lab 04** in the heading. Select **Run example**. Find .s04/04/offline/chroma after the run. Look at filenames without editing them. Compare the reopened count and dimensions with your prediction. Inspect the trace for source IDs.

**Figure 1. Reopen a compatible collection**

![Four records reopen with 2,560 coordinates each. The matching configuration needs no rebuild.](images/base.jpg)

**Expected offline result.** The reopened collection has four records with 2,560 coordinates each. The example accepts matching settings. Closing the browser does not remove the index.

10. Find **Rebuilt**. Under Evidence choose **Inspect the trace**. Use the browser’s Find command to locate one of these fields, `stored`, `current`, `collection`, `retrieved`. Compare each element of stored and current. This isolated simulation changes the stored width by one. The actual vector stays unchanged. A rebuild happens only after the check fails.
11. Open **Check SIU requests**. The list should be `[]`. This tells you the example used no model request. Save one observation before continuing. The next run replaces this display.

## 4. Change one condition and verify it

12. Simulate a dimension mismatch. Watch Rebuilt as the application checks compatibility. Compare the final count with the first count and look for duplicate IDs.
13. Choose **Try the change** in the same tab. Find **Changed run**. Read the metric again and match at least one line of the evidence table to the trace.

**Figure 2. Reject an incompatible collection**

![The dimension mismatch triggers a rebuild and returns a compatible four-record index.](images/change.jpg)

**Expected offline result.** The mismatch triggers a rebuild. The valid index again holds four records at the expected width. A correct count alone would have hidden the intervening incompatibility.

14. Reopen the local folder. In PowerShell use `Get-ChildItem -Force .s04/04/offline/chroma`. In a Linux or Mac terminal use `ls -a .s04/04/offline/chroma`. Locate the SQLite file. The example rebuilds its own starting state on each run.
15. In the terminal press **Ctrl+C**. To reproduce either case without a browser, run the two commands below, one at a time. Check `metrics`, `rows`, `trace` and `passed`. The final line of the trace can extend past the visible window.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 04
.\.venv\Scripts\python.exe run.py 04 --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 04
.venv/bin/python run.py 04 --change
```

**Why this changed.** The same number of coordinates does not guarantee the same meaning. Two different embedding models can produce equally long vectors in different coordinate systems.

## 5. Implement and test a rule

16. Open [`04-persistence/starter.py`](starter.py) and find `rule(stored, current)`. Compare complete index descriptions. Return True only if model, dimension and revision are identical. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[['a', 3, 1], ['a', 3, 1]]`. Each item is a separate argument. Predict the return value on paper, then check it against `True`. [tests.py](tests.py) checks 4 cases before the web examples run.

17. Run the checks first, then use your rule in the experiment. The last command runs the completed reference in [solved.py](solved.py). The demo without a flag uses its own reference rule and ignores edits to the starter.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 04 --student --test
.\.venv\Scripts\python.exe run.py 04 --student
.\.venv\Scripts\python.exe run.py 04 --solved
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 04 --student --test
.venv/bin/python run.py 04 --student
.venv/bin/python run.py 04 --solved
```

18. Look for **04 PASS offline**. Check the rule’s caller in [campus/search.py](../campus/search.py) and follow the returned value to the result it affects. Add a different case to your notes, call the rule and explain why your expected result is reasonable. If you see a message about an unfinished rule, save the file, check its path and restart the command.

## 6. Compare with the live SIU models

19. Connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Review [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). Use only this fictional handbook. Run `--check` once per setup to list the required models and make three small probe requests. Skip the probe if you just checked the same setup.
20. At the hidden terminal prompt, enter your own SIU key. It is held in process memory as `SIU_AI_KEY`. A new process can ask again. Keep it out of files, screenshots, browser fields, shell history and Git. Run only one live task at a time.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py --check
.\.venv\Scripts\python.exe run.py 04 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py --check
.venv/bin/python run.py 04 --live
```

21. Generate fresh SIU Qwen3 vectors, write them to the live folder, reopen the collection and inspect one source locator. Confirm that the input width agrees with the reopened dimensions. Look for **SIU live** and the actual routes under `calls`. This experiment uses `/v1/embeddings`. The optional `--web` flag opens the same interface with **Live SIU**. Each button sends new requests. A live error never becomes an offline result.
22. Compare the same variant offline and live. Model wording and rankings can vary. Quote one short piece of evidence, label the mode and record the exact model. See the [SIU model guides](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/README.md) for route examples.

## 7. Explain and extend

**Discussion.** Which stored field prevents a model change from silently reusing old vectors even if the width is identical?

**Challenge.** Change only the revision in a new test case. Show that your rule rejects the old settings. Outline how you would keep the last good index available until its replacement has been verified.

## Troubleshooting and cleanup

- **Different result.** If Chroma cannot open the directory, stop other copies of this lab and check write access. Use the bundled index cleanup steps after closing the process. Avoid editing database files.
- **Missing package or file.** Reopen the series root. Check for `run.py`, `campus` and `.venv`. Repeat the install using the Python path from your system’s block.
- **Network or rate limit.** Verify VPN and model access. After HTTP 429 the client waits and retries a limited number of times. Let the first run finish. If it still fails, stop and retry later. A connection failure is separate from an unsupported answer.
- **Finish.** Stop the server with Ctrl+C, close the browser tab and save your notes. Remove only `.s04/04` under this series folder if you want to discard your local runs. Tests store disposable databases under `.s04/checks/04`. Keep `.venv` for the next lab or remove that environment when finished. Leave `campus` and the other labs intact.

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

[Compare with the worked solution](solution.md) · [Series directory](../README.md)
