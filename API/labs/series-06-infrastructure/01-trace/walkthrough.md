# Series 6 · Lab 01 walkthrough. Trace a Qwen4 request

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Solution](solution.md) · [Glossary](../GLOSSARY.md)

**Plan for 45–60 minutes.** A student reports that the campus chat assistant answered correctly, but took too long. The service team asks for one trace. You have a pair of clock readings and two token counters. Use them to decide whether the request met its target, then measure one real call.

**Client requirements.** Use a private terminal and a browser. These exercises run on Windows PowerShell, WSL Ubuntu or Linux without a GPU or model installation. The offline calculations use local data only.

## 1. Find the series folder

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip) first. Open `START-HERE.html` and find your lab. If you use a Git checkout, start in the folder containing `API`. Use a working copy so you can keep the supplied files.
2. Choose the environment where the client runs. You need only one environment for your first attempt.

- **Native Windows.** In File Explorer choose **Extract All**. Open the extracted folder containing `API`. Click the address bar, type `powershell` and press Enter. Run `py -3 --version` and `Get-ChildItem`. If only `python` works and it reports a supported version, use `python` in place of `py -3` throughout.
- **Ubuntu on Windows.** WSL means Windows Subsystem for Linux. From PowerShell in that folder run `wsl -d Ubuntu`. In Ubuntu run `pwd`, `ls` and `python3 --version`. Look for `API`. If you started in a different folder, navigate to your extracted copy under `/mnt/c/`.
- **Linux VM.** A virtual machine runs its own operating system. Extract the ZIP inside the guest, open the extracted folder and choose **Open in Terminal**. Run `ls` and `python3 --version`. Use a browser in the guest. A terminal-only host can run the console checks but will need a desktop for the illustrated browser exercise.

3. Use CPython 3.12 where available. Python 3.10 or newer is supported for the client. From the folder that contains `API`, run `cd API/labs/series-06-infrastructure` once. Confirm you see `lab.py` with `Get-ChildItem` or `ls`. Run all remaining commands from here.

## 2. Predict before running the offline fixture

A fixture is a saved example you can repeat. Open [`01-trace/data.json`](data.json) in a text editor. JSON stores structured values. Read the `base` section first. A later input replaces only the fields listed under `change`.

Find `start_ms` and `end_ms`. The suffix `ms` means milliseconds. One second contains 1,000 milliseconds. In your notes draw a line from the first reading to the second. The length of the line is the duration.

**Write a prediction.** A request starts at 100 ms and finishes at 460 ms. How much of a 500 ms allowance remains?

Use these column headings for your notes. Add one row per case. Leave out all credentials.

| Clock start and end | Elapsed ms | Usage in tokens | Meets 500 ms? |
| --- | --- | --- | --- |
| Your observation | … | … | … |

## 3. Start the offline browser

The browser uses only the fixture. It cannot call the gateway or launch a container. Choose the command for your terminal.

**Windows PowerShell**

```powershell
py -3 lab.py 01 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 01 --web
```

Keep that terminal open. Visit `http://127.0.0.1:18630/` in your browser. This address points to your own machine. For WSL use your Windows browser. In a desktop VM use the guest browser. Check the **Lab 01** number and **Offline practice** label. Tab moves among the buttons and Enter activates one.

**Figure 1. Find the two clock readings.**

![The trace starts at 100 ms and ends at 460 ms. Usage lists 30 input and 12 output tokens.](images/start.png)

## 4. Run and read the evidence

Select **Run fixture**. In **Fixture result**, locate **Elapsed**, **Total tokens** and **500 ms target**. Match each number to its unit. Write the sum of the two token counters beside the time calculation. Do the two units ever belong in the same addition?

**Figure 2. Read elapsed time and usage separately.**

![The first trace took 360 milliseconds and used 42 tokens.](images/result.png)

**Elapsed** `360 ms` · **Total tokens** `42` · **500 ms target** `OK`

**Check your arithmetic or reasoning.** 460 − 100 = 360 ms. The response has 140 ms to spare. Usage totals 42 tokens.

## 5. Change one input

Read `change` in [data.json](data.json). Predict which output fields will move. Select **Change one input** and look for **Changed input** beneath the buttons.

**Elapsed** `720 ms` · **Total tokens** `42` · **500 ms target** `SLOW`

820 − 100 = 720 ms, or 220 ms over the target. Usage stays at 42 tokens. Compare the two rows in your notes. Which part of your prediction survived the change?

## 6. Diagnose a local fault

Select **Try a fault**. Find **Local fault**, then check that **Status** says **Stopped safely** and **Remote calls** is **0**. The end precedes the start. Measure both on the same monotonic clock.

The fake clock now ends before it starts. A negative duration means you cannot trust this measurement. Use the same monotonic clock for both readings. This kind of clock measures intervals without being reset by an adjustment to the time of day.

Choose **Run fixture** once more to restore the baseline view. The controls select examples in memory. They do not rewrite the data file. Return to the terminal and press Ctrl+C.

