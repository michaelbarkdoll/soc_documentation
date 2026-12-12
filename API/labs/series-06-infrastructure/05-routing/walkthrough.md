# Series 6 · Lab 05 walkthrough. Route chat and embedding requests

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Solution](solution.md) · [Glossary](../GLOSSARY.md)

**Plan for 75–100 minutes.** A practice deployment broke a service. You have two possible notes, one about returning to a working release and another about a cafeteria. First find the more relevant note. Then ask the chat model to name the action a technician should take.

**Linux stack.** Use a dedicated Linux x86-64 host with Docker Engine 29.10.2, Compose v2.40.3 and a local Docker context. The [image recipe](../stack/Dockerfile) pins Python 3.12.12 and LiteLLM 1.113.3. No GPU is needed. Windows, WSL and Linux can run the Python client independently. Run the container activity alongside Docker on the Linux host. Read the [pinned setup](../stack/README.md) before building.

## 1. Find the series folder

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip) first. Open `START-HERE.html` and find your lab. If you use a Git checkout, start in the folder containing `API`. Use a working copy so you can keep the supplied files.
2. Choose the environment where the client runs. You need only one environment for your first attempt.

- **Native Windows.** In File Explorer choose **Extract All**. Open the extracted folder containing `API`. Click the address bar, type `powershell` and press Enter. Run `py -3 --version` and `Get-ChildItem`. If only `python` works and it reports a supported version, use `python` in place of `py -3` throughout.
- **Ubuntu on Windows.** WSL means Windows Subsystem for Linux. From PowerShell in that folder run `wsl -d Ubuntu`. In Ubuntu run `pwd`, `ls` and `python3 --version`. Look for `API`. If you started in a different folder, navigate to your extracted copy under `/mnt/c/`.
- **Linux VM.** A virtual machine runs its own operating system. Extract the ZIP inside the guest, open the extracted folder and choose **Open in Terminal**. Run `ls` and `python3 --version`. Use a browser in the guest. A terminal-only host can run the console checks but will need a desktop for the illustrated browser exercise.

3. Use CPython 3.12 where available. Python 3.10 or newer is supported for the client. From the folder that contains `API`, run `cd API/labs/series-06-infrastructure` once. Confirm you see `lab.py` with `Get-ChildItem` or `ls`. Run all remaining commands from here.

## 2. Predict before running the offline fixture

A fixture is a saved example you can repeat. Open [`05-routing/data.json`](data.json) in a text editor. JSON stores structured values. Read the `base` section first. A later input replaces only the fields listed under `change`.

Find `task` inside **Fixture input**. The short name `embed` asks for a vector. Sketch the shape of the result you expect, such as a list of numbers. A chat request should produce a message.

**Write a prediction.** A student asks which note describes restoring service. Should the first request return a sentence or vectors?

Use these column headings for your notes. Add one row per case. Leave out all credentials.

| Task | Model or alias | Endpoint | Evidence returned |
| --- | --- | --- | --- |
| Your observation | … | … | … |

## 3. Start the offline browser

The browser uses only the fixture. It cannot call the gateway or launch a container. Choose the command for your terminal.

**Windows PowerShell**

```powershell
py -3 lab.py 05 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 05 --web
```

Keep that terminal open. Visit `http://127.0.0.1:18630/` in your browser. This address points to your own machine. For WSL use your Windows browser. In a desktop VM use the guest browser. Check the **Lab 05** number and **Offline practice** label. Tab moves among the buttons and Enter activates one.

**Figure 1. Find the requested task.**

![The task is embed. Choose a route that returns a numerical representation.](images/start.png)

## 4. Run and read the evidence

Select **Run fixture**. Read **Model**, **Route** and **Output** as a group. Check that the model ID ending in `Embedding-4B` is paired with the embeddings path and vector output. The changed run must switch all three fields.

**Figure 2. Check the embedding path.**

![The router selects /v1/embeddings for the embed task.](images/result.png)

**Model** `Qwen3-Embedding-4B` · **Route** `/v1/embeddings` · **Output** `vector`

**Check your arithmetic or reasoning.** embed maps to /v1/embeddings. The expected response contains vectors.

## 5. Change one input

Read `change` in [data.json](data.json). Predict which output fields will move. Select **Change one input** and look for **Changed input** beneath the buttons.

**Model** `Qwen4-35B-A3B-128K` · **Route** `/v1/chat/completions` · **Output** `text`

chat maps to /v1/chat/completions. The expected response contains a message. Compare the two rows in your notes. Which part of your prediction survived the change?

## 6. Diagnose a local fault

Select **Try a fault**. Find **Local fault**, then check that **Status** says **Stopped safely** and **Remote calls** is **0**. No audio route exists here. Choose embed or chat.

The fixture asks for audio. This local router has only two supported tasks. Return an unsupported decision without trying either campus endpoint.

Choose **Run fixture** once more to restore the baseline view. The controls select examples in memory. They do not rewrite the data file. Return to the terminal and press Ctrl+C.

## 7. Reproduce the exercise in a terminal

Run one line at a time. The first three correspond to the three browser buttons. The last runs the supplied local tests.

**Windows PowerShell**

```powershell
py -3 lab.py 05
py -3 lab.py 05 --change
py -3 lab.py 05 --error
py -3 lab.py 05 --test
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 05
python3 lab.py 05 --change
python3 lab.py 05 --error
python3 lab.py 05 --test
```

Find the same values you just recorded. The intentional fault should be handled. A Python traceback or failed test needs investigation. Compare the [tests](test_lab.py) and [offline operations](../operations.py) with the fixture before proceeding.

