# Series 6 · Lab 09 walkthrough. Diagnose a broken Compose deployment

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Solution](solution.md) · [Glossary](../GLOSSARY.md)

**Plan for 80–110 minutes.** The new client starts, yet a readiness check fails. The proxy may still be healthy. Your job is to locate one wrong setting, restore the client and collect enough evidence to show the problem is fixed.

**Linux stack.** Use a dedicated Linux x86-64 host with Docker Engine 29.10.2, Compose v2.40.3 and a local Docker context. The [image recipe](../stack/Dockerfile) pins Python 3.12.12 and LiteLLM 1.113.3. No GPU is needed. Windows, WSL and Linux can run the Python client independently. Run the container activity alongside Docker on the Linux host. Read the [pinned setup](../stack/README.md) before building.

## 1. Find the series folder

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip) first. Open `START-HERE.html` and find your lab. If you use a Git checkout, start in the folder containing `API`. Use a working copy so you can keep the supplied files.
2. Choose the environment where the client runs. You need only one environment for your first attempt.

- **Native Windows.** In File Explorer choose **Extract All**. Open the extracted folder containing `API`. Click the address bar, type `powershell` and press Enter. Run `py -3 --version` and `Get-ChildItem`. If only `python` works and it reports a supported version, use `python` in place of `py -3` throughout.
- **Ubuntu on Windows.** WSL means Windows Subsystem for Linux. From PowerShell in that folder run `wsl -d Ubuntu`. In Ubuntu run `pwd`, `ls` and `python3 --version`. Look for `API`. If you started in a different folder, navigate to your extracted copy under `/mnt/c/`.
- **Linux VM.** A virtual machine runs its own operating system. Extract the ZIP inside the guest, open the extracted folder and choose **Open in Terminal**. Run `ls` and `python3 --version`. Use a browser in the guest. A terminal-only host can run the console checks but will need a desktop for the illustrated browser exercise.

3. Use CPython 3.12 where available. Python 3.10 or newer is supported for the client. From the folder that contains `API`, run `cd API/labs/series-06-infrastructure` once. Confirm you see `lab.py` with `Get-ChildItem` or `ls`. Run all remaining commands from here.

## 2. Predict before running the offline fixture

A fixture is a saved example you can repeat. Open [`09-deploy/data.json`](data.json) in a text editor. JSON stores structured values. Read the `base` section first. A later input replaces only the fields listed under `change`.

The first local fixture is deliberately broken. Copy `configured_port` and `expected_port` into separate columns. Circle the digit that differs. Change only the client value in your prediction.

**Write a prediction.** The client targets port 18639 while the local proxy expects 18633. Which value should change?

Use these column headings for your notes. Add one row per case. Leave out all credentials.

| Phase | Configured port | Client status | Proxy status |
| --- | --- | --- | --- |
| Your observation | … | … | … |

## 3. Start the offline browser

The browser uses only the fixture. It cannot call the gateway or launch a container. Choose the command for your terminal.

**Windows PowerShell**

```powershell
py -3 lab.py 09 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 09 --web
```

Keep that terminal open. Visit `http://127.0.0.1:18630/` in your browser. This address points to your own machine. For WSL use your Windows browser. In a desktop VM use the guest browser. Check the **Lab 09** number and **Offline practice** label. Tab moves among the buttons and Enter activates one.

**Figure 1. Compare the last digits.**

![The configured port is 18639 while the expected port is 18633.](images/start.png)

## 4. Run and read the evidence

Select **Run fixture**. Read **Client target** first and **Proxy port** second. Match **Ready** to **HTTP status**. A 503 is the client’s simulated failure to become ready. It says nothing about SIU availability.

**Figure 2. Identify the failed connection check.**

![The two different ports fail the equality test.](images/result.png)

**Client target** `18639` · **Proxy port** `18633` · **Ready** `False` · **HTTP status** `503`

**Check your arithmetic or reasoning.** 18639 and 18633 differ. The port check returns False.

## 5. Change one input

Read `change` in [data.json](data.json). Predict which output fields will move. Select **Change one input** and look for **Changed input** beneath the buttons.

**Client target** `18633` · **Proxy port** `18633` · **Ready** `True` · **HTTP status** `200`

Both values are 18633. The port check returns True. Compare the two rows in your notes. Which part of your prediction survived the change?

## 6. Diagnose a local fault

Select **Try a fault**. Find **Local fault**, then check that **Status** says **Stopped safely** and **Remote calls** is **0**. The probe failed. Inspect the client port before restarting.

The local fault uses the original mismatched setting deliberately. The baseline calculates the resulting readiness status. The fault view explains why the procedure should stop before trying real traffic.

Choose **Run fixture** once more to restore the baseline view. The controls select examples in memory. They do not rewrite the data file. Return to the terminal and press Ctrl+C.

## 7. Reproduce the exercise in a terminal

Run one line at a time. The first three correspond to the three browser buttons. The last runs the supplied local tests.

**Windows PowerShell**

```powershell
py -3 lab.py 09
py -3 lab.py 09 --change
py -3 lab.py 09 --error
py -3 lab.py 09 --test
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 09
python3 lab.py 09 --change
python3 lab.py 09 --error
python3 lab.py 09 --test
```

Find the same values you just recorded. The intentional fault should be handled. A Python traceback or failed test needs investigation. Compare the [tests](test_lab.py) and [offline operations](../operations.py) with the fixture before proceeding.

