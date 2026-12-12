# Series 6 · Lab 08. Read a redacted operations dashboard

[Series 6](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Download all ten labs (ZIP)](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip)

[Editable handout](handout.docx) · [Tagged PDF](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test record](../TESTING.md)

**Can four quick requests hide a fifth request that crosses the latency target?**

Four students report fast service and one reports a long delay. A dashboard shows a health alert even while the local proxy responds to probes. Decide which observations can coexist and which details you can safely share.

**Time** 60–90 minutes · **Prerequisites** Sort numbers, read a chart and run the local client and proxy for health checks.

## What you will learn

- Compute a nearest-rank 95th percentile.
- Compare a latency alert with service health.
- Keep sensitive request content off a dashboard.

## Terms you will use

| Term | Meaning in this lab |
| --- | --- |
| Metric | A numerical observation about a system. |
| p95 | The 95th percentile. This lab uses the first sorted rank that reaches 95 percent. |
| Redaction | Removing details that could expose sensitive information. |
| Health probe | A small check of whether a service meets a defined condition. |

[Series glossary](../GLOSSARY.md)

## Start here

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip). Open `START-HERE.html` to find this guide offline. Keep the entire `API` directory together.
2. Open a terminal in the folder containing `API`. Run `cd API/labs/series-06-infrastructure` once. Look for `lab.py` beside `08-dashboard`.
3. Use CPython 3.12 for the examples. The standard-library client supports Python 3.10 or newer. No packages, accounts or containers are needed for offline practice.
4. Predict the answer below and run the commands for your system, one line at a time. The final command starts a local website and keeps the terminal busy.

**Offline prediction.** Four of five durations are below 250 ms. Can the 95th percentile still exceed 500 ms?

**Windows PowerShell**

```powershell
py -3 lab.py 08
py -3 lab.py 08 --test
py -3 lab.py 08 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 08
python3 lab.py 08 --test
python3 lab.py 08 --web
```

Open `http://127.0.0.1:18630/` on the same machine. In WSL use your Windows browser. In a Linux desktop VM, use the guest’s browser. Select **Run fixture**. Check the first result against the values below. Press Ctrl+C in the terminal to close the website.

**Samples** `5` · **Median** `200 ms` · **p95** `680 ms` · **Health** `ALERT`

## Your assignment

1. Order the five values from 120 to 680 ms.
2. Round 0.95 × 5 up to rank five. Check that row against 500 ms.
3. Replace 680 with 260 and recompute the rank and result.

Your offline program is [`08-dashboard/starter.py`](starter.py). Edit the function `decide(d)` in that file. Return nearest-rank p95 in milliseconds for a nonempty list. Sort a copy. Follow the [illustrated walkthrough](walkthrough.md) for the changed input, safe fault, tests and cleanup.

[Starter](starter.py) · [Worked source](solved.py) · [Fixture](data.json) · [Tests](test_lab.py) · [Lesson data](lesson.json) · [Launcher](../lab.py)

## Live and local requirements

Compare the dashboard with real local health probes. Ask SIU to judge the synthetic threshold independently.

**Linux stack.** Use a dedicated Linux x86-64 host with Docker Engine 29.10.2, Compose v2.40.3 and a local Docker context. The [image recipe](../stack/Dockerfile) pins Python 3.12.12 and LiteLLM 1.113.3. No GPU is needed. Windows, WSL and Linux can run the Python client independently. Run the container activity alongside Docker on the Linux host. Read the [pinned setup](../stack/README.md) before building.

**Live SIU task.** Ask Qwen4 to classify a synthetic p95 of 680 ms against a 500 ms target. Expect ALERT. Compare with local health separately. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Complete the offline exercise before the live phase. Never enter a key in this lab’s browser, a file or a command line. Use only the supplied synthetic task. Keep load and failure experiments on your own machine.

## How the experiment works

| Step | What to watch |
| --- | --- |
| Collect | Read the five synthetic durations. |
| Sort | Arrange the milliseconds from fastest to slowest. |
| Select | Round 95 percent of the sample count up to a whole rank. |
| Judge | Compare that value with the 500 ms target. |

**Common mistake.** Five observations put p95 at the maximum. A larger sample can place p95 below the maximum.

## Challenge

Use 20 durations where 18 equal 100 ms, one is 490 ms and one is 900 ms. Which value becomes p95? Explain why.

Test the change in a local copy or a short offline test. Keep the original [fixture](data.json) intact. Use the [solution](solution.md) to check your reasoning after you try it.

## What to submit

- Two ranks and both threshold decisions.
- A tested percentile function and the 20-value check.
- A redacted dashboard observation, health check and live label.

Include one prediction and the result that tested it. Mark any unrun check **not run** with the reason. Omit keys, request headers, private details and raw terminal captures. A fixture demonstrates a rule. A real service observation needs its own evidence.

## Rubric

| Criterion | Points |
| --- | --- |
| Ranks and units | 20 |
| Percentile rule tested on a longer list | 30 |
| Dashboard, health and policy evidence | 30 |
| Redaction and sample-size explanation | 20 |
| Total | 100 |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| Your answer is the middle value | Use rank five here. The middle value is the median. |
| A health check passes during an alert | Check whether the probe and latency threshold measure different things. |

## Discuss

When could a service look healthy while users still experience slow replies?

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Prometheus on interpreting distributions and quantiles](https://prometheus.io/docs/practices/histograms/) · [Rounding up in Python](https://docs.python.org/3/library/math.html#math.ceil)
