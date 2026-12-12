# Series 4 validation record

[Series overview](README.md) · [PDF and Office checks](PDF-CHECKS.md) · [Offline verification](verify.py) · [CI workflow](https://github.com/michaelbarkdoll/soc_documentation/actions/workflows/series-04.yml)

**December 12, 2026.** These exercises use a fictional handbook. We tested the extracted student files, with no personal records and no third-party model provider. This record distinguishes a completed measurement from a correct answer. In Lab 01 the unaided model matched none of the reference phrases. That is a useful baseline, not evidence that the model knew the policy.

## Test matrix

All three environments used CPython 3.12.16, chromadb 1.5.5 and pypdf 6.8.0. Each completed offline run covers ten reference experiments, 42 solved rule cases, both web form choices in every lab, per-lab failure checks, and HTTP 403 and 400 responses on each local server. “UI” here means the actual loopback HTTP form, including its token, action, output headings, table, trace and response status.

| Environment | Fresh setup | Offline and error cases | Form submissions | Live SIU |
| --- | --- | --- | --- | --- |
| Windows PowerShell on Windows | Passed | 10/10 | 20/20 | 10/10, first cases |
| Ubuntu 22.04.3 on WSL 2 | Passed | 10/10 | 20/20 | 10/10, changed cases via Windows transport |
| Ubuntu 24.04.5 in a separate VirtualBox 7.2.8 guest | Passed | 10/10 | 20/20 | 10/10, first cases over guest NAT |

The illustrated ZIP passed a fresh Windows installation, the full offline suite and all ten live tasks. The release candidate with the illustrated guides, slides, source and handouts has SHA-256 `174b69f731639634de8e71ab614dace6e13925d76c7b3e209a5fb431fa3b909f`. It predates the validation logs. This hash identifies the tested candidate, not the final download. The build checks all 76 runtime inputs against a frozen manifest before writing the distribution.

After live testing, we corrected a heading in every Word handout and re-exported the PDFs. We also added these test records and refreshed the offline navigation. All executable files, fixtures, source documents used by the assistant, walkthrough screenshots and held-out data match the tested candidate. The separate [accessibility record](PDF-CHECKS.md) identifies the final teaching files by hash.

We also operated all ten offline applications in a browser on Windows, selected both buttons and captured 20 result views. The capstone images exclude individual questions. Linux UI tests used HTTP requests, without a native desktop browser. No local macOS test is claimed.

### Student editing check on Windows

We extracted the illustrated package with validation records into a fresh path containing spaces. Using the same Windows interpreter, we ran each original starter with `python run.py NN --student --test` and checked that the incomplete rule stopped the test. We also confirmed that `python run.py NN --live` with no key and a closed input pipe stopped before making a request. The demo passed with `python run.py NN --test`. In this disposable copy only, we then replaced the contents of each `starter.py` with its worked `solved.py`. All ten passed `python run.py NN --student --test` and `python run.py NN --student --change`. Replace `NN` with the two-digit lab number.

Lab 09 illustrates an important distinction. Our initial extra test expected an incomplete deletion rule to fail on the first edition. The first edition requires no deletions. We corrected the test to expect the original edition to open and the incomplete rule to stop `--student --change`. Both checks passed. We also repeated the 16-request privacy audit against the packaged files.

In another fresh Windows extraction we ran `verify.py` with the key removed. A process-local Python audit hook monitored DNS lookups, binds, connections and datagram sends. All 120 observed socket events were local. This measures the Python socket layer only. It does not cover package installation or native libraries that bypass Python sockets.

### Live observations by lab

| Task | Windows, first case | WSL, changed case | VirtualBox, first case |
| --- | --- | --- | --- |
| 01. Unaided Qwen4 | 0/2 matches | 0/3 matches | 0/2 matches |
| 02. Summary facts | 3/3 facts present | 4/4 facts present | 3/3 facts present |
| 03. Chunk boundaries | 5 windows, 1 complete | 7 windows, 2 complete | 5 windows, 1 complete |
| 04. Chroma reopen | 4 records, 2,560 values, no rebuild | 4 records after rebuild, 2,560 values | 4 records, 2,560 values, no rebuild |
| 05. Recall by method | k=1, keyword 0.667, dense 1, hybrid 1 | k=2, all three 1 | k=1, keyword 0.667, dense 1, hybrid 1 |
| 06. Reranking | LOAN@1 first | ROOM@1 first | LOAN@1 first |
| 07. Citations | 1 supported citation | 1 refusal | 1 supported citation |
| 08. Access | Student, 1 answer, 0 leaks | Staff, 2 answers, 0 leaks | Student, 1 answer, 0 leaks |
| 09. Revisions | 4 active, 0 stale | 3 active, 2 removed, 0 stale | 4 active, 0 stale |
| 10. Held-out | k=1, recall 1, 3/3, 2 declines, 0 leaks | k=3, recall 1, 3/3, 2 declines, 0 leaks | k=1, recall 1, 3/3, 2 declines, 0 leaks |

For Lab 10, citation support is verified answers divided by answers given. Declines are counted separately. Mean recall excludes questions without a reference passage. Zero leaks means zero unauthorized passages in returned results **and** zero in model evidence. Each answer has an exact quotation, an allowed source, the current version and the expected fact. The updated loan answer uses LOAN@2. Withdrawn or unauthorized evidence cannot support an answer. The test questions and labels reside in separate files. Labels enter only after generation. Repeat runs are regression checks on the same five cases.

### Gateway and failure checks

- The campus gateway returned all three expected models at `https://api.cs.siu.edu/v1/models`. Small probes verified `/v1/embeddings` with Qwen3-Embedding-4B (2,560 dimensions), `/v1/rerank` with Qwen3-Reranker-4B and `/v1/chat/completions` with Qwen4-35B-A3B-128K at low reasoning effort. The live exercises checked actual route calls, not just catalog entries.
- Lab 08 uses a synthetic role, a permission filter on both search paths and an audit before the answer request. We replayed 16 outgoing request bodies across the student and held-out exercises. None contained the restricted record ID or text. Independent tests introduced a mock leak, verified both counters, blocked generation, rejected four invalid citations and rejected unknown or widened roles.
- Early unpaced runs failed on several live forms. The initial form error did not identify a cause for every failure. A separate VM retry confirmed HTTP 429 at the final capstone request. The revised client respects a numeric Retry-After value up to 120 seconds, otherwise uses bounded delays of 15, 35 and 60 seconds when a usable header is absent. It stops on longer requested waits. Fourteen mocked retry and error scenarios passed. In WSL a rate-limited Lab 07 request recovered and the unsupported question was declined. No failed request was replaced with offline output.
- Direct WSL connections to SIU timed out despite successful DNS resolution. A test-only private stream carried WSL’s encrypted traffic through the Windows host to `api.cs.siu.edu:443`. The WSL client still performed TLS, hostname and certificate verification, sent the actual requests and parsed the responses. **Direct WSL networking remains unverified.** The adapter is absent from student code. On a network with this limitation, use native Windows or a Linux host with a working campus connection.
- The Linux package setup first missed a required Linux wheel for uvloop when collecting packages on Windows. Rebuilding the cache with the correct wheel and reinstalling in a fresh environment resolved it. The guest used a separate Ubuntu image and local ephemeral work folders.

## Reproduce the checks

Extract the ZIP and start in `API/labs/series-04-rag`. Use the [setup notes](README.md) for the CPython prerequisite. We set up fresh environments using the following commands. Substitute the installed Python 3.12 interpreter for the first line as needed.

**PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -X utf8 -B verify.py
.\.venv\Scripts\python.exe -X utf8 -B verify.py --live
```

**WSL or Ubuntu guest**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --no-index --find-links="$WHEELS" --only-binary=:all: -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python -X utf8 -B verify.py
.venv/bin/python -X utf8 -B verify.py --live --change
.venv/bin/python -X utf8 -B verify.py --live
```

`WHEELS` is a prepared local package directory matching Python and the operating system. For an online install, omit `--no-index --find-links="$WHEELS"`. Use just one live command. WSL took the changed branch and the guest took the first branch. During testing, a private operator wrapper spaced live requests by five seconds on Windows and six seconds on Linux. It called the same test runner. Credentials entered through a private process environment or an input pipe. The supported interactive route asks for the key without echoing it. Do not put it in a command or repository file.

For a single check, append `--only 7` to the verification command. For the isolated example run `python run.py 07 --test` with the environment’s Python. The full suite reads the held-out inputs. During development restrict the run to `--only 1 2 3 4 5 6 7 8 9` and freeze your work before running Lab 10.

## Regression checks outside Series 4

From `API/labs` on Windows with CPython 3.14.5, `python -X utf8 -B verify.py` passed 126 tests and 77 form inputs in the original 14 labs. From `01a-build-a-tutor`, `python -X utf8 -B tutor.py --test` passed 16 additional tests. The separate Series 4 CI workflow runs the offline checks on Windows, Ubuntu and macOS without a gateway key. Consult the linked workflow for actual hosted results.
