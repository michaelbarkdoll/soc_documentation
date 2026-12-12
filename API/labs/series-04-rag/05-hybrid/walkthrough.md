# Series 4, Lab 05. Compare three search methods

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**Time** 90–120 minutes  
**Preparation** Fractions, ranked lists and Lab 04  
**Live task** Qwen3 embeddings through SIU

**Will a search for a video workstation find a policy about an editing suite?** Three students phrase their requests in different ways. Compare the same three questions against the same sources before choosing a search method.

Keyword search rewards shared terms. Dense search compares embeddings. Hybrid search combines ranks. Recall at k is the fraction of relevant IDs found in the first k results.

## Objectives

- Compare the same queries under three retrieval methods.
- Compute reciprocal rank fusion using one-based ranks.
- Distinguish a miss at position one from missing evidence.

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
6. Read questions A, B and C in campus/dev.json and underline words they share with their source. Predict which one has the least literal overlap. Give each method the same three questions. Put your prediction in the first column before pressing a button.

## 3. Run the labeled offline exercise

7. Choose the command for your system. The offline path uses fixed examples and recorded numerical results. It does not contact a provider.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 05 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 05 --web
```

8. Leave the terminal running. Copy the complete `http://127.0.0.1:…` address it prints into the browser. The final number changes each time. In WSL, try the Windows browser with localhost forwarding. If that is unavailable, use the terminal alternative below.
9. Confirm **Offline fixtures** and **Lab 05** in the heading. Select **Run example**. Read across each question and mark where its trusted ID appears. At k equal to 1, count a hit only when that ID is first. Divide the number of hits by three and compare the displayed scores.

**Figure 1. Cutoff of one**

![At a cutoff of one, keyword search finds two of three targets. Dense and hybrid find all three.](images/base.jpg)

**Expected offline result.** At k equal to 1 the keyword method finds two of three targets. Dense and hybrid find all three on this small fixture. A score of 0.667 means two hits rounded to three decimal places.

10. Find **Keyword, Dense and Hybrid**. Under Evidence choose **Inspect the trace**. Use the browser’s Find command to locate one of these fields, `retrieved`, `hits`, `keyword_rank`, `dense_rank`, `fusion`, `hybrid_rank`. Look for ROOM@1 in question B. It is second by literal terms and first by meaning. The loan and booking records tie on their summed reciprocal ranks. The better dense rank breaks that tie.
11. Open **Check SIU requests**. The list should be `[]`. This tells you the example used no model request. Save one observation before continuing. The next run replaces this display.

## 4. Change one condition and verify it

12. Increase k to 2 without adding a source or changing the query wording. Find the previous miss and check whether the expected ID is now in the first two positions.
13. Choose **Try the change** in the same tab. Find **Changed run**. Read the metric again and match at least one line of the evidence table to the trace.

**Figure 2. Cutoff of two**

![At a cutoff of two the three methods recover every target on this question set.](images/change.jpg)

**Expected offline result.** At k equal to 2 all three methods find the reference IDs. One extra candidate can change recall even though the ranked lists themselves stay fixed.

14. Compute the score for keyword rank 2 and dense rank 1 as `1 / (60 + 2) + 1 / (60 + 1)`. Compare that sum with the one from reversed ranks. What would change if ties favored keywords?
15. In the terminal press **Ctrl+C**. To reproduce either case without a browser, run the two commands below, one at a time. Check `metrics`, `rows`, `trace` and `passed`. The final line of the trace can extend past the visible window.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 05
.\.venv\Scripts\python.exe run.py 05 --change
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 05
.venv/bin/python run.py 05 --change
```

**Why this changed.** Reciprocal rank fusion adds 1 divided by 60 plus the rank, with the entire sum in the denominator, once for each list. It rewards high positions without comparing unrelated raw scores.

## 5. Implement and test a rule

16. Open [`05-hybrid/starter.py`](starter.py) and find `rule(keyword_rank, dense_rank)`. Sum reciprocal ranks, adding 60 to each positive rank before taking its reciprocal. Raise ValueError if either rank is below 1. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[1, 1]`. Each item is a separate argument. Predict the return value on paper, then check it against `0.03278688524590164`. [tests.py](tests.py) checks 5 cases before the web examples run.

17. Run the checks first, then use your rule in the experiment. The last command runs the completed reference in [solved.py](solved.py). The demo without a flag uses its own reference rule and ignores edits to the starter.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 05 --student --test
.\.venv\Scripts\python.exe run.py 05 --student
.\.venv\Scripts\python.exe run.py 05 --solved
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 05 --student --test
.venv/bin/python run.py 05 --student
.venv/bin/python run.py 05 --solved
```

18. Look for **05 PASS offline**. Check the rule’s caller in [campus/search.py](../campus/search.py) and follow the returned value to the result it affects. Add a different case to your notes, call the rule and explain why your expected result is reasonable. If you see a message about an unfinished rule, save the file, check its path and restart the command.

## 6. Compare with the live SIU models

19. Connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Review [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). Use only this fictional handbook. Run `--check` once per setup to list the required models and make three small probe requests. Skip the probe if you just checked the same setup.
20. At the hidden terminal prompt, enter your own SIU key. It is held in process memory as `SIU_AI_KEY`. A new process can ask again. Keep it out of files, screenshots, browser fields, shell history and Git. Run only one live task at a time.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py --check
.\.venv\Scripts\python.exe run.py 05 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py --check
.venv/bin/python run.py 05 --live
```

21. Embed the same passages and questions with Qwen3. Record one keyword ranking and one dense ranking for the same question. Recompute the winning hybrid score and compare with the trace. Look for **SIU live** and the actual routes under `calls`. This experiment uses `/v1/embeddings`. The optional `--web` flag opens the same interface with **Live SIU**. Each button sends new requests. A live error never becomes an offline result.
22. Compare the same variant offline and live. Model wording and rankings can vary. Quote one short piece of evidence, label the mode and record the exact model. See the [SIU model guides](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/README.md) for route examples.

## 7. Explain and extend

**Discussion.** Would you send both passages to an answer writer if the first one is already correct? Discuss extra reading cost and possible distraction.

**Challenge.** Compare a passage at ranks 1 and 4 with one at ranks 2 and 2. Compute both sums by hand before using your rule. What does the result tell you about agreement between searches?

## Troubleshooting and cleanup

- **Different result.** If every method seems to tie, check k first. If your fusion scores look too large, use one-based positions and add 60 inside each denominator.
- **Missing package or file.** Reopen the series root. Check for `run.py`, `campus` and `.venv`. Repeat the install using the Python path from your system’s block.
- **Network or rate limit.** Verify VPN and model access. After HTTP 429 the client waits and retries a limited number of times. Let the first run finish. If it still fails, stop and retry later. A connection failure is separate from an unsupported answer.
- **Finish.** Stop the server with Ctrl+C, close the browser tab and save your notes. Remove only `.s04/05` under this series folder if you want to discard your local runs. Tests store disposable databases under `.s04/checks/05`. Keep `.venv` for the next lab or remove that environment when finished. Leave `campus` and the other labs intact.

## What to submit

- A prediction, first result and changed result. Include **Keyword, Dense and Hybrid**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Keyword, Dense and Hybrid using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen3 embeddings result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Compare with the worked solution](solution.md) · [Series directory](../README.md)
