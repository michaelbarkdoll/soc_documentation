# Series 6 · Lab 01. Trace a Qwen4 request

[Series 6](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Download all ten labs (ZIP)](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip)

[Editable handout](handout.docx) · [Tagged PDF](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test record](../TESTING.md)

**Can a correct answer still miss a 500 ms target?**

A student reports that the campus chat assistant answered correctly, but took too long. The service team asks for one trace. You have a pair of clock readings and two token counters. Use them to decide whether the request met its target, then measure one real call.

**Time** 45–60 minutes · **Prerequisites** Read a Python dictionary and subtract two times.

## What you will learn

- Measure one request from the client’s point of view.
- Keep elapsed time separate from token counts.
- Check a model’s label against a known threshold.

## Terms you will use

| Term | Meaning in this lab |
| --- | --- |
| Latency | Time from the start of a request until its response arrives. |
| Token | A piece of text counted by a model. A word can use several tokens. |
| Trace | A sequence of observations for one request. |

[Series glossary](../GLOSSARY.md)

## Start here

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip). Open `START-HERE.html` to find this guide offline. Keep the entire `API` directory together.
2. Open a terminal in the folder containing `API`. Run `cd API/labs/series-06-infrastructure` once. Look for `lab.py` beside `01-trace`.
3. Use CPython 3.12 for the examples. The standard-library client supports Python 3.10 or newer. No packages, accounts or containers are needed for offline practice.
4. Predict the answer below and run the commands for your system, one line at a time. The final command starts a local website and keeps the terminal busy.

**Offline prediction.** A request starts at 100 ms and finishes at 460 ms. How much of a 500 ms allowance remains?

**Windows PowerShell**

```powershell
py -3 lab.py 01
py -3 lab.py 01 --test
py -3 lab.py 01 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 01
python3 lab.py 01 --test
python3 lab.py 01 --web
```

Open `http://127.0.0.1:18630/` on the same machine. In WSL use your Windows browser. In a Linux desktop VM, use the guest’s browser. Select **Run fixture**. Check the first result against the values below. Press Ctrl+C in the terminal to close the website.

**Elapsed** `360 ms` · **Total tokens** `42` · **500 ms target** `OK`

## Your assignment

1. Circle the two clock readings. Subtract the start from the finish.
2. Add 30 input tokens and 12 output tokens. Keep the units visible.
3. Move the finish to 820 ms. Compare the new duration with 500 ms.

Your offline program is [`01-trace/starter.py`](starter.py). Edit the function `decide(d)` in that file. Return the elapsed milliseconds. The two timestamps share one clock. Follow the [illustrated walkthrough](walkthrough.md) for the changed input, safe fault, tests and cleanup.

[Starter](starter.py) · [Worked source](solved.py) · [Fixture](data.json) · [Tests](test_lab.py) · [Lesson data](lesson.json) · [Launcher](../lab.py)

## Live and local requirements

Measure one real Qwen4 call and check its label against the time in the prompt.

**Client requirements.** Use a private terminal and a browser. These exercises run on Windows PowerShell, WSL Ubuntu or Linux without a GPU or model installation. The offline calculations use local data only.

**Live SIU task.** Ask Qwen4 to classify a synthetic duration of 720 ms against a 500 ms limit. Expect SLOW. Separately record the time and usage of this real call. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Complete the offline exercise before the live phase. Never enter a key in this lab’s browser, a file or a command line. Use only the supplied synthetic task. Keep load and failure experiments on your own machine.

## How the experiment works

| Step | What to watch |
| --- | --- |
| Start | Record the client clock just before sending. |
| Finish | Read the same clock after receiving the reply. |
| Account | Add the input and output counts in usage. |
| Judge | Check timing and the model’s answer separately. |

**Common mistake.** The 720 ms in the question describes a fictional request. Your own call has a separate duration.

## Challenge

Keep the 100 ms start. Find the last finish that meets the target and the first whole millisecond that misses it.

Test the change in a local copy or a short offline test. Keep the original [fixture](data.json) intact. Use the [solution](solution.md) to check your reasoning after you try it.

## What to submit

- Two timed rows with units and token totals.
- Your duration function and a boundary test.
- The live label, measured duration and one limit of the evidence.

Include one prediction and the result that tested it. Mark any unrun check **not run** with the reason. Omit keys, request headers, private details and raw terminal captures. A fixture demonstrates a rule. A real service observation needs its own evidence.

## Rubric

| Criterion | Points |
| --- | --- |
| Two correct predictions with units | 20 |
| Elapsed time function and boundary test | 30 |
| Trace, usage and live label check | 30 |
| Explanation of what one call cannot establish | 20 |
| Total | 100 |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| Your result is 460 ms | Subtract start_ms. The clock did not start at zero. |
| The live time differs from 720 ms | Read the model’s label and your timer as two separate observations. |

## Discuss

What else besides generating tokens can add to the time measured by a client?

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Timing intervals in Python](https://docs.python.org/3/library/time.html#time.perf_counter)
