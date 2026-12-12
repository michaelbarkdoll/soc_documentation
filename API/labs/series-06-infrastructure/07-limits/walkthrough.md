# Series 6 · Lab 07 walkthrough. Limit concurrent work and fallback requests

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Solution](solution.md) · [Glossary](../GLOSSARY.md)

**Plan for 60–80 minutes.** Five synthetic student requests arrive at once. The first primary attempt will fail and require a backup. The worker can run two attempts at once but has permission to spend only four attempts total. Decide which jobs will finish.

**Client requirements.** Use a private terminal and a browser. These exercises run on Windows PowerShell, WSL Ubuntu or Linux without a GPU or model installation. The offline calculations use local data only.

## 1. Find the series folder

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip) first. Open `START-HERE.html` and find your lab. If you use a Git checkout, start in the folder containing `API`. Use a working copy so you can keep the supplied files.
2. Choose the environment where the client runs. You need only one environment for your first attempt.

- **Native Windows.** In File Explorer choose **Extract All**. Open the extracted folder containing `API`. Click the address bar, type `powershell` and press Enter. Run `py -3 --version` and `Get-ChildItem`. If only `python` works and it reports a supported version, use `python` in place of `py -3` throughout.
- **Ubuntu on Windows.** WSL means Windows Subsystem for Linux. From PowerShell in that folder run `wsl -d Ubuntu`. In Ubuntu run `pwd`, `ls` and `python3 --version`. Look for `API`. If you started in a different folder, navigate to your extracted copy under `/mnt/c/`.
- **Linux VM.** A virtual machine runs its own operating system. Extract the ZIP inside the guest, open the extracted folder and choose **Open in Terminal**. Run `ls` and `python3 --version`. Use a browser in the guest. A terminal-only host can run the console checks but will need a desktop for the illustrated browser exercise.

3. Use CPython 3.12 where available. Python 3.10 or newer is supported for the client. From the folder that contains `API`, run `cd API/labs/series-06-infrastructure` once. Confirm you see `lab.py` with `Get-ChildItem` or `ls`. Run all remaining commands from here.

## 2. Predict before running the offline fixture

A fixture is a saved example you can repeat. Open [`07-limits/data.json`](data.json) in a text editor. JSON stores structured values. Read the `base` section first. A later input replaces only the fields listed under `change`.

Draw two boxes for active slots. Give yourself four tally marks for attempts. The first job, J1, will need a second mark for its backup. Reserve that mark before starting other work.

**Write a prediction.** Five jobs share two slots and four attempts. After reserving one attempt, how many jobs can finish?

Use these column headings for your notes. Add one row per case. Leave out all credentials.

| Wave | Active attempts | Attempts left | Completed jobs |
| --- | --- | --- | --- |
| Your observation | … | … | … |

## 3. Start the offline browser

The browser uses only the fixture. It cannot call the gateway or launch a container. Choose the command for your terminal.

**Windows PowerShell**

```powershell
py -3 lab.py 07 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 07 --web
```

Keep that terminal open. Visit `http://127.0.0.1:18630/` in your browser. This address points to your own machine. For WSL use your Windows browser. In a desktop VM use the guest browser. Check the **Lab 07** number and **Offline practice** label. Tab moves among the buttons and Enter activates one.

**Figure 1. Separate demand from capacity.**

![Five jobs share two slots and a budget of four attempts. One attempt is reserved.](images/start.png)

## 4. Run and read the evidence

Select **Run fixture**. Read **Finished**, **Spent**, **Peak in flight** and **Deferred**. Each wave is one group of simultaneous attempts. Count each entry in a wave as one attempt. J1 and backup belong to one logical job.

**Figure 2. Count jobs that fit.**

![With four attempts, the system can complete three jobs and defer two.](images/result.png)

**Finished** `3` · **Spent** `4` · **Peak in flight** `2` · **Deferred** `2`

**Check your arithmetic or reasoning.** Four attempts leave room for three jobs and one fallback. Two jobs must wait.

## 5. Change one input

Read `change` in [data.json](data.json). Predict which output fields will move. Select **Change one input** and look for **Changed input** beneath the buttons.

**Finished** `5` · **Spent** `6` · **Peak in flight** `2` · **Deferred** `0`

Six attempts allow five jobs and one fallback. The concurrency limit remains two. Compare the two rows in your notes. Which part of your prediction survived the change?

## 6. Diagnose a local fault

Select **Try a fault**. Find **Local fault**, then check that **Status** says **Stopped safely** and **Remote calls** is **0**. No requests remain. Defer new work, including fallback.

The budget is zero. The scheduler should spend nothing, including on fallback. If your arithmetic produces a negative count, enforce a lower bound of zero.

Choose **Run fixture** once more to restore the baseline view. The controls select examples in memory. They do not rewrite the data file. Return to the terminal and press Ctrl+C.

## 7. Reproduce the exercise in a terminal

