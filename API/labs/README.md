# SIU AI Gateway Labs

**[Series 2. AI Workflow Automation](series-02-n8n/README.md)** follows four fictional tickets through ten low-code n8n labs. Build a local help desk, review cited replies and prove that replaying the same requests creates no duplicate drafts. [Start Lab 01](series-02-n8n/01-models/walkthrough.md) or [download the illustrated Series 2 ZIP](../downloads/SIU-AI-Gateway-S02-Illustrated.zip).

**[Series 3. AI Application Development](series-03-langchain/README.md)** follows one fictional course planner through 12 Python labs. Use LangChain to verify course facts and LangGraph to restore two conversations after a restart. [Start Lab 01](series-03-langchain/01-connect/walkthrough.md) or [download the illustrated Series 3 ZIP](../downloads/SIU-AI-Gateway-S03-Illustrated.zip).

**[Series 4. Enterprise Knowledge Systems](series-04-rag/README.md)** adds ten labs. Build an assistant for a fictional campus handbook, trace its citations and check what happens when a policy changes or a student asks for a staff record. [Start Lab 01](series-04-rag/01-baseline/walkthrough.md) or [download the illustrated Series 4 ZIP](../downloads/SIU-AI-Gateway-S04-Illustrated.zip). The original 15 labs have their own download below.

**[Series 5. AI Testing and Evaluation](series-05-evaluation/README.md)** adds ten labs. Decide whether to release a revised SIU knowledge assistant. Reproduce a parking pass error, test citations and refusals, compare Qwen4 trials and catch a regression with pytest. [Start the illustrated walkthrough](series-05-evaluation/01-baseline/walkthrough.md) or [download all 10 Series 5 labs](../downloads/SIU-AI-Gateway-S05-Illustrated.zip).

**[Series 6. AI Infrastructure and Operations](series-06-infrastructure/README.md)** adds ten labs. Trace a Qwen4 request, serve a small model on Linux and recover a local deployment. [Start Lab 01](series-06-infrastructure/01-trace/walkthrough.md) or [download the illustrated Series 6 ZIP](../downloads/SIU-AI-Gateway-S06-Illustrated.zip).

**[Series 7. AI Model Customization](series-07-lora/README.md)** adds eight projects on routing synthetic help desk tickets. Compare Qwen4 and D3-Nano, train a small LoRA adapter on your CPU, verify rollback and write a model card. [Download the separate Series 7 ZIP](../downloads/SIU-AI-Gateway-S07-Illustrated.zip) or [start the first walkthrough](series-07-lora/01-baselines/walkthrough.md). The original 15-project collection remains available below.

