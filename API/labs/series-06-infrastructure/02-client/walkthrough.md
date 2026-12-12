# Series 6 · Lab 02 walkthrough. Package a non-root client

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Solution](solution.md) · [Glossary](../GLOSSARY.md)

**Plan for 75–100 minutes.** A teaching assistant can start the client but sees requests rejected. The lab requires the process to use an ordinary account and to receive its credential when it starts. Test each requirement before deciding whether to send work.

**Linux stack.** Use a dedicated Linux x86-64 host with Docker Engine 29.10.2, Compose v2.40.3 and a local Docker context. The [image recipe](../stack/Dockerfile) pins Python 3.12.12 and LiteLLM 1.113.3. No GPU is needed. Windows, WSL and Linux can run the Python client independently. Run the container activity alongside Docker on the Linux host. Read the [pinned setup](../stack/README.md) before building.

## 1. Find the series folder

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip) first. Open `START-HERE.html` and find your lab. If you use a Git checkout, start in the folder containing `API`. Use a working copy so you can keep the supplied files.
2. Choose the environment where the client runs. You need only one environment for your first attempt.

- **Native Windows.** In File Explorer choose **Extract All**. Open the extracted folder containing `API`. Click the address bar, type `powershell` and press Enter. Run `py -3 --version` and `Get-ChildItem`. If only `python` works and it reports a supported version, use `python` in place of `py -3` throughout.
- **Ubuntu on Windows.** WSL means Windows Subsystem for Linux. From PowerShell in that folder run `wsl -d Ubuntu`. In Ubuntu run `pwd`, `ls` and `python3 --version`. Look for `API`. If you started in a different folder, navigate to your extracted copy under `/mnt/c/`.
- **Linux VM.** A virtual machine runs its own operating system. Extract the ZIP inside the guest, open the extracted folder and choose **Open in Terminal**. Run `ls` and `python3 --version`. Use a browser in the guest. A terminal-only host can run the console checks but will need a desktop for the illustrated browser exercise.

3. Use CPython 3.12 where available. Python 3.10 or newer is supported for the client. From the folder that contains `API`, run `cd API/labs/series-06-infrastructure` once. Confirm you see `lab.py` with `Get-ChildItem` or `ls`. Run all remaining commands from here.

## 2. Predict before running the offline fixture

A fixture is a saved example you can repeat. Open [`02-client/data.json`](data.json) in a text editor. JSON stores structured values. Read the `base` section first. A later input replaces only the fields listed under `change`.

Locate `uid` and `mounted`. A Boolean is a yes-or-no value. In JSON it is written `true` or `false`. In Python the matching words begin with capital letters. Here the flag represents availability. The fixture contains no secret.

**Write a prediction.** A client runs as UID 10001 with its secret present. What should change if the secret disappears?

Use these column headings for your notes. Add one row per case. Leave out all credentials.

| UID | Secret present? | Ready? | Probe code |
| --- | --- | --- | --- |
| Your observation | … | … | … |

## 3. Start the offline browser

The browser uses only the fixture. It cannot call the gateway or launch a container. Choose the command for your terminal.

**Windows PowerShell**

```powershell
py -3 lab.py 02 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 02 --web
```

Keep that terminal open. Visit `http://127.0.0.1:18630/` in your browser. This address points to your own machine. For WSL use your Windows browser. In a desktop VM use the guest browser. Check the **Lab 02** number and **Offline practice** label. Tab moves among the buttons and Enter activates one.

**Figure 1. Locate the two readiness inputs.**

![The fixture lists UID 10001 and a mounted secret. It shows a flag instead of a credential.](images/start.png)

## 4. Run and read the evidence

Select **Run fixture**. Read **User ID** and **Secret present** before **Ready**. The HTTP status is the response code for a simulated readiness check. A 200 means success. A 503 means this client cannot currently take work.

**Figure 2. Check readiness before accepting work.**

