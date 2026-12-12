# Series 6 · Lab 05. Route chat and embedding requests

[Series 6](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Download all ten labs (ZIP)](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip)

[Editable handout](handout.docx) · [Tagged PDF](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test record](../TESTING.md)

**Which request can rank a rollback note, and which one can name the action to take?**

A practice deployment broke a service. You have two possible notes, one about returning to a working release and another about a cafeteria. First find the more relevant note. Then ask the chat model to name the action a technician should take.

**Time** 75–100 minutes · **Prerequisites** Read JSON fields, compare decimal numbers and use the isolated proxy from Lab 03.

## What you will learn

- Route a task to the correct API path.
- Match each route to its input and result fields.
- Compare a ranked note with a chat decision.

## Terms you will use

| Term | Meaning in this lab |
| --- | --- |
| Endpoint | The address and request method for an operation. |
| Embedding | A list of numbers representing a passage. |
| Cosine similarity | A score for how closely two vectors point in the same direction. |

[Series glossary](../GLOSSARY.md)

## Start here

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip). Open `START-HERE.html` to find this guide offline. Keep the entire `API` directory together.
2. Open a terminal in the folder containing `API`. Run `cd API/labs/series-06-infrastructure` once. Look for `lab.py` beside `05-routing`.
3. Use CPython 3.12 for the examples. The standard-library client supports Python 3.10 or newer. No packages, accounts or containers are needed for offline practice.
4. Predict the answer below and run the commands for your system, one line at a time. The final command starts a local website and keeps the terminal busy.

**Offline prediction.** A student asks which note describes restoring service. Should the first request return a sentence or vectors?

**Windows PowerShell**

```powershell
py -3 lab.py 05
py -3 lab.py 05 --test
py -3 lab.py 05 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 05
python3 lab.py 05 --test
python3 lab.py 05 --web
```

Open `http://127.0.0.1:18630/` on the same machine. In WSL use your Windows browser. In a Linux desktop VM, use the guest’s browser. Select **Run fixture**. Check the first result against the values below. Press Ctrl+C in the terminal to close the website.

**Model** `Qwen3-Embedding-4B` · **Route** `/v1/embeddings` · **Output** `vector`

## Your assignment

1. Read the task named embed. Choose the endpoint that returns vectors.
2. Find the model ID and the output type for the first task.
3. Change to chat, compare both paths and reject an unsupported task locally.

Your offline program is [`05-routing/starter.py`](starter.py). Edit the function `decide(d)` in that file. Map embed and chat to their API paths. Return "unsupported" otherwise. Follow the [illustrated walkthrough](walkthrough.md) for the changed input, safe fault, tests and cleanup.

[Starter](starter.py) · [Worked source](solved.py) · [Fixture](data.json) · [Tests](test_lab.py) · [Lesson data](lesson.json) · [Launcher](../lab.py)

## Live and local requirements

Rank the two notes by embedding similarity and check the chat decision via the local proxy.

**Linux stack.** Use a dedicated Linux x86-64 host with Docker Engine 29.10.2, Compose v2.40.3 and a local Docker context. The [image recipe](../stack/Dockerfile) pins Python 3.12.12 and LiteLLM 1.113.3. No GPU is needed. Windows, WSL and Linux can run the Python client independently. Run the container activity alongside Docker on the Linux host. Read the [pinned setup](../stack/README.md) before building.

**Live SIU task.** Embed a recovery query and two candidate notes. Expect the rollback note ahead of the cafeteria note. Ask Qwen4 to name the recovery action and check for ROLLBACK. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Complete the offline exercise before the live phase. Never enter a key in this lab’s browser, a file or a command line. Use only the supplied synthetic task. Keep load and failure experiments on your own machine.

## How the experiment works

| Step | What to watch |
| --- | --- |
| Classify | Decide whether you need a vector or text. |
| Route | Select the API path that handles that task. |
| Rank | Compare the query vector with each candidate. |
| Explain | Check a chat label against the matching note. |

**Common mistake.** An embedding is a numerical representation. To use it for search, compare it with the other vectors.

## Challenge

Try a third task called summarize. Decide how to handle it before sending data. Explain why an unknown task should have no default route.

Test the change in a local copy or a short offline test. Keep the original [fixture](data.json) intact. Use the [solution](solution.md) to check your reasoning after you try it.

## What to submit

- A route table with model, path, request and result fields.
- Your tested router with an unknown-task case.
- The two ranks, chat label and your explanation.

Include one prediction and the result that tested it. Mark any unrun check **not run** with the reason. Omit keys, request headers, private details and raw terminal captures. A fixture demonstrates a rule. A real service observation needs its own evidence.

## Rubric

| Criterion | Points |
| --- | --- |
| Correct task and response types | 20 |
| Routing code and unsupported case | 30 |
| Live ranking and chat evidence | 30 |
| Reasoned comparison and limitations | 20 |
| Total | 100 |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| No message appears in an embedding response | Inspect the vectors in data, then compare them. |
| The wrong note ranks first | Match each vector to its input index and check the ordering of the scores. |

## Discuss

Could a high similarity score prove that a rollback has already succeeded?

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SIU embedding example and response format](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md) · [LiteLLM model configuration](https://docs.litellm.ai/docs/proxy/configs)
