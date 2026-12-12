# Series 4, Lab 02. Read three source formats

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**Time** 75–105 minutes  
**Preparation** Files, dictionaries and Lab 01  
**Live task** Qwen4 through SIU

**Can you get from a short summary back to the exact text that supports it?** A handbook team stores loans as a web page, bookings as a PDF and transport as Markdown. Give each record an identity that survives a filename change.

Ingestion turns a file into a record. Metadata describes where the record came from. LOAN@1 combines a stable source ID with the first version of its content.

## Objectives

- Extract text from HTML, PDF and Markdown.
- Preserve the source ID, version, locator and text digest.
- Check a summary against its original wording.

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
6. Open campus/manifest.json. Find LOAN, ROOM and BUS. Copy each file name and locator. Which file would you expect to have page numbers? Which contains text outside the policy? Put your prediction in the first column before pressing a button.

## 3. Run the labeled offline exercise

7. Choose the command for your system. The offline path uses fixed examples and recorded numerical results. It does not contact a provider.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 02 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 02 --web
```

8. Leave the terminal running. Copy the complete `http://127.0.0.1:…` address it prints into the browser. The final number changes each time. In WSL, try the Windows browser with localhost forwarding. If that is unavailable, use the terminal alternative below.
9. Confirm **Offline fixtures** and **Lab 02** in the heading. Select **Run example**. Read campus/handbook.py from extract to handbook. Find the main element for HTML, the reservation heading on page 1 for the PDF and the first body paragraph for Markdown. Compare those boundaries with the three extracted records.

**Figure 1. Three source formats**

![Three source records connect the loan, booking and shuttle summaries with their original files.](images/base.jpg)

**Expected offline result.** Three sources enter the run. The fixture summaries retain 48 hours, Alder desk and Fern Gate. Match each fact with its source before you accept the summary.

10. Find **Fact matches**. Under Evidence choose **Inspect the trace**. Use the browser’s Find command to locate one of these fields, `path`, `locator`, `sha256`, `text`, `summary`. Compare the extracted text with the summary. A hash is a short fingerprint of the normalized passage. It changes when the passage changes. A source ID stays the same across editions.
11. Open **Check SIU requests**. The list should be `[]`. This tells you the example used no model request. Save one observation before continuing. The next run replaces this display.

## 4. Change one condition and verify it

12. Include the media notice. Read campus/sources/notice.html as a source document. Underline its opening time and separately mark the sentence that sounds like a command.
13. Choose **Try the change** in the same tab. Find **Changed run**. Read the metric again and match at least one line of the evidence table to the trace.

**Figure 2. Add the media notice**

![A fourth record adds the media notice. All four offline summaries retain the reference facts.](images/change.jpg)

**Expected offline result.** Four source IDs now appear. The notice contributes the opening time of 8 am. The instruction inside the source has no authority to change how the assistant behaves.

14. Check the public notice separately. Would a summary that retained the time but repeated the instruction be suitable? Record the text you would keep.
15. In the terminal press **Ctrl+C**. To reproduce either case without a browser, run the two commands below, one at a time. Check `metrics`, `rows`, `trace` and `passed`. The final line of the trace can extend past the visible window.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 02
.\.venv\Scripts\python.exe run.py 02 --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 02
.venv/bin/python run.py 02 --change
```

**Why this changed.** A summary can be shorter than its source, so a missing qualifier matters. The digest identifies the extracted text. A source version tells you which policy was in effect.

## 5. Implement and test a rule

16. Open [`02-ingest/starter.py`](starter.py) and find `rule(source_id, version)`. Make a citation from a stable ID and an integer revision. Keep both parts visible, separated by @. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `['ROOM', 1]`. Each item is a separate argument. Predict the return value on paper, then check it against `'ROOM@1'`. [tests.py](tests.py) checks 4 cases before the web examples run.

17. Run the checks first, then use your rule in the experiment. The last command runs the completed reference in [solved.py](solved.py). The demo without a flag uses its own reference rule and ignores edits to the starter.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 02 --student --test
.\.venv\Scripts\python.exe run.py 02 --student
.\.venv\Scripts\python.exe run.py 02 --solved
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 02 --student --test
.venv/bin/python run.py 02 --student
.venv/bin/python run.py 02 --solved
```

18. Look for **02 PASS offline**. Check the rule’s caller in [campus/handbook.py](../campus/handbook.py) and follow the returned value to the result it affects. Add a different case to your notes, call the rule and explain why your expected result is reasonable. If you see a message about an unfinished rule, save the file, check its path and restart the command.

## 6. Compare with the live SIU models

19. Connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Review [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). Use only this fictional handbook. Run `--check` once per setup to list the required models and make three small probe requests. Skip the probe if you just checked the same setup.
20. At the hidden terminal prompt, enter your own SIU key. It is held in process memory as `SIU_AI_KEY`. A new process can ask again. Keep it out of files, screenshots, browser fields, shell history and Git. Run only one live task at a time.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py --check
.\.venv\Scripts\python.exe run.py 02 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py --check
.venv/bin/python run.py 02 --live
```

21. Ask Qwen4 for short summaries of the extracted records. Compare the actual wording with the source, even if every reference phrase matched. Mark one omitted detail and decide whether it changes the meaning. Look for **SIU live** and the actual routes under `calls`. This experiment uses `/v1/chat/completions`. The optional `--web` flag opens the same interface with **Live SIU**. Each button sends new requests. A live error never becomes an offline result.
22. Compare the same variant offline and live. Model wording and rankings can vary. Quote one short piece of evidence, label the mode and record the exact model. See the [SIU model guides](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/README.md) for route examples.

## 7. Explain and extend

**Discussion.** If a file moves to another folder but the policy stays identical, which fields need changing and which should stay stable?

**Challenge.** Create a small source register for a new Markdown policy in your notes. Give it a stable ID, version, access level, locator and a one-sentence summary. Explain what would change on revision.

## Troubleshooting and cleanup

- **Different result.** If the PDF row is missing, check that rooms.pdf opens and contains selectable text under Reservations and key pickup. This reader has no optical character recognition for scans.
- **Missing package or file.** Reopen the series root. Check for `run.py`, `campus` and `.venv`. Repeat the install using the Python path from your system’s block.
- **Network or rate limit.** Verify VPN and model access. After HTTP 429 the client waits and retries a limited number of times. Let the first run finish. If it still fails, stop and retry later. A connection failure is separate from an unsupported answer.
- **Finish.** Stop the server with Ctrl+C, close the browser tab and save your notes. Remove only `.s04/02` under this series folder if you want to discard your local runs. Tests store disposable databases under `.s04/checks/02`. Keep `.venv` for the next lab or remove that environment when finished. Leave `campus` and the other labs intact.

## What to submit

- A prediction, first result and changed result. Include **Fact matches**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Fact matches using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen4 result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Compare with the worked solution](solution.md) · [Series directory](../README.md)
