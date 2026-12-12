# Series 6 · Lab 02. Package a non-root client

[Series 6](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Download all ten labs (ZIP)](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip)

[Editable handout](handout.docx) · [Tagged PDF](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test record](../TESTING.md)

**Should a process that is running but missing its secret accept a request?**

A teaching assistant can start the client but sees requests rejected. The lab requires the process to use an ordinary account and to receive its credential when it starts. Test each requirement before deciding whether to send work.

**Time** 75–100 minutes · **Prerequisites** Use a terminal, read a Boolean condition and access a Linux Docker host for the container task.

## What you will learn

- Check a container’s numeric user ID.
- Provide a local token only at runtime.
- Distinguish a running process from a ready client.

## Terms you will use

| Term | Meaning in this lab |
| --- | --- |
| Image | A reusable package of a program and its dependencies. |
| Container | A running instance of an image with its own process environment. |
| UID | The numeric user ID of a Linux process. Zero identifies root. |
| Readiness | Whether the service can accept the work it was designed to handle. |

[Series glossary](../GLOSSARY.md)

## Start here

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip). Open `START-HERE.html` to find this guide offline. Keep the entire `API` directory together.
2. Open a terminal in the folder containing `API`. Run `cd API/labs/series-06-infrastructure` once. Look for `lab.py` beside `02-client`.
3. Use CPython 3.12 for the examples. The standard-library client supports Python 3.10 or newer. No packages, accounts or containers are needed for offline practice.
4. Predict the answer below and run the commands for your system, one line at a time. The final command starts a local website and keeps the terminal busy.

**Offline prediction.** A client runs as UID 10001 with its secret present. What should change if the secret disappears?

**Windows PowerShell**

```powershell
py -3 lab.py 02
py -3 lab.py 02 --test
py -3 lab.py 02 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 02
python3 lab.py 02 --test
python3 lab.py 02 --web
```

Open `http://127.0.0.1:18630/` on the same machine. In WSL use your Windows browser. In a Linux desktop VM, use the guest’s browser. Select **Run fixture**. Check the first result against the values below. Press Ctrl+C in the terminal to close the website.

**User ID** `10001` · **Secret present** `True` · **Ready** `True` · **HTTP status** `200`

## Your assignment

1. Check that the user ID is greater than zero.
2. Find the mounted flag. It records availability without exposing the secret.
3. Remove only that flag in the second case. Predict whether the client is ready.

Your offline program is [`02-client/starter.py`](starter.py). Edit the function `decide(d)` in that file. Return a Boolean. Require a positive user ID and a runtime secret. Follow the [illustrated walkthrough](walkthrough.md) for the changed input, safe fault, tests and cleanup.

[Starter](starter.py) · [Worked source](solved.py) · [Fixture](data.json) · [Tests](test_lab.py) · [Lesson data](lesson.json) · [Launcher](../lab.py)

## Live and local requirements

Run the non-root client in a Linux container and check its UID and health. Use the supplied model task to check your readiness rule.

**Linux stack.** Use a dedicated Linux x86-64 host with Docker Engine 29.10.2, Compose v2.40.3 and a local Docker context. The [image recipe](../stack/Dockerfile) pins Python 3.12.12 and LiteLLM 1.113.3. No GPU is needed. Windows, WSL and Linux can run the Python client independently. Run the container activity alongside Docker on the Linux host. Read the [pinned setup](../stack/README.md) before building.

**Live SIU task.** Ask Qwen4 whether a client with UID 10001 and a missing secret may take work. Expect BLOCK. Compare that decision with your local rule. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Complete the offline exercise before the live phase. Never enter a key in this lab’s browser, a file or a command line. Use only the supplied synthetic task. Keep load and failure experiments on your own machine.

## How the experiment works

| Step | What to watch |
| --- | --- |
| Build | Read the image recipe and find the user setting. |
| Start | Supply the local credential at runtime. |
| Probe | Check readiness and the running user ID. |
| Decide | Allow work only if both conditions hold. |

**Common mistake.** A process can keep running even if a required credential is unavailable.

## Challenge

Test UID 0 with a mounted secret. Explain why a credential by itself cannot make this client ready.

Test the change in a local copy or a short offline test. Keep the original [fixture](data.json) intact. Use the [solution](solution.md) to check your reasoning after you try it.

## What to submit

- Two readiness decisions and the UID 0 check.
- The tested rule, container UID and health result.
- A comparison with BLOCK that contains no credentials.

Include one prediction and the result that tested it. Mark any unrun check **not run** with the reason. Omit keys, request headers, private details and raw terminal captures. A fixture demonstrates a rule. A real service observation needs its own evidence.

## Rubric

| Criterion | Points |
| --- | --- |
| Predictions for both input flags | 20 |
| Correct two-condition rule with a root test | 30 |
| Container UID, health and live policy evidence | 30 |
| Runtime secret handling and cleanup | 20 |
| Total | 100 |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| Readiness stays true without a secret | Require both a positive UID and the mounted flag. |
| Container health never becomes ready | Check the lab stack status and credential setup without printing the environment. |

## Discuss

Why check for the presence of a secret without printing its value?

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Dockerfile USER and HEALTHCHECK instructions](https://docs.docker.com/reference/dockerfile/#user) · [Runtime secrets in Compose](https://docs.docker.com/compose/how-tos/use-secrets/)
