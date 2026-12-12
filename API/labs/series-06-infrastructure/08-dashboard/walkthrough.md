# Series 6 · Lab 08 walkthrough. Read a redacted operations dashboard

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Solution](solution.md) · [Glossary](../GLOSSARY.md)

**Plan for 60–90 minutes.** Four students report fast service and one reports a long delay. A dashboard shows a health alert even while the local proxy responds to probes. Decide which observations can coexist and which details you can safely share.

**Linux stack.** Use a dedicated Linux x86-64 host with Docker Engine 29.10.2, Compose v2.40.3 and a local Docker context. The [image recipe](../stack/Dockerfile) pins Python 3.12.12 and LiteLLM 1.113.3. No GPU is needed. Windows, WSL and Linux can run the Python client independently. Run the container activity alongside Docker on the Linux host. Read the [pinned setup](../stack/README.md) before building.

## 1. Find the series folder

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip) first. Open `START-HERE.html` and find your lab. If you use a Git checkout, start in the folder containing `API`. Use a working copy so you can keep the supplied files.
2. Choose the environment where the client runs. You need only one environment for your first attempt.

- **Native Windows.** In File Explorer choose **Extract All**. Open the extracted folder containing `API`. Click the address bar, type `powershell` and press Enter. Run `py -3 --version` and `Get-ChildItem`. If only `python` works and it reports a supported version, use `python` in place of `py -3` throughout.
- **Ubuntu on Windows.** WSL means Windows Subsystem for Linux. From PowerShell in that folder run `wsl -d Ubuntu`. In Ubuntu run `pwd`, `ls` and `python3 --version`. Look for `API`. If you started in a different folder, navigate to your extracted copy under `/mnt/c/`.
- **Linux VM.** A virtual machine runs its own operating system. Extract the ZIP inside the guest, open the extracted folder and choose **Open in Terminal**. Run `ls` and `python3 --version`. Use a browser in the guest. A terminal-only host can run the console checks but will need a desktop for the illustrated browser exercise.

3. Use CPython 3.12 where available. Python 3.10 or newer is supported for the client. From the folder that contains `API`, run `cd API/labs/series-06-infrastructure` once. Confirm you see `lab.py` with `Get-ChildItem` or `ls`. Run all remaining commands from here.

## 2. Predict before running the offline fixture

A fixture is a saved example you can repeat. Open [`08-dashboard/data.json`](data.json) in a text editor. JSON stores structured values. Read the `base` section first. A later input replaces only the fields listed under `change`.

Write the five numbers in order. Give the values ranks 1 through 5. To find the nearest-rank p95, multiply the number of samples by 0.95 and round the product up to the next whole rank if needed.

**Write a prediction.** Four of five durations are below 250 ms. Can the 95th percentile still exceed 500 ms?

Use these column headings for your notes. Add one row per case. Leave out all credentials.

| Samples | Median ms | p95 ms | Health |
| --- | --- | --- | --- |
| Your observation | … | … | … |

## 3. Start the offline browser

The browser uses only the fixture. It cannot call the gateway or launch a container. Choose the command for your terminal.

**Windows PowerShell**

```powershell
py -3 lab.py 08 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 08 --web
```

Keep that terminal open. Visit `http://127.0.0.1:18630/` in your browser. This address points to your own machine. For WSL use your Windows browser. In a desktop VM use the guest browser. Check the **Lab 08** number and **Offline practice** label. Tab moves among the buttons and Enter activates one.

**Figure 1. Read the five durations.**

![The local dashboard uses 120, 160, 200, 240 and 680 milliseconds.](images/start.png)

## 4. Run and read the evidence

Select **Run fixture**. Read **Samples**, **Median**, **p95** and **Health**. The median here is the middle value. Compare it with p95. Inspect the result for private request fields. The input panel above it shows synthetic data only.

**Figure 2. Compare the tail with the target.**

![The 95th percentile is 680 milliseconds, above the 500 millisecond target.](images/result.png)

**Samples** `5` · **Median** `200 ms` · **p95** `680 ms` · **Health** `ALERT`

**Check your arithmetic or reasoning.** Rank five gives 680 ms. The 500 ms target is exceeded by 180 ms.

## 5. Change one input

Read `change` in [data.json](data.json). Predict which output fields will move. Select **Change one input** and look for **Changed input** beneath the buttons.

**Samples** `5` · **Median** `200 ms` · **p95** `260 ms` · **Health** `OK`

The fifth value becomes 260 ms. The same rank now meets the target. Compare the two rows in your notes. Which part of your prediction survived the change?

## 6. Diagnose a local fault

Select **Try a fault**. Find **Local fault**, then check that **Status** says **Stopped safely** and **Remote calls** is **0**. No measurements. Report unknown instead of zero latency.

