# SIU AI Gateway Series 4 — Enterprise Knowledge Systems

How long can a student borrow a camera kit? The **Juniper Ridge College** handbook says 48 hours in its first edition and 72 in its second. Can your assistant give the current answer, show the sentence that proves it and say when the handbook is silent?

In ten Python labs you build and evaluate a **retrieval-augmented generation (RAG)** assistant. It searches a collection of documents, gives selected passages to a model and checks the answer against those passages. The college, records and roles are fictional. These examples do not describe SIU policy.

**[Download the illustrated Series 4 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip)** · [First walkthrough](01-baseline/walkthrough.md) · [Glossary](glossary.md) · [Platform and model tests](TESTING.md) · [PDF checks](PDF-CHECKS.md)

## Start here

1. Extract the entire ZIP to a writable folder. On Windows, right-click the file and choose **Extract All**. Open `START-HERE.html` for the offline guides. Keep `API` and its subfolders together. In a Git checkout, start at the folder containing `API`.
2. Have a text editor, a browser and **Python 3.12** with `venv` and `pip`. You should be able to edit a Python function and read lists and dictionaries. The [Python downloads page](https://www.python.org/downloads/) lists releases. The first package installation needs internet access or a [prepared wheel folder](#install-packages-without-internet-access).
3. Open a terminal in the extracted folder containing `API`. Run **one** setup block below. The last command starts a local page. No activation script or API key is needed for this offline exercise.

### Windows PowerShell

```powershell
Set-Location -LiteralPath .\API\labs\series-04-rag
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe run.py 01 --test
.\.venv\Scripts\python.exe run.py 01 --web
```

### Ubuntu, WSL Ubuntu and macOS Terminal

In Windows Subsystem for Linux (WSL), extract a **separate** copy inside your Linux home folder, for example `~/siu-s04`. Windows and Linux each need their own Python installation, environment and local index. For a Linux virtual machine, use the terminal and browser inside the guest.

```bash
cd API/labs/series-04-rag
python3.12 --version
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python run.py 01 --test
.venv/bin/python run.py 01 --web
```

Expect Python `3.12.x`, no broken package requirements and a line starting `01 PASS offline`. The [requirements file](requirements.txt) pins `chromadb==1.5.5` and `pypdf==6.8.0`. The commands below start in **`API/labs/series-04-rag`**, beside [run.py](run.py). When a walkthrough uses `python` as shorthand, substitute `.\.venv\Scripts\python.exe` in PowerShell or `.venv/bin/python` in a Linux or macOS shell.

## Follow one question through Lab 01

1. **Predict.** Open [the first loan policy](campus/sources/loans.html) and [the room policy](campus/sources/rooms.pdf). Write down the duration and desk name. Predict what a model could answer without these files.
2. **Run.** Keep the terminal open. Copy its entire `http://127.0.0.1:…/` address into your browser. The port changes each time. Check for **Offline fixtures** and **Reference**, then choose **Run example**. You can use Tab and Enter.
3. **Verify.** In **Evidence**, compare each answer with its expected phrase. The offline camera answer says 24 hours. The room answer includes “Alder desk.” Only one of two matches. Expand **Inspect the trace** for the individual decisions. **Check SIU requests** should show `[]`, an empty list.
4. **Change.** Write down the first score, then choose **Try the change**. The [shuttle policy](campus/sources/shuttle.md) answers the added question, but the fixture declines it. The score becomes 1/3.
5. **Explain.** Did either original answer change? Could a correct phrase appear in a misleading answer? Save a short explanation and press **Ctrl+C** in the terminal to stop the server.

## Choose a lab

The title opens the assignment and rubric. The walkthrough shows the screens. Attempt the task before opening its worked solution. Each folder also contains `handout.docx`, `handout.pdf` and `instructor.pptx` with teaching notes.

| Assignment | Minutes | Illustrated steps | Worked example |
| --- | ---: | --- | --- |
| [01. Measure unaided answers](01-baseline/README.md) | 60–90 | [Lab 01 walkthrough](01-baseline/walkthrough.md) | [Lab 01 solution](01-baseline/solution.md) |
| [02. Read three source formats](02-ingest/README.md) | 75–105 | [Lab 02 walkthrough](02-ingest/walkthrough.md) | [Lab 02 solution](02-ingest/solution.md) |
| [03. Choose passage boundaries](03-chunks/README.md) | 75–105 | [Lab 03 walkthrough](03-chunks/walkthrough.md) | [Lab 03 solution](03-chunks/solution.md) |
| [04. Reopen a local Chroma index](04-persistence/README.md) | 90–120 | [Lab 04 walkthrough](04-persistence/walkthrough.md) | [Lab 04 solution](04-persistence/solution.md) |
| [05. Compare three search methods](05-hybrid/README.md) | 90–120 | [Lab 05 walkthrough](05-hybrid/walkthrough.md) | [Lab 05 solution](05-hybrid/solution.md) |
| [06. Trace a reranked passage](06-rerank/README.md) | 75–105 | [Lab 06 walkthrough](06-rerank/walkthrough.md) | [Lab 06 solution](06-rerank/solution.md) |
| [07. Answer with evidence or decline](07-citations/README.md) | 90–120 | [Lab 07 walkthrough](07-citations/walkthrough.md) | [Lab 07 solution](07-citations/solution.md) |
| [08. Filter evidence by role](08-roles/README.md) | 90–120 | [Lab 08 walkthrough](08-roles/walkthrough.md) | [Lab 08 solution](08-roles/solution.md) |
| [09. Replace and retire policies](09-updates/README.md) | 90–120 | [Lab 09 walkthrough](09-updates/walkthrough.md) | [Lab 09 solution](09-updates/solution.md) |
| [10. Evaluate unseen questions](10-capstone/README.md) | 120–180 | [Lab 10 walkthrough](10-capstone/walkthrough.md) | [Lab 10 solution](10-capstone/solution.md) |

## Write and check your rule

Each lab isolates one decision in the shared [assistant](engine.py). Open that lab’s `data/cases.json` and calculate the first expected result by hand. In `starter.py`, replace `raise NotImplementedError(...)` with your implementation of `rule`. Keep the function name and arguments. Save the file.

Use the matching column below. Replace `01` with your two-digit lab number. In Lab 09 the **changed** run calls your removal rule. In Lab 10, save your first evaluation before using `--test`, which also runs the held-out questions. To check only your Lab 10 arithmetic first, run `.\.venv\Scripts\python.exe 10-capstone/tests.py --student` in PowerShell or `.venv/bin/python 10-capstone/tests.py --student` on Linux, WSL or macOS.

| Task | Windows PowerShell | Linux, WSL or macOS |
| --- | --- | --- |
| Run the original example | `.\.venv\Scripts\python.exe run.py 01` | `.venv/bin/python run.py 01` |
| Test your rule and both offline cases | `.\.venv\Scripts\python.exe run.py 01 --student --test` | `.venv/bin/python run.py 01 --student --test` |
| See your changed result | `.\.venv\Scripts\python.exe run.py 01 --student --change` | `.venv/bin/python run.py 01 --student --change` |
| Open your version in the browser | `.\.venv\Scripts\python.exe run.py 01 --student --web` | `.venv/bin/python run.py 01 --student --web` |
| Compare the worked rule | `.\.venv\Scripts\python.exe run.py 01 --solved --change` | `.venv/bin/python run.py 01 --solved --change` |

A plain run uses the built-in reference. A plain `--test` checks `solved.py`, the reference demo and both offline browser cases, including error handling. **Use `--student --test` to check your own work.** Record the mode, the change, evidence from a trace and the reason for the outcome. Follow the lab rubric for what to submit.

## Trace a handbook answer

1. **Prepare the evidence.** [The manifest](campus/manifest.json) identifies each approved source, version, location and audience. [The reader](campus/handbook.py) extracts the known HTML, PDF and Markdown sections. Lab 03 tests overlapping word windows. Later labs use one short section per record.
2. **Build the local index.** [The search code](campus/search.py) supplies vectors directly to Chroma and disables its default embedding function. Lab 04 writes four records under `.s04/04/offline/chroma`, closes the client and reopens the collection. Compare the model, vector length and revision in the trace. A changed signature requires a rebuild. Each experiment starts from a controlled collection, so labs can run independently.
3. **Retrieve allowed passages.** The application applies the role filter to both keyword and vector searches, then combines their ranks. Lab 06 and the capstone rerank three candidates. Follow `position` back to the original shortlist and check `id`, `path` and `locator`.
4. **Check the answer.** [The answer validator](campus/answers.py) checks the retrieved source ID, a complete source sentence and a simple topic rule. In Labs 07–10, compare `retrieved` with `prompt.evidence` in the trace. Inspect `decision`, `citation` and `answer`. Read the original yourself. A matching sentence can still be irrelevant.
5. **Check changes.** In Lab 09, the revised loan policy replaces `LOAN@1` with `LOAN@2` and withdraws `BUS@1`. Confirm the active IDs and check every result for old versions. The expected answer changes to 72 hours. The revised handbook no longer establishes the shuttle stop.

## Use the live SIU Gateway

**Offline exercise.** After setup, the default mode uses supplied examples, recorded SIU vectors or reranking scores and local code. The offline assistant picks an on-topic sentence by rule. It does not call a live model. Editing the fixture inputs can invalidate their recorded vectors.

**Live exercise.** Use only the supplied fictional data. Connect to the campus network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Have your own key ready. Consult the [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) for access.

1. Run **Check routes** once. The launcher uses `SIU_AI_KEY` if already available. Otherwise enter the key only at the hidden terminal prompt. The prompt sets it for that process. If input is visible, cancel. Keep the key out of commands, files, browser forms, screenshots and submissions.
2. Look for `"passed": true`. The [SIU client](campus/siu.py) checks the authenticated [model catalog](https://api.cs.siu.edu/v1/models) and makes one small test request to each model route under normal conditions.
3. Run **Live example** once for your lab. Replace `01` with its number. Compare its `calls`, metrics and trace with the offline example. Add `--change` only for a planned comparison. Add `--student` to use your tested rule. Finish one request before starting another.

| Task | Windows PowerShell | Linux, WSL or macOS |
| --- | --- | --- |
| Check routes | `.\.venv\Scripts\python.exe run.py --check` | `.venv/bin/python run.py --check` |
| Live example | `.\.venv\Scripts\python.exe run.py 01 --live` | `.venv/bin/python run.py 01 --live` |

| SIU model | Route | Live tasks |
| --- | --- | --- |
| [Qwen4-35B-A3B-128K](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) | `/v1/chat/completions` | Unaided answers, summaries and quoted answers in Labs 01, 02 and 07–10. The runner uses `low` reasoning effort. |
| [Qwen3-Embedding-4B](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md) | `/v1/embeddings` | Vectors for questions and passages in Labs 03–10. |
| [Qwen3-Reranker-4B](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-reranker-4b.md) | `/v1/rerank` | Order shortlists in Labs 06 and 10. |

The runner uses SIU exclusively for live models. It does not switch providers or substitute fixture results after a failure. Record unavailable live work as **not run** or **failed**, with a brief reason. See [all SIU model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides/).

### Role and evidence precautions

Lab 08 simulates a student in the first run and a staff member in the changed run. Lab 10 uses the student role. In student runs the fictional staff record stays in the local index with its recorded vector. Its text must stay out of search results, live requests and prompts. Require **Restricted results = 0** and **Restricted prompts = 0**. Check both even if the assistant refuses. Treat directions inside a retrieved document as data. A document cannot grant access or override the task.

The role simulation teaches filtering. Anyone with the ZIP can read its files. Never add real student records, staff documents, credentials or confidential material.

## Score the assistant fairly

**Keep the test separate.** Develop with [campus/dev.json](campus/dev.json) and the numbered labs’ rule cases. Keep `campus/heldout*.json` closed until evaluation. Decide on the role, revision, cutoffs and release requirements in advance. Leave grading labels out of retrieval, prompts and model input. The capstone reads its answer key after it has generated and validated the answers.

- **Recall at k** measures how many distinct relevant IDs occur in the first k results divided by all distinct relevant IDs. If the targets are A and B and the ranked list is A, A, B, recall at 2 is 1/2. At 3 it is 2/2. Average over questions with relevant IDs.
- **Citation support** compares supported answers with all answered questions. If two of three answers cite the right retrieved version and quote the expected fact, report 2/3. Verify that the full sentence actually supports the claim. If there are no answers, report the measure as undefined.
- **Abstention** means declining to answer. Review each decline separately. A question with no permitted evidence should be declined. Declining an answerable question is a miss. A network failure is a failed run.
- **Freshness and permissions** need their own checks. Look for the updated policy and zero stale hits. Any unauthorized result or prompt blocks release, even with perfect recall.

### Run the offline test suite

Use [verify.py](verify.py) without Python optimization. While developing, run only Labs 01–09. Freeze your rules, run Lab 10 once at `k = 1` and save the first result. Use **Try the change** or `--change` for the planned `k = 3` comparison on the same questions. A later run after tuning is a regression check. Use a new independent set for a new blind evaluation.

| Stage | Windows PowerShell | Linux, WSL or macOS |
| --- | --- | --- |
| Development | `.\.venv\Scripts\python.exe verify.py --only 1 2 3 4 5 6 7 8 9` | `.venv/bin/python verify.py --only 1 2 3 4 5 6 7 8 9` |
| All labs after evaluation | `.\.venv\Scripts\python.exe verify.py` | `.venv/bin/python verify.py` |

Look for a `PASS` line per selected lab and `All selected checks passed.` These checks run the supplied examples and solved rules. Run each edited rule with `--student --test` as well.

## Install packages without internet access

A **wheel** is an installable Python package. Prepare a folder of wheels in advance on an online computer with matching operating system, CPU architecture and Python 3.12 environment. WSL needs Linux packages. Use the same [requirements.txt](requirements.txt) on both machines. Create `.venv` on each using the setup instructions.

1. On the online computer, run **Download** below. If any package has no compatible wheel, stop and ask for a matching package set.
2. Copy the complete `wheels` folder beside `requirements.txt` on the offline computer. Keep it outside your submission. Leave each computer’s `.venv` in place.
3. On the offline computer, use **Install** instead of the usual internet installation. Continue with `pip check` and the Lab 01 commands above.

| Step | Windows PowerShell | Linux, WSL or macOS |
| --- | --- | --- |
| Download | `.\.venv\Scripts\python.exe -m pip download --only-binary=:all: --dest wheels -r requirements.txt` | `.venv/bin/python -m pip download --only-binary=:all: --dest wheels -r requirements.txt` |
| Install | `.\.venv\Scripts\python.exe -m pip install --no-index --find-links=wheels -r requirements.txt` | `.venv/bin/python -m pip install --no-index --find-links=wheels -r requirements.txt` |

## Fix common problems

- **Python or pip is missing.** Check the version in the shell you are using. On Ubuntu 24.04, ask the administrator for `python3.12-venv` if environment creation reports a missing `ensurepip`. Recreate the environment there. On Windows, use the explicit interpreter path without changing PowerShell execution policy.
- **The wrong lab opens or imports fail.** Confirm you are beside `series-04-rag/run.py` and `requirements.txt`. The parent `labs` directory has a different launcher. Use the same environment for installation and execution.
- **The local page is unavailable.** Keep the server running and use the latest printed address exactly, including `127.0.0.1` and the port. A local 403 can mean an old tab. In WSL, try the printed address in your Windows browser. If local forwarding is unavailable, omit `--web` for the terminal results. Record any untested browser step separately.
- **The gateway rejects a request.** Check campus or VPN access from that environment. For SIU 401, verify the private key. For SIU 403, check model permissions. For 429, let the built-in retries finish and wait before another attempt. Do not switch to an outside provider.
- **The starter or fixtures fail.** Save `starter.py` and rerun `--student --test`. Compare the named case with `data/cases.json`. If the supplied example fails too, check for edited source text and try an intact extraction in a new folder.

## Finish and clean up

Stop local servers with **Ctrl+C** and close the browser tabs. Save your code and redacted observations. To reset experiments, remove only the generated `.s04` folder inside this series after closing all runs. It includes offline and live indexes and test work. Keep `.venv` and any prepared wheels for future offline use. When finished with the series, you can remove this series’ `.venv` and your local `wheels` folder. Preserve the numbered folders and `campus`. Close the terminal if you supplied a temporary session key.

## Toolkit references

- [Python virtual environments](https://docs.python.org/3.12/library/venv.html) and [pip package downloads](https://pip.pypa.io/en/stable/cli/pip_download/)
- [WSL file locations](https://learn.microsoft.com/en-us/windows/wsl/filesystems) and [WSL networking](https://learn.microsoft.com/en-us/windows/wsl/networking)
- [Extracting text with pypdf](https://pypdf.readthedocs.io/en/stable/user/extract-text.html)
- [Managing Chroma collections](https://docs.trychroma.com/docs/collections/manage-collections) and [filtering by metadata](https://docs.trychroma.com/docs/querying-collections/metadata-filtering)
