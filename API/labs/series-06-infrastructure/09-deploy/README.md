# Series 6 · Lab 09. Diagnose a broken Compose deployment

[Series 6](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Download all ten labs (ZIP)](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip)

[Editable handout](handout.docx) · [Tagged PDF](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test record](../TESTING.md)

**How can a valid Compose deployment send its client to the wrong port?**

The new client starts, yet a readiness check fails. The proxy may still be healthy. Your job is to locate one wrong setting, restore the client and collect enough evidence to show the problem is fixed.

**Time** 80–110 minutes · **Prerequisites** Work on a dedicated Linux Docker host and understand the client, proxy and health checks from prior labs.

## What you will learn

- Inspect the host and port in a local service connection.
- Diagnose a mismatch using readiness evidence.
- Restore the correct configuration and verify recovery.

## Terms you will use

| Term | Meaning in this lab |
| --- | --- |
| Compose | Docker’s tool for defining and running related containers together. |
| Port | A number identifying a network endpoint on a host. |
| Configuration | Settings that determine how a program operates. |
| Loopback | An address such as 127.0.0.1 that refers to the current machine. |

[Series glossary](../GLOSSARY.md)

## Start here

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip). Open `START-HERE.html` to find this guide offline. Keep the entire `API` directory together.
2. Open a terminal in the folder containing `API`. Run `cd API/labs/series-06-infrastructure` once. Look for `lab.py` beside `09-deploy`.
3. Use CPython 3.12 for the examples. The standard-library client supports Python 3.10 or newer. No packages, accounts or containers are needed for offline practice.
4. Predict the answer below and run the commands for your system, one line at a time. The final command starts a local website and keeps the terminal busy.

**Offline prediction.** The client targets port 18639 while the local proxy expects 18633. Which value should change?

**Windows PowerShell**

```powershell
py -3 lab.py 09
py -3 lab.py 09 --test
py -3 lab.py 09 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 09
python3 lab.py 09 --test
python3 lab.py 09 --web
```

Open `http://127.0.0.1:18630/` on the same machine. In WSL use your Windows browser. In a Linux desktop VM, use the guest’s browser. Select **Run fixture**. Check the first result against the values below. Press Ctrl+C in the terminal to close the website.

**Client target** `18639` · **Proxy port** `18633` · **Ready** `False` · **HTTP status** `503`

## Your assignment

1. Compare the configured and expected ports digit by digit.
2. Record the first decision before changing any setting.
3. Correct only the configured port and verify the new decision.

Your offline program is [`09-deploy/starter.py`](starter.py). Edit the function `decide(d)` in that file. Return whether the configured and expected port numbers match. Follow the [illustrated walkthrough](walkthrough.md) for the changed input, safe fault, tests and cleanup.

[Starter](starter.py) · [Worked source](solved.py) · [Fixture](data.json) · [Tests](test_lab.py) · [Lesson data](lesson.json) · [Launcher](../lab.py)

## Live and local requirements

Break and repair only the disposable Compose project. Ask SIU to compare the two fictional ports.

**Linux stack.** Use a dedicated Linux x86-64 host with Docker Engine 29.10.2, Compose v2.40.3 and a local Docker context. The [image recipe](../stack/Dockerfile) pins Python 3.12.12 and LiteLLM 1.113.3. No GPU is needed. Windows, WSL and Linux can run the Python client independently. Run the container activity alongside Docker on the Linux host. Read the [pinned setup](../stack/README.md) before building.

**Live SIU task.** Ask Qwen4 to compare the two fictional port numbers. Expect MISMATCH. Verify recovery on your own local stack. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Complete the offline exercise before the live phase. Never enter a key in this lab’s browser, a file or a command line. Use only the supplied synthetic task. Keep load and failure experiments on your own machine.

## How the experiment works

| Step | What to watch |
| --- | --- |
| Deploy | Start the dedicated project and check its initial health. |
| Change | Introduce one controlled local mismatch. |
| Locate | Compare the configured port with the expected destination. |
| Restore | Apply the known good settings and repeat the same checks. |

**Common mistake.** An integer can be a valid port number while still pointing to the wrong service.

## Challenge

Set both fixture ports to the same unused number. Explain why equality can pass even when no service listens there.

Test the change in a local copy or a short offline test. Keep the original [fixture](data.json) intact. Use the [solution](solution.md) to check your reasoning after you try it.

## What to submit

- Healthy, broken and restored local observations.
- A tested port check and one counterexample.
- The model’s diagnosis, your own evidence and cleanup result.

Include one prediction and the result that tested it. Mark any unrun check **not run** with the reason. Omit keys, request headers, private details and raw terminal captures. A fixture demonstrates a rule. A real service observation needs its own evidence.

## Rubric

| Criterion | Points |
| --- | --- |
| Baseline and fault prediction | 20 |
| Port equality rule with a counterexample | 30 |
| Real failure, restored health and live diagnosis | 30 |
| Justified fix and project-only cleanup | 20 |
| Total | 100 |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| A local status check fails before the exercise | Resolve the initial host or port conflict before introducing a fault. |
| The corrected fixture passes but the client fails | Check the deployed configuration and probe the real client again. |

## Discuss

Which extra observation would distinguish matching configuration from a reachable endpoint?

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Compose startup order and health checks](https://docs.docker.com/compose/how-tos/startup-order/) · [Docker Compose service networking](https://docs.docker.com/compose/how-tos/networking/)
