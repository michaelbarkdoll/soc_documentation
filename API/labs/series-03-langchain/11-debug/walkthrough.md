# Lab 11 walkthrough. Trace a failed catalog lookup

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**The checker gets no answer on its first call. What would you need to learn before telling a student that a course is blocked?**

The catalog tool simulates a timeout without waiting for a real service outage. Watch the graph react to one temporary failure, a missing course and two failures in a row. Use the trace to tell what the assistant actually learned.

**Allow 65 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Labs 04 and 08. Understand a read-only tool, a conditional edge and a Python exception.

- Read graph updates as an ordered trace.
- Retry one simulated tool failure.
- Separate missing data from unavailable evidence.

## 1. Find your working folder

[Download all 12 labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract the entire ZIP. Open `START-HERE.html` for the offline directory. Keep the numbered folders together with `planner`, `requirements.txt` and `run.py`. A repository checkout uses the same path starting from the folder containing `API`.

You will **run commands** from `API/labs/series-03-langchain` and **edit one file** inside `11-debug`. Leave [solved.py](solved.py) intact so you can compare your version with the reference.

If you already installed this series in the same folder, reopen your terminal there, activate the existing environment and skip to step 2. Use a fresh environment when changing operating systems.

### Windows PowerShell

Use **Extract All** in File Explorer. Open the extracted folder that contains `API`. Click its address bar, type `powershell` and press Enter. Run one line at a time.

```powershell
cd API/labs/series-03-langchain
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` wherever the next steps say `python`. For example, run `.\.venv\Scripts\python.exe -m pip check` after installing the packages. You can leave the PowerShell policy unchanged.

### macOS, Linux or WSL Ubuntu

On macOS, extract the ZIP. Open Terminal, type `cd ` with a trailing space, drag the folder containing `API` onto the window and press Return. On a Linux desktop, open a terminal in the extracted folder. For WSL or a Linux virtual machine, use a separate copy extracted in your Linux home folder. Run `ls` and check that `API` appears before continuing.

```bash
cd API/labs/series-03-langchain
python3.12 -m venv .venv
source .venv/bin/activate
```

If Ubuntu says `ensurepip` is unavailable, check that the virtual environment package for Python 3.12 is installed. Ask the lab administrator if you use a managed machine.

### Install the pinned packages once

The [requirements file](../requirements.txt) fixes the versions used by these exercises, including LangGraph 1.3.3 and its SQLite checkpoint package 3.2.0. A virtual environment gives this project its own installed packages.

```text
python --version
python -m pip install -r requirements.txt
python -m pip check
```

Expect Python 3.12.x and `No broken requirements found.` If you see a different Python version, check which environment is active. If the requirements file cannot be found, use `dir` on Windows or `ls` on macOS and Linux. You should see `run.py`, `planner` and the 12 numbered folders.

## 2. Predict what the program will do

- **Trace.** An ordered record of the steps taken and their results.
- **Timeout.** A request did not return a result in the allowed time. This exercise simulates that condition.
- **ToolException.** A LangChain exception a tool can raise to report a controlled failure.
- **Retry.** An additional attempt to complete the same operation.

Retry one temporary catalog failure and use an ordered trace to explain the outcome. The first lookup times out. A second would find CS201. Predict how the final answer would differ if the program treated the first timeout as a missing prerequisite.

In a notebook, make three rows named Original, Change and Error. Use these column headings for the evidence you will collect.

**Course, Simulated timeouts, Trace, Attempts, Final status and Missing.**

Open [the three failure schedules](data/cases.json). In `normal`, the value `timeouts` is 1. In [solved.py](solved.py), the `probe` tool raises a controlled exception on the first attempt. Keep the network connected. The program simulates the problem locally.

## 3. Run Original offline

In your terminal, run the first command and read its output. Then run the second. Both use [solved.py](solved.py) with the [saved inputs](data/cases.json).

```text
python run.py 11
python run.py 11 --web
```

1. Look for **Offline practice** and the title **Trace a failed catalog lookup**. The second command prints an address beginning with `http://127.0.0.1:`. The number after the colon can change.
2. Copy the printed address into your browser. Leave the terminal running. If you use WSL, use your Windows browser. In a Linux desktop virtual machine, use its own browser.
3. Verify **Cedar College / Lab 11** at the top. At the bottom, look for `solved.py`. If you see `starter.py`, stop the server and rerun the second command without `--starter`.
4. Select **Original**, then **Run case**. Wait for **Original result**.

Figure 1. Original. A single retry turns a simulated timeout into a verified result.

![The first lookup times out and the second finds CS201 eligible. Two attempts leave no missing course.](images/original.jpg)

### Read the evidence

1. Read Course and Simulated timeouts. The second value is the number of failures to inject into this exercise.
2. Match the event numbers in Trace to the Attempts count. The first timeout did not establish eligibility.
3. Read Final status and Missing together. The second attempt reached the real local catalog check.
4. Read Draft and identify which trace event supports its recommendation.

**Checkpoint.** The trace shows 1 timeout → 2 eligible. One retry reaches the catalog and verifies CS201. Missing is none. Underline the part of your prediction that the result supports. Revise one detail if needed.

## 4. Change the example

1. Read the `change` entry in [data/cases.json](data/cases.json). Before you run it, predict one field that will change and one field that will stay the same.
2. In the browser, choose **Change**, then **Run case**. Look for **Change result**.
3. Fill in your second row. Find the zero beside **Simulated timeouts**. A working catalog was asked to find CS999 and found no entry. Changing the course code could help. Trying the same unchanged request again gives no new evidence.

Figure 2. Change. An unknown code ends the search after one catalog lookup.

![CS999 returns unknown on attempt one. Simulated timeouts is zero. Missing remains unverified.](images/change.jpg)

**Check your result.** The catalog responds normally but has no CS999. Trace is 1 unknown. No retry can fix the same course code in this unchanged catalog.

## 5. Reproduce a failure

Select **Error** and choose **Run case**. This deliberate failure has its own sample input. It should produce a readable result with an Error row. A connection error or a Python traceback is a separate problem.

Figure 3. After a second timeout the graph stops with eligibility still unverified.

![CS201 has two simulated timeouts. Trace reads 1 timeout then 2 timeout. The program leaves eligibility unverified.](images/error.jpg)

Two simulated timeouts exhaust the budget. Final status is timeout and Missing stays unverified. The program can report failure without saying the student is ineligible.

Both calls timed out. Missing says unverified rather than naming a course. Count the entries in the trace to confirm there was one initial attempt and only one retry.

Complete the last row in your notes. Press Ctrl+C in the terminal and close the local page. If you have only a terminal, `python run.py 11 --case change` and `python run.py 11 --case error` produce the same reference fields.

## 6. Repair the starter

Try the unfinished program before editing it.

```text
python run.py 11 --starter
```

The starter ends at `1 timeout`. It reports no eligibility decision. The next scheduled lookup would have reached the catalog, but the edge ended the run.

Open `API/labs/series-03-langchain/11-debug/starter.py` in a text editor. Keep a copy of the original file. Search for `def route`.

1. Find `def route(state: Trace)`. Then locate the call to `add_conditional_edges` inside `run`. Identify the two allowed destinations.
2. Trace the increment inside `lookup`. The first call reports attempt 1 before the route runs. Decide which comparison permits one more attempt.
3. Combine a check on the status with a check on the count. If either condition fails, keep the END path. Do not change how `probe` simulates a failure.

Keep the existing indentation and save the file as `starter.py`.

### Verify your edit

Run the three starter cases from the series folder. Each command starts a fresh copy of your code.

```text
python run.py 11 --starter
python run.py 11 --starter --case change
python run.py 11 --starter --case error
```

Use the three observations to check your edits. The Error case should fail in the specific way shown below.

| Case | Trace | Conclusion |
| --- | --- | --- |
| Original | 1 timeout → 2 eligible | Eligible |
| Change | 1 unknown | Check the code |
| Error | 1 timeout → 2 timeout | Leave unverified |

Initially Original ends at 1 timeout. With your change it reaches 2 eligible. An unknown ID must stop after one attempt. Two timeouts must still stop the graph.

For a browser comparison, run `python run.py 11 --web --starter` and open the newly printed address. Confirm the footer now names `starter.py`. Restart this command if you make another edit. Use Ctrl+C to stop the server after testing.

### Check the supplied reference

```text
python verify.py --lab 11 --ui
```

Look for `11 PASS`. The verification script starts its own temporary server and submits the cases for you. Its unit tests target the reference program. Keep the separate evidence from your three starter commands.

Open [tests.py](tests.py) and find `test_tool_exception`. The test deliberately calls the tool with a simulated timeout and verifies that it raises ToolException. The other tests inspect how the graph handles the exception.

## 7. Compare a live SIU result if you have access

1. Connect to campus or the SIU VPN. Check the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the fictional data supplied for this lab.
2. Run `python run.py --models`. The launcher uses the private `SIU_AI_KEY` environment variable if present. Otherwise enter your assigned key at the hidden terminal prompt. No characters appear while you type. Keep keys out of files, commands, screenshots and reports.
3. Confirm `Qwen4-35B-A3B-128K` is listed. If access fails, label your work **Offline practice** and use the saved result. Do not describe a saved example as a live reply.
4. For one live Original comparison, run the command below. The terminal may prompt for the key again. The [gateway client](../planner/gateway.py) uses [low reasoning effort](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md).

```text
python run.py 11 --live
```

Qwen4 summarizes the two attempts and suggests a next step. Compare each claim with the local trace. The temporary lookup failure is simulated even in live mode.

If the model says the learner completed a course between calls, identify the missing evidence for that claim. The only change was whether the local tool returned a result. Record your own assessment. For an offline-only submission, critique the saved wording using the same standard.

## 8. Explain and extend

**Discuss.** Why is an unknown course different from an unavailable catalog? What evidence would you need before saying the learner lacks a prerequisite?

**Challenge.** In a copy of the Change case, set timeouts to 1 and leave CS999 in place. Predict both events and verify the final status. Restore the fixture afterward.

With your server stopped, keep a backup of `11-debug/data/cases.json`. Edit the working copy in a text editor. Use `python run.py 11 --starter --case change` to test the change, then restore the original file.

Record the two-event trace before you add a new test. In a working copy of `tests.py`, copy the pattern in `test_blocked_is_not_a_timeout`, pick a new method name starting with `test_` and assert the exact trace for your prediction. The [worked example](solution.md) includes a test you can compare with your attempt.

Compare your work with the [worked solution](solution.md). Identify the first place where your evidence or implementation differs. For the framework behavior, consult [LangGraph streaming](https://docs.langchain.com/oss/python/langgraph/streaming) and [testing](https://docs.langchain.com/oss/python/langgraph/test).

## Troubleshooting

- **The output differs from the screenshot.** Check the selected case, the source label and the filename in the footer. A live draft can vary even when a deterministic decision stays the same.
- **Your edit behaves unexpectedly.** If you see extra attempts for CS999, check that the retry condition requires both timeout and remaining budget. The local test raises ToolException intentionally. You do not need to disconnect your network.
- **The run still fails.** If only the last event appears, check the loop that appends each update to `events`. Look for `stream_mode="updates"` in `run`. Those graph events describe tool attempts, while a streamed chat answer arrives as pieces of text.
- **Python cannot find a module.** Activate the environment in the series folder, check `python --version` and run `python -m pip check`. Keep the entire [planner package](../planner/graphs.py) alongside the labs.

## Submit and clean up

- Your route function and a trace for each of the three cases.
- One new test covering a timeout followed by an unknown course.
- A short explanation of the status a student should see when both attempts fail.

See the [10-point rubric](README.md). Save only your edited work and evidence. Exclude keys, personal details and the `.venv` folder.

Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close the terminal. Keep your extracted folder and environment if you plan to continue.

[Series guide](../README.md) · [Test record](../TESTING.md) · [Glossary](../GLOSSARY.md)