There are no measurements. A dashboard with no samples should say the health is unknown. A value of 0 ms would imply you observed an instant response.

Choose **Run fixture** once more to restore the baseline view. The controls select examples in memory. They do not rewrite the data file. Return to the terminal and press Ctrl+C.

## 7. Reproduce the exercise in a terminal

Run one line at a time. The first three correspond to the three browser buttons. The last runs the supplied local tests.

**Windows PowerShell**

```powershell
py -3 lab.py 08
py -3 lab.py 08 --change
py -3 lab.py 08 --error
py -3 lab.py 08 --test
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 08
python3 lab.py 08 --change
python3 lab.py 08 --error
python3 lab.py 08 --test
```

Find the same values you just recorded. The intentional fault should be handled. A Python traceback or failed test needs investigation. Compare the [tests](test_lab.py) and [offline operations](../operations.py) with the fixture before proceeding.

## 8. Implement your decision

Your offline program is [`08-dashboard/starter.py`](starter.py). Edit the function `decide(d)` in that file. Return nearest-rank p95 in milliseconds for a nonempty list. Sort a copy.

1. In your text editor, open `API/labs/series-06-infrastructure/08-dashboard/starter.py`. Read the function’s instructions. Remove only the line beginning `raise NotImplementedError`.
2. Write your code inside `decide(d)`, with four spaces for the first level. Sort a copy of the nonempty list. The rank begins at one and a Python index begins at zero. Consider `math.ceil` to round up, then convert the rank to an index once.
3. Save as a Python file, keeping the name `starter.py`. Run the command for your system from the series folder.

**Windows PowerShell**

```powershell
py -3 lab.py 08 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 08 --student
```

Look for `3/3 checks passed` after the base, change and edge rows. An edge case tests a boundary or unusual input. If you see an unexpected value, compare the input with `base` plus that case’s changes. Fix your function and rerun. The offline browser is a reference demonstration. Use `--student` to check your own edits.

## 9. Challenge and explain

Use 20 durations where 18 equal 100 ms, one is 490 ms and one is 900 ms. Which value becomes p95? Explain why.

Work locally in a separate scratch file or on paper. Keep the supplied data intact. Would you publish a request body to help explain a spike? Identify a useful numerical measurement that would reveal less information.

## 10. Operate the disposable Linux stack

Use a dedicated Linux host with a local Docker socket. From `API/labs/series-06-infrastructure` on that host, run the following checks one at a time.

```bash
docker context show
docker version
docker compose version
docker buildx version
docker ps -aq --filter label=com.docker.compose.project=siu-s06
```

Check the Docker context against your local lab context. If it points at another host, stop here. The recipe uses Buildx 0.29.1 to build the images. The final command should print no container IDs. If any appear, stop and use a fresh sandbox. Leave any existing services alone.

Open [stack/compose.yaml](../stack/compose.yaml) and find the `client` and `proxy` services. This recipe uses Linux host networking. Each server binds to loopback. Ports 18632 and 18633 belong to this exercise. Health checks ask each process for a status without sending model requests.

Use a fresh private Bash session on the dedicated host. From the extracted folder containing `API`, run `cd API/labs/series-06-infrastructure` if you have not already done so. Disable shell tracing, create a new random token for local calls and enter your own SIU key at the hidden prompt. Run one line at a time. The key will not appear as you type.

```bash
set +x
export S06_TOKEN="$(python3 -c 'import secrets;print("sk-"+secrets.token_hex(32))')"
read -rs -p 'SIU key (hidden): ' SIU_AI_KEY
printf '\n'
export SIU_AI_KEY
```

Keep this shell open for the whole exercise. Never print the environment or put either value in a file. The two names identify different credentials. Use `S06_TOKEN` only for the local service and `SIU_AI_KEY` only for SIU.

Start the [project controller](../stack/stack.py) and inspect the baseline before introducing any change. The first build may take several minutes.

```bash
python3 stack/stack.py up
python3 stack/stack.py status
```

In the status report, find the client at `127.0.0.1:18632` and LiteLLM at `127.0.0.1:18633`. Look for HTTP 200 from both services, UID 10001 and `configured_port=18633`. If the initial checks fail, investigate the host and project setup before continuing.

**Opt in to the real local dashboard.** Keep the Linux stack running. The browser in step 3 showed a fixed teaching example. This separate command takes a new snapshot of the services you started. Run it once from the same Linux host.

```bash
python3 lab.py 08 --dashboard
```

