# Series 6 · Lab 04. Serve a small model with vLLM

[Series 6](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Download all ten labs (ZIP)](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip)

[Editable handout](handout.docx) · [Tagged PDF](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test record](../TESTING.md)

**What does a successful response tell you if the answer is wrong?**

Your team is considering a small local model for classroom demonstrations. Before making a recommendation, show that the server can answer a request and that you can check the content independently. Use the capital of France as a fact you can check by hand.

**Time** 90–150 minutes, plus downloads · **Prerequisites** Use a Linux terminal on a compatible x86-64 CPU host. Check the vLLM setup guide before downloading.

## What you will learn

- Check host support and the model license.
- Serve a tiny model with vLLM on Linux.
- Score a completion and a Qwen4 reply against the same fact.

## Terms you will use

| Term | Meaning in this lab |
| --- | --- |
| vLLM | Software that runs a model and serves requests. |
| Inference | Using learned model weights to produce a prediction. |
| Completion | Text a model adds after a supplied prompt. |
| Weights | The numerical parameters learned during training. |

[Series glossary](../GLOSSARY.md)

## Start here

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip). Open `START-HERE.html` to find this guide offline. Keep the entire `API` directory together.
2. Open a terminal in the folder containing `API`. Run `cd API/labs/series-06-infrastructure` once. Look for `lab.py` beside `04-vllm`.
3. Use CPython 3.12 for the examples. The standard-library client supports Python 3.10 or newer. No packages, accounts or containers are needed for offline practice.
4. Predict the answer below and run the commands for your system, one line at a time. The final command starts a local website and keeps the terminal busy.

**Offline prediction.** Will a leading space and a final period prevent the answer “ Paris.” from matching paris?

**Windows PowerShell**

```powershell
py -3 lab.py 04
py -3 lab.py 04 --test
py -3 lab.py 04 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 04
python3 lab.py 04 --test
python3 lab.py 04 --web
```

Open `http://127.0.0.1:18630/` on the same machine. In WSL use your Windows browser. In a Linux desktop VM, use the guest’s browser. Select **Run fixture**. Check the first result against the values below. Press Ctrl+C in the terminal to close the website.

**Completion** `Paris.` · **Contains Paris** `True`

## Your assignment

1. Inspect the exact returned text, including its punctuation.
2. Compare a lowercase version with the target word.
3. Replace Paris with Lyon and record whether the factual check still passes.

Your offline program is [`04-vllm/starter.py`](starter.py). Edit the function `decide(d)` in that file. Return whether the substring paris occurs, ignoring letter case. Follow the [illustrated walkthrough](walkthrough.md) for the changed input, safe fault, tests and cleanup.

[Starter](starter.py) · [Worked source](solved.py) · [Fixture](data.json) · [Tests](test_lab.py) · [Lesson data](lesson.json) · [Launcher](../lab.py)

## Live and local requirements

Serve the licensed model on a compatible Linux CPU and compare its completion with Qwen4.

**Linux serving host.** Use an isolated Ubuntu x86-64 host that exposes AVX512F and AVX512_BF16, with at least 12 GiB free RAM and 20 GiB free storage. The CPU recipe uses vLLM 0.24.0 and Python 3.12.16. No GPU is needed. Windows, WSL and Linux clients can do the offline and SIU exercises independently. Run the local comparison beside vLLM on a compatible Linux host. Review the [pinned setup](../stack/README.md) before downloading weights.

**Live SIU task.** Ask Qwen4 for the capital of France. Expect Paris. Compare its chat reply with a completion from the tiny local model. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Complete the offline exercise before the live phase. Never enter a key in this lab’s browser, a file or a command line. Use only the supplied synthetic task. Keep load and failure experiments on your own machine.

## How the experiment works

| Step | What to watch |
| --- | --- |
| Prepare | Check the host, model revision and license. |
| Serve | Start the Linux CPU service on the local machine. |
| Probe | Wait for health before requesting a completion. |
| Score | Check the returned text against the expected place name. |

**Common mistake.** A healthy server can generate an incorrect answer. A text match can also accept a negated claim.

## Challenge

Try “Paris is wrong” against your rule. Explain the false positive and propose a stricter test for a one-word answer.

Test the change in a local copy or a short offline test. Keep the original [fixture](data.json) intact. Use the [solution](solution.md) to check your reasoning after you try it.

## What to submit

- Host capabilities, model ID, revision and license.
- The tested text rule and one false positive.
- Health, both model results and a separate factual judgment.

Include one prediction and the result that tested it. Mark any unrun check **not run** with the reason. Omit keys, request headers, private details and raw terminal captures. A fixture demonstrates a rule. A real service observation needs its own evidence.

## Rubric

| Criterion | Points |
| --- | --- |
| Host and license checks | 20 |
| Text test with a counterexample | 30 |
| Real vLLM and Qwen4 evidence | 30 |
| Interpretation and safe shutdown | 20 |
| Total | 100 |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| The local model never becomes ready | Check CPU flags, available memory and the pinned Linux setup. |
| A wrong answer passes | Read the whole reply. A substring check only proves that the characters occurred. |

## Discuss

How would you score a full sentence that mentions two different cities?

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SmolLM2-135M-Instruct model card and Apache-2.0 license](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) · [vLLM CPU installation requirements](https://docs.vllm.ai/en/latest/getting_started/installation/cpu/) · [Serving a model online with vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/)
