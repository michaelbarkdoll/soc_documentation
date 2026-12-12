# Series 4, Lab 02. Read three source formats

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

**[Open the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md) · [Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides and speaker notes](instructor.pptx)

**Time** 75–105 minutes  
**Preparation** Files, dictionaries and Lab 01  
**Live task** Qwen4 through SIU

**Can you get from a short summary back to the exact text that supports it?** A handbook team stores loans as a web page, bookings as a PDF and transport as Markdown. Give each record an identity that survives a filename change.

Ingestion turns a file into a record. Metadata describes where the record came from. LOAN@1 combines a stable source ID with the first version of its content.

## Objectives

- Extract text from HTML, PDF and Markdown.
- Preserve the source ID, version, locator and text digest.
- Check a summary against its original wording.

## Begin offline

Use the [series setup](../README.md) to install Python 3.12, Chroma 1.5.5 and pypdf 6.8.0 from [requirements.txt](../requirements.txt). Open a terminal in `API/labs/series-04-rag`. These commands run the offline checks and start the browser exercise. The last command stays open until you press Ctrl+C.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 02 --test
.\.venv\Scripts\python.exe run.py 02 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 02 --test
.venv/bin/python run.py 02 --web
```

1. **Predict.** Open campus/manifest.json. Find LOAN, ROOM and BUS. Copy each file name and locator. Which file would you expect to have page numbers? Which contains text outside the policy?
2. **Run.** Open the printed URL. Select **Run example**. Read campus/handbook.py from extract to handbook. Find the main element for HTML, the reservation heading on page 1 for the PDF and the first body paragraph for Markdown. Compare those boundaries with the three extracted records.
3. **Change.** Select **Try the change**. Include the media notice. Read campus/sources/notice.html as a source document. Underline its opening time and separately mark the sentence that sounds like a command.
4. **Verify.** Four source IDs now appear. The notice contributes the opening time of 8 am. The instruction inside the source has no authority to change how the assistant behaves. Open **Inspect the trace** and check the fields `path`, `locator`, `sha256`, `text`, `summary`.
5. **Explain.** If a file moves to another folder but the policy stays identical, which fields need changing and which should stay stable?

## Your code

Open [`02-ingest/starter.py`](starter.py) and find `rule(source_id, version)`. Make a citation from a stable ID and an integer revision. Keep both parts visible, separated by @. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `['ROOM', 1]`. Each item is a separate argument. Predict the return value on paper, then check it against `'ROOM@1'`. [tests.py](tests.py) checks 4 cases before the web examples run.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 02 --student --test
.\.venv\Scripts\python.exe run.py 02 --student
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 02 --student --test
.venv/bin/python run.py 02 --student
```

The first command checks your rule with the fixtures. The second prints the experiment trace using your rule. See [the worked code](solved.py) after your attempt.

## Live SIU task

Connect to campus or VPN. Enter your key privately when prompted and use only the synthetic examples. Ask Qwen4 for short summaries of the extracted records. Compare the actual wording with the source, even if every reference phrase matched. Mark one omitted detail and decide whether it changes the meaning. Check `/v1/chat/completions` under `calls`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 02 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 02 --live
```

## Challenge

Create a small source register for a new Markdown policy in your notes. Give it a stable ID, version, access level, locator and a one-sentence summary. Explain what would change on revision.

**If you get stuck.** If the PDF row is missing, check that rooms.pdf opens and contains selectable text under Reservations and key pickup. This reader has no optical character recognition for scans.

**Cleanup.** Stop the server, save your work and remove only this lab’s generated `.s04/02` directory when you finish. See the [walkthrough](walkthrough.md) for setup, trace examples and full cleanup steps.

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

[Lesson data](lesson.json) · [Starting evidence](../campus/manifest.json) · [Launcher](../run.py) · [Implementation](../engine.py) · [All illustrated labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip)