1. Open `http://127.0.0.1:18631/` on this host. In WSL use your Windows browser. In a Linux desktop VM use its own browser. Keep the service on loopback.
2. Check for **Local health dashboard** and **Local services**. Under **Service checks**, identify the two HTTP statuses and the individual times for the client and proxy.
3. Find **Five local client checks**. These are five additional client readiness measurements, separate from the first two probes. Record the sample count, median, p95 and Health. Verify that p95 is at least the median. An ALERT indicates p95 exceeded 500 ms.
4. Refresh once. The numbers should stay unchanged. The page displays a fixed snapshot taken at startup. It never sends prompts to a model. Close the tab and press Ctrl+C in the dashboard terminal.

If you see **Snapshot unavailable**, record the failure. An incomplete sample cannot establish a latency. Stop the dashboard and run `python3 stack/stack.py status`. Resolve the local readiness problem before restarting the dashboard. Keep any failed observation in your notes.

For a second comparison in the terminal, run the following. It takes a new sample, so the durations may differ from the browser. This phase also checks only the local sandbox.

```bash
python3 lab.py 08 --stack
```

Compare the client and proxy response codes with the dashboard’s **Health** label. Under `local client checks` look for five measurements of the real local endpoint, its median, p95 and state. Keep the synthetic fixture, the browser snapshot and the terminal snapshot in separate rows.

Read [the metrics function](../operations.py). Note which fields it explicitly permits in the result. Omit raw requests, headers and identifiers from your report.

**Clean up on the same host.** Stop the services created in this exercise with the supplied controller. Remove both temporary credentials from this Bash session.

```bash
python3 stack/stack.py down
unset SIU_AI_KEY S06_TOKEN
docker ps -aq --filter label=com.docker.compose.project=siu-s06
```

The controller should confirm that no `siu-s06` containers remain, and the last command should return no IDs. Leave unrelated projects, volumes and images alone. If a step fails after starting your own disposable project, perform this same scoped cleanup.

## 11. Complete the SIU task

Ask Qwen4 to classify a synthetic p95 of 680 ms against a 500 ms target. Expect ALERT. Compare with local health separately.

Connect on campus or via the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use your own assigned key in a private terminal. The client can use `SIU_AI_KEY` from its process environment or prompt without echo. Never pass a key as a command argument. Keep keys out of the browser, source, screenshots and reports.

Once per session, use `py -3 lab.py 01 --models` in PowerShell or `python3 lab.py 01 --models` in Linux. Lab 01 provides this shared check for the whole series. It reads `GET https://api.cs.siu.edu/v1/models`. Look for `true` beside `Qwen4-35B-A3B-128K` and `Qwen3-Embedding-4B`. If either is absent, check your assigned access with the [gateway setup instructions](https://soc.siu.edu/resources/ai-api-gateway.php).

The chat path is `POST /v1/chat/completions` with `reasoning_effort` set to `low`.

The exercise gives Qwen4 this question.

> Service p95 is 680 ms, and the limit is 500 ms. Choose ALERT if p95 exceeds the limit or OK otherwise. Reply with one word only.

**One direct client check.** Run the command for your system once. The real request uses a short, fictional question.

**Windows PowerShell**

```powershell
py -3 lab.py 08 --live
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 08 --live
```

For chat, check the short answer against the expected label `ALERT`. Record any mismatch as a failed check. Compare `direct.answer` with the original dashboard state. The threshold in the question applies to the five fixture values, not the duration of this model request. Do not send a loop of requests or recreate a fault against SIU. If you lack campus access, keep the offline evidence and mark the live phase **not run**.

## Finish and check your evidence

Close the browser tab and stop any remaining `--web` terminal with Ctrl+C. Close the dedicated credential session once you finish. Keep your work and notes. Remove private information before sharing.

- Two ranks and both threshold decisions.
- A tested percentile function and the 20-value check.
- A redacted dashboard observation, health check and live label.

**Explain one limitation.** When could a service look healthy while users still experience slow replies?

[View the 100-point rubric](README.md) · [Compare the worked solution](solution.md)

## If something goes wrong

| Symptom | What to try |
| --- | --- |
| Your answer is the middle value | Use rank five here. The middle value is the median. |
| A health check passes during an alert | Check whether the probe and latency threshold measure different things. |
| Cannot open lab.py | Locate the extracted folder containing API. From there run `cd API/labs/series-06-infrastructure` once. |
| Wrong lab opens or the port is busy | Stop your previous lab with Ctrl+C. Do not terminate another user’s service. |
| 401, 403 or a missing model | Check the campus network, VPN and assigned access. Keep your key private. |
| Campus timeout or 429 | Stop the live run. Follow SIU guidance before trying again. Continue with the offline fixture. |

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Prometheus on interpreting distributions and quantiles](https://prometheus.io/docs/practices/histograms/) · [Rounding up in Python](https://docs.python.org/3/library/math.html#math.ceil)
