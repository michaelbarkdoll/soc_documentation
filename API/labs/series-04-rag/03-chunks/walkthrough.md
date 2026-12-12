# Series 4, Lab 03. Choose passage boundaries

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**Time** 75–105 minutes  
**Preparation** List slices and Lab 02  
**Live task** Qwen3 embeddings through SIU

**What if the number 48 ends one passage and the word hours starts the next?** A student asks how long a camera loan lasts. The search engine can return a passage containing the right number while leaving its unit behind.

A chunk is a slice of text. Overlap repeats words across neighboring slices. An embedding is a list of numbers used to compare meaning. The stride is the distance between starts.

## Objectives

- Calculate the next window start by hand.
- Compare 8-word and 16-word chunks on one question.
- Measure how often a complete fact survives each split.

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
6. Count the words in the first sentence of loans.html. Mark words 8 and 9. Write which of two consecutive 8-word windows would contain both the quantity and unit without overlap. Put your prediction in the first column before pressing a button.

## 3. Run the labeled offline exercise

7. Choose the command for your system. The offline path uses fixed examples and recorded numerical results. It does not contact a provider.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 03 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 03 --web
```

8. Leave the terminal running. Copy the complete `http://127.0.0.1:…` address it prints into the browser. The final number changes each time. In WSL, try the Windows browser with localhost forwarding. If that is unavailable, use the terminal alternative below.
9. Confirm **Offline fixtures** and **Lab 03** in the heading. Select **Run example**. Look at the windows for each size. Find the source offsets for 48 and hours. Compare the highest similarity with the text that would be sent to the answer writer.

**Figure 1. No overlap**

![Five windows use zero overlap. One preserves the complete camera loan duration.](images/base.jpg)

**Expected offline result.** With zero overlap, three small chunks and two large chunks cover the 24 words. Only one of the five contains the complete phrase. The short split separates 48 from hours.

10. Find **Complete chunks**. Under Evidence choose **Inspect the trace**. Use the browser’s Find command to locate one of these fields, `start`, `end`, `size`, `text`, `cosine`. A cosine score compares vector directions. Larger values indicate closer directions in this example. A high score alone does not prove the answer is complete.
11. Open **Check SIU requests**. The list should be `[]`. This tells you the example used no model request. Save one observation before continuing. The next run replaces this display.

## 4. Change one condition and verify it

12. Repeat four words at each boundary. Calculate the new starts for size 8. Compare words 5 through 12 with the first eight words. Leave the question and source unchanged.
13. Choose **Try the change** in the same tab. Find **Changed run**. Read the metric again and match at least one line of the evidence table to the trace.

**Figure 2. Four words of overlap**

![Four repeated words yield seven windows. Two contain both the number and the unit.](images/change.jpg)

**Expected offline result.** The combined count rises to seven chunks. Two now carry the complete phrase. One is the overlapping short window and one is the original long window.

14. Make two columns for sizes 8 and 16. Enter both strides. Count the windows and underline 48 hours where it appears together. The app counts windows, even when two windows share identical text.
15. In the terminal press **Ctrl+C**. To reproduce either case without a browser, run the two commands below, one at a time. Check `metrics`, `rows`, `trace` and `passed`. The final line of the trace can extend past the visible window.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 03
.\.venv\Scripts\python.exe run.py 03 --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 03
.venv/bin/python run.py 03 --change
```

**Why this changed.** The change adds two chunk entries. Repetition can restore context while giving a repeated source more chances to occupy the shortlist.

## 5. Implement and test a rule

16. Open [`03-chunks/starter.py`](starter.py) and find `rule(size, overlap)`. Return the distance between consecutive window starts. Reject negative overlap or overlap at least as large as size with ValueError. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[8, 0]`. Each item is a separate argument. Predict the return value on paper, then check it against `8`. [tests.py](tests.py) checks 5 cases before the web examples run.

17. Run the checks first, then use your rule in the experiment. The last command runs the completed reference in [solved.py](solved.py). The demo without a flag uses its own reference rule and ignores edits to the starter.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 03 --student --test
.\.venv\Scripts\python.exe run.py 03 --student
.\.venv\Scripts\python.exe run.py 03 --solved
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 03 --student --test
.venv/bin/python run.py 03 --student
.venv/bin/python run.py 03 --solved
```

18. Look for **03 PASS offline**. Check the rule’s caller in [campus/handbook.py](../campus/handbook.py) and follow the returned value to the result it affects. Add a different case to your notes, call the rule and explain why your expected result is reasonable. If you see a message about an unfinished rule, save the file, check its path and restart the command.

## 6. Compare with the live SIU models

19. Connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Review [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). Use only this fictional handbook. Run `--check` once per setup to list the required models and make three small probe requests. Skip the probe if you just checked the same setup.
20. At the hidden terminal prompt, enter your own SIU key. It is held in process memory as `SIU_AI_KEY`. A new process can ask again. Keep it out of files, screenshots, browser fields, shell history and Git. Run only one live task at a time.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py --check
.\.venv\Scripts\python.exe run.py 03 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py --check
.venv/bin/python run.py 03 --live
```

21. Use Qwen3 to embed both passage sizes and the loan question. Compare the top window for each size with its exact wording. Record the offsets and whether the complete phrase survived. Look for **SIU live** and the actual routes under `calls`. This experiment uses `/v1/embeddings`. The optional `--web` flag opens the same interface with **Live SIU**. Each button sends new requests. A live error never becomes an offline result.
22. Compare the same variant offline and live. Model wording and rankings can vary. Quote one short piece of evidence, label the mode and record the exact model. See the [SIU model guides](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/README.md) for route examples.

## 7. Explain and extend

**Discussion.** Would you prefer the highest scoring passage if it has only the number? Give a reason that depends on the answer the student needs.

**Challenge.** On paper use 10-word windows with 2 words of overlap. List every span until the last word, calculate the stride and identify all spans containing the duration.

## Troubleshooting and cleanup

- **Different result.** An overlap equal to the size would advance zero words. Keep overlap nonnegative and smaller than size. Recount the last partial window only once.
- **Missing package or file.** Reopen the series root. Check for `run.py`, `campus` and `.venv`. Repeat the install using the Python path from your system’s block.
- **Network or rate limit.** Verify VPN and model access. After HTTP 429 the client waits and retries a limited number of times. Let the first run finish. If it still fails, stop and retry later. A connection failure is separate from an unsupported answer.
- **Finish.** Stop the server with Ctrl+C, close the browser tab and save your notes. Remove only `.s04/03` under this series folder if you want to discard your local runs. Tests store disposable databases under `.s04/checks/03`. Keep `.venv` for the next lab or remove that environment when finished. Leave `campus` and the other labs intact.

## What to submit

- A prediction, first result and changed result. Include **Complete chunks**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Complete chunks using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen3 embeddings result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Compare with the worked solution](solution.md) · [Series directory](../README.md)
