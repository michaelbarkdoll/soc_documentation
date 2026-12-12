# Series 6 · Lab 06. Recover a queue after a timeout or 429

[Series 6](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Download all ten labs (ZIP)](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip)

[Editable handout](handout.docx) · [Tagged PDF](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test record](../TESTING.md)

**Does a third response help if the queue allows only two attempts?**

The help desk sends one job to a practice worker. Its first attempt times out. The second response asks it to slow down. Decide whether it should make another attempt, then compare your rule with a single model judgment about this fictional event.

**Time** 55–75 minutes · **Prerequisites** Read a Python list and follow a loop with a stopping condition.

## What you will learn

- Track attempts in a local queue.
- Distinguish a timeout from HTTP 429.
- Stop when a request succeeds or a retry limit is reached.

## Terms you will use

| Term | Meaning in this lab |
| --- | --- |
| Queue | Work waiting to be processed. |
| Timeout | The caller stopped waiting before it received a result. |
| HTTP 429 | A response indicating too many requests. |
| Retry-After | A response field indicating how long to wait before trying again. |

[Series glossary](../GLOSSARY.md)

## Start here

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip). Open `START-HERE.html` to find this guide offline. Keep the entire `API` directory together.
2. Open a terminal in the folder containing `API`. Run `cd API/labs/series-06-infrastructure` once. Look for `lab.py` beside `06-queue`.
3. Use CPython 3.12 for the examples. The standard-library client supports Python 3.10 or newer. No packages, accounts or containers are needed for offline practice.
4. Predict the answer below and run the commands for your system, one line at a time. The final command starts a local website and keeps the terminal busy.

**Offline prediction.** The event list is timeout, 429, 200. Which events can a worker see with a two-attempt limit?

**Windows PowerShell**

```powershell
py -3 lab.py 06
py -3 lab.py 06 --test
py -3 lab.py 06 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 06
python3 lab.py 06 --test
python3 lab.py 06 --web
```

Open `http://127.0.0.1:18630/` on the same machine. In WSL use your Windows browser. In a Linux desktop VM, use the guest’s browser. Select **Run fixture**. Check the first result against the values below. Press Ctrl+C in the terminal to close the website.

**Attempts** `3` · **Virtual clock** `3 s` · **Job** `complete`

## Your assignment

1. Follow the timeout and add one second to the virtual clock.
2. Read the 429. Wait two virtual seconds before the third attempt.
3. Cap the worker at two attempts. Mark the event it cannot reach.

Your offline program is [`06-queue/starter.py`](starter.py). Edit the function `decide(d)` in that file. Count attempts through the first 200, the end of events or the attempt limit. Follow the [illustrated walkthrough](walkthrough.md) for the changed input, safe fault, tests and cleanup.

[Starter](starter.py) · [Worked source](solved.py) · [Fixture](data.json) · [Tests](test_lab.py) · [Lesson data](lesson.json) · [Launcher](../lab.py)

## Live and local requirements

Keep the queue and all retries local. Send only the fictional policy question to SIU.

**Client requirements.** Use a private terminal and a browser. These exercises run on Windows PowerShell, WSL Ubuntu or Linux without a GPU or model installation. The offline calculations use local data only.

**Live SIU task.** Ask Qwen4 what to do after a fictional 429 with Retry-After of two seconds and an attempt remaining. Expect WAIT. Send no retry traffic. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Complete the offline exercise before the live phase. Never enter a key in this lab’s browser, a file or a command line. Use only the supplied synthetic task. Keep load and failure experiments on your own machine.

## How the experiment works

| Step | What to watch |
| --- | --- |
| Take | Select one job from the local queue. |
| Attempt | Read one simulated event and count it. |
| Wait | Advance the virtual clock only if another attempt is allowed. |
| Stop | End at success or the attempt limit. |

**Common mistake.** A timeout leaves the outcome unknown. Repeating an operation that writes data could apply it twice.

## Challenge

Move 200 to the first position. Count how many later events the worker should consume and how long it should wait.

Test the change in a local copy or a short offline test. Keep the original [fixture](data.json) intact. Use the [solution](solution.md) to check your reasoning after you try it.

## What to submit

- A timeline of attempts and virtual waits.
- A tested stopping rule with early success.
- A live policy label and an explanation of when replay is unsafe.

Include one prediction and the result that tested it. Mark any unrun check **not run** with the reason. Omit keys, request headers, private details and raw terminal captures. A fixture demonstrates a rule. A real service observation needs its own evidence.

## Rubric

| Criterion | Points |
| --- | --- |
| Correct event sequence and wait units | 20 |
| Bounded loop with early exit | 30 |
| Two limits and live policy evidence | 30 |
| Distinction between a timeout and a rejection | 20 |
| Total | 100 |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| The worker reports four attempts | Count the first attempt against the limit. |
| The failed run reports success | Stop reading events once the limit has been reached. |

## Discuss

What evidence would allow you to retry a request that created an order?

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [HTTP 429 in RFC 6585 section 4](https://www.rfc-editor.org/rfc/rfc6585#section-4) · [Retry-After in RFC 9110 section 10.2.3](https://www.rfc-editor.org/rfc/rfc9110#section-10.2.3) · [Python queues with deque](https://docs.python.org/3/library/collections.html#collections.deque)
