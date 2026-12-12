# SIU AI Gateway Labs

[Gateway setup](../README.md) · [Model guides](../model-guides/README.md) · [Test results and limits](TESTING.md) · [Download the repository ZIP](https://github.com/michaelbarkdoll/soc_documentation/archive/refs/heads/master.zip)

Choose one of 14 projects, predict what should happen and run an example locally. Each guide includes a worked example, assignment, assessment rubric and extension.

**Prefer a chat interface?** [Lab 14. No-code automation with Hermes Desktop](14-hermes-desktop/README.md) takes 60–90 minutes. Check a weekly report, then optionally approve one click in a practice VM. For offline practice, extract the ZIP and double-click `API/labs/14-hermes-desktop/practice.html`. Skip the Python setup below.

**First visit?** Start with [Lab 01](01-tutor/README.md) if you know Python loops, [Lab 03](03-semantic-search/README.md) if you want to work with vectors or [Lab 08](08-navigator/README.md) if you have studied graphs. You can complete the offline portion of every project without a key.

## Run your first Python lab

1. Install [Python](https://www.python.org/downloads/) 3.10 or newer with SQLite support. The main examples use the standard library. The optional container and supervised desktop activities have separate setup steps.
2. At the [repository root](https://github.com/michaelbarkdoll/soc_documentation), choose **Code → Download ZIP**. Extract the ZIP, then open the extracted folder containing `API` and `ASA` in a terminal. If you use Git, clone the repository and open `soc_documentation` instead.
3. Run the commands for your platform. Keep the entire `API/labs` folder together. The numbered projects share a launcher, gateway client and local web interface.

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

The tutor reports **3 of 6** passing examples in the deliberately faulty function. The separate test suite checks that the tutor detects the bug and should pass. Open the `http://127.0.0.1:…/` address printed by the last command, expand **Load a sample input**, select **Second hint with history** and choose **Run experiment**. Press **Ctrl+C** in your terminal when finished.

Replace `01` with any lab number. To try a custom case from `API/labs`, run `py -3 run.py 11 --text "rr 1"` on Windows or `python3 run.py 11 --text "rr 1"` on macOS or Linux. Compare the new schedule with the default `rr 2`.

## Choose a project

Hours are estimates for the programming and evaluation work. Choose the project title for setup, code, tests and the rubric. On GitHub, use **Download raw file** if an Office file has no preview.

### Applied programming

| Project | What you will do | Hours | Materials |
| --- | --- | --- | --- |
| [01. AI programming tutor](01-tutor/README.md) | Debug a boundary error and design hints that leave the fix to the student. | 3–5 | [Word](01-tutor/handout.docx) · [PDF](01-tutor/handout.pdf) · [Slides](01-tutor/instructor.pptx) |
| [02. Intelligent IT help desk](02-help-desk/README.md) | Route tickets, measure escalation errors and draft a reply from evidence. | 4–6 | [Word](02-help-desk/handout.docx) · [PDF](02-help-desk/handout.pdf) · [Slides](02-help-desk/instructor.pptx) |
| [03. Semantic search engine](03-semantic-search/README.md) | Compare keyword and vector search with mean reciprocal rank. | 4–6 | [Word](03-semantic-search/handout.docx) · [PDF](03-semantic-search/handout.pdf) · [Slides](03-semantic-search/instructor.pptx) |
| [04. Ask your database](04-ask-your-database/README.md) | Generate SQL, constrain it and check course totals against a reference. | 5–8 | [Word](04-ask-your-database/handout.docx) · [PDF](04-ask-your-database/handout.pdf) · [Slides](04-ask-your-database/instructor.pptx) |

### Application engineering

| Project | What you will do | Hours | Materials |
| --- | --- | --- | --- |
| [05. SIU knowledge assistant](05-knowledge/README.md) | Retrieve and rerank passages. Cite a source or abstain. | 8–12 | [Word](05-knowledge/handout.docx) · [PDF](05-knowledge/handout.pdf) · [Slides](05-knowledge/instructor.pptx) |
| [06. Computer vision and accessibility](06-vision/README.md) | Score a dialog transcription and test the reading order. | 6–10 | [Word](06-vision/handout.docx) · [PDF](06-vision/handout.pdf) · [Slides](06-vision/instructor.pptx) |
| [07. Automated code review and testing](07-code-review/README.md) | Measure defects and false alarms with syntax trees and model reviews. | 8–12 | [Word](07-code-review/handout.docx) · [PDF](07-code-review/handout.pdf) · [Slides](07-code-review/instructor.pptx) |
| [08. Campus navigator](08-navigator/README.md) | Convert directions into constraints and verify two shortest-path algorithms. | 8–12 | [Word](08-navigator/handout.docx) · [PDF](08-navigator/handout.pdf) · [Slides](08-navigator/instructor.pptx) |

### Advanced projects

| Project | What you will do | Hours | Materials |
| --- | --- | --- | --- |
| [09. Multi-agent research assistant](09-research/README.md) | Check conflicting evidence before writing a report on caching. | 12–18 | [Word](09-research/handout.docx) · [PDF](09-research/handout.pdf) · [Slides](09-research/instructor.pptx) |
| [10. AI reasoning benchmark](10-reasoning/README.md) | Run paired trials at three reasoning levels and score them independently. | 8–12 | [Word](10-reasoning/handout.docx) · [PDF](10-reasoning/handout.pdf) · [Slides](10-reasoning/instructor.pptx) |
| [11. Operating systems simulator](11-os-simulator/README.md) | Trace schedules and check a model’s claims against exact waiting times. | 12–18 | [Word](11-os-simulator/handout.docx) · [PDF](11-os-simulator/handout.pdf) · [Slides](11-os-simulator/instructor.pptx) |
| [12. Enterprise AI service platform](12-platform/README.md) | Implement queue, access, recovery and routing policies in a local service. | 20–40 | [Word](12-platform/handout.docx) · [PDF](12-platform/handout.pdf) · [Slides](12-platform/instructor.pptx) |
| [13. Computer use with Hermes and Holo4](13-hermes/README.md) | Validate proposed clicks and observe a supervised GUI action in a VM. | 8–12 | [Word](13-hermes/handout.docx) · [PDF](13-hermes/handout.pdf) · [Slides](13-hermes/instructor.pptx) |

### No-code automation

| Project | What you will do | Time | Materials |
| --- | --- | --- | --- |
| [14. No-code automation with Hermes Desktop](14-hermes-desktop/README.md) | Verify a report from fictional CSV data, review a file change and practice safe approval decisions. | 60–90 min plus 15–20 min optional | [Word](14-hermes-desktop/handout.docx) · [PDF](14-hermes-desktop/handout.pdf) · [Slides](14-hermes-desktop/instructor.pptx) |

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
| Generate, explain or review | [Qwen4-35B-A3B-128K](../model-guides/qwen4-35b-a3b-128k.md) | 01, 02, 04–12, 14 |
| Classify and route | [D3-Nano](../model-guides/d3-nano.md) | 02, 12 |
| Embed text | [Qwen3-Embedding-4B](../model-guides/qwen3-embedding-4b.md) | 03, 05, 09 |
| Rerank candidates | [Qwen3-Reranker-4B](../model-guides/qwen3-reranker-4b.md) | 05, 09, 12 |
| Interpret the synthetic dialog | [Holo4-27B](../model-guides/holo4-27b.md) | 06, 12, 13, 14 (optional) |

**Qwen4 supports `low`, `high` and `xhigh`.** Lab 10 compares them with three requests per task per trial. Start with `search 1`. In Lab 13, the runner only simulates a decision. Real desktop input requires the [separate supervised guest exercise](13-hermes/README.md#3-prepare-a-disposable-desktop).

## Teach and assess

- Each PowerPoint has speaker notes. Use the opening question for a prediction, demonstrate the local run and ask students to explain one mismatch before making a change.
- Distribute the two-page Word or tagged PDF handout alongside the Markdown guide. Use the guide's rubric to assess changes, reproducible tests and evidence. A convincing model response alone cannot establish correctness.
- Before class, run `py -3 verify.py` or `python3 verify.py` from this folder. This checks all 14 projects without contacting SIU. Lab 14's optional instructor comparison is independent of Hermes Desktop. See [validation details](TESTING.md) for exact coverage, findings and remaining checks.

## Troubleshooting

- **Launcher missing** — Check that `run.py` is in the current directory. On Windows, use `python` in place of `py -3` if `python --version` reports a supported Python 3 release.
- **Browser cannot connect** — Keep the terminal running and use the exact address it printed. Each launch chooses a free local port.
- **Gateway unreachable** — Check campus or VPN access first. For HTTP 401 or 403, check your key and model access. For HTTP 429, let outstanding requests finish and check your budget.
- **Unexpected result** — Save the input, model, mode, observed output and an independent check. Omit secrets. Compare with the offline run and the lab's worked case before deciding what failed.
