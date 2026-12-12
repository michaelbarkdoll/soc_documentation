# Series 6 · AI Infrastructure and Operations

[Download all 10 illustrated labs (ZIP)](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip) · [Glossary](GLOSSARY.md) · [Linux sandbox](stack/README.md) · [Test record](TESTING.md) · [PDF checks](PDF-CHECKS.md)

A student reports that an AI tool is slow. You trace one request and find that most of the time passes before a response arrives. Is the model slow, is the service waiting for capacity, or is the client talking to the wrong address? In these ten labs you collect evidence, make a small change and decide whether the service recovered.

Start with [Lab 01](01-trace/walkthrough.md) if this is your first time working with an API. If you already use Docker, compare the [Lab 03 proxy](03-proxy/walkthrough.md) with [Lab 04 model serving](04-vllm/walkthrough.md). For a short exercise without an account, use [Lab 06](06-queue/walkthrough.md) to predict when a request gets another turn.

## Pick a lab

| Illustrated walkthrough | Time | What you will do |
| --- | --- | --- |
| [01. Trace a Qwen4 request](01-trace/walkthrough.md) | 45–60 minutes | Measure one call and account for every reported token. [Solution](01-trace/solution.md) |
| [02. Package a non-root client](02-client/walkthrough.md) | 75–100 minutes | Tell the difference between a running process and a ready one. [Solution](02-client/solution.md) |
| [03. Compare a proxy alias with a direct call](03-proxy/walkthrough.md) | 75–100 minutes | Compare an alias with the same task sent directly. [Solution](03-proxy/solution.md) |
| [04. Serve a small model with vLLM](04-vllm/walkthrough.md) | 90–150 minutes, plus downloads | Check a tiny completion against a factual answer. [Solution](04-vllm/solution.md) |
| [05. Route chat and embedding requests](05-routing/walkthrough.md) | 75–100 minutes | Route text generation and similarity search to different endpoints. [Solution](05-routing/solution.md) |
| [06. Recover a queue after a timeout or 429](06-queue/walkthrough.md) | 55–75 minutes | Recover a queued job after a simulated timeout and rate limit. [Solution](06-queue/solution.md) |
| [07. Limit concurrent work and fallback requests](07-limits/walkthrough.md) | 60–80 minutes | Count a backup against the same budget as its failed primary. [Solution](07-limits/solution.md) |
| [08. Read a redacted operations dashboard](08-dashboard/walkthrough.md) | 60–90 minutes | Compare a slow tail with a healthy midpoint. [Solution](08-dashboard/solution.md) |
| [09. Diagnose a broken Compose deployment](09-deploy/walkthrough.md) | 80–110 minutes | Find a bad port without rebuilding the whole stack. [Solution](09-deploy/solution.md) |
| [10. Roll back and verify recovery](10-rollback/walkthrough.md) | 90–120 minutes | Recover service and remove only the lab deployment. [Solution](10-rollback/solution.md) |

## Run a first experiment

1. Download the ZIP above. On Windows choose **Extract All**. On Linux use **Extract Here**. Open **START-HERE.html** in the extracted folder for offline copies of the student guides, walkthroughs and solutions. Keep the `API` folder beside it. All code, figures, test data, printable handouts and decks are included. Docker images and model weights download separately.
2. Use standard CPython 3.10 or newer with SSL support. Python 3.12 is the teaching version. For the ordinary client, no package installation or GPU is necessary. Know how to edit a text file and read a Python dictionary. Each walkthrough lists its additional prerequisites.
3. Open a terminal in the folder containing `START-HERE.html`. On Windows, type `powershell` in the Explorer address bar. In WSL, run `wsl` there and check that `ls` shows `API`. On a Linux desktop, right-click the extracted folder and choose **Open in Terminal**.
4. Run the block for your system. The first exercise deliberately keeps both the sample data and all decisions on your machine.

### Windows PowerShell

```powershell
cd API/labs/series-06-infrastructure
py -3 --version
py -3 lab.py 01 --offline
py -3 lab.py 01 --web
```

### WSL Ubuntu or a Linux terminal

