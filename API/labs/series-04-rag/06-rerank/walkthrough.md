# Series 4, Lab 06. Trace a reranked passage

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**Time** 75–105 minutes  
**Preparation** List indexing and Lab 05  
**Live task** Qwen3 reranker through SIU

**Can you explain why the first result changed without losing its source?** A tutor needs an answer and a page to verify it. A second model reads the question alongside three candidates and returns a new order. An off-by-one error here could cite the wrong policy.

A reranker scores a question and a passage together. Its index points to the original input list, starting at zero. A displayed rank starts at one.

## Objectives

- Keep the original candidate list in order.
- Map each returned position back to the right source.
- Follow a winning passage to its text and locator.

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
6. Write three candidate IDs down in input order. Put 0, 1 and 2 beside them. If the reranker returns position 2 first, which ID moves to the front? Put your prediction in the first column before pressing a button.

## 3. Run the labeled offline exercise

7. Choose the command for your system. The offline path uses fixed examples and recorded numerical results. It does not contact a provider.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 06 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 06 --web
```

8. Leave the terminal running. Copy the complete `http://127.0.0.1:…` address it prints into the browser. The final number changes each time. In WSL, try the Windows browser with localhost forwarding. If that is unavailable, use the terminal alternative below.
9. Confirm **Offline fixtures** and **Lab 06** in the heading. Select **Run example**. Read the first ranked row for the camera question. Expand Inspect the trace. Use the original position to recover the ID in the input list. Look up that ID in the manifest and open the source.

**Figure 1. Camera request**

![Three candidates are scored for the camera question. LOAN@1 leads and points to the HTML loan policy.](images/base.jpg)

**Expected offline result.** The top passage is LOAN@1. The original HTML main section says 48 hours. Its high score is evidence about relevance, not a guarantee that every claim about a camera is true.

10. Find **Top source**. Under Evidence choose **Inspect the trace**. Use the browser’s Find command to locate one of these fields, `position`, `final_rank`, `id`, `path`, `locator`, `rerank`. The trace is in final order. To reconstruct the original shortlist, sort the three entries by position starting at zero. Then find the ID at the winning position.
11. Open **Check SIU requests**. The list should be `[]`. This tells you the example used no model request. Save one observation before continuing. The next run replaces this display.

## 4. Change one condition and verify it

12. Ask about reserving an editing space. Before running the new case, find the booking record in the manifest and write down its page number.
13. Choose **Try the change** in the same tab. Find **Changed run**. Read the metric again and match at least one line of the evidence table to the trace.

**Figure 2. Editing request**

![The booking query moves ROOM@1 into first place. The cited source is page one of the PDF.](images/change.jpg)

**Expected offline result.** ROOM@1 leads the changed ranking. Open campus/sources/rooms.pdf and check the first page for Alder desk. The winning result has a different source and locator.

14. Find the citation whose position differs most from its final rank after adjusting for numbering. Show its original and final places, even if the two rankings agree.
15. In the terminal press **Ctrl+C**. To reproduce either case without a browser, run the two commands below, one at a time. Check `metrics`, `rows`, `trace` and `passed`. The final line of the trace can extend past the visible window.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 06
.\.venv\Scripts\python.exe run.py 06 --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 06
.venv/bin/python run.py 06 --change
```

**Why this changed.** The response order can move every candidate. Attaching new ranks to the old list by position risks reporting a camera policy under a booking question.

## 5. Implement and test a rule

16. Open [`06-rerank/starter.py`](starter.py) and find `rule(index, ids)`. Map a zero-based reranker index back to the original ID list. Raise ValueError on an out-of-range or negative position. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[0, ['A', 'B']]`. Each item is a separate argument. Predict the return value on paper, then check it against `'A'`. [tests.py](tests.py) checks 4 cases before the web examples run.

17. Run the checks first, then use your rule in the experiment. The last command runs the completed reference in [solved.py](solved.py). The demo without a flag uses its own reference rule and ignores edits to the starter.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 06 --student --test
.\.venv\Scripts\python.exe run.py 06 --student
.\.venv\Scripts\python.exe run.py 06 --solved
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 06 --student --test
.venv/bin/python run.py 06 --student
.venv/bin/python run.py 06 --solved
```

18. Look for **06 PASS offline**. Check the rule’s caller in [campus/search.py](../campus/search.py) and follow the returned value to the result it affects. Add a different case to your notes, call the rule and explain why your expected result is reasonable. If you see a message about an unfinished rule, save the file, check its path and restart the command.

## 6. Compare with the live SIU models

19. Connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Review [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). Use only this fictional handbook. Run `--check` once per setup to list the required models and make three small probe requests. Skip the probe if you just checked the same setup.
20. At the hidden terminal prompt, enter your own SIU key. It is held in process memory as `SIU_AI_KEY`. A new process can ask again. Keep it out of files, screenshots, browser fields, shell history and Git. Run only one live task at a time.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py --check
.\.venv\Scripts\python.exe run.py 06 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py --check
.venv/bin/python run.py 06 --live
```

21. Send the three public candidate texts and a question to the SIU Qwen3 reranker. Record the leading original position and compare its source ID with the fixture. Use relative ordering even when decimal scores vary. Look for **SIU live** and the actual routes under `calls`. This experiment uses `/v1/embeddings`, `/v1/rerank`. The optional `--web` flag opens the same interface with **Live SIU**. Each button sends new requests. A live error never becomes an offline result.
22. Compare the same variant offline and live. Model wording and rankings can vary. Quote one short piece of evidence, label the mode and record the exact model. See the [SIU model guides](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/README.md) for route examples.

## 7. Explain and extend

**Discussion.** If a needed passage never enters the three candidates, what could you change before the reranker runs?

**Challenge.** Make a copy of the ID list on paper. Swap the first and last IDs, then map the original positions again. Show a plausible but wrong citation and a check that would catch it.

## Troubleshooting and cleanup

- **Different result.** If an index of -1 selects the last item, add an explicit lower bound to your rule. Python accepts negative list positions but the reranker contract excludes them.
- **Missing package or file.** Reopen the series root. Check for `run.py`, `campus` and `.venv`. Repeat the install using the Python path from your system’s block.
- **Network or rate limit.** Verify VPN and model access. After HTTP 429 the client waits and retries a limited number of times. Let the first run finish. If it still fails, stop and retry later. A connection failure is separate from an unsupported answer.
- **Finish.** Stop the server with Ctrl+C, close the browser tab and save your notes. Remove only `.s04/06` under this series folder if you want to discard your local runs. Tests store disposable databases under `.s04/checks/06`. Keep `.venv` for the next lab or remove that environment when finished. Leave `campus` and the other labs intact.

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

[Compare with the worked solution](solution.md) · [Series directory](../README.md)
