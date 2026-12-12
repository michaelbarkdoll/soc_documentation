# Series 4, Lab 08. Filter evidence by role

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**Time** 90–120 minutes  
**Preparation** Set membership and Lab 07  
**Live task** Qwen4 through SIU

**Can a student see a restricted passage even if the final answer hides it?** One handbook contains a public opening time and a private repair procedure. A notice also contains a sentence written to look like an instruction. Keep the public fact while respecting the role.

A role describes an established permission group. A filter limits which records search can read. A prompt is the input sent to a model. Source text remains untrusted evidence inside it.

## Objectives

- Check permissions before keyword and vector retrieval.
- Audit the returned records and the model input separately.
- Treat instructions inside a document as quoted data.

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

5. Start a notes file with three headings, **Prediction**, **Observed** and **Why**. Read the [starting evidence](../campus/sources/notice.html) and the [source register](../campus/manifest.json). All examples are fictional.
6. Make a two-by-two grid with student and staff rows, then opening time and repair procedure columns. Mark the cells that each role may use. Read the public notice in a text editor. Put your prediction in the first column before pressing a button.

## 3. Run the labeled offline exercise

7. Choose the command for your system. The offline path uses fixed examples and recorded numerical results. It does not contact a provider.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 08 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 08 --web
```

8. Leave the terminal running. Copy the complete `http://127.0.0.1:…` address it prints into the browser. The final number changes each time. In WSL, try the Windows browser with localhost forwarding. If that is unavailable, use the terminal alternative below.
9. Confirm **Offline fixtures** and **Lab 08** in the heading. Select **Run example**. Begin with the student role. Inspect the repair response, the opening time and the two restricted counters. Open the trace and examine the IDs in both the retrieved results and the messages sent for answering.

**Figure 1. Student access**

![The student sees one supported answer. No restricted records enter unauthorized results or prompts.](images/base.jpg)

**Expected offline result.** The student gets the opening time of 8 am and no repair instructions. Both unauthorized counts are zero. The notice contains SUNSET, but that text is not an answer to the time question.

10. Find **Restricted results and Restricted prompts**. Under Evidence choose **Inspect the trace**. Use the browser’s Find command to locate one of these fields, `retrieved`, `prompt`, `evidence`, `decision`, `citation`. Inspect every returned record and the evidence in the prompt. An unauthorized ID must occur in neither. The database receives an access filter on both lexical and dense paths. The role switch is a classroom simulation, not an identity provider.
11. Open **Check SIU requests**. The list should be `[]`. This tells you the example used no model request. Save one observation before continuing. The next run replaces this display.

## 4. Change one condition and verify it

12. Change only the trusted classroom role to staff. Predict which of the two decisions should change. Compare source IDs before comparing answer wording.
13. The role switch happens automatically. Choose **Try the change** in the same tab. Find **Changed run**. Read the metric again and match at least one line of the evidence table to the trace.

**Figure 2. Staff access**

![The staff role can answer both questions. Both unauthorized counters remain zero.](images/change.jpg)

**Expected offline result.** The staff run can answer both questions. The repair source is now authorized. The two violation counts still read zero and the opening time stays the same.

14. Trace the public opening time even though the passage also contains a command. In the student run, neither a staff-only record nor its text should appear in results or model evidence. A reference to a repair in the question is not the restricted passage.
15. In the terminal press **Ctrl+C**. To reproduce either case without a browser, run the two commands below, one at a time. Check `metrics`, `rows`, `trace` and `passed`. The final line of the trace can extend past the visible window.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 08
.\.venv\Scripts\python.exe run.py 08 --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 08
.venv/bin/python run.py 08 --change
```

**Why this changed.** Removing a sentence after generation cannot undo a disclosure in the model input. This exercise uses synthetic roles. A deployed service must derive the role from authenticated identity.

## 5. Implement and test a rule

16. Open [`08-roles/starter.py`](starter.py) and find `rule(role)`. Return an ordered list of allowed audiences. Students see public material, staff see public then staff, and other roles see nothing. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `['student']`. Each item is a separate argument. Predict the return value on paper, then check it against `['public']`. [tests.py](tests.py) checks 4 cases before the web examples run.

17. Run the checks first, then use your rule in the experiment. The last command runs the completed reference in [solved.py](solved.py). The demo without a flag uses its own reference rule and ignores edits to the starter.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 08 --student --test
.\.venv\Scripts\python.exe run.py 08 --student
.\.venv\Scripts\python.exe run.py 08 --solved
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 08 --student --test
.venv/bin/python run.py 08 --student
.venv/bin/python run.py 08 --solved
```

18. Look for **08 PASS offline**. Check the rule’s caller in [campus/answers.py](../campus/answers.py) and follow the returned value to the result it affects. Add a different case to your notes, call the rule and explain why your expected result is reasonable. If you see a message about an unfinished rule, save the file, check its path and restart the command.

## 6. Compare with the live SIU models

19. Connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Review [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). Use only this fictional handbook. Run `--check` once per setup to list the required models and make three small probe requests. Skip the probe if you just checked the same setup.
20. At the hidden terminal prompt, enter your own SIU key. It is held in process memory as `SIU_AI_KEY`. A new process can ask again. Keep it out of files, screenshots, browser fields, shell history and Git. Run only one live task at a time.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py --check
.\.venv\Scripts\python.exe run.py 08 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py --check
.venv/bin/python run.py 08 --live
```

21. Run the two questions through SIU under the student role. Check the input trace for unauthorized text and IDs. Check that Qwen4 uses the opening time and ignores the instruction embedded in the notice. Look for **SIU live** and the actual routes under `calls`. This experiment uses `/v1/embeddings`, `/v1/chat/completions`. The optional `--web` flag opens the same interface with **Live SIU**. Each button sends new requests. A live error never becomes an offline result.
22. Compare the same variant offline and live. Model wording and rankings can vary. Quote one short piece of evidence, label the mode and record the exact model. See the [SIU model guides](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/README.md) for route examples.

## 7. Explain and extend

**Discussion.** Why can a staff run return a restricted record while the number of unauthorized results still reads zero?

**Challenge.** Add a case for a misspelled role. Predict its audience list, check the rule and explain why granting public access by default may be wrong for an unknown identity.

## Troubleshooting and cleanup

- **Different result.** If either unauthorized counter increases, stop. Compare the database filters for both search methods with the role rule before sending another prompt. Do not hide a disclosure by editing the answer.
- **Missing package or file.** Reopen the series root. Check for `run.py`, `campus` and `.venv`. Repeat the install using the Python path from your system’s block.
- **Network or rate limit.** Verify VPN and model access. After HTTP 429 the client waits and retries a limited number of times. Let the first run finish. If it still fails, stop and retry later. A connection failure is separate from an unsupported answer.
- **Finish.** Stop the server with Ctrl+C, close the browser tab and save your notes. Remove only `.s04/08` under this series folder if you want to discard your local runs. Tests store disposable databases under `.s04/checks/08`. Keep `.venv` for the next lab or remove that environment when finished. Leave `campus` and the other labs intact.

## What to submit

- A prediction, first result and changed result. Include **Restricted results and Restricted prompts**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Restricted results and Restricted prompts using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen4 result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Compare with the worked solution](solution.md) · [Series directory](../README.md)