```bash
cd API/labs/series-06-infrastructure
python3 --version
python3 lab.py 01 --offline
python3 lab.py 01 --web
```

5. Leave the terminal open. Visit [the local exercise](http://127.0.0.1:18630/) in the browser on the same computer. WSL users can use the Windows browser when localhost forwarding is available. Use the guest browser inside a Linux desktop VM. The address `127.0.0.1` always means the machine handling the connection.
6. Read **Fixture input**. A fixture is a saved example with a known result. Predict the elapsed time, select **Run fixture** and find **360 ms**. Select **Change one input**. The end time is now 820 ms. Explain why 720 ms appears instead of 820 ms. Select **Try a fault** to inspect a rejected example.
7. Stop the server with **Ctrl+C** in its terminal. Use the same terminal for your next lab. If the address is busy, close your previous lab server. Leave other applications running.

## Turn a prediction into code

Open `01-trace/starter.py`. Replace the unfinished line inside `decide(d)` with an expression that returns the duration. Save it, then try the commands below. In PowerShell substitute `py -3` for `python3`. Use the two-digit number of another lab to switch projects.

```bash
python3 lab.py 01 --student
python3 lab.py 01 --solved
python3 lab.py 01 --test
python3 verify.py
```

The first command checks your work against a baseline, a change and a boundary case. An untouched starter stops with a reminder. The second checks the reference code. The last two check one lab and the whole series independently of your edits. These offline tests include browser routes and local service checks with simulated inputs. They do not certify a working deployment or a live account.

## Try the two live routes

**Direct SIU task.** Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Follow the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) for access. In your terminal run `python3 lab.py 01 --models`. It checks the names your key can use at `https://api.cs.siu.edu/v1/models`. The client reads `SIU_AI_KEY` or asks at a hidden prompt. Keep it out of files, notebooks, chat, Git, shell history and screenshots.

Run `python3 lab.py 01 --live` once. The fixed synthetic case asks [Qwen4](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) to evaluate a 720 ms observation. The returned label describes that example. The reported `ms` measures this new call. After recording the result, use each lab’s own instructions. Chat uses `/v1/chat/completions` with low reasoning effort. Lab 05 adds one batch at `/v1/embeddings` using [Qwen3 Embedding](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md). Stop on a live timeout or HTTP 429. Reproduce failures only in the offline exercise.

**Linux sandbox.** Read the [pinned setup and cleanup](stack/README.md) before running `--stack`. The sandbox uses a separate randomly generated `S06_TOKEN`. Docker Compose runs a non-root client on 18632 and LiteLLM on 18633. LiteLLM maps `campus-chat` to the SIU chat model. The separate vLLM process on 18634 serves a pinned copy of SmolLM2-135M-Instruct locally. An alias comparison can therefore use SIU even though its first connection is local.

The tested CPU setup uses a dedicated x86-64 Linux environment with AVX512F and AVX512_BF16, four or more CPU threads, 12 GiB of available memory and 20 GiB of free disk. No GPU is required for this recipe. Run the Linux commands on the host itself. If a Windows or VM client cannot reach Linux loopback, move the client exercise to the Linux host or use an instructor-managed local tunnel. Do not expose the services on the network.

## Observe, recover and clean up

Lab 08 has two dashboards. `python3 lab.py 08 --web` uses saved data. After you launch the sandbox, `python3 lab.py 08 --dashboard` takes one local health snapshot at [the operations dashboard](http://127.0.0.1:18631/). The five latency samples come from local health checks. The dashboard contains no model text or credentials. To resample, stop it and start it again.

Use only the supplied controller for the broken deployment and rollback. After the capstone, stop the browser server with **Ctrl+C**, stop your recorded vLLM job and run `python3 stack/stack.py down` as described in the [Linux sandbox guide](stack/README.md). Confirm the lab project is gone. Clear both temporary environment variables or close the dedicated terminal. The exercises require no changes to the campus gateway.

## Evidence for a lab report

Keep a short table with your prediction, the input changed, the result with units and the decision it supports. Explain one alternative explanation. Submit your own function, one extra test and the evidence requested in the lab rubric. Identify the source of each observation as fixture, local service or SIU. If an exercise could not run, record the reason and leave the result unverified.
