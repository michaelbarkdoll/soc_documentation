# Series 2 test record

[Series guide](README.md) · [Setup and cleanup](SETUP.md) · [Glossary](GLOSSARY.md) · [PDF accessibility checks](PDF-CHECKS.md)

## What was tested on December 12, 2026

Ten n8n workflows ran against fictional help desk tickets. We tested each starter, the corrected offline example, an intentionally bad input and a live SIU model task. Lab 10 also ran a second time against the same local records. No workflow was published in n8n. The outbox lists approved drafts locally and cannot send mail.

The live and browser results below cover fresh extractions of a **preflight ZIP**. Its SHA-256 digest was `4166d820bb1ddbd7d931c08854e73dfeb17534690868ddb076d1fdda31503741`. This digest identifies the test archive only. A second round exercised the illustrated package after adding offline HTML. The 55 files used to run and test the workflows remained identical across the two archives.

**Pending checks are excluded from pass totals.** The browser checks, command-line runs and installation checks have separate results. The [PDF record](PDF-CHECKS.md) covers the handouts.

## Setup and test environments

All three systems used Node.js 24.15.0, npm 11.12.1 and n8n 2.50.9. Each imported 20 inactive workflows into a fresh editor profile. Automated executions used temporary profiles and separate local review databases.

| Environment | Python | Installation and import | Desk tests | n8n command-line results |
| --- | --- | --- | --- | --- |
| Windows build 26300, native PowerShell | 3.14.5 | Installed into an empty user folder, checked versions and loaded profile `fresh` | 7/7 | 41/41 |
| WSL 2, Ubuntu 22.04.3 LTS | 3.10.12 | Cache-assisted installation, version check and clean imports | 7/7 | 41/41 after a targeted retry |
| VirtualBox 7.2.8, Ubuntu 24.04.5 LTS | 3.12.3 | Staged Linux dependencies, version check and clean imports | 7/7 | 41/41 after a targeted retry |

- **Windows.** The pinned installer added 2,270 packages. npm printed dependency warnings. The version check and workflow import succeeded.
- **WSL.** Direct requests to npm and SIU timed out. The installer ran in an empty dependency directory with a prepared npm cache, lock file and Linux native packages. The platform runs used a private Linux runtime.
- **VirtualBox.** The separate Linux guest reached npm and SIU. The WSL installation had used more memory than the guest had available. We staged the pinned Linux dependencies, supplied the cache and reran the installer and version check.
- **Scope.** The Linux installation checks used previously downloaded packages. A clean download from npm in either Linux environment remains unverified. The macOS instructions have not been tested on a Mac.

## Per-lab workflow results

The logs show **41 of 41 distinct n8n cases per platform**. The number of nodes visited matched across platforms for every corresponding case. Each platform column shows successful cases out of required cases. Labs 01–09 have four cases each. Lab 10 has a fifth case for replay. A passing starter reached **Result**. This check allows the deliberate issue in each starter. Only the corrected workflow is scored against the expected answers in each lab’s `tests/check.py`.