![The client meets both conditions, so the readiness decision is true.](images/result.png)

**User ID** `10001` · **Secret present** `True` · **Ready** `True` · **HTTP status** `200`

**Check your arithmetic or reasoning.** UID 10001 is positive and mounted is true. The readiness rule returns True.

## 5. Change one input

Read `change` in [data.json](data.json). Predict which output fields will move. Select **Change one input** and look for **Changed input** beneath the buttons.

**User ID** `10001` · **Secret present** `False` · **Ready** `False` · **HTTP status** `503`

The same user lacks the required secret. Readiness becomes False. Compare the two rows in your notes. Which part of your prediction survived the change?

## 6. Diagnose a local fault

Select **Try a fault**. Find **Local fault**, then check that **Status** says **Stopped safely** and **Remote calls** is **0**. User 0 is root. Set a positive USER in the client image.

The user ID is now zero, which gives the process root privileges inside the container. The exercise rejects that account even with a secret present. Correct the user in the image definition. Do not work around the check by giving the container more privileges.

Choose **Run fixture** once more to restore the baseline view. The controls select examples in memory. They do not rewrite the data file. Return to the terminal and press Ctrl+C.

## 7. Reproduce the exercise in a terminal

Run one line at a time. The first three correspond to the three browser buttons. The last runs the supplied local tests.

**Windows PowerShell**

```powershell
py -3 lab.py 02
py -3 lab.py 02 --change
py -3 lab.py 02 --error
py -3 lab.py 02 --test
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 02
python3 lab.py 02 --change
python3 lab.py 02 --error
python3 lab.py 02 --test
```

Find the same values you just recorded. The intentional fault should be handled. A Python traceback or failed test needs investigation. Compare the [tests](test_lab.py) and [offline operations](../operations.py) with the fixture before proceeding.

## 8. Implement your decision

Your offline program is [`02-client/starter.py`](starter.py). Edit the function `decide(d)` in that file. Return a Boolean. Require a positive user ID and a runtime secret.

1. In your text editor, open `API/labs/series-06-infrastructure/02-client/starter.py`. Read the function’s instructions. Remove only the line beginning `raise NotImplementedError`.
2. Write your code inside `decide(d)`, with four spaces for the first level. Return a Python Boolean. Make a two-column truth table for “positive UID” and “secret present.” Circle the single row that satisfies both requirements.
3. Save as a Python file, keeping the name `starter.py`. Run the command for your system from the series folder.

**Windows PowerShell**

```powershell
py -3 lab.py 02 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 02 --student
```

Look for `3/3 checks passed` after the base, change and edge rows. An edge case tests a boundary or unusual input. If you see an unexpected value, compare the input with `base` plus that case’s changes. Fix your function and rerun. The offline browser is a reference demonstration. Use `--student` to check your own edits.

## 9. Challenge and explain

Test UID 0 with a mounted secret. Explain why a credential by itself cannot make this client ready.

Work locally in a separate scratch file or on paper. Keep the supplied data intact. How would you demonstrate that a secret was available without including the secret itself, an environment dump or the contents of a mounted file in your report?

## 10. Complete the SIU task

Ask Qwen4 whether a client with UID 10001 and a missing secret may take work. Expect BLOCK. Compare that decision with your local rule.

Connect on campus or via the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use your own assigned key in a private terminal. The client can use `SIU_AI_KEY` from its process environment or prompt without echo. Never pass a key as a command argument. Keep keys out of the browser, source, screenshots and reports.