Run one line at a time. The first three correspond to the three browser buttons. The last runs the supplied local tests.

**Windows PowerShell**

```powershell
py -3 lab.py 07
py -3 lab.py 07 --change
py -3 lab.py 07 --error
py -3 lab.py 07 --test
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 07
python3 lab.py 07 --change
python3 lab.py 07 --error
python3 lab.py 07 --test
```

Find the same values you just recorded. The intentional fault should be handled. A Python traceback or failed test needs investigation. Compare the [tests](test_lab.py) and [offline operations](../operations.py) with the fixture before proceeding.

## 8. Implement your decision

Your offline program is [`07-limits/starter.py`](starter.py). Edit the function `decide(d)` in that file. Count completed jobs. Reserve one request for a fallback. Do not exceed jobs.

1. In your text editor, open `API/labs/series-06-infrastructure/07-limits/starter.py`. Read the function’s instructions. Remove only the line beginning `raise NotImplementedError`.
2. Write your code inside `decide(d)`, with four spaces for the first level. Count completed jobs rather than attempts. After reserving one request, clamp the remainder at zero, then consider how many jobs actually exist. Assume a positive number of reusable slots.
3. Save as a Python file, keeping the name `starter.py`. Run the command for your system from the series folder.

**Windows PowerShell**

```powershell
py -3 lab.py 07 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 07 --student
```

Look for `3/3 checks passed` after the base, change and edge rows. An edge case tests a boundary or unusual input. If you see an unexpected value, compare the input with `base` plus that case’s changes. Fix your function and rerun. The offline browser is a reference demonstration. Use `--student` to check your own edits.

## 9. Challenge and explain

Give the worker one attempt and then zero. Show that neither run admits fresh work or returns a negative count.

Work locally in a separate scratch file or on paper. Keep the supplied data intact. If three attempts were already spent and one was still reserved, why would scheduling a fourth primary put recovery at risk?

## 10. Complete the SIU task

Ask Qwen4 whether to start fresh work after three of four attempts have been spent and one is reserved. Expect DEFER.

Connect on campus or via the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use your own assigned key in a private terminal. The client can use `SIU_AI_KEY` from its process environment or prompt without echo. Never pass a key as a command argument. Keep keys out of the browser, source, screenshots and reports.

Once per session, use `py -3 lab.py 01 --models` in PowerShell or `python3 lab.py 01 --models` in Linux. Lab 01 provides this shared check for the whole series. It reads `GET https://api.cs.siu.edu/v1/models`. Look for `true` beside `Qwen4-35B-A3B-128K` and `Qwen3-Embedding-4B`. If either is absent, check your assigned access with the [gateway setup instructions](https://soc.siu.edu/resources/ai-api-gateway.php).

The chat path is `POST /v1/chat/completions` with `reasoning_effort` set to `low`.

The exercise gives Qwen4 this question.

> Three of four requests were spent. One must stay reserved for fallback. For a new primary request choose DEFER or ADMIT without exceeding that limit. Reply with one word only.

**One direct client check.** Run the command for your system once. The real request uses a short, fictional question.

**Windows PowerShell**

```powershell
py -3 lab.py 07 --live
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 07 --live
```

For chat, check the short answer against the expected label `DEFER`. Record any mismatch as a failed check. Record `direct.answer` beside your calculation of the remaining allowance. There is no need to issue multiple requests to demonstrate the budget. Do not send a loop of requests or recreate a fault against SIU. If you lack campus access, keep the offline evidence and mark the live phase **not run**.

## Finish and check your evidence

Close the browser tab and stop any remaining `--web` terminal with Ctrl+C. Close the dedicated credential session once you finish. Keep your work and notes. Remove private information before sharing.

- An admission calculation for each budget.
- A tested completion rule and a zero-budget example.
- A schedule, live decision and explanation of the reservation.

**Explain one limitation.** If you added a third slot without changing the budget, what could actually improve?

[View the 100-point rubric](README.md) · [Compare the worked solution](solution.md)

## If something goes wrong

| Symptom | What to try |
| --- | --- |
| You report two completions in both runs | Apply the slot limit to concurrent jobs, then reuse slots. |
| The zero-budget result is negative | Clamp the remaining allowance to zero before comparing it with demand. |
| Cannot open lab.py | Locate the extracted folder containing API. From there run `cd API/labs/series-06-infrastructure` once. |
| Wrong lab opens or the port is busy | Stop your previous lab with Ctrl+C. Do not terminate another user’s service. |
| 401, 403 or a missing model | Check the campus network, VPN and assigned access. Keep your key private. |
| Campus timeout or 429 | Stop the live run. Follow SIU guidance before trying again. Continue with the offline fixture. |

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [LiteLLM fallback behavior](https://docs.litellm.ai/docs/proxy/reliability) · [Python queues with deque](https://docs.python.org/3/library/collections.html#collections.deque)
