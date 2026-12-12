# Series 6 · Lab 03. Compare a proxy alias with a direct call

[Series 6](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Download all ten labs (ZIP)](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip)

[Editable handout](handout.docx) · [Tagged PDF](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test record](../TESTING.md)

**If a local name and a direct request reach the same model, what evidence should agree?**

An instructor wants every laptop to use one stable model name, even if a lab administrator later changes its destination. Your task is to show the path taken by one request and decide what happens when a name has been retired.

**Time** 75–100 minutes · **Prerequisites** Read a Python dictionary and run the Lab 02 client on a dedicated Linux Docker host.

## What you will learn

- Resolve a model alias with an exact lookup.
- Keep local and campus credentials separate.
- Compare a direct call and a call through LiteLLM.

## Terms you will use

| Term | Meaning in this lab |
| --- | --- |
| Proxy | A service that accepts a request and forwards it to another service. |
| Alias | A local name that refers to a configured model. |
| Upstream | The destination that receives the forwarded request. |

[Series glossary](../GLOSSARY.md)

## Start here

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip). Open `START-HERE.html` to find this guide offline. Keep the entire `API` directory together.
2. Open a terminal in the folder containing `API`. Run `cd API/labs/series-06-infrastructure` once. Look for `lab.py` beside `03-proxy`.
3. Use CPython 3.12 for the examples. The standard-library client supports Python 3.10 or newer. No packages, accounts or containers are needed for offline practice.
4. Predict the answer below and run the commands for your system, one line at a time. The final command starts a local website and keeps the terminal busy.

**Offline prediction.** The local table has one entry named campus-chat. Where will the proxy send a request named retired?

**Windows PowerShell**

```powershell
py -3 lab.py 03
py -3 lab.py 03 --test
py -3 lab.py 03 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 03
python3 lab.py 03 --test
python3 lab.py 03 --web
```

Open `http://127.0.0.1:18630/` on the same machine. In WSL use your Windows browser. In a Linux desktop VM, use the guest’s browser. Select **Run fixture**. Check the first result against the values below. Press Ctrl+C in the terminal to close the website.

**Alias** `campus-chat` · **Upstream model** `Qwen4-35B-A3B-128K` · **Decision** `route`

## Your assignment

1. Read the alias and locate its exact key in routes.
2. Write down the upstream model ID, including the context suffix.
3. Switch to retired. Verify that the lookup stops locally.

Your offline program is [`03-proxy/starter.py`](starter.py). Edit the function `decide(d)` in that file. Look up the exact alias. Return "unmapped" if it is missing. Follow the [illustrated walkthrough](walkthrough.md) for the changed input, safe fault, tests and cleanup.

[Starter](starter.py) · [Worked source](solved.py) · [Fixture](data.json) · [Tests](test_lab.py) · [Lesson data](lesson.json) · [Launcher](../lab.py)

## Live and local requirements

Compare direct Qwen4 access with the local LiteLLM alias on your Linux host.

**Linux stack.** Use a dedicated Linux x86-64 host with Docker Engine 29.10.2, Compose v2.40.3 and a local Docker context. The [image recipe](../stack/Dockerfile) pins Python 3.12.12 and LiteLLM 1.113.3. No GPU is needed. Windows, WSL and Linux can run the Python client independently. Run the container activity alongside Docker on the Linux host. Read the [pinned setup](../stack/README.md) before building.

**Live SIU task.** Ask Qwen4 for the capital of Japan. Expect Tokyo. With the stack running, compare one direct answer with one through campus-chat. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Complete the offline exercise before the live phase. Never enter a key in this lab’s browser, a file or a command line. Use only the supplied synthetic task. Keep load and failure experiments on your own machine.

## How the experiment works

| Step | What to watch |
| --- | --- |
| Read | Locate the name requested by the client. |
| Resolve | Look for an exact entry in the local route table. |
| Forward | Use the configured upstream and its own credential. |
| Compare | Check the answer and route independently. |

**Common mistake.** Two models can both answer Tokyo. Check the route table before attributing either answer to a model.

## Challenge

Try Campus-Chat in a copy of the fixture. Decide whether changing letter case should silently select a route.

Test the change in a local copy or a short offline test. Keep the original [fixture](data.json) intact. Use the [solution](solution.md) to check your reasoning after you try it.

## What to submit

- An annotated direct path and proxy path with credential names only.
- An exact lookup function with a missing-name test.
- A comparison of the two answers and a routing limitation.

Include one prediction and the result that tested it. Mark any unrun check **not run** with the reason. Omit keys, request headers, private details and raw terminal captures. A fixture demonstrates a rule. A real service observation needs its own evidence.

## Rubric

| Criterion | Points |
| --- | --- |
| Both request paths and credential boundaries | 20 |
| Exact lookup and local rejection | 30 |
| Observed direct and aliased results | 30 |
| Explanation of what matching answers prove | 20 |
| Total | 100 |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| A retired name still resolves | Remove the default model from your lookup and return unmapped for a missing key. |
| Only the proxy path fails | Check its health, local token and the exact configured alias before making another call. |

## Discuss

Which setting would you inspect if the direct call worked and the alias failed?

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [LiteLLM model list and provider configuration](https://docs.litellm.ai/docs/proxy/configs)
