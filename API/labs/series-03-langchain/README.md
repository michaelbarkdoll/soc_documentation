# SIU AI Gateway Series 3 · AI Application Development

[Download all 12 labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) · [Glossary](GLOSSARY.md) · [Test record](TESTING.md) · [PDF checks](PDF-CHECKS.md) · [All SIU labs](https://soc.siu.edu/resources/ai-gateway-labs.php)

**Can a student take Algorithms after only one programming course?** In the fictional Cedar College catalog, CS301 requires CS201. An assistant can explain that fact in many ways. Your application must reach the same decision each time.

Build a Python course planner with LangChain and LangGraph. By the final exercise, your program will restore two independent conversations, leave an unknown course unresolved and ask a human to approve a replacement for a blocked plan. All records are synthetic. No exercise enrolls anyone, uses real student records or gives SIU advising guidance.

## Which file should I open?

1. Extract the ZIP, then open **START-HERE.html**. It has local copies of the guides and solutions, so you can read them without a connection.
2. Open [Lab 01’s walkthrough](01-connect/walkthrough.md) and keep it beside your editor. The first pass uses a saved example called a *fixture*. It needs no gateway key.
3. Each lab includes an editable `starter.py` and a working `solved.py`. Read the task, predict the output and run the reference. Then change your starter and compare the evidence. The worked solution explains why a change works.

Allow about 15 hours for the sequence, plus installation. Start with Python functions, lists and dictionaries. New to tracing? Try the [introductory tutor](https://soc.siu.edu/resources/ai-lab-01-tutor.php). To practice retrieval first, see [the knowledge lab](https://soc.siu.edu/resources/ai-lab-05-knowledge.php).

## Choose a project

Labs 01–04 connect a model and check proposed requests. Labs 05–06 find a supporting passage. Labs 07–12 turn the pieces into a workflow that can pause, recover and explain its choices. Each folder includes its own fixtures so you can start a later lab without finishing the previous starter.

| Lab and source files | Minutes | Follow along | Check your reasoning |
| --- | ---: | --- | --- |
| [01. Connect a course assistant to SIU Qwen4](01-connect/README.md) | 60 | [Walkthrough](01-connect/walkthrough.md) | [Solution](01-connect/solution.md) |
| [02. Compare prompts and streamed replies](02-messages/README.md) | 70 | [Walkthrough](02-messages/walkthrough.md) | [Solution](02-messages/solution.md) |
| [03. Validate a typed course request](03-requests/README.md) | 80 | [Walkthrough](03-requests/walkthrough.md) | [Solution](03-requests/solution.md) |
| [04. Check prerequisites with a read-only tool](04-tools/README.md) | 85 | [Walkthrough](04-tools/walkthrough.md) | [Solution](04-tools/solution.md) |
| [05. Split a catalog and label the sources](05-documents/README.md) | 80 | [Walkthrough](05-documents/walkthrough.md) | [Solution](05-documents/solution.md) |
| [06. Retrieve, rerank and cite courses](06-search/README.md) | 100 | [Walkthrough](06-search/walkthrough.md) | [Solution](06-search/solution.md) |
| [07. Build a course-checking graph](07-graph/README.md) | 65 | [Walkthrough](07-graph/walkthrough.md) | [Solution](07-graph/solution.md) |
| [08. Ask for a missing course code](08-routing/README.md) | 60 | [Walkthrough](08-routing/walkthrough.md) | [Solution](08-routing/solution.md) |
| [09. Restore two sessions from SQLite](09-memory/README.md) | 70 | [Walkthrough](09-memory/walkthrough.md) | [Solution](09-memory/solution.md) |
| [10. Pause a plan for human review](10-approval/README.md) | 75 | [Walkthrough](10-approval/walkthrough.md) | [Solution](10-approval/solution.md) |
| [11. Trace a failed catalog lookup](11-debug/README.md) | 65 | [Walkthrough](11-debug/walkthrough.md) | [Solution](11-debug/solution.md) |
| [12. Resume and approve a course plan](12-capstone/README.md) | 100 | [Walkthrough](12-capstone/walkthrough.md) | [Solution](12-capstone/solution.md) |

## Set up once

Use Python **3.12** with SQLite, an editor and a browser. [Install Python](https://www.python.org/downloads/) if needed. Internet access is necessary for the initial package installation unless your instructor supplies a local package cache. [requirements.txt](requirements.txt) fixes the versions of LangChain 1.6.0, langchain-openai 1.8.9, LangGraph 1.3.3, langgraph-checkpoint-sqlite 3.2.0, Pydantic 2.14.4 and their dependencies.

Open the folder containing `START-HERE.html` and `API`. If working from Git, open the repository root instead. Keep the folder structure intact.

### Windows PowerShell

In File Explorer choose **Extract All**, open the extracted folder, then choose **Open in Terminal**. Select PowerShell. Run each line separately.

```powershell
cd API/labs/series-03-langchain
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

If PowerShell blocks activation, leave its policy alone. Substitute `.\.venv\Scripts\python.exe` for `python` from the install step onward. A virtual environment is an isolated folder of packages for this project.

### Ubuntu, WSL, Linux VM or macOS

Extract inside your Linux home folder when using WSL or a guest. Open Terminal in the extracted folder. On macOS, type `cd ` followed by a space, drag the folder into Terminal and press Return. In Ubuntu 24.04, install `python3.12-venv` through your package manager if the venv module is unavailable. Ubuntu 22.04 normally comes with Python 3.10, so arrange a separate Python 3.12 installation before starting. Use the same environment for every step.

```bash
cd API/labs/series-03-langchain
python3.12 --version
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

Look for Python 3.12 and `No broken requirements found.` If your interpreter or packages differ, check `python -c "import sys; print(sys.executable)"`. The path should include `.venv`. Never share an environment directory between operating systems.

## Run the first experiment offline

From `API/labs/series-03-langchain`, run the command below. You will use this same folder for every numbered project.

```console
python run.py 01 --web
```

1. Open the printed `http://127.0.0.1:.../` address in your browser. Leave the terminal running. With WSL use your Windows browser. With a desktop VM open the browser inside the VM. A headless host can run the terminal commands below.
2. Under **Offline practice**, keep **Original** selected and click **Run case**. Match the CS101 course code to Python Foundations. `FakeListChatModel` is LangChain’s fixture player.
3. Choose **Change** and **Run case**. Find CS210. Which two fields now describe a different course?
4. Try **Error**. CS999 has no entry and the application makes zero chat calls. Explain why guessing a title would be misleading.
5. Press **Ctrl+C** in the terminal. Open [01-connect/starter.py](01-connect/starter.py) and complete the check. These commands show the three starter results and run the reference tests.

```console
python run.py 01 --starter
python run.py 01 --starter --case change
python run.py 01 --starter --case error
python verify.py --lab 01 --ui
```

The reference tests check the supplied program. They do not grade your edits. Run `python run.py 01 --starter --web` to inspect your own results. Run `python verify.py --ui` for all 12 projects. Each check uses local fixtures, including real SQLite writes and process exits for the restart exercises.

## Compare with the live SIU models

Connect from campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Follow the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) to obtain your own key. The terminal reads `SIU_AI_KEY` if your environment provides it. Otherwise it prompts privately. Nothing appears as you type. Never paste a credential into Python, a command line, a browser form or a screenshot. Use only the supplied fictional inputs.

```console
python run.py --models
python run.py 01 --live
```

The first command checks `GET /v1/models`. The second sends one CS101 question. A live reply may use different words. Verify each statement against [the catalog](planner/catalog.py). Keep a short note about any disagreement. The application does not save chat logs. Each web server started with `--live --web` accepts just one Original submission. Stop it with Ctrl+C. Use offline mode for Change and Error.

| Route | Model | Purpose |
| --- | --- | --- |
| `/v1/chat/completions` | `Qwen4-35B-A3B-128K` | Explain facts, stream, extract, label, propose tools and draft clarifications. We use low reasoning effort. |
| `/v1/embeddings` | `Qwen3-Embedding-4B` | Compare the Lab 06 question to all six passages in one request. |
| `/v1/rerank` | `Qwen3-Reranker-4B` | Reorder three candidates and map their positions to source IDs. |

Lab 04 uses verified native tool calling. The code compares the requested arguments with the model’s proposal, rejects unknown or malformed input and asks [a local tool](planner/catalog.py) to decide eligibility. A *blocked* result means a known prerequisite is missing. *Unknown* means no catalog entry matched. The model has no write access. A failed live request stays visible as a failure. To practice without access, omit `--live` and label the result offline.

## Finish the planning assistant

Run `python run.py 12`. A short-lived Python process records requests and exits. A new graph opens the SQLite file, identifies thread A’s pending review and resumes it. B retains an unknown course. This reproducible replay uses scripted choices.

To decide for yourself run `python 12-capstone/review.py`. Enter `edit CS210`. Review the replacement and enter `approve` or `reject`. Compare A and B. A new run starts from the same fictional history. Nothing remains registered after the exercise.

## Fixes and cleanup

- **The browser cannot connect.** Keep the terminal running and copy the address printed for this run. A new launch may use a new port.
- **A module is missing.** Activate the environment in the current terminal and rerun the pinned installation. Do not install globally.
- **The model is missing or access fails.** Recheck VPN and `--models`. For rate limits, wait and check [SIU model status](https://api.cs.siu.edu/soc/status) before retrying a single comparison.
- **A saved state appears missing.** Confirm the selected thread and the name of the pending node. Each exercise creates its own temporary data and removes it at the end.
- Stop the server with Ctrl+C, run `deactivate` if activated, then close the terminal. Keep your edited files. To reclaim disk space after the course, remove only this project’s `.venv` folder. You can recreate it from the pins.

## Code and further reading

The [SIU LangChain quickstart](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/examples/langchain) and [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) supply the gateway conventions. [Shared client](planner/gateway.py) and [graph helpers](planner/graphs.py) show the working configuration. Consult [ChatOpenAI](https://docs.langchain.com/oss/python/integrations/chat/openai), [tools](https://docs.langchain.com/oss/python/langchain/tools), [Pydantic strict mode](https://docs.pydantic.dev/latest/concepts/strict_mode/), [recursive splitting](https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter), [graph state](https://docs.langchain.com/oss/python/langgraph/graph-api), [checkpoints](https://docs.langchain.com/oss/python/langgraph/persistence) and [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) for the underlying APIs.
