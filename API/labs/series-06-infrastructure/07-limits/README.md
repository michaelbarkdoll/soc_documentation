# Series 6 · Lab 07. Limit concurrent work and fallback requests

[Series 6](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Download all ten labs (ZIP)](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip)

[Editable handout](handout.docx) · [Tagged PDF](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test record](../TESTING.md)

**How many of five jobs finish if one of four attempts must remain available for fallback?**

Five synthetic student requests arrive at once. The first primary attempt will fail and require a backup. The worker can run two attempts at once but has permission to spend only four attempts total. Decide which jobs will finish.

**Time** 60–80 minutes · **Prerequisites** Use integer arithmetic, minimum and maximum values, and the retry timeline from Lab 06.

## What you will learn

- Reserve one attempt for a local fallback.
- Distinguish simultaneous work from total work.
- Explain why extra slots cannot create more budget.

## Terms you will use

| Term | Meaning in this lab |
| --- | --- |
| Concurrency | How many jobs can be active at one time. |
| Slot | Capacity for one active job. |
| Budget | The total number of attempts available for this exercise. |
| Fallback | A second local path used after the first path fails. |

[Series glossary](../GLOSSARY.md)

## Start here

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip). Open `START-HERE.html` to find this guide offline. Keep the entire `API` directory together.
2. Open a terminal in the folder containing `API`. Run `cd API/labs/series-06-infrastructure` once. Look for `lab.py` beside `07-limits`.
3. Use CPython 3.12 for the examples. The standard-library client supports Python 3.10 or newer. No packages, accounts or containers are needed for offline practice.
4. Predict the answer below and run the commands for your system, one line at a time. The final command starts a local website and keeps the terminal busy.

**Offline prediction.** Five jobs share two slots and four attempts. After reserving one attempt, how many jobs can finish?

**Windows PowerShell**

```powershell
py -3 lab.py 07
py -3 lab.py 07 --test
py -3 lab.py 07 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 07
python3 lab.py 07 --test
python3 lab.py 07 --web
```

Open `http://127.0.0.1:18630/` on the same machine. In WSL use your Windows browser. In a Linux desktop VM, use the guest’s browser. Select **Run fixture**. Check the first result against the values below. Press Ctrl+C in the terminal to close the website.

**Finished** `3` · **Spent** `4` · **Peak in flight** `2` · **Deferred** `2`

## Your assignment

1. Subtract the fallback reservation from the total budget.
2. Group the admitted jobs into rounds of at most two active jobs.
3. Increase the budget to six. Keep the number of slots unchanged.

Your offline program is [`07-limits/starter.py`](starter.py). Edit the function `decide(d)` in that file. Count completed jobs. Reserve one request for a fallback. Do not exceed jobs. Follow the [illustrated walkthrough](walkthrough.md) for the changed input, safe fault, tests and cleanup.

[Starter](starter.py) · [Worked source](solved.py) · [Fixture](data.json) · [Tests](test_lab.py) · [Lesson data](lesson.json) · [Launcher](../lab.py)

## Live and local requirements

Keep every simulated failure, burst and fallback local. Ask SIU to judge a single budget decision.

**Client requirements.** Use a private terminal and a browser. These exercises run on Windows PowerShell, WSL Ubuntu or Linux without a GPU or model installation. The offline calculations use local data only.

**Live SIU task.** Ask Qwen4 whether to start fresh work after three of four attempts have been spent and one is reserved. Expect DEFER. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Complete the offline exercise before the live phase. Never enter a key in this lab’s browser, a file or a command line. Use only the supplied synthetic task. Keep load and failure experiments on your own machine.

## How the experiment works

| Step | What to watch |
| --- | --- |
| Reserve | Keep one attempt available for fallback. |
| Admit | Count how many jobs fit the remaining budget. |
| Schedule | Use no more than the available slots at once. |
| Review | Report completed and deferred work separately. |

**Common mistake.** Two slots limit simultaneous work. A slot can be reused when its job finishes.

## Challenge

Give the worker one attempt and then zero. Show that neither run admits fresh work or returns a negative count.

Test the change in a local copy or a short offline test. Keep the original [fixture](data.json) intact. Use the [solution](solution.md) to check your reasoning after you try it.

## What to submit

- An admission calculation for each budget.
- A tested completion rule and a zero-budget example.
- A schedule, live decision and explanation of the reservation.

Include one prediction and the result that tested it. Mark any unrun check **not run** with the reason. Omit keys, request headers, private details and raw terminal captures. A fixture demonstrates a rule. A real service observation needs its own evidence.

## Rubric

| Criterion | Points |
| --- | --- |
| Reservation arithmetic | 20 |
| Completion rule and boundary tests | 30 |
| Slot schedule and live policy evidence | 30 |
| Reasoning about limits and deferred work | 20 |
| Total | 100 |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| You report two completions in both runs | Apply the slot limit to concurrent jobs, then reuse slots. |
| The zero-budget result is negative | Clamp the remaining allowance to zero before comparing it with demand. |

## Discuss

If you added a third slot without changing the budget, what could actually improve?

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [LiteLLM fallback behavior](https://docs.litellm.ai/docs/proxy/reliability) · [Python queues with deque](https://docs.python.org/3/library/collections.html#collections.deque)
