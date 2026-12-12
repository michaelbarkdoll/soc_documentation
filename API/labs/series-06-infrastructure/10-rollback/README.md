# Series 6 · Lab 10. Roll back and verify recovery

[Series 6](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Download all ten labs (ZIP)](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip)

[Editable handout](handout.docx) · [Tagged PDF](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test record](../TESTING.md)

**When a new release fails, which version should serve requests and how will you verify it?**

A new release is ready for a class demonstration, but its readiness check fails minutes before the session. Decide whether an earlier version can take traffic, prove the restored path works and leave no running lab service behind.

**Time** 90–120 minutes · **Prerequisites** Complete the local proxy, health and Compose tasks. Use a dedicated Linux Docker host.

## What you will learn

- Choose the newest healthy release.
- Compare a restored alias with one direct SIU probe.
- Verify that only the lab’s resources were removed.

## Terms you will use

| Term | Meaning in this lab |
| --- | --- |
| Release | A named version of a service and its settings. |
| Rollback | Restoring an earlier known good version. |
| Probe | A small request with a result you can independently check. |
| Teardown | Stopping and removing the resources created for one project. |

[Series glossary](../GLOSSARY.md)

## Start here

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip). Open `START-HERE.html` to find this guide offline. Keep the entire `API` directory together.
2. Open a terminal in the folder containing `API`. Run `cd API/labs/series-06-infrastructure` once. Look for `lab.py` beside `10-rollback`.
3. Use CPython 3.12 for the examples. The standard-library client supports Python 3.10 or newer. No packages, accounts or containers are needed for offline practice.
4. Predict the answer below and run the commands for your system, one line at a time. The final command starts a local website and keeps the terminal busy.

**Offline prediction.** Blue is older and healthy. Green is newer and failed. Which version should handle the next job?

**Windows PowerShell**

```powershell
py -3 lab.py 10
py -3 lab.py 10 --test
py -3 lab.py 10 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 10
python3 lab.py 10 --test
python3 lab.py 10 --web
```

Open `http://127.0.0.1:18630/` on the same machine. In WSL use your Windows browser. In a Linux desktop VM, use the guest’s browser. Select **Run fixture**. Check the first result against the values below. Press Ctrl+C in the terminal to close the website.

**Latest** `green` · **Selected** `blue` · **Action** `roll back`

## Your assignment

1. Pair blue with the first health flag and green with the second.
2. Inspect green first, then move to blue if necessary.
3. Make both flags true and see which version wins.

Your offline program is [`10-rollback/starter.py`](starter.py). Edit the function `decide(d)` in that file. Choose the newest healthy release from oldest to newest. Otherwise return "stop". Follow the [illustrated walkthrough](walkthrough.md) for the changed input, safe fault, tests and cleanup.

[Starter](starter.py) · [Worked source](solved.py) · [Fixture](data.json) · [Tests](test_lab.py) · [Lesson data](lesson.json) · [Launcher](../lab.py)

## Live and local requirements

Recover the local deployment, compare the two paths with the same small question and verify scoped cleanup.

**Linux stack.** Use a dedicated Linux x86-64 host with Docker Engine 29.10.2, Compose v2.40.3 and a local Docker context. The [image recipe](../stack/Dockerfile) pins Python 3.12.12 and LiteLLM 1.113.3. No GPU is needed. Windows, WSL and Linux can run the Python client independently. Run the container activity alongside Docker on the Linux host. Read the [pinned setup](../stack/README.md) before building.

**Live SIU task.** Ask Qwen4 to choose between healthy blue and failed green. Expect BLUE. After local recovery compare the direct and proxy paths. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Complete the offline exercise before the live phase. Never enter a key in this lab’s browser, a file or a command line. Use only the supplied synthetic task. Keep load and failure experiments on your own machine.

## How the experiment works

| Step | What to watch |
| --- | --- |
| Identify | Match each release with its own health result. |
| Decide | Search from newest to oldest and stop if none is healthy. |
| Recover | Restore the healthy path and verify its behavior. |
| Close | Remove only this lab project and verify its state. |

**Common mistake.** An older release can also be unhealthy. Require evidence before sending traffic to it.

## Challenge

Set both health flags to false. Verify that your rule returns stop and explain why a blind rollback could fail.

Test the change in a local copy or a short offline test. Keep the original [fixture](data.json) intact. Use the [solution](solution.md) to check your reasoning after you try it.

## What to submit

- An incident timeline with a decision at each checkpoint.
- Your tested selection function and no-healthy case.
- A tiny recovered-path comparison and scoped teardown evidence.

Include one prediction and the result that tested it. Mark any unrun check **not run** with the reason. Omit keys, request headers, private details and raw terminal captures. A fixture demonstrates a rule. A real service observation needs its own evidence.

## Rubric

| Criterion | Points |
| --- | --- |
| Timeline and decision points | 20 |
| Newest healthy selection and safe stop | 30 |
| Recovery, direct and aliased evidence | 30 |
| Scope, teardown and incident explanation | 20 |
| Total | 100 |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| The oldest version wins every time | Search in reverse release order while keeping the matching health flags. |
| The local probe fails after rollback | Check the dedicated project’s status and alias mapping before considering another campus call. |

## Discuss

Which evidence would make you stop the rollout even if both health probes pass?

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Compose project isolation](https://docs.docker.com/compose/how-tos/project-name/) · [What docker compose down removes](https://docs.docker.com/reference/cli/docker/compose/down/)
