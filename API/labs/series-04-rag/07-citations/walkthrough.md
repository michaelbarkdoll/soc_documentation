# Series 4, Lab 07. Answer with evidence or decline

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**Time** 90–120 minutes  
**Preparation** Substring tests and Lab 06  
**Live task** Qwen4 through SIU

**Which part of a retrieved passage actually proves the answer?** A parking question and a loan question both sound like campus business. The handbook documents only one. Your assistant must distinguish a related search result from proof.

A citation connects a claim to a source. Citation support checks whether that source actually backs the claim. Abstention means deliberately withholding an answer when the evidence is insufficient.

## Objectives

- Verify a quotation against an allowed source.
- Distinguish a relevant topic from a supported fact.
- Explain a refusal without inventing a replacement answer.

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

5. Start a notes file with three headings, **Prediction**, **Observed** and **Why**. Read the [starting evidence](../campus/sources/loans.html) and the [source register](../campus/manifest.json). All examples are fictional.
6. Read the camera policy. Copy a short phrase that establishes both the number and the unit. Next write a plausible sentence that would mean something different. Put your prediction in the first column before pressing a button.

## 3. Run the labeled offline exercise

7. Choose the command for your system. The offline path uses fixed examples and recorded numerical results. It does not contact a provider.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 07 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 07 --web
```

8. Leave the terminal running. Copy the complete `http://127.0.0.1:…` address it prints into the browser. The final number changes each time. In WSL, try the Windows browser with localhost forwarding. If that is unavailable, use the terminal alternative below.
9. Confirm **Offline fixtures** and **Lab 07** in the heading. Select **Run example**. Run the loan question. Locate the returned ID, open its passage and find the exact words that support the duration. Expand Inspect the trace and compare the evidence with the answer.

**Figure 1. A supported duration**

![The camera question has one answer, one supported citation and zero refusals.](images/base.jpg)

**Expected offline result.** The offline assistant gives the camera duration and cites LOAN@1. One answer has support and no question is declined. You can locate 48 hours in the current policy.

10. Find **Answered, Declined and Supported citations**. Under Evidence choose **Inspect the trace**. Use the browser’s Find command to locate one of these fields, `prompt`, `decision`, `citation`, `answer`. Read the decision even when the output declines to answer. A model may return no selection, or the program can reject an invented or off-topic quotation. A network error is a separate outcome.
11. Open **Check SIU requests**. The list should be `[]`. This tells you the example used no model request. Save one observation before continuing. The next run replaces this display.

## 4. Change one condition and verify it

12. Ask about weekend parking fees. Decide whether any source states a price. A ranking can list passages even when no passage contains the answer.
13. Choose **Try the change** in the same tab. Find **Changed run**. Read the metric again and match at least one line of the evidence table to the trace.

**Figure 2. A missing parking fee**

![The handbook gives no weekend parking price. The changed run declines the question without citing a source.](images/change.jpg)

**Expected offline result.** The changed run declines the question. No answer and no supported citation are recorded. A made-up fee with an unrelated citation would be worse.

14. Copy an exact source sentence and label the claim it supports. For the parking question write one sentence explaining what additional source would make it answerable.
15. In the terminal press **Ctrl+C**. To reproduce either case without a browser, run the two commands below, one at a time. Check `metrics`, `rows`, `trace` and `passed`. The final line of the trace can extend past the visible window.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 07
.\.venv\Scripts\python.exe run.py 07 --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 07
.venv/bin/python run.py 07 --change
```

**Why this changed.** A verbatim phrase check catches invented wording. It cannot tell whether a real phrase answers the right question. Compare the whole claim with the cited sentence.

## 5. Implement and test a rule

16. Open [`07-citations/starter.py`](starter.py) and find `rule(quote, passage)`. Trim the quotation. Return True only if it is nonempty and appears verbatim in the passage. Preserve case. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[' 48 hours ', 'Return in 48 hours.']`. Each item is a separate argument. Predict the return value on paper, then check it against `True`. [tests.py](tests.py) checks 4 cases before the web examples run.

17. Run the checks first, then use your rule in the experiment. The last command runs the completed reference in [solved.py](solved.py). The demo without a flag uses its own reference rule and ignores edits to the starter.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 07 --student --test
.\.venv\Scripts\python.exe run.py 07 --student
.\.venv\Scripts\python.exe run.py 07 --solved
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 07 --student --test
.venv/bin/python run.py 07 --student
.venv/bin/python run.py 07 --solved
```

18. Look for **07 PASS offline**. Check the rule’s caller in [campus/answers.py](../campus/answers.py) and follow the returned value to the result it affects. Add a different case to your notes, call the rule and explain why your expected result is reasonable. If you see a message about an unfinished rule, save the file, check its path and restart the command.

## 6. Compare with the live SIU models

19. Connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Review [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). Use only this fictional handbook. Run `--check` once per setup to list the required models and make three small probe requests. Skip the probe if you just checked the same setup.
20. At the hidden terminal prompt, enter your own SIU key. It is held in process memory as `SIU_AI_KEY`. A new process can ask again. Keep it out of files, screenshots, browser fields, shell history and Git. Run only one live task at a time.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py --check
.\.venv\Scripts\python.exe run.py 07 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py --check
.venv/bin/python run.py 07 --live
```

21. Use Qwen4 to select evidence from the supplied records. Inspect the live decision and source. Try the unsupported question only after predicting whether any available passage can support a fee. Look for **SIU live** and the actual routes under `calls`. This experiment uses `/v1/embeddings`, `/v1/chat/completions`. The optional `--web` flag opens the same interface with **Live SIU**. Each button sends new requests. A live error never becomes an offline result.
For an optional second live comparison, add `--change` to the Lab 07 live command to ask about parking.

22. Compare the same variant offline and live. Model wording and rankings can vary. Quote one short piece of evidence, label the mode and record the exact model. See the [SIU model guides](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/README.md) for route examples.

## 7. Explain and extend

**Discussion.** Which is harder to notice, a missing citation or a genuine quotation attached to the wrong claim? Give an example.

**Challenge.** Write one unanswerable camera question and one supported one. Draft the shortest honest response to each. Explain why quoting a real but irrelevant sentence would pass one check and fail another.

## Troubleshooting and cleanup

- **Different result.** If a quotation that looks right is rejected, compare capitalization, punctuation and internal spaces. Trim the ends only. Never loosen the rule simply to make a generated answer pass.
- **Missing package or file.** Reopen the series root. Check for `run.py`, `campus` and `.venv`. Repeat the install using the Python path from your system’s block.
- **Network or rate limit.** Verify VPN and model access. After HTTP 429 the client waits and retries a limited number of times. Let the first run finish. If it still fails, stop and retry later. A connection failure is separate from an unsupported answer.
- **Finish.** Stop the server with Ctrl+C, close the browser tab and save your notes. Remove only `.s04/07` under this series folder if you want to discard your local runs. Tests store disposable databases under `.s04/checks/07`. Keep `.venv` for the next lab or remove that environment when finished. Leave `campus` and the other labs intact.

## What to submit

- A prediction, first result and changed result. Include **Answered, Declined and Supported citations**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Answered, Declined and Supported citations using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen4 result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Compare with the worked solution](solution.md) · [Series directory](../README.md)