## 7. Reproduce the exercise in a terminal

Run one line at a time. The first three correspond to the three browser buttons. The last runs the supplied local tests.

**Windows PowerShell**

```powershell
py -3 lab.py 01
py -3 lab.py 01 --change
py -3 lab.py 01 --error
py -3 lab.py 01 --test
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 01
python3 lab.py 01 --change
python3 lab.py 01 --error
python3 lab.py 01 --test
```

Find the same values you just recorded. The intentional fault should be handled. A Python traceback or failed test needs investigation. Compare the [tests](test_lab.py) and [offline operations](../operations.py) with the fixture before proceeding.

## 8. Implement your decision

Your offline program is [`01-trace/starter.py`](starter.py). Edit the function `decide(d)` in that file. Return the elapsed milliseconds. The two timestamps share one clock.

1. In your text editor, open `API/labs/series-06-infrastructure/01-trace/starter.py`. Read the function’s instructions. Remove only the line beginning `raise NotImplementedError`.
2. Write your code inside `decide(d)`, with four spaces for the first level. Return a number of milliseconds, without the unit suffix. Both readings use the same origin. If a clock starts at 290 instead of 100, will the duration increase or decrease for the same finish?
3. Save as a Python file, keeping the name `starter.py`. Run the command for your system from the series folder.

**Windows PowerShell**

```powershell
py -3 lab.py 01 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 01 --student
```

Look for `3/3 checks passed` after the base, change and edge rows. An edge case tests a boundary or unusual input. If you see an unexpected value, compare the input with `base` plus that case’s changes. Fix your function and rerun. The offline browser is a reference demonstration. Use `--student` to check your own edits.

## 9. Challenge and explain

Keep the 100 ms start. Find the last finish that meets the target and the first whole millisecond that misses it.

Work locally in a separate scratch file or on paper. Keep the supplied data intact. Suppose a classmate calls the 42 tokens “42 words” and divides them by the trace duration to estimate model generation speed. Which numbers include the input, and which parts of the duration happen outside the model?

## 10. Complete the SIU task

Ask Qwen4 to classify a synthetic duration of 720 ms against a 500 ms limit. Expect SLOW. Separately record the time and usage of this real call.

Connect on campus or via the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use your own assigned key in a private terminal. The client can use `SIU_AI_KEY` from its process environment or prompt without echo. Never pass a key as a command argument. Keep keys out of the browser, source, screenshots and reports.

Once per session, use `py -3 lab.py 01 --models` in PowerShell or `python3 lab.py 01 --models` in Linux. Lab 01 provides this shared check for the whole series. It reads `GET https://api.cs.siu.edu/v1/models`. Look for `true` beside `Qwen4-35B-A3B-128K` and `Qwen3-Embedding-4B`. If either is absent, check your assigned access with the [gateway setup instructions](https://soc.siu.edu/resources/ai-api-gateway.php).

The chat path is `POST /v1/chat/completions` with `reasoning_effort` set to `low`.

The exercise gives Qwen4 this question.

> Classify a 720 ms request against a 500 ms maximum. Choose SLOW if it exceeds the maximum, otherwise OK. Reply with one word only.

**One direct client check.** Run the command for your system once. The real request uses a short, fictional question.

**Windows PowerShell**

```powershell
py -3 lab.py 01 --live
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 01 --live
```

For chat, check the short answer against the expected label `SLOW`. Record any mismatch as a failed check. Under `direct` copy `ms`, `prompt_tokens`, `completion_tokens` and `total_tokens`. Add the first two token counts and check the sum. The client times the interval from sending the HTTPS request to finishing the response read. Classify the measured interval separately from the synthetic one. Do not send a loop of requests or recreate a fault against SIU. If you lack campus access, keep the offline evidence and mark the live phase **not run**.

## Finish and check your evidence

Close the browser tab and stop any remaining `--web` terminal with Ctrl+C. Close the dedicated credential session once you finish. Keep your work and notes. Remove private information before sharing.

- Two timed rows with units and token totals.
- Your duration function and a boundary test.
- The live label, measured duration and one limit of the evidence.

**Explain one limitation.** What else besides generating tokens can add to the time measured by a client?

[View the 100-point rubric](README.md) · [Compare the worked solution](solution.md)

## If something goes wrong

| Symptom | What to try |
| --- | --- |
| Your result is 460 ms | Subtract start_ms. The clock did not start at zero. |
| The live time differs from 720 ms | Read the model’s label and your timer as two separate observations. |
| Cannot open lab.py | Locate the extracted folder containing API. From there run `cd API/labs/series-06-infrastructure` once. |
| Wrong lab opens or the port is busy | Stop your previous lab with Ctrl+C. Do not terminate another user’s service. |
| 401, 403 or a missing model | Check the campus network, VPN and assigned access. Keep your key private. |
| Campus timeout or 429 | Stop the live run. Follow SIU guidance before trying again. Continue with the offline fixture. |

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Timing intervals in Python](https://docs.python.org/3/library/time.html#time.perf_counter)