## 8. Implement your decision

Your offline program is [`05-routing/starter.py`](starter.py). Edit the function `decide(d)` in that file. Map embed and chat to their API paths. Return "unsupported" otherwise.

1. In your text editor, open `API/labs/series-06-infrastructure/05-routing/starter.py`. Read the function’s instructions. Remove only the line beginning `raise NotImplementedError`.
2. Write your code inside `decide(d)`, with four spaces for the first level. Use the task as the key. Return a path that begins with a slash. Return `unsupported` for any other key. Choosing a path and making a request are separate operations.
3. Save as a Python file, keeping the name `starter.py`. Run the command for your system from the series folder.

**Windows PowerShell**

```powershell
py -3 lab.py 05 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 05 --student
```

Look for `3/3 checks passed` after the base, change and edge rows. An edge case tests a boundary or unusual input. If you see an unexpected value, compare the input with `base` plus that case’s changes. Fix your function and rerun. The offline browser is a reference demonstration. Use `--student` to check your own edits.

## 9. Challenge and explain

Try a third task called summarize. Decide how to handle it before sending data. Explain why an unknown task should have no default route.

Work locally in a separate scratch file or on paper. Keep the supplied data intact. A rollback note can be close in meaning to “restore service after a bad release.” Does a high score say whether anyone has actually applied that rollback?

## 10. Complete the SIU task

Embed a recovery query and two candidate notes. Expect the rollback note ahead of the cafeteria note. Ask Qwen4 to name the recovery action and check for ROLLBACK.

Connect on campus or via the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use your own assigned key in a private terminal. The client can use `SIU_AI_KEY` from its process environment or prompt without echo. Never pass a key as a command argument. Keep keys out of the browser, source, screenshots and reports.

Once per session, use `py -3 lab.py 01 --models` in PowerShell or `python3 lab.py 01 --models` in Linux. Lab 01 provides this shared check for the whole series. It reads `GET https://api.cs.siu.edu/v1/models`. Look for `true` beside `Qwen4-35B-A3B-128K` and `Qwen3-Embedding-4B`. If either is absent, check your assigned access with the [gateway setup instructions](https://soc.siu.edu/resources/ai-api-gateway.php).

The chat path is `POST /v1/chat/completions` with `reasoning_effort` set to `low`. The embedding request uses `POST /v1/embeddings`.

The exercise gives Qwen4 this question.

> A deployment has broken service. Select ROLLBACK to restore the last working release or CONTINUE to keep the broken release. Which restores service? Reply with one word only.

**Direct client only.** Use the stack command for the full routing exercise. It includes the campus model tasks. Run the command below only if the Linux service is unavailable or your instructor needs a separate client check. Mark the missing stack work as unrun.

**Windows PowerShell**

```powershell
py -3 lab.py 05 --live
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 05 --live
```

For chat, check the short answer against the expected label `ROLLBACK`. Also record which candidate ranks first. Read `ranking.rollback` and `ranking.cafeteria`. The higher score should belong to the rollback note. Check `dimensions` for the size of each vector. The direct or aliased chat answer is recorded separately. Do not send a loop of requests or recreate a fault against SIU. If you lack campus access, keep the offline evidence and mark the live phase **not run**.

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

Check [stack/proxy.yaml](../stack/proxy.yaml) for `campus-chat`. This alias handles chat. The embedding request goes directly to SIU with `Qwen3-Embedding-4B`. Open [the client code](../gateway.py) and find the recovery and cafeteria examples. Predict the closest note to the recovery query before running the comparison.

```bash
python3 lab.py 05 --stack
```

Check that the rollback note ranks ahead of the cafeteria note. Match the chat label to the expected action ROLLBACK. These checks address two different questions. One measures relatedness between texts. The other asks the chat model to choose an action. Neither sends an instruction to modify a real service.

**Clean up on the same host.** Stop the services created in this exercise with the supplied controller. Remove both temporary credentials from this Bash session.

```bash
python3 stack/stack.py down
unset SIU_AI_KEY S06_TOKEN
docker ps -aq --filter label=com.docker.compose.project=siu-s06
```

The controller should confirm that no `siu-s06` containers remain, and the last command should return no IDs. Leave unrelated projects, volumes and images alone. If a step fails after starting your own disposable project, perform this same scoped cleanup.

## Finish and check your evidence

Close the browser tab and stop any remaining `--web` terminal with Ctrl+C. Close the dedicated credential session once you finish. Keep your work and notes. Remove private information before sharing.

- A route table with model, path, request and result fields.
- Your tested router with an unknown-task case.
- The two ranks, chat label and your explanation.

**Explain one limitation.** Could a high similarity score prove that a rollback has already succeeded?

[View the 100-point rubric](README.md) · [Compare the worked solution](solution.md)

## If something goes wrong

| Symptom | What to try |
| --- | --- |
| No message appears in an embedding response | Inspect the vectors in data, then compare them. |
| The wrong note ranks first | Match each vector to its input index and check the ordering of the scores. |
| Cannot open lab.py | Locate the extracted folder containing API. From there run `cd API/labs/series-06-infrastructure` once. |
| Wrong lab opens or the port is busy | Stop your previous lab with Ctrl+C. Do not terminate another user’s service. |
| 401, 403 or a missing model | Check the campus network, VPN and assigned access. Keep your key private. |
| Campus timeout or 429 | Stop the live run. Follow SIU guidance before trying again. Continue with the offline fixture. |

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SIU embedding example and response format](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md) · [LiteLLM model configuration](https://docs.litellm.ai/docs/proxy/configs)