Once per session, use `py -3 lab.py 01 --models` in PowerShell or `python3 lab.py 01 --models` in Linux. Lab 01 provides this shared check for the whole series. It reads `GET https://api.cs.siu.edu/v1/models`. Look for `true` beside `Qwen4-35B-A3B-128K` and `Qwen3-Embedding-4B`. If either is absent, check your assigned access with the [gateway setup instructions](https://soc.siu.edu/resources/ai-api-gateway.php).

The chat path is `POST /v1/chat/completions` with `reasoning_effort` set to `low`.

The exercise gives Qwen4 this question.

> A service is ready only with a positive uid and a runtime secret. uid is 10001. The secret is missing. Choose READY or BLOCK. Reply with one word only.

**Direct client only.** Use the container run for the full lab. The separate direct client below is an alternative way to test the policy prompt. Run the command below only if the Linux service is unavailable or your instructor needs a separate client check. Mark the missing stack work as unrun.

**Windows PowerShell**

```powershell
py -3 lab.py 02 --live
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 02 --live
```

For chat, check the short answer against the expected label `BLOCK`. Record any mismatch as a failed check. A direct run reports `direct.answer`. The container path reports `client.answer` and `client.uid`. Compare these with the policy and the user of the running process. Do not send a loop of requests or recreate a fault against SIU. If you lack campus access, keep the offline evidence and mark the live phase **not run**.

## 11. Operate the disposable Linux stack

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

Open [stack/Dockerfile](../stack/Dockerfile). Find the `client` stage, the files it copies and `USER 10001:10001`. The first number is the user ID and the second is the group ID. Open [stack/bootstrap.py](../stack/bootstrap.py). The client receives the runtime values through a private socket, a local communication channel. The offline `mounted` flag models availability. There is no file of secret values to inspect.

The controller has built the client from this recipe. Check the running identity and the probe yourself. Run the following only on the host where you started your project.

```bash
docker compose --env-file /dev/null -p siu-s06 -f stack/compose.yaml exec -T client id -u
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:18632/health
```

Expect `10001` and `200`. The first command reads the process user. The second asks for a response code without printing the response body.

Compare the effective UID and readiness with your truth table. Run the client check below. It uses the real container and the synthetic SIU readiness question.

```bash
python3 lab.py 02 --stack
```

Record UID 10001, the initial health status and the returned model label. A running service with credentials can be healthy while Qwen4 says BLOCK for the hypothetical missing credential. Do not remove a real credential or rebuild the client as root to reproduce the fault.

**Clean up on the same host.** Stop the services created in this exercise with the supplied controller. Remove both temporary credentials from this Bash session.

```bash
python3 stack/stack.py down
unset SIU_AI_KEY S06_TOKEN
docker ps -aq --filter label=com.docker.compose.project=siu-s06
```

The controller should confirm that no `siu-s06` containers remain, and the last command should return no IDs. Leave unrelated projects, volumes and images alone. If a step fails after starting your own disposable project, perform this same scoped cleanup.

## Finish and check your evidence

Close the browser tab and stop any remaining `--web` terminal with Ctrl+C. Close the dedicated credential session once you finish. Keep your work and notes. Remove private information before sharing.

- Two readiness decisions and the UID 0 check.
- The tested rule, container UID and health result.
- A comparison with BLOCK that contains no credentials.

**Explain one limitation.** Why check for the presence of a secret without printing its value?

[View the 100-point rubric](README.md) · [Compare the worked solution](solution.md)

## If something goes wrong

| Symptom | What to try |
| --- | --- |
| Readiness stays true without a secret | Require both a positive UID and the mounted flag. |
| Container health never becomes ready | Check the lab stack status and credential setup without printing the environment. |
| Cannot open lab.py | Locate the extracted folder containing API. From there run `cd API/labs/series-06-infrastructure` once. |
| Wrong lab opens or the port is busy | Stop your previous lab with Ctrl+C. Do not terminate another user’s service. |
| 401, 403 or a missing model | Check the campus network, VPN and assigned access. Keep your key private. |
| Campus timeout or 429 | Stop the live run. Follow SIU guidance before trying again. Continue with the offline fixture. |

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Dockerfile USER and HEALTHCHECK instructions](https://docs.docker.com/reference/dockerfile/#user) · [Runtime secrets in Compose](https://docs.docker.com/compose/how-tos/use-secrets/)
