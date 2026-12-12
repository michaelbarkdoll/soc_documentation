# Series 3 test record

[Student guide](README.md) · [PDF and Office checks](PDF-CHECKS.md) · [Offline and live test runner](verify.py) · [Hosted checks](https://github.com/michaelbarkdoll/soc_documentation/actions/workflows/series-03.yml)

## Results on December 12, 2026

The first column for each system covers the installed environment, solved and starter commands, unit tests, three offline scenarios, three valid local browser submissions and two invalid form requests. The second column covers a live request through the same form handler and rejection of a repeated submission. We used the supplied synthetic examples only.

| Project | Unit tests | Windows offline | Windows live | WSL offline | WSL live | VM offline | VM live |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| [01. Connect a course assistant to SIU Qwen4](01-connect/walkthrough.md) | 5 | Pass | Pass | Pass | Pass | Pass | Pass |
| [02. Compare prompts and streamed replies](02-messages/walkthrough.md) | 5 | Pass | Pass | Pass | Pass | Pass | Pass |
| [03. Validate a typed course request](03-requests/walkthrough.md) | 5 | Pass | Pass | Pass | Pass | Pass | Pass |
| [04. Check prerequisites with a read-only tool](04-tools/walkthrough.md) | 7 | Pass | Pass | Pass | Pass | Pass | Pass |
| [05. Split a catalog and label the sources](05-documents/walkthrough.md) | 4 | Pass | Pass | Pass | Pass | Pass | Pass |
| [06. Retrieve, rerank and cite courses](06-search/walkthrough.md) | 5 | Pass | Pass | Pass | Pass | Pass | Pass |
| [07. Build a course-checking graph](07-graph/walkthrough.md) | 5 | Pass | Pass | Pass | Pass | Pass | Pass |
| [08. Ask for a missing course code](08-routing/walkthrough.md) | 5 | Pass | Pass | Pass | Pass | Pass | Pass |
| [09. Restore two sessions from SQLite](09-memory/walkthrough.md) | 5 | Pass | Pass | Pass | Pass | Pass | Pass |
| [10. Pause a plan for human review](10-approval/walkthrough.md) | 5 | Pass | Pass | Pass | Pass | Pass | Pass |
| [11. Trace a failed catalog lookup](11-debug/walkthrough.md) | 5 | Pass | Pass | Pass | Pass | Pass | Pass |
| [12. Resume and approve a course plan](12-capstone/walkthrough.md) | 5 | Pass | Pass | Pass | Pass | Pass | Pass |

The suite has 61 unit tests. Labs 10 and 12 also exercise the separate keyboard review program with two decisions, an edit followed by approval and a rejection. Labs 09 and 12 write SQLite checkpoints in a child process that exits before another graph opens the database. A missing thread and a thread without a pending review both have safe outcomes. The capstone checks that approving A leaves B unchanged.

## What we ran

| System | Interpreter and dependencies | Setup |
| --- | --- | --- |
| Native Windows 11 build 26300, PowerShell 7.7.0 | CPython 3.12.16, pip 26.2.2, SQLite 3.53.1 | Expanded each ZIP using Expand-Archive. Created and activated a clean environment with an installed Python 3.12 interpreter. Installed from PyPI. |
| Ubuntu 22.04.3 in WSL 2 | CPython 3.12.16, pip 26.3.1, SQLite 3.55.0 | Used a verified Python distribution and local wheel cache. Direct HTTPS timed out. Live comparisons used a temporary SIU-only loopback connection through the Windows host. Standard end-to-end HTTPS certificate validation remained enabled. |
| Ubuntu 24.04.5 on VirtualBox 7.2.8 | CPython 3.12.16, pip 26.3.1, SQLite 3.55.0 | Separate Ubuntu guest, local wheel cache, direct SIU HTTPS over NAT. The guest had its own virtual disk. |

The [48 pinned packages](requirements.txt) include LangChain 1.6.0, langchain-core 1.9.4, langchain-openai 1.8.9, langchain-text-splitters 1.2.0, LangGraph 1.3.3, langgraph-checkpoint-sqlite 3.2.0 and Pydantic 2.14.4. Linux used the same versions from local wheels downloaded via Windows with `PIP_NO_INDEX=1` and `PIP_FIND_LINKS` pointing to that cache during installation. WSL’s temporary interpreter had to be restaged after idle shutdown. Its subsequent clean installation passed.

We extracted fresh copies in all three environments. Windows ran live checks on the first archive and repeated offline checks on the illustrated and revised handout archives. WSL and the VM ran the illustrated candidate. We compared all 77 runtime files, including the pins, lessons and fixtures, byte for byte against the final materials. Live calls were limited to one pass per system. We updated the handout layout and verification records after these tests. The final download includes its own SHA-256 manifest.

| Test archive | SHA-256 |
| --- | --- |
| Windows live | `3ee8adad1c74700188351ff079cde024252df1ba4a8f40579f02b859741fdb4c` |
| Illustrated candidate, all three systems | `7fe8915057a3454518f6e02bf25a39ed8904861ce6b56853399e39478cf9a5a9` |
| Revised handouts, Windows offline | `4f42d5ae2555e5838ad01c8253d92f7df3f7d0c81bd841931dff27da8c77b556` |

### Windows PowerShell

Run from the extracted folder. On the test machine the full installed Python 3.12 executable path took the place of `py -3.12`.

```powershell
cd API/labs/series-03-langchain
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
python verify.py --ui
python run.py --models
python verify.py --live
```

### WSL and the Linux VM

```bash
cd API/labs/series-03-langchain
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python verify.py --ui
.venv/bin/python verify.py --live
```

To investigate one exercise, add `--lab 04` to either test command. Live mode reads `SIU_AI_KEY` in memory or prompts privately. It never prints an authorization header. No gateway key is configured for CI.

## SIU route evidence

- The authenticated Windows `GET /v1/models` check listed `Qwen4-35B-A3B-128K`, `Qwen3-Embedding-4B` and `Qwen3-Reranker-4B`. The client uses `https://api.cs.siu.edu/v1`.
- `POST /v1/chat/completions` served both ordinary and streamed replies with low reasoning effort. The tool probe bound only `check_prerequisite`. Qwen4 returned one native call for CS301 with CS101 completed. The deterministic local lookup returned Blocked with CS201 missing. No simulated tool was used for that live test.
- `POST /v1/embeddings` produced 2,560 numbers per vector in the two-text check. `POST /v1/rerank` ranked the SQL record above a design record. Lab 06 checks the actual three-candidate ranking, quote and citation.
- The live runs test request handling and visible outcomes. Wording can vary and a nonempty reply does not establish factual accuracy. The student compares every claim with catalog evidence.

## Additional checks and limits

The Windows browser exercised all 36 offline case selections and supplied the screenshots. The Linux checks ran the real HTTP server, submitted forms and inspected responses. They do not establish how a Linux desktop browser or a screen reader presents each page. Windows checks also applied the published solution edits on temporary copies and reproduced the 36 reference results. The Lab 03 pre-edit handout command was corrected to exercise the malformed input and the PDF was regenerated.

The original collection also passed `python verify.py` from `API/labs` and `python 01a-build-a-tutor/tutor.py --test`. That was 126 tests and 77 form inputs plus 16 tutor tests in Windows Python 3.14.5, WSL Python 3.10.12 and Ubuntu VM Python 3.12.3. The separate Series 3 CI workflow runs the offline suite on Python 3.12 on Windows, Ubuntu and macOS. Check the linked run for the exact revision of interest.
