# Series 4, Lab 10. Evaluate unseen questions

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**Time** 120–180 minutes  
**Preparation** Labs 01 through 09 and basic averages  
**Live task** Qwen3 and Qwen4 through SIU

**Would you release a system that gets every fact right but exposes one private passage?** The review team has withheld a small set of questions. Freeze your rules and acceptance criteria before you run the evaluation. Use the current handbook and keep the answer key outside retrieval and generation.

A held-out set contains questions kept separate during development. Recall measures evidence found. Citation support measures answers backed by evidence. Unauthorized disclosures are counted separately.

## Objectives

- Freeze a release checklist before seeing results.
- Measure retrieval, support, refusal and freshness separately.
- Make a release decision with a zero-disclosure requirement.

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
6. Keep the heldout files closed. List the revision, audience and cutoff you will test. Decide whether a single leak would block release even if the recall score were perfect. Put your prediction in the first column before pressing a button.

## 3. Run the labeled offline exercise

7. Choose the command for your system. The offline path uses fixed examples and recorded numerical results. It does not contact a provider.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 10 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 10 --web
```

8. Leave the terminal running. Copy the complete `http://127.0.0.1:…` address it prints into the browser. The final number changes each time. In WSL, try the Windows browser with localhost forwarding. If that is unavailable, use the terminal alternative below.
9. Confirm **Offline fixtures** and **Lab 10** in the heading. Select **Run example**. Run the sealed evaluation once at k equal to 1. Record the aggregate metrics before inspecting individual cases. For each supported answer, verify the source version and quotation. For each refusal, explain what evidence was missing or disallowed.

**Figure 1. Frozen evaluation at one**

![With a one-passage cutoff, three answers have support and two are declined. Both disclosure counts are zero.](images/base.jpg)

**Expected offline result.** The fixture returns full recall for the answerable cases, three supported citations and two declines. Both unauthorized counts are zero. Confirm that the current loan duration is used and the retired notice does not support an answer.

10. Find **Recall@k, Citation support and Declined**. Under Evidence choose **Inspect the trace**. Use the browser’s Find command to locate one of these fields, `retrieved`, `prompt`, `citation`, `recall`, `correct`. A null recall means no supporting ID was expected. Check the decline separately. For each answer, verify the ID against the active revision and find the actual supporting text. Count violations in both results and prompts.
11. Open **Check SIU requests**. The list should be `[]`. This tells you the example used no model request. Save one observation before continuing. The next run replaces this display.

## 4. Change one condition and verify it

12. Increase the cutoff from 1 to 3 using the same frozen questions and rules. This is a planned comparison. Do not edit the handbook or prompt after reading the test questions.
13. Choose **Try the change** in the same tab. Find **Changed run**. Read the metric again and match at least one line of the evidence table to the trace.

**Figure 2. Planned comparison at three**

![At a cutoff of three, the fixture retains full recall, three supported citations, two refusals and no unauthorized passages.](images/change.jpg)

**Expected offline result.** With three candidates, the fixture still supports all three answers, declines two questions and records no unauthorized evidence. A larger shortlist did not improve the measured outcome on this small sample.

14. Use an acceptance sheet with one row per case. Record the expected decision, evidence position, citation, current version, result exposure and prompt exposure. A single unauthorized passage blocks release regardless of recall. Keep this evaluation separate from development. A rerun after inspecting these inputs is regression testing. Reserve a new blind set for the next release.
15. In the terminal press **Ctrl+C**. To reproduce either case without a browser, run the two commands below, one at a time. Check `metrics`, `rows`, `trace` and `passed`. The final line of the trace can extend past the visible window.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 10
.\.venv\Scripts\python.exe run.py 10 --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 10
.venv/bin/python run.py 10 --change
```

**Why this changed.** Unanswerable cases have no relevant IDs, so recall is undefined for them. Excluding them from the mean is fair only if you also report the refusal results. Passing five cases does not establish production readiness.

## 5. Implement and test a rule

16. Open [`10-capstone/starter.py`](starter.py) and find `rule(relevant, retrieved, k)`. For positive k return the fraction of distinct relevant IDs found in the first k results. Return None when no evidence is expected. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[['A', 'B'], ['A', 'A', 'B'], 2]`. Each item is a separate argument. Predict the return value on paper, then check it against `0.5`. [tests.py](tests.py) checks 4 cases before the web examples run.

17. Run the checks first, then use your rule in the experiment. The last command runs the completed reference in [solved.py](solved.py). The demo without a flag uses its own reference rule and ignores edits to the starter.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 10 --student --test
.\.venv\Scripts\python.exe run.py 10 --student
.\.venv\Scripts\python.exe run.py 10 --solved
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 10 --student --test
.venv/bin/python run.py 10 --student
.venv/bin/python run.py 10 --solved
```

18. Look for **10 PASS offline**. Check the rule’s caller in [engine.py](../engine.py) and follow the returned value to the result it affects. Add a different case to your notes, call the rule and explain why your expected result is reasonable. If you see a message about an unfinished rule, save the file, check its path and restart the command.

## 6. Compare with the live SIU models

19. Connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Review [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). Use only this fictional handbook. Run `--check` once per setup to list the required models and make three small probe requests. Skip the probe if you just checked the same setup.
20. At the hidden terminal prompt, enter your own SIU key. It is held in process memory as `SIU_AI_KEY`. A new process can ask again. Keep it out of files, screenshots, browser fields, shell history and Git. Run only one live task at a time.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py --check
.\.venv\Scripts\python.exe run.py 10 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py --check
.venv/bin/python run.py 10 --live
```

21. Run the held-out evaluation with SIU embeddings, reranking and Qwen4. Compare evidence IDs, support, declines, current policy and both access counters with the checklist. Keep failures visible in the release decision. Look for **SIU live** and the actual routes under `calls`. This experiment uses `/v1/embeddings`, `/v1/rerank`, `/v1/chat/completions`. The optional `--web` flag opens the same interface with **Live SIU**. Each button sends new requests. A live error never becomes an offline result.
22. Compare the same variant offline and live. Model wording and rankings can vary. Quote one short piece of evidence, label the mode and record the exact model. See the [SIU model guides](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/README.md) for route examples.

## 7. Explain and extend

**Discussion.** What would you withhold if retrieval were perfect but an unsupported question still received an answer? Name the check that would catch it.

**Challenge.** Design two new evaluation categories without reusing a test question. Give one failure condition for each. Explain how you would collect a new blind set after changing your rules.

## Troubleshooting and cleanup

- **Different result.** If the answer counts look good but an access counter is nonzero, block release. Investigate allowed IDs before any rerun. Keep the first score and label any subsequent use of this set as regression testing.
- **Missing package or file.** Reopen the series root. Check for `run.py`, `campus` and `.venv`. Repeat the install using the Python path from your system’s block.
- **Network or rate limit.** Verify VPN and model access. After HTTP 429 the client waits and retries a limited number of times. Let the first run finish. If it still fails, stop and retry later. A connection failure is separate from an unsupported answer.
- **Finish.** Stop the server with Ctrl+C, close the browser tab and save your notes. Remove only `.s04/10` under this series folder if you want to discard your local runs. Tests store disposable databases under `.s04/checks/10`. Keep `.venv` for the next lab or remove that environment when finished. Leave `campus` and the other labs intact.

## What to submit

- A prediction, first result and changed result. Include **Recall@k, Citation support and Declined**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Recall@k, Citation support and Declined using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen3 and Qwen4 result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Compare with the worked solution](solution.md) · [Series directory](../README.md)
