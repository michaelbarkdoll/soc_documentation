# Series 6 · Lab 06 walkthrough. Recover a queue after a timeout or 429

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Solution](solution.md) · [Glossary](../GLOSSARY.md)

**Plan for 55–75 minutes.** The help desk sends one job to a practice worker. Its first attempt times out. The second response asks it to slow down. Decide whether it should make another attempt, then compare your rule with a single model judgment about this fictional event.

**Client requirements.** Use a private terminal and a browser. These exercises run on Windows PowerShell, WSL Ubuntu or Linux without a GPU or model installation. The offline calculations use local data only.

## 1. Find the series folder

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip) first. Open `START-HERE.html` and find your lab. If you use a Git checkout, start in the folder containing `API`. Use a working copy so you can keep the supplied files.
2. Choose the environment where the client runs. You need only one environment for your first attempt.

- **Native Windows.** In File Explorer choose **Extract All**. Open the extracted folder containing `API`. Click the address bar, type `powershell` and press Enter. Run `py -3 --version` and `Get-ChildItem`. If only `python` works and it reports a supported version, use `python` in place of `py -3` throughout.
- **Ubuntu on Windows.** WSL means Windows Subsystem for Linux. From PowerShell in that folder run `wsl -d Ubuntu`. In Ubuntu run `pwd`, `ls` and `python3 --version`. Look for `API`. If you started in a different folder, navigate to your extracted copy under `/mnt/c/`.
- **Linux VM.** A virtual machine runs its own operating system. Extract the ZIP inside the guest, open the extracted folder and choose **Open in Terminal**. Run `ls` and `python3 --version`. Use a browser in the guest. A terminal-only host can run the console checks but will need a desktop for the illustrated browser exercise.

3. Use CPython 3.12 where available. Python 3.10 or newer is supported for the client. From the folder that contains `API`, run `cd API/labs/series-06-infrastructure` once. Confirm you see `lab.py` with `Get-ChildItem` or `ls`. Run all remaining commands from here.

## 2. Predict before running the offline fixture

A fixture is a saved example you can repeat. Open [`06-queue/data.json`](data.json) in a text editor. JSON stores structured values. Read the `base` section first. A later input replaces only the fields listed under `change`.

Draw three columns labeled virtual time, event and next action. The first attempt begins at 0 seconds. The queue advances its own clock. You do not have to wait in real time.

**Write a prediction.** The event list is timeout, 429, 200. Which events can a worker see with a two-attempt limit?

Use these column headings for your notes. Add one row per case. Leave out all credentials.

| Attempt | Virtual second | Event | Next action |
| --- | --- | --- | --- |
| Your observation | … | … | … |

## 3. Start the offline browser

The browser uses only the fixture. It cannot call the gateway or launch a container. Choose the command for your terminal.

**Windows PowerShell**

```powershell
py -3 lab.py 06 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 06 --web
```

Keep that terminal open. Visit `http://127.0.0.1:18630/` in your browser. This address points to your own machine. For WSL use your Windows browser. In a desktop VM use the guest browser. Check the **Lab 06** number and **Offline practice** label. Tab moves among the buttons and Enter activates one.

**Figure 1. Read the event list in order.**

![The local job encounters a timeout, a 429 and a 200. It allows three attempts.](images/start.png)

## 4. Run and read the evidence

Select **Run fixture**. Check **Attempts**, **Virtual clock** and **Job**. In the explanation below, find the time assigned to each event. A response code of 200 represents a successful request. The string `429` means the caller should slow down.

**Figure 2. Find the successful attempt.**

![The third local attempt reaches 200 after two simulated waits.](images/result.png)

**Attempts** `3` · **Virtual clock** `3 s` · **Job** `complete`

**Check your arithmetic or reasoning.** The third attempt reaches 200. The two waits total three virtual seconds.

## 5. Change one input

Read `change` in [data.json](data.json). Predict which output fields will move. Select **Change one input** and look for **Changed input** beneath the buttons.

**Attempts** `2` · **Virtual clock** `1 s` · **Job** `parked`

Two attempts end at 429. The worker never consumes the success event. Compare the two rows in your notes. Which part of your prediction survived the change?

## 6. Diagnose a local fault

Select **Try a fault**. Find **Local fault**, then check that **Status** says **Stopped safely** and **Remote calls** is **0**. Two timeouts spent the limit. Park the job for review.

Two timeouts exhaust a limit of two attempts. The job is parked for review. A parked job leaves the active queue until a person or another policy decides what to do.

Choose **Run fixture** once more to restore the baseline view. The controls select examples in memory. They do not rewrite the data file. Return to the terminal and press Ctrl+C.

## 7. Reproduce the exercise in a terminal

Run one line at a time. The first three correspond to the three browser buttons. The last runs the supplied local tests.

**Windows PowerShell**