## 8. Implement your decision

Your offline program is [`09-deploy/starter.py`](starter.py). Edit the function `decide(d)` in that file. Return whether the configured and expected port numbers match.

1. In your text editor, open `API/labs/series-06-infrastructure/09-deploy/starter.py`. Read the function’s instructions. Remove only the line beginning `raise NotImplementedError`.
2. Write your code inside `decide(d)`, with four spaces for the first level. Compare the two numbers supplied in the input. Returning a Boolean lets the caller choose the HTTP response. Avoid embedding the number 18633 as a universal rule.
3. Save as a Python file, keeping the name `starter.py`. Run the command for your system from the series folder.

**Windows PowerShell**

```powershell
py -3 lab.py 09 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 09 --student
```

Look for `3/3 checks passed` after the base, change and edge rows. An edge case tests a boundary or unusual input. If you see an unexpected value, compare the input with `base` plus that case’s changes. Fix your function and rerun. The offline browser is a reference demonstration. Use `--student` to check your own edits.

## 9. Challenge and explain

Set both fixture ports to the same unused number. Explain why equality can pass even when no service listens there.

Work locally in a separate scratch file or on paper. Keep the supplied data intact. A valid Compose file can contain a wrong port. What additional test would prove that the client found its intended destination after startup?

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

First confirm a working baseline. Change the local client’s configured destination with the controller. This is the only service you should deliberately break.

```bash
python3 stack/stack.py break
```

Expect client readiness to fall to HTTP 503 because its target is 18639 while the proxy is on 18633. Record the client and proxy observations. If the initial state did not work, this comparison cannot isolate a cause. Do not edit a campus service or forward test traffic to the bad port.

Restore the original configuration and check it again.

```bash
python3 stack/stack.py rollback
python3 stack/stack.py status
python3 lab.py 09 --stack
```

Look for the client’s successful response after the correction. Check the proxy as well. Compare the three states in order, then record one diagnosis supported by the change you made.

**Clean up on the same host.** Stop the services created in this exercise with the supplied controller. Remove both temporary credentials from this Bash session.

```bash
python3 stack/stack.py down
unset SIU_AI_KEY S06_TOKEN
docker ps -aq --filter label=com.docker.compose.project=siu-s06
```

The controller should confirm that no `siu-s06` containers remain, and the last command should return no IDs. Leave unrelated projects, volumes and images alone. If a step fails after starting your own disposable project, perform this same scoped cleanup.

## 11. Complete the SIU task

Ask Qwen4 to compare the two fictional port numbers. Expect MISMATCH. Verify recovery on your own local stack.

Connect on campus or via the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use your own assigned key in a private terminal. The client can use `SIU_AI_KEY` from its process environment or prompt without echo. Never pass a key as a command argument. Keep keys out of the browser, source, screenshots and reports.

Once per session, use `py -3 lab.py 01 --models` in PowerShell or `python3 lab.py 01 --models` in Linux. Lab 01 provides this shared check for the whole series. It reads `GET https://api.cs.siu.edu/v1/models`. Look for `true` beside `Qwen4-35B-A3B-128K` and `Qwen3-Embedding-4B`. If either is absent, check your assigned access with the [gateway setup instructions](https://soc.siu.edu/resources/ai-api-gateway.php).

The chat path is `POST /v1/chat/completions` with `reasoning_effort` set to `low`.

The exercise gives Qwen4 this question.

> The client uses port 18639. The proxy listens only on port 18633. Classify the port configuration as MATCH or MISMATCH. Reply with one word only.

**One direct client check.** Run the command for your system once. The real request uses a short, fictional question.

**Windows PowerShell**

```powershell
py -3 lab.py 09 --live
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 09 --live
```

For chat, check the short answer against the expected label `MISMATCH`. Record any mismatch as a failed check. Match `direct.answer` to the original port mismatch. The repaired local ports have a different relationship. Do not send a loop of requests or recreate a fault against SIU. If you lack campus access, keep the offline evidence and mark the live phase **not run**.

## Finish and check your evidence

Close the browser tab and stop any remaining `--web` terminal with Ctrl+C. Close the dedicated credential session once you finish. Keep your work and notes. Remove private information before sharing.

- Healthy, broken and restored local observations.
- A tested port check and one counterexample.
- The model’s diagnosis, your own evidence and cleanup result.

**Explain one limitation.** Which extra observation would distinguish matching configuration from a reachable endpoint?

[View the 100-point rubric](README.md) · [Compare the worked solution](solution.md)

## If something goes wrong

| Symptom | What to try |
| --- | --- |
| A local status check fails before the exercise | Resolve the initial host or port conflict before introducing a fault. |
| The corrected fixture passes but the client fails | Check the deployed configuration and probe the real client again. |
| Cannot open lab.py | Locate the extracted folder containing API. From there run `cd API/labs/series-06-infrastructure` once. |
| Wrong lab opens or the port is busy | Stop your previous lab with Ctrl+C. Do not terminate another user’s service. |
| 401, 403 or a missing model | Check the campus network, VPN and assigned access. Keep your key private. |
| Campus timeout or 429 | Stop the live run. Follow SIU guidance before trying again. Continue with the offline fixture. |

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Compose startup order and health checks](https://docs.docker.com/compose/how-tos/startup-order/) · [Docker Compose service networking](https://docs.docker.com/compose/how-tos/networking/)
