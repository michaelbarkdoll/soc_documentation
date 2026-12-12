# Series 6 test record

[Series guide](README.md) · [Offline runner](verify.py) · [Linux setup](stack/README.md) · [PDF checks](PDF-CHECKS.md) · [Hosted workflow](https://github.com/michaelbarkdoll/soc_documentation/actions/workflows/s06-offline.yml)

**December 12, 2026.** On each of three systems, we ran the offline examples and direct SIU tasks for all ten labs. The seven labs with service activities also exercised the Linux sandbox from each client.

## Coverage by lab

Each fraction counts client systems with a recorded result. An offline result includes setup, normal use, one changed input, a handled fault, local web responses, starter and reference checks, and the lab test suite. A direct result includes the expected SIU answer and a successful response. A stack result covers a real service on the shared Linux host. N/A means the lab has no stack command and contributes no stack pass.

| Lab | Offline and UI | Direct SIU | Service activity | Stack |
| --- | --- | --- | --- | --- |
| [01. Trace a Qwen4 request](01-trace/walkthrough.md) | 3/3 | 3/3 | Direct SIU only | N/A |
| [02. Package a non-root client](02-client/walkthrough.md) | 3/3 | 3/3 | Container and SIU | 3/3 |
| [03. Compare a proxy alias with a direct call](03-proxy/walkthrough.md) | 3/3 | 3/3 | Direct and alias | 3/3 |
| [04. Serve a small model with vLLM](04-vllm/walkthrough.md) | 3/3 | 3/3 | CPU vLLM and SIU | 3/3 |
| [05. Route chat and embedding requests](05-routing/walkthrough.md) | 3/3 | 3/3 | Alias and embedding | 3/3 |
| [06. Recover a queue after a timeout or 429](06-queue/walkthrough.md) | 3/3 | 3/3 | Direct SIU only | N/A |
| [07. Limit concurrent work and fallback requests](07-limits/walkthrough.md) | 3/3 | 3/3 | Direct SIU only | N/A |
| [08. Read a redacted operations dashboard](08-dashboard/walkthrough.md) | 3/3 | 3/3 | Redacted local probes | 3/3 |
| [09. Diagnose a broken Compose deployment](09-deploy/walkthrough.md) | 3/3 | 3/3 | Local repair | 3/3 |
| [10. Roll back and verify recovery](10-rollback/walkthrough.md) | 3/3 | 3/3 | Rollback and paired SIU | 3/3 |

### Browser and ZIP checks

We ran the student code from fresh copies on all three systems again after adding the offline HTML guides and Git attributes. This included all 30 normal, changed-input and handled-error exercises, the web endpoints and the local test runner. The Windows, WSL and VirtualBox clients used the same 55 runtime files as the live campaign. WSL cleared a temporary extraction between sessions on an earlier attempt. Extracting and testing in the same session resolved that setup problem.

We also used Chrome on Windows to operate the three sets of Python web servers. WSL used loopback forwarding. The separate Ubuntu guest used an SSH tunnel bound to loopback. Each lab opened at **Predict the outcome**. We selected **Run fixture**, **Change one input** and **Try a fault** in order. All 120 views rendered, the active button matched each action and the result fields agreed across systems. We checked for horizontal overflow at the tested browser width.

The temporary browser harness used separate loopback ports so the tests could run together. The student instructions use one lab at a time on port 18630. The first browser session stalled after Lab 01. We reconnected and verified the full set. We repeated a Windows-only test harness shutdown after a timing issue, confirmed a clean exit and checked that its temporary listeners had closed.

## Test environments

The client runs came from fresh extractions of a Series 6 test ZIP. We checked the executable sources, configurations and fixtures against the release source tree. Adding the evidence pages and packaging the final documents changes the archive hash. This record identifies the tested programs independently of the surrounding documents.

| Client | Environment | OS or kernel release | Python | Model check time |
| --- | --- | --- | --- | --- |
| Windows | Windows 11, Windows PowerShell 5.1.26100.10248 | 11 | 3.14.5 | 14:13:24 |
| WSL | WSL 2 Ubuntu 22.04.3 | 6.18.58.1-microsoft-standard-WSL2 | 3.10.12 | 14:14:26 |
| VM | VirtualBox, Ubuntu 24.04.5 LTS, 1 virtual CPU and 2 GiB RAM | 6.8.0-147-generic | 3.12.3 | 14:17:18 |

The last column gives the local time in Carbondale when `GET /v1/models` confirmed both `Qwen4-35B-A3B-128K` and `Qwen3-Embedding-4B`. Discovery preceded the direct probes. The client used the assigned SIU credential in memory. Each chat request used a fixed synthetic question, low reasoning effort and an output limit of 1,024 tokens.

- **Linux service host.** WSL Ubuntu on an AMD Ryzen 9 7950X with 15 GiB assigned, AVX512F and AVX512_BF16. The run used CPU inference. Windows and the separate VirtualBox guest were clients. The stack was installed once on the compatible Linux host.
- **Containers.** Docker Engine 29.10.2, Compose plugin v2.40.3, Buildx 0.29.1, Python 3.12.12 slim Bookworm and LiteLLM 1.113.3. Both containers ran with UID 10001. The Docker metadata check found no credentials. Container logging was disabled.
- **Model server.** uv 0.13.15, Python 3.12.16 and vLLM 0.24.0 CPU. The Apache-2.0 [SmolLM2-135M-Instruct model](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) used revision `12fd25f77366fa6b3b4b768ec3050bf629380bac`. The server used BF16, a 512-token limit and a 1 GiB key-value cache.
- **Connectivity.** WSL required a temporary loopback relay for the campus HTTPS connection. It allowed the SIU destination and preserved TLS. The guest used temporary loopback SSH forwarding to reach services on the Linux host. The local credentials differed from the SIU credential. No load test or injected fault targeted SIU.
- **Source fingerprint.** The SHA-256 of `lab.py` was `89454156fd07b9f357a16f3981609a5c761364e2d588c941205ac629a8398579`. The combined digest for 55 runtime files was `4fedbf52c7fbbf48e71bf85a32ae64bd3637f8ae60455255f0ef374d75f692ef`. To reproduce it, sort the series-relative paths for Python files, Bash scripts, YAML files, `data.json`, `Dockerfile` and `Dockerfile.dockerignore`. Hash the UTF-8 list of lowercase SHA-256 values, two spaces, the path with forward slashes and one LF per row. Use the extracted ZIP to avoid checkout newline conversion.

## Client procedure

From the extracted folder run `cd API/labs/series-06-infrastructure`. Use the matching interpreter for your system. The Windows campaign used the installed native interpreter from Windows PowerShell. The examples use the Windows launcher shorthand. The Linux runs used Python 3 inside Ubuntu.

```powershell
py -3 -B -X utf8 verify.py
py -3 -B -X utf8 lab.py 01 --models
```

```bash
python3 -B -X utf8 verify.py
python3 -B -X utf8 lab.py 01 --models
```

The first command runs six offline tests for each of ten labs and six local stack checks. The model-list command requires campus access. For each lab, use the following forms with the two-digit number and matching folder. These are individual checks. Do not loop live requests. The browser command runs until Ctrl+C.

```bash
python3 -B lab.py 01
python3 -B lab.py 01 --offline
python3 -B lab.py 01 --change
python3 -B lab.py 01 --error
python3 -B lab.py 01 --test
python3 -B 01-trace/test_lab.py
python3 -B lab.py 01 --solved
python3 -B lab.py 01 --student
python3 -B lab.py 01 --web
python3 -B lab.py 01 --live
```

The untouched starter must ask the student to complete `decide(d)`. A separate temporary copy with the solved implementation must pass all three cases. We also executed every Python example printed in the ten solution pages on Windows and WSL, including the challenge assertions against the completed starter.

For each running browser server the test client requested the opening page, original result, changed result, fault, unsupported live view and health endpoint. The unsupported view returned HTTP 404 by design. These are HTTP tests of the running UI. The guides include 20 browser screenshots. The per-platform results do not claim a manual browser or assistive-technology session on every desktop.

### Offline duration per lab

Elapsed seconds cover the local command and UI sequence, including launching Python. They exclude the separate series-wide runner and the live gateway probes.

| Lab | Windows | WSL | VM |
| --- | --- | --- | --- |
| [01. Trace a Qwen4 request](01-trace/walkthrough.md) | Pass · 1.7 s | Pass · 0.6 s | Pass · 1.1 s |
| [02. Package a non-root client](02-client/walkthrough.md) | Pass · 2.1 s | Pass · 0.6 s | Pass · 0.8 s |
| [03. Compare a proxy alias with a direct call](03-proxy/walkthrough.md) | Pass · 1.9 s | Pass · 0.6 s | Pass · 0.7 s |
| [04. Serve a small model with vLLM](04-vllm/walkthrough.md) | Pass · 1.9 s | Pass · 0.6 s | Pass · 0.7 s |
| [05. Route chat and embedding requests](05-routing/walkthrough.md) | Pass · 1.8 s | Pass · 0.6 s | Pass · 0.8 s |
| [06. Recover a queue after a timeout or 429](06-queue/walkthrough.md) | Pass · 1.7 s | Pass · 0.7 s | Pass · 0.7 s |
| [07. Limit concurrent work and fallback requests](07-limits/walkthrough.md) | Pass · 1.9 s | Pass · 0.6 s | Pass · 0.7 s |
| [08. Read a redacted operations dashboard](08-dashboard/walkthrough.md) | Pass · 1.9 s | Pass · 0.6 s | Pass · 0.9 s |
| [09. Diagnose a broken Compose deployment](09-deploy/walkthrough.md) | Pass · 1.6 s | Pass · 0.5 s | Pass · 0.8 s |
| [10. Roll back and verify recovery](10-rollback/walkthrough.md) | Pass · 1.8 s | Pass · 0.5 s | Pass · 0.9 s |

## Direct SIU measurements

Each client cell gives elapsed milliseconds, then input + completion = total tokens. The label in the second column was checked against the matching response. HTTP 200, the expected label and matching usage totals were required. These are individual observations. They cannot establish typical performance or service capacity.

| Lab | Label | Windows | WSL | VM |
| --- | --- | --- | --- | --- |
| 01 | SLOW | 160.0 ms · 58 + 17 = 75 | 224.6 ms · 58 + 17 = 75 | 157.3 ms · 58 + 17 = 75 |
| 02 | BLOCK | 263.5 ms · 61 + 30 = 91 | 347.3 ms · 61 + 30 = 91 | 266.8 ms · 61 + 30 = 91 |
| 03 | TOKYO | 170.1 ms · 36 + 7 = 43 | 241.7 ms · 36 + 7 = 43 | 170.0 ms · 36 + 7 = 43 |
| 04 | PARIS | 180.5 ms · 36 + 11 = 47 | 289.6 ms · 36 + 11 = 47 | 195.1 ms · 36 + 11 = 47 |
| 05 | ROLLBACK | 118.1 ms · 57 + 7 = 64 | 242.1 ms · 57 + 7 = 64 | 130.8 ms · 57 + 7 = 64 |
| 06 | WAIT | 167.7 ms · 61 + 4 = 65 | 236.3 ms · 61 + 4 = 65 | 171.7 ms · 61 + 4 = 65 |
| 07 | DEFER | 335.8 ms · 58 + 63 = 121 | 454.1 ms · 58 + 63 = 121 | 398.4 ms · 58 + 63 = 121 |
| 08 | ALERT | 194.0 ms · 62 + 16 = 78 | 259.1 ms · 62 + 16 = 78 | 209.3 ms · 62 + 16 = 78 |
| 09 | MISMATCH | 203.4 ms · 63 + 31 = 94 | 288.5 ms · 63 + 31 = 94 | 255.4 ms · 63 + 31 = 94 |
| 10 | BLUE | 168.0 ms · 57 + 4 = 61 | 240.6 ms · 57 + 4 = 61 | 179.1 ms · 57 + 4 = 61 |

Lab 01 asks about a hypothetical 720 ms duration. The recorded timing measures the new request. A result of SLOW and a measured trip under 500 ms are consistent.

### Lab 05 embeddings

Each ranking uses one batch with the recovery query and two notes. Direct and stack rows both use the SIU embedding endpoint. In the stack exercise the separate chat call goes through the proxy. The client checked the returned indices, matching dimensions and the ordering of cosine scores.

| Client | Run | Dimensions | Time in ms | Rollback | Cafeteria |
| --- | --- | --- | --- | --- | --- |
| Windows | Direct | 2560 | 228.1 | 0.5135 | 0.1345 |
| WSL | Direct | 2560 | 308.8 | 0.5135 | 0.1347 |
| VM | Direct | 2560 | 241.7 | 0.5135 | 0.1347 |
| Windows | Stack | 2560 | 235.1 | 0.5135 | 0.1347 |
| WSL | Stack | 2560 | 290.2 | 0.5135 | 0.1347 |
| VM | Stack | 2560 | 235.5 | 0.5135 | 0.1347 |

## Linux service evidence

Use the [private setup and cleanup instructions](stack/README.md) for the token, host and starting directory. The controller ran `python3 stack/stack.py up` and `python3 stack/stack.py status`. The vLLM host used `bash stack/prepare.sh` and `bash stack/serve.sh`. The client comparison command was `python3 lab.py 03 --stack` with the applicable lab number. Windows used native Python. All three clients checked the same isolated services.

| Lab | Windows | WSL | VM |
| --- | --- | --- | --- |
| [02. Package a non-root client](02-client/walkthrough.md) | UID 10001 · BLOCK · 337.5 ms | UID 10001 · BLOCK · 338.1 ms | UID 10001 · BLOCK · 328.6 ms |
| [03. Compare a proxy alias with a direct call](03-proxy/walkthrough.md) | TOKYO twice · 170.1 / 372.1 ms | TOKYO twice · 220.6 / 214.9 ms | TOKYO twice · 171.3 / 188.8 ms |
| [04. Serve a small model with vLLM](04-vllm/walkthrough.md) | Paris found · 281.7 ms · 17 tokens · SIU 192.5 ms | Paris found · 242.3 ms · 17 tokens · SIU 271.4 ms | Paris found · 208.0 ms · 17 tokens · SIU 193.9 ms |
| [05. Route chat and embedding requests](05-routing/walkthrough.md) | ROLLBACK · 277.3 ms · embed 235.1 ms | ROLLBACK · 227.2 ms · embed 290.2 ms | ROLLBACK · 241.3 ms · embed 235.5 ms |
| [08. Read a redacted operations dashboard](08-dashboard/walkthrough.md) | 2.6 ms · 12.6 ms · OK | 1.4 ms · 1.5 ms · OK | 4.0 ms · 4.8 ms · OK |
| [09. Diagnose a broken Compose deployment](09-deploy/walkthrough.md) | 200 / 200 · 4.0 / 7.2 ms | 200 / 200 · 1.3 / 2.7 ms | 200 / 200 · 5.1 / 5.2 ms |
| [10. Roll back and verify recovery](10-rollback/walkthrough.md) | BLUE twice · 172.9 / 182.1 ms | BLUE twice · 236.7 / 189.4 ms | BLUE twice · 173.3 / 205.1 ms |

- **02** reports the effective user, policy label and container’s SIU timing.
- **03 and 10** report the two matching labels and the elapsed times in direct / alias order.
- **04** reports the local city check, local completion latency, total local tokens and the campus latency. In an independent server check the continuation began with Paris and consumed 5 prompt tokens and 12 completion tokens. The answer check and server readiness were separate.
- **05** reports chat through the alias and the direct embedding batch.
- **08** reports the median, p95 and threshold state of five real local readiness measurements. The offline sample is separate.
- **09** reports client / proxy status codes and times after restoring the working port.

### Failure and recovery

The local preflight measured startup, a deliberately broken client and recovery separately. A 503 below is the expected refusal of a broken local service. It would fail the healthy check.

The local preflight passed 23/23 checks. The service campaign passed 50/50 checks, including the 21 lab and client combinations above. These counts include local controller commands, recovery probes and access checks. They do not measure SIU traffic.

| Controller step | Client target | Client / proxy | Duration |
| --- | --- | --- | --- |
| `python3 stack/stack.py up` | 18633 | 200 / 200 | 19.6 s |
| `python3 stack/stack.py break` | 18639 | 503 / 200 | 2.4 s |
| `python3 stack/stack.py rollback` | 18633 | 200 / 200 | 3.3 s |
| `python3 stack/stack.py down` | Removed | No project containers | 1.2 s |

For Lab 08 we started `python3 lab.py 08 --dashboard` on each client, read the local page twice, compared the bytes and stopped the server. The healthy snapshot reported five checks. The faulty snapshot reported unavailable. Refresh preserved the original observation.

| Client | Healthy dashboard | Unavailable dashboard | 09 fault | 10 fault |
| --- | --- | --- | --- | --- |
| Windows | 200 | 503 | 503 | 503 |
| WSL | 200 | 503 | 503 | 503 |
| VM | 200 | 503 | 503 | 503 |

The three unauthenticated local probes returned 401. The final stack controller confirmed zero remaining project containers. The recorded vLLM process stopped separately.

## Issues corrected and repeated

- The first disposable guest failed to boot with a kernel panic. The replacement configuration used one virtual CPU and 2 GiB of memory. It booted Ubuntu and ran the client tests.
- An early container build prevented the non-root account from traversing the fixture directory. The corrected recipe permits directory traversal and read-only access to the fixture. A non-root build check verifies the read.
- The isolated Docker daemon had no bridge. The client build could run with networking disabled. The public dependency installation for the proxy used the dedicated host’s network. WSL’s blocked outbound route required a temporary loopback HTTPS relay restricted to SIU and the public dependency and model download hosts.
- An initial alias probe encountered a real HTTP 429. Testing stopped. After a cooldown, the single Lab 03 task succeeded with HTTP 200 and 43 total tokens. The campaign also recorded interruptions below. We retained successful earlier observations and resumed only outstanding work. Simulated timeouts and 429s remained local.

| Client | Lab | Phase | Evidence |
| --- | --- | --- | --- |
| WSL | 04 | live | HTTP 429 at 14:14:45. Successful result at 14:15:59, 74 seconds later. |

## Regression and release checks

The original lab collection passed on Windows and WSL. From `API/labs` we ran `python -B -X utf8 verify.py` on Windows and `python3 -B -X utf8 verify.py` in WSL, then ran `tutor.py --test` with the same interpreter inside `01a-build-a-tutor`. Each environment passed 126 original tests and 77 local form inputs plus 16 Lab 1A tests.

The [offline GitHub Actions workflow](https://github.com/michaelbarkdoll/soc_documentation/actions/workflows/s06-offline.yml) reports results per commit. The local evidence above does not establish a hosted run. See [the file-specific PDF validation record](PDF-CHECKS.md) for separate accessibility results.