```powershell
py -3 lab.py 06
py -3 lab.py 06 --change
py -3 lab.py 06 --error
py -3 lab.py 06 --test
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 06
python3 lab.py 06 --change
python3 lab.py 06 --error
python3 lab.py 06 --test
```

Find the same values you just recorded. The intentional fault should be handled. A Python traceback or failed test needs investigation. Compare the [tests](test_lab.py) and [offline operations](../operations.py) with the fixture before proceeding.

## 8. Implement your decision

Your offline program is [`06-queue/starter.py`](starter.py). Edit the function `decide(d)` in that file. Count attempts through the first 200, the end of events or the attempt limit.

1. In your text editor, open `API/labs/series-06-infrastructure/06-queue/starter.py`. Read the function’s instructions. Remove only the line beginning `raise NotImplementedError`.
2. Write your code inside `decide(d)`, with four spaces for the first level. Count the first attempt. Read events in order and stop when the job succeeds, when the limit is reached or when the event list ends. Return a count even if the job did not finish.
3. Save as a Python file, keeping the name `starter.py`. Run the command for your system from the series folder.

**Windows PowerShell**

```powershell
py -3 lab.py 06 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 06 --student
```

Look for `3/3 checks passed` after the base, change and edge rows. An edge case tests a boundary or unusual input. If you see an unexpected value, compare the input with `base` plus that case’s changes. Fix your function and rerun. The offline browser is a reference demonstration. Use `--student` to check your own edits.

## 9. Challenge and explain

Move 200 to the first position. Count how many later events the worker should consume and how long it should wait.

Work locally in a separate scratch file or on paper. Keep the supplied data intact. A server might receive and complete work even if the answer never reaches you. How would you check the status of a payment or a file creation before attempting the operation again?

## 10. Complete the SIU task

Ask Qwen4 what to do after a fictional 429 with Retry-After of two seconds and an attempt remaining. Expect WAIT. Send no retry traffic.

Connect on campus or via the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use your own assigned key in a private terminal. The client can use `SIU_AI_KEY` from its process environment or prompt without echo. Never pass a key as a command argument. Keep keys out of the browser, source, screenshots and reports.

Once per session, use `py -3 lab.py 01 --models` in PowerShell or `python3 lab.py 01 --models` in Linux. Lab 01 provides this shared check for the whole series. It reads `GET https://api.cs.siu.edu/v1/models`. Look for `true` beside `Qwen4-35B-A3B-128K` and `Qwen3-Embedding-4B`. If either is absent, check your assigned access with the [gateway setup instructions](https://soc.siu.edu/resources/ai-api-gateway.php).

The chat path is `POST /v1/chat/completions` with `reasoning_effort` set to `low`.

The exercise gives Qwen4 this question.

> A client got HTTP 429 with Retry-After 2 seconds. It has another attempt. Choose WAIT to honor the header or SEND to retry immediately. Reply with one word only.

**One direct client check.** Run the command for your system once. The real request uses a short, fictional question.

**Windows PowerShell**

```powershell
py -3 lab.py 06 --live
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 06 --live
```

For chat, check the short answer against the expected label `WAIT`. Record any mismatch as a failed check. Read `direct.http` and `direct.answer`. A successful 200 with WAIT describes advice for a fictional 429. The gateway did not need to reject your actual call. Do not send a loop of requests or recreate a fault against SIU. If you lack campus access, keep the offline evidence and mark the live phase **not run**.

## Finish and check your evidence

Close the browser tab and stop any remaining `--web` terminal with Ctrl+C. Close the dedicated credential session once you finish. Keep your work and notes. Remove private information before sharing.

- A timeline of attempts and virtual waits.
- A tested stopping rule with early success.
- A live policy label and an explanation of when replay is unsafe.

**Explain one limitation.** What evidence would allow you to retry a request that created an order?

[View the 100-point rubric](README.md) · [Compare the worked solution](solution.md)

## If something goes wrong

| Symptom | What to try |
| --- | --- |
| The worker reports four attempts | Count the first attempt against the limit. |
| The failed run reports success | Stop reading events once the limit has been reached. |
| Cannot open lab.py | Locate the extracted folder containing API. From there run `cd API/labs/series-06-infrastructure` once. |
| Wrong lab opens or the port is busy | Stop your previous lab with Ctrl+C. Do not terminate another user’s service. |
| 401, 403 or a missing model | Check the campus network, VPN and assigned access. Keep your key private. |
| Campus timeout or 429 | Stop the live run. Follow SIU guidance before trying again. Continue with the offline fixture. |

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [HTTP 429 in RFC 6585 section 4](https://www.rfc-editor.org/rfc/rfc6585#section-4) · [Retry-After in RFC 9110 section 10.2.3](https://www.rfc-editor.org/rfc/rfc9110#section-10.2.3) · [Python queues with deque](https://docs.python.org/3/library/collections.html#collections.deque)