[Gateway setup](../README.md) · [Model guides](../model-guides/README.md) · [Test results and limits](TESTING.md) · [Download the repository ZIP](https://github.com/michaelbarkdoll/soc_documentation/archive/refs/heads/master.zip)

**[Download the illustrated student ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-Labs-Illustrated.zip)**. Extract it and open `START-HERE.html` for a searchable directory. Each project includes a walkthrough with screenshots and a **Solution** with the reasoning, code or worked example. Try a prediction first, then compare it with the solution. [PDF validation results](PDF-CHECKS.md) are listed by lab.

Choose from [15 illustrated walkthroughs](#choose-a-project). Each one shows where to start, what to look for on screen and what to submit. You can try every project offline without an API key.

**Prefer a chat interface?** [Lab 14. No-code automation with Hermes Desktop](14-hermes-desktop/README.md) takes 60–90 minutes. Check a weekly report, then optionally approve one click in a practice VM. For offline practice, extract the ZIP and double-click `API/labs/14-hermes-desktop/practice.html`. Skip the Python setup below.

**Learning Python?** Start with [Lab 1. Use a tutor](01-tutor/walkthrough.md). Follow the counter as it handles a score of 70, then repair the learner’s program. In [Lab 1A. Build a tutor](01a-build-a-tutor/walkthrough.md), you switch roles. You write three functions that decide what help a learner receives.

**Already comfortable with loops?** Try [Lab 3 for vectors](03-semantic-search/walkthrough.md) or [Lab 8 for graphs](08-navigator/walkthrough.md).

## Run your first Python lab

1. Install [Python](https://www.python.org/downloads/) 3.10 or newer with SQLite support. The main examples use the standard library. The optional container and supervised desktop activities have separate setup steps.
2. Extract the course ZIP from your instructor. Alternatively, at the [repository root](https://github.com/michaelbarkdoll/soc_documentation), choose **Code → Download ZIP**. Open the extracted folder containing `API` in a terminal. If you use Git, open your `soc_documentation` checkout instead.
3. Run the commands for your platform. Keep the entire `API/labs` folder together. Labs 01 through 13 share a launcher, gateway client and local web interface. [Lab 1A has its own commands](#start-lab-1a).

**Windows PowerShell**

```powershell
cd API/labs
py -3 --version
py -3 run.py 01
py -3 run.py 01 --test
py -3 run.py 01 --web
```

**macOS Terminal or Linux shell**

```bash
cd API/labs
python3 --version
python3 run.py 01
python3 run.py 01 --test
python3 run.py 01 --web
```

The tutor reports **3 of 6** passing examples in the deliberately faulty function. The separate test suite checks that the tutor detects the bug and should pass. Open the `http://127.0.0.1:…/` address printed by the last command. Leave the editor unchanged and choose **Run experiment**. Find the **At cutoff** row and compare the expected count with the actual count. Then expand **Load a sample input**, select **Second hint with history** and run again. Press **Ctrl+C** in your terminal when finished.

To switch projects, replace `01` with a two-digit number from `02` through `13`. For example, try `py -3 run.py 11 --text "rr 1"` on Windows or `python3 run.py 11 --text "rr 1"` on macOS or Linux. Compare the new schedule with the default `rr 2`. Lab 14 uses the [browser activity](14-hermes-desktop/walkthrough.md) for students.

### Start Lab 1A

From `API/labs`, run `cd 01a-build-a-tutor`. If that directory is missing from your ZIP, use the instructor’s course copy. Run the first two commands in your platform’s column.

| What to do | Windows PowerShell | macOS or Linux |
| --- | --- | --- |
| Check the supplied app | `py -3 tutor.py --test` | `python3 tutor.py --test` |
| Start the demo | `py -3 tutor.py` | `python3 tutor.py` |
| Start your version after completing the three stages | `py -3 tutor.py --build` | `python3 tutor.py --build` |

Open the printed address and check for **Demo / Offline**. Follow the [Lab 1A walkthrough](01a-build-a-tutor/walkthrough.md) to try the exercises, stop the server and edit `student.py`. Once the stage checks pass, use the last command and look for **Your build / Offline**. Press **Ctrl+C** to stop the server and use `cd ..` to return to `API/labs`.

## Choose a project

Choose **Illustrated walkthrough** for step-by-step instructions and screenshots. Choose the project title for the full assignment, tests and grading rubric. Time estimates include programming and evaluation. On GitHub, use **Download raw file** if an Office file has no preview.

### Applied programming

| Project | What you will do | Hours | Materials |
| --- | --- | --- | --- |
| [01. Use an AI programming tutor](01-tutor/README.md) | Trace a grade counter, compare two hints and fix a boundary error. | 3–5 | [Illustrated walkthrough](01-tutor/walkthrough.md) · [Solution](01-tutor/solution.md) · [Word](01-tutor/handout.docx) · [PDF](01-tutor/handout.pdf) · [Slides](01-tutor/instructor.pptx) |
| [1A. Build your own AI programming tutor](01a-build-a-tutor/README.md) | Decide which failure to show, adapt hints and check the numbers they cite. | 4–6 | [Illustrated walkthrough](01a-build-a-tutor/walkthrough.md) · [Solution](01a-build-a-tutor/solution.md) · [Word](01a-build-a-tutor/handout.docx) · [PDF](01a-build-a-tutor/handout.pdf) · [Slides](01a-build-a-tutor/instructor.pptx) |
| [02. Intelligent IT help desk](02-help-desk/README.md) | Route tickets, measure escalation errors and draft a reply from evidence. | 4–6 | [Illustrated walkthrough](02-help-desk/walkthrough.md) · [Solution](02-help-desk/solution.md) · [Word](02-help-desk/handout.docx) · [PDF](02-help-desk/handout.pdf) · [Slides](02-help-desk/instructor.pptx) |
| [03. Semantic search engine](03-semantic-search/README.md) | Compare keyword and vector search with mean reciprocal rank. | 4–6 | [Illustrated walkthrough](03-semantic-search/walkthrough.md) · [Solution](03-semantic-search/solution.md) · [Word](03-semantic-search/handout.docx) · [PDF](03-semantic-search/handout.pdf) · [Slides](03-semantic-search/instructor.pptx) |
| [04. Ask your database](04-ask-your-database/README.md) | Generate SQL, constrain it and check course totals against a reference. | 5–8 | [Illustrated walkthrough](04-ask-your-database/walkthrough.md) · [Solution](04-ask-your-database/solution.md) · [Word](04-ask-your-database/handout.docx) · [PDF](04-ask-your-database/handout.pdf) · [Slides](04-ask-your-database/instructor.pptx) |

### Application engineering

| Project | What you will do | Hours | Materials |
| --- | --- | --- | --- |
| [05. SIU knowledge assistant](05-knowledge/README.md) | Retrieve and rerank passages. Cite a source or abstain. | 8–12 | [Illustrated walkthrough](05-knowledge/walkthrough.md) · [Solution](05-knowledge/solution.md) · [Word](05-knowledge/handout.docx) · [PDF](05-knowledge/handout.pdf) · [Slides](05-knowledge/instructor.pptx) |
| [06. Computer vision and accessibility](06-vision/README.md) | Score a dialog transcription and test the reading order. | 6–10 | [Illustrated walkthrough](06-vision/walkthrough.md) · [Solution](06-vision/solution.md) · [Word](06-vision/handout.docx) · [PDF](06-vision/handout.pdf) · [Slides](06-vision/instructor.pptx) |
| [07. Automated code review and testing](07-code-review/README.md) | Measure defects and false alarms with syntax trees and model reviews. | 8–12 | [Illustrated walkthrough](07-code-review/walkthrough.md) · [Solution](07-code-review/solution.md) · [Word](07-code-review/handout.docx) · [PDF](07-code-review/handout.pdf) · [Slides](07-code-review/instructor.pptx) |
| [08. Campus navigator](08-navigator/README.md) | Convert directions into constraints and verify two shortest-path algorithms. | 8–12 | [Illustrated walkthrough](08-navigator/walkthrough.md) · [Solution](08-navigator/solution.md) · [Word](08-navigator/handout.docx) · [PDF](08-navigator/handout.pdf) · [Slides](08-navigator/instructor.pptx) |

### Advanced projects

| Project | What you will do | Hours | Materials |
| --- | --- | --- | --- |
| [09. Multi-agent research assistant](09-research/README.md) | Check conflicting evidence before writing a report on caching. | 12–18 | [Illustrated walkthrough](09-research/walkthrough.md) · [Solution](09-research/solution.md) · [Word](09-research/handout.docx) · [PDF](09-research/handout.pdf) · [Slides](09-research/instructor.pptx) |
| [10. AI reasoning benchmark](10-reasoning/README.md) | Run paired trials at three reasoning levels and score them independently. | 8–12 | [Illustrated walkthrough](10-reasoning/walkthrough.md) · [Solution](10-reasoning/solution.md) · [Word](10-reasoning/handout.docx) · [PDF](10-reasoning/handout.pdf) · [Slides](10-reasoning/instructor.pptx) |
| [11. Operating systems simulator](11-os-simulator/README.md) | Trace schedules and check a model’s claims against exact waiting times. | 12–18 | [Illustrated walkthrough](11-os-simulator/walkthrough.md) · [Solution](11-os-simulator/solution.md) · [Word](11-os-simulator/handout.docx) · [PDF](11-os-simulator/handout.pdf) · [Slides](11-os-simulator/instructor.pptx) |
| [12. Enterprise AI service platform](12-platform/README.md) | Implement queue, access, recovery and routing policies in a local service. | 20–40 | [Illustrated walkthrough](12-platform/walkthrough.md) · [Solution](12-platform/solution.md) · [Word](12-platform/handout.docx) · [PDF](12-platform/handout.pdf) · [Slides](12-platform/instructor.pptx) |
| [13. Computer use with Hermes and Holo4](13-hermes/README.md) | Validate proposed clicks and observe a supervised GUI action in a VM. | 8–12 | [Illustrated walkthrough](13-hermes/walkthrough.md) · [Solution](13-hermes/solution.md) · [Word](13-hermes/handout.docx) · [PDF](13-hermes/handout.pdf) · [Slides](13-hermes/instructor.pptx) |

### No-code automation

| Project | What you will do | Time | Materials |
| --- | --- | --- | --- |
| [14. No-code automation with Hermes Desktop](14-hermes-desktop/README.md) | Verify a report from fictional CSV data, review a file change and practice safe approval decisions. | 60–90 min plus 15–20 min optional | [Illustrated walkthrough](14-hermes-desktop/walkthrough.md) · [Solution](14-hermes-desktop/solution.md) · [Word](14-hermes-desktop/handout.docx) · [PDF](14-hermes-desktop/handout.pdf) · [Slides](14-hermes-desktop/instructor.pptx) |

Use the [sample tickets](14-hermes-desktop/requests.csv) and [local browser activity](14-hermes-desktop/practice.html). For a supervised desktop session, follow the [instructor setup](14-hermes-desktop/instructor.md).

## Compare with the live gateway

Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use the [access instructions](../README.md#23-list-the-models-your-key-can-use) to check which models your individual key can use. Run one example at a time from `API/labs`.

| Platform | Terminal | Local browser |
| --- | --- | --- |
| Windows | `py -3 run.py 01 --live` | `py -3 run.py 01 --web --live` |
| macOS or Linux | `python3 run.py 01 --live` | `python3 run.py 01 --web --live` |

Enter your key at the **hidden terminal prompt**. If `SIU_AI_KEY` is already set, the launcher uses it automatically. The browser form takes only experiment input. Never put a key into that form, a command argument, a file you commit, a screenshot or a submission. Use the supplied examples and fictional data. Live calls use your gateway budget and results can vary.

| Purpose | Model | Labs |
| --- | --- | --- |
| Generate, explain or review | [Qwen4-35B-A3B-128K](../model-guides/qwen4-35b-a3b-128k.md) | 01, 1A, 02, 04–12, 14 |
| Classify and route | [D3-Nano](../model-guides/d3-nano.md) | 02, 12 |
| Embed text | [Qwen3-Embedding-4B](../model-guides/qwen3-embedding-4b.md) | 03, 05, 09 |
| Rerank candidates | [Qwen3-Reranker-4B](../model-guides/qwen3-reranker-4b.md) | 05, 09, 12 |
| Interpret the synthetic dialog | [Holo4-27B](../model-guides/holo4-27b.md) | 06, 12, 13, 14 (optional) |

**Qwen4 supports `low`, `high` and `xhigh`.** Lab 10 compares them with three requests per task per trial. Start with `search 1`. In Lab 13, the runner only simulates a decision. Real desktop input requires the [separate supervised guest exercise](13-hermes/README.md#3-prepare-a-disposable-desktop).

## Teach and assess

- Each PowerPoint has speaker notes. Use the opening question for a prediction, demonstrate the local run and ask students to explain one mismatch before making a change.
- Distribute the illustrated Word or PDF handout alongside the Markdown guide. Use the guide's rubric to assess changes, reproducible tests and evidence. A convincing model response alone cannot establish correctness.
- Before class, run `py -3 verify.py` or `python3 verify.py` from this folder. This checks Labs 01–14 through the shared launcher without contacting SIU. Check [Lab 1A separately](#start-lab-1a) with `tutor.py --test`. Lab 14's optional instructor comparison is independent of Hermes Desktop. See [validation details](TESTING.md) for exact coverage, findings and remaining checks.

## Troubleshooting

- **Launcher missing** — Check that `run.py` is in the current directory. On Windows, use `python` in place of `py -3` if `python --version` reports a supported Python 3 release.
- **Browser cannot connect** — Keep the terminal running and use the exact address it printed. Each launch chooses a free local port.
- **Gateway unreachable** — Check campus or VPN access first. For HTTP 401 or 403, check your key and model access. For HTTP 429, let outstanding requests finish and check your budget.
- **Unexpected result** — Save the input, model, mode, observed output and an independent check. Omit secrets. Compare with the offline run and the lab's worked case before deciding what failed.
