# Series 4, Lab 01. Measure unaided answers

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**Time** 60–90 minutes  
**Preparation** Python strings, lists and functions  
**Live task** Qwen4 through SIU

**Would you lend a camera for as long as a chatbot suggests?** At fictional Juniper Ridge College a student wants a camera for a weekend. Before you give the model a handbook, find out how often its unaided answers agree with the college.

A baseline is a score before an intervention. A reference answer is a fact you checked independently. Here a match means the expected phrase appears in the answer.

## Objectives

- Write two answerable questions and one deliberately unsupported one.
- Check each expected phrase against an approved passage.
- Score unaided answers and explain the limits of phrase matching.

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

5. Start a notes file with three headings, **Prediction**, **Observed** and **Why**. Read the [starting evidence](../campus/dev.json) and the [source register](../campus/manifest.json). All examples are fictional.
6. Open campus/sources/loans.html. Read the sentence inside the page. Open rooms.pdf in the same directory. Record the loan duration and reservation desk before you look at any model output. Put your prediction in the first column before pressing a button.

## 3. Run the labeled offline exercise

7. Choose the command for your system. The offline path uses fixed examples and recorded numerical results. It does not contact a provider.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 01 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 01 --web
```

8. Leave the terminal running. Copy the complete `http://127.0.0.1:…` address it prints into the browser. The final number changes each time. In WSL, try the Windows browser with localhost forwarding. If that is unavailable, use the terminal alternative below.
9. Confirm **Offline fixtures** and **Lab 01** in the heading. Select **Run example**. Open campus/dev.json in a text editor. Follow A and B across question, relevant and expected. Keep the expected answers on the grading side. In the browser, compare the two response rows with your notes.

**Figure 1. A and B**

![The offline grader accepts the desk name and rejects the camera duration. One of two answers matches.](images/base.jpg)

**Expected offline result.** The camera answer says 24 hours but the policy says 48 hours. The booking answer contains Alder desk. One of two phrases matches, so the baseline is 50%.

10. Find **Matches**. Under Evidence choose **Inspect the trace**. Use the browser’s Find command to locate one of these fields, `question`, `expected`, `answer`, `match`. Look up the phrase in the source before scoring. The program folds case and joins runs of whitespace. A positive score says nothing about where the response came from.
11. Open **Check SIU requests**. The list should be `[]`. This tells you the example used no model request. Save one observation before continuing. The next run replaces this display.

## 4. Change one condition and verify it

12. Add the evening shuttle question to the same two questions. Check its boarding location in campus/sources/shuttle.md first. A refusal counts as a miss when a source contains the answer.
13. Choose **Try the change** in the same tab. Find **Changed run**. Read the metric again and match at least one line of the evidence table to the trace.

**Figure 2. A, B and C**

![Adding the shuttle question leaves one match across three questions.](images/change.jpg)

**Expected offline result.** One of three answers matches. The third response admits uncertainty. The original two scores did not change. The denominator increased to three.

14. Create two more answerable questions and an unsupported one. For each, write an ID, question, trusted source and expected phrase. Use an empty list of sources for the last one. Leave the released data unchanged. Draft both questions, then write the unsupported question last. Give the model only the question when measuring an unaided response.
15. In the terminal press **Ctrl+C**. To reproduce either case without a browser, run the two commands below, one at a time. Check `metrics`, `rows`, `trace` and `passed`. The final line of the trace can extend past the visible window.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 01
.\.venv\Scripts\python.exe run.py 01 --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 01
.venv/bin/python run.py 01 --change
```

**Why this changed.** Even a correct guess provides no evidence. A refusal avoids inventing a stop, but it still leaves a student with an answerable question. Track both outcomes.

## 5. Implement and test a rule

16. Open [`01-baseline/starter.py`](starter.py) and find `rule(answer, expected)`. Normalize case and whitespace, then check for a nonempty reference phrase inside the response. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `['Collect in  48 HOURS.', '48 hours']`. Each item is a separate argument. Predict the return value on paper, then check it against `True`. [tests.py](tests.py) checks 4 cases before the web examples run.

17. Run the checks first, then use your rule in the experiment. The last command runs the completed reference in [solved.py](solved.py). The demo without a flag uses its own reference rule and ignores edits to the starter.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 01 --student --test
.\.venv\Scripts\python.exe run.py 01 --student
.\.venv\Scripts\python.exe run.py 01 --solved
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 01 --student --test
.venv/bin/python run.py 01 --student
.venv/bin/python run.py 01 --solved
```

18. Look for **01 PASS offline**. Check the rule’s caller in [engine.py](../engine.py) and follow the returned value to the result it affects. Add a different case to your notes, call the rule and explain why your expected result is reasonable. If you see a message about an unfinished rule, save the file, check its path and restart the command.

## 6. Compare with the live SIU models

19. Connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Review [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). Use only this fictional handbook. Run `--check` once per setup to list the required models and make three small probe requests. Skip the probe if you just checked the same setup.
20. At the hidden terminal prompt, enter your own SIU key. It is held in process memory as `SIU_AI_KEY`. A new process can ask again. Keep it out of files, screenshots, browser fields, shell history and Git. Run only one live task at a time.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py --check
.\.venv\Scripts\python.exe run.py 01 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py --check
.venv/bin/python run.py 01 --live
```

21. Send just the development questions to Qwen4. Record how many answers match, how many decline and one statement you could not verify. Keep the handbook and answer key out of the prompt. Look for **SIU live** and the actual routes under `calls`. This experiment uses `/v1/chat/completions`. The optional `--web` flag opens the same interface with **Live SIU**. Each button sends new requests. A live error never becomes an offline result.
22. Compare the same variant offline and live. Model wording and rankings can vary. Quote one short piece of evidence, label the mode and record the exact model. See the [SIU model guides](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/README.md) for route examples.

## 7. Explain and extend

**Discussion.** Would the answer “Do not return it after 48 hours” pass the phrase check? Explain why you would still need a reader.

**Challenge.** Write a question about returning accessories. Record the exact answer, source ID and a plausible but incomplete response. Score it by hand, then add a test that exposes a weakness in the rule.

## Troubleshooting and cleanup

- **Different result.** If the score changes unexpectedly, check whether you used --live or the changed set. Only the offline fixtures reproduce the displayed counts.
- **Missing package or file.** Reopen the series root. Check for `run.py`, `campus` and `.venv`. Repeat the install using the Python path from your system’s block.
- **Network or rate limit.** Verify VPN and model access. After HTTP 429 the client waits and retries a limited number of times. Let the first run finish. If it still fails, stop and retry later. A connection failure is separate from an unsupported answer.
- **Finish.** Stop the server with Ctrl+C, close the browser tab and save your notes. Remove only `.s04/01` under this series folder if you want to discard your local runs. Tests store disposable databases under `.s04/checks/01`. Keep `.venv` for the next lab or remove that environment when finished. Leave `campus` and the other labs intact.

## What to submit

- A prediction, first result and changed result. Include **Matches**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Matches using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen4 result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Compare with the worked solution](solution.md) · [Series directory](../README.md)