| Lab | Windows | WSL | VM | Corrected offline result and fault check | Live SIU task |
| --- | --- | --- | --- | --- | --- |
| [01 · Models](01-models/walkthrough.md) | 4/4 | 4/4 | 4/4 | Three IDs permit a question for T101. Two IDs stop it. | Discover models and ask Qwen4 a question. |
| [02 · Chat](02-chat/walkthrough.md) | 4/4 | 4/4 | 4/4 | The complete response has 71 tokens. The 66-token sample ends early and goes on hold. | Map the text, model, finish reason and token count. |
| [03 · CSV](03-csv/walkthrough.md) | 4/4 | 4/4 | 4/4 | Four rows include two printing tickets. An empty request on T103 blocks the summary. | Summarize the four tickets in one request. |
| [04 · Validation](04-validate/walkthrough.md) | 4/4 | 4/4 | 4/4 | The valid object passes. Broken JSON produces `invalid_json` and a blank summary. | Extract a structured record for T102. |
| [05 · Routing](05-route/walkthrough.md) | 4/4 | 4/4 | 4/4 | At a cutoff of 0.8, T102 goes to network and T104 goes to review. | Use D3-Nano to score clarity and choose a route. |
| [06 · Retry](06-retry/walkthrough.md) | 4/4 | 4/4 | 4/4 | Three distinct tickets take four attempts. A second simulated 429 holds T102. | Write a handoff from the batch results. |
| [07 · FAQ](07-faq/walkthrough.md) | 4/4 | 4/4 | 4/4 | Shortlist index 1 selects F2. Index 9 withholds both citation and passage. | Embed the question and FAQ cards, rerank the shortlist and recover F2. |
| [08 · Review](08-review/walkthrough.md) | 4/4 | 4/4 | 4/4 | A practice approval lists T102. A rejection leaves the local outbox empty. | Draft a reply using F2. The automated reviewer rejects it. |
| [09 · Weekly report](09-weekly/walkthrough.md) | 4/4 | 4/4 | 4/4 | Two printing, one network and one other match four rows. A proposed total of five is held. | Draft a weekly summary from the counts. |
| [10 · Replay](10-replay/walkthrough.md) | 5/5 | 5/5 | 5/5 | Four drafts on intake, zero new drafts on replay. Removing T104’s review blocks intake. | Suggest an audit check for the recorded outcomes. |

**Capstone evidence.** The verifier compared both saved ledger states for equality. Each had four unique IDs, with T101, T102 and T103 in the outbox and T104 rejected. The list of rejected items found in the outbox was empty. The separate live test starts from an empty ledger. The [student exercise](10-replay/walkthrough.md) keeps the ledger after replay to observe a live audit with zero new drafts.

**Desk evidence.** The seven [desk tests](test_desk.py) check persistence after reopening, conflicting decisions, rejection, invalid IDs and fields, reset isolation, repeated intake and HTTP submission with readback. They use temporary databases.

## Browser checks

These checks used the n8n editor with offline examples. The browser exercise covers the diagram and visible results. The error and live coverage in the table above comes from real n8n command-line executions. A scripted review decision is counted separately from a person submitting a waiting form.

| Editor host and source | Result |
| --- | --- |
| Windows, initial local workflows | All ten ran. Lab 08 paused for a human rejection and Lab 10 completed a second intake. |
| Windows, fresh preflight extraction | All ten ran. The weekly report matched all four rows. Replay created zero drafts and left T104 out of the three approved IDs. |
| WSL Ubuntu, fresh preflight extraction | All ten ran and Lab 10 completed the replay. |
| VirtualBox Ubuntu, fresh preflight extraction | All ten ran. Replay created zero new drafts. Four remained on file, three approved and T104 rejected. |

A Windows browser reached both Linux editors. The local ledgers in WSL and VirtualBox started empty and contained identical records after replay, including the same rejected ID. Both had exactly three approved IDs in the local outbox.

Lab 09 used **Select trigger node → From Run once**. The schedule is set to Monday at 09:00 in `America/Chicago`. No automatic weekly execution was observed or counted. The [Lab 08 walkthrough](08-review/walkthrough.md) shows the separate form rejection.

## Live gateway evidence and limits

The test runner restricted each task to the expected SIU routes. Both Linux installations executed their workflows in Linux. A private test connection carried their requests to the campus-connected Windows host, which supplied authentication in memory and made the HTTPS calls. The live results therefore cover model responses through that host. Direct authenticated requests from the Linux guests remain unverified. Students need campus or VPN access **from the computer running n8n**.

| Method and route on `https://api.cs.siu.edu` | Lab | Observed service |
| --- | --- | --- |
| `GET /v1/models` | 01 | The account catalog included the requested Qwen4 ID. |
| `POST /v1/chat/completions` | 01–04, 06, 08–10 | `Qwen4-35B-A3B-128K` |
| `POST /v1/decisions` | 05 | `D3-Nano` |
| `POST /v1/embeddings` | 07 | `Qwen3-Embedding-4B` |
| `POST /v1/rerank` | 07 | `Qwen3-Reranker-4B` |

The first live runs of WSL Lab 04 and VirtualBox Lab 01 encountered **HTTP 429** on Qwen4 chat. After a pause, each affected lab ran individually from the unchanged extraction. Both retries returned HTTP 200 and passed the lab assertions. Lab 01 repeated discovery before chat. These were real rate limits, separate from the synthetic error in Lab 06.

Automated checks validate response structure, expected branches and specific output fields. A person still needs to check generated wording against the source tickets. The runner uses a temporary credential marker in n8n and a local test relay. Check your own editor credential separately.

## Reproduce the checks

Open `API/labs/series-02-n8n` in the extracted folder and follow [setup](SETUP.md). The commands below use the public launchers. Install once, check the tool versions, then use a previously unused profile name for the import. The offline checks do not require a gateway key.

| Task | Native Windows PowerShell | Ubuntu, including WSL |
| --- | --- | --- |
| Install | `py -3 studio.py --install` | `python3 studio.py --install` |
| Check versions | `py -3 studio.py --check` | `python3 studio.py --check` |
| Import 20 workflows | `py -3 studio.py --load --profile fresh` | `python3 studio.py --load --profile fresh` |
| Test the desk | `py -3 -B -m unittest -v test_desk` | `python3 -B -m unittest -v test_desk` |
| Run all starters | `py -3 verify.py --case starter` | `python3 verify.py --case starter` |
| Run all offline, fault and replay checks | `py -3 verify.py` | `python3 verify.py` |
| Start the desk for browser checks | `py -3 desk.py` | `python3 desk.py` |
| Open the imported editor in another terminal | `py -3 studio.py --profile fresh` | `python3 studio.py --profile fresh` |

The preflight Linux runs used profile `s02-rec1` with `--port 56285` in WSL and `--port 56288` in VirtualBox. The public launcher defaults to port 5678. The test runner starts its own temporary desk. You only need a separately running desk for the browser exercises that use it.

**Live checks require permission and campus access.** The combined test used the equivalent of `verify.py --live` with private authentication. That option runs all solved offline and fault cases, replay and the ten live tasks. The two targeted reruns used `verify.py --case live --lab 04` in WSL and `verify.py --case live --lab 01` in the VM. For an individual live task, prefix the command with `py -3` or `python3` and use the hidden prompt in a private terminal. Keep the key out of commands, workflow files, screenshots, logs and submissions. Stop on a rate limit.

## Earlier labs and release checks

On Windows, WSL and the Linux VM, the earlier `API/labs/verify.py` suite passed all 14 numbered labs with 126 unit tests and 77 local web inputs. The separate `API/labs/01a-build-a-tutor/tutor.py --test` suite passed 16 tests on each platform. These results are independent of the Series 2 totals.

### Illustrated package

We extracted the illustrated candidate separately on each host. Its test digest was `048a55354e11bb3a636477b0837e101c44f33dba87d8c6d5d5974f256c751626`. The archive contained 190 files, 36 HTML pages, 24 different screenshots and 1,333 local references. The package checker followed the links and fragments and compared extracted materials with their sources. Subsequent handout corrections and the dated evidence change the ZIP hash. Use the [per-file record](PDF-CHECKS.md) for the exact handouts and decks.

| Fresh illustrated extraction | Version check | Inactive import | Desk | Starters | Corrected offline | Faults | Lab 10 replay |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Windows PowerShell | Pass | 20/20 | 7/7 | 10/10 | 10/10 | 10/10 | Pass |
| WSL Ubuntu | Pass | 20/20 | 7/7 | 10/10 | 10/10 | 10/10 | Pass |
| VirtualBox Ubuntu | Pass | 20/20 | 7/7 | 10/10 | 10/10 | 10/10 | Pass |

For this repeat we ran the version check, import, desk tests, starter tests and offline tests from the command table above. No live calls were repeated for editorial changes. Compare the released branch with the [GitHub Actions offline runs](https://github.com/michaelbarkdoll/soc_documentation/actions/workflows/series-02-n8n.yml). Each run checks a specific commit. A local test result does not establish that a hosted job ran.
