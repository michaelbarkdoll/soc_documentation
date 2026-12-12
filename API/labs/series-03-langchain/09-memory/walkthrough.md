# Lab 09 walkthrough. Restore two sessions from SQLite

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**Two learners ask the same question. A has taken CS101 and B has taken no courses. What has to survive a restart for the assistant to distinguish them?**

A has completed CS101. B has completed no courses. A short-lived Python process saves both fictional records in one SQLite file and exits. A fresh graph opens the file and receives only a course code. The thread ID selects whose history it should use.

**Allow 70 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Lab 07 and Python dictionaries. Familiarity with a database file helps, but no SQL is required.

- Store two independent thread histories in SQLite.
- Recover state after the writer process exits.
- Distinguish an empty completion list from an absent record.

## 1. Find your working folder

[Download all 12 labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract the entire ZIP. Open `START-HERE.html` for the offline directory. Keep the numbered folders together with `planner`, `requirements.txt` and `run.py`. A repository checkout uses the same path starting from the folder containing `API`.

You will **run commands** from `API/labs/series-03-langchain` and **edit one file** inside `09-memory`. Leave [solved.py](solved.py) intact so you can compare your version with the reference.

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

- **SQLite.** A database stored in a local file.
- **Checkpoint.** A saved copy of graph state that can be loaded later.
- **Thread ID.** A label used to find one conversation’s checkpoints. It does not grant permission to view them.
- **Process.** A running copy of a program with its own memory.

Restore the right learner’s history from a saved database before checking a course. A and B each ask for CS201. Write which thread should be eligible and name the one fact the program must recover to decide.

In a notebook, make three rows named Original, Change and Error. Use these column headings for the evidence you will collect.

**Thread, New input, Restored, History, Other thread and Missing.**

Open [the writer](../planner/restart.py) and find `write_sessions`. It starts a new interpreter with `subprocess.run` and waits for that process to finish. The writer stores two records and closes its SQLite connection. Back in [solved.py](solved.py), the reader opens the database and obtains the prior values with `get_state`. This handoff happens within each run, so there is no need to exit your terminal.

## 3. Run Original offline

In your terminal, run the first command and read its output. Then run the second. Both use [solved.py](solved.py) with the [saved inputs](data/cases.json).

```text
python run.py 09
python run.py 09 --web
```

1. Look for **Offline practice** and the title **Restore two sessions from SQLite**. The second command prints an address beginning with `http://127.0.0.1:`. The number after the colon can change.
2. Copy the printed address into your browser. Leave the terminal running. If you use WSL, use your Windows browser. In a Linux desktop virtual machine, use its own browser.
3. Verify **Cedar College / Lab 09** at the top. At the bottom, look for `solved.py`. If you see `starter.py`, stop the server and rerun the second command without `--starter`.
4. Select **Original**, then **Run case**. Wait for **Original result**.

Figure 1. Original. A new graph restores A’s saved course after the writer exits.

![A restores CS101 from SQLite. CS201 is eligible. The other thread B still has one event.](images/original.jpg)

### Read the evidence

1. Wait for Restart to say SQLite reopened. This run starts a second Python process and can take several seconds.
2. Compare New input with Restored. Only CS201 was supplied to the new graph. CS101 had to come from the saved record.
3. Read History in order. The saved event came from the writer. The second event records the new decision.
4. Read Other thread. B should keep exactly one event. Compare that count after selecting Change.

**Checkpoint.** The writer exits. Thread A restores CS101, adds CS201 eligible to its saved event and leaves B with one event. The new input contained only CS201. Underline the part of your prediction that the result supports. Revise one detail if needed.

## 4. Change the example

1. Read the `change` entry in [data/cases.json](data/cases.json). Before you run it, predict one field that will change and one field that will stay the same.
2. In the browser, choose **Change**, then **Run case**. Look for **Change result**.
3. Fill in your second row. Compare **New input** in both screenshots. It is CS201 each time. **Restored** changes from CS101 to none. Check that **History** still begins with saved. This is positive evidence that B’s record exists even though the list is empty.

Figure 2. Change. Thread B restores a saved but empty course list.

![B has a saved event but no completed courses. Its CS201 request is blocked. A still has one event.](images/change.jpg)

**Check your result.** A fresh rehearsal selects B. Restored says none. B has a saved record with an empty completion list. CS201 is blocked because CS101 is missing. A keeps one event.

## 5. Reproduce a failure

Select **Error** and choose **Run case**. This deliberate failure has its own sample input. It should produce a readable result with an Error row. A connection error or a Python traceback is a separate problem.

Figure 3. The reader stops before checking CS201 because C has no saved record.

![Thread C shows no restored course. The error says there is no checkpoint and suggests A or B.](images/error.jpg)

Thread C has no checkpoint. The graph stops before checking eligibility. Contrast this with B, whose saved record contains an empty list.

Both B and C display none for Restored. In C there is an error instead of a history. Open [solved.py](solved.py) and find the guard `if not saved`. It checks the entire saved state, which is different from testing only the completion list.

Complete the last row in your notes. Press Ctrl+C in the terminal and close the local page. If you have only a terminal, `python run.py 09 --case change` and `python run.py 09 --case error` produce the same reference fields.

## 6. Repair the starter

Try the unfinished program before editing it.

```text
python run.py 09 --starter
```

The starter selects `new`. The writer never saved that ID, so you see the same diagnostic as for C. Note which field proves the reader asked for the wrong record.

Open `API/labs/series-03-langchain/09-memory/starter.py` in a text editor. Keep a copy of the original file. Search for `def config_for`.

1. Find `def config_for(name: str)`. Identify the value that stays the same whether the caller requests A, B or C.
2. Open the `thread` helper in [planner/graphs.py](../planner/graphs.py). Compare the two nested dictionary keys with those in your function.
3. Preserve the structure and use the supplied argument for the ID. A hard-coded A would seem to fix Original while quietly loading the wrong learner for Change.

Keep the existing indentation and save the file as `starter.py`.

### Verify your edit

Run the three starter cases from the series folder. Each command starts a fresh copy of your code.

```text
python run.py 09 --starter
python run.py 09 --starter --case change
python run.py 09 --starter --case error
```

Use the three observations to check your edits. The Error case should fail in the specific way shown below.

| Thread | Restored | Evidence |
| --- | --- | --- |
| A | CS101 | CS201 eligible, B keeps one event |
| B | none | CS201 blocked, A keeps one event |
| C | none | No checkpoint, no new decision |

The starter initially looks for new and reports no checkpoint. After your edit, A restores CS101, B restores an empty list, and C still reports a missing checkpoint.

For a browser comparison, run `python run.py 09 --web --starter` and open the newly printed address. Confirm the footer now names `starter.py`. Restart this command if you make another edit. Use Ctrl+C to stop the server after testing.

### Check the supplied reference

```text
python verify.py --lab 09 --ui
```

Look for `09 PASS`. The verification script starts its own temporary server and submits the cases for you. Its unit tests target the reference program. Keep the separate evidence from your three starter commands.

Open [tests.py](tests.py) and find `test_a_and_b_reopen_in_one_database`. This test reopens one database, checks a course in B and compares the entire A record with its original saved values.

## 7. Compare a live SIU result if you have access

1. Connect to campus or the SIU VPN. Check the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the fictional data supplied for this lab.
2. Run `python run.py --models`. The launcher uses the private `SIU_AI_KEY` environment variable if present. Otherwise enter your assigned key at the hidden terminal prompt. No characters appear while you type. Keep keys out of files, commands, screenshots and reports.
3. Confirm `Qwen4-35B-A3B-128K` is listed. If access fails, label your work **Offline practice** and use the saved result. Do not describe a saved example as a live reply.
4. For one live Original comparison, run the command below. The terminal may prompt for the key again. The [gateway client](../planner/gateway.py) uses [low reasoning effort](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md).

```text
python run.py 09 --live
```

Qwen4 summarizes the next step using only the selected thread’s completed courses and decision. Check that the draft addresses A and draws no conclusions about B.

A next step for A can mention CS201 and a completed CS101. The assistant has no reason to mention another learner. Mark any implication that a missing record means a person completed no courses. Record your own assessment. For an offline-only submission, critique the saved wording using the same standard.

## 8. Explain and extend

**Discuss.** What observable difference distinguishes a saved record with no completed courses from a thread that has never existed?

**Challenge.** In a temporary copy of the Change case, give B a completed list of ["CS101"]. Predict B’s decision and A’s event count before you rerun. Restore the file afterward.

With your server stopped, keep a backup of `09-memory/data/cases.json`. Edit the working copy in a text editor. Use `python run.py 09 --starter --case change` to test the change, then restore the original file.

Each case creates and closes its own temporary database, then removes it. The comparison demonstrates a real process restart within one run. If you run the program again, it builds a new pair of records.

Compare your work with the [worked solution](solution.md). Identify the first place where your evidence or implementation differs. For the framework behavior, consult [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) and [SQLite saver](https://reference.langchain.com/python/langgraph.checkpoint.sqlite/SqliteSaver/from_conn_string).

## Troubleshooting

- **The output differs from the screenshot.** Check the selected case, the source label and the filename in the footer. A live draft can vary even when a deterministic decision stays the same.
- **Your edit behaves unexpectedly.** A missing checkpoint for A usually means the ID differs between writing and reading. Compare config_for with planner/graphs.py. Each run uses a new temporary file and removes it when the run ends.
- **The run still fails.** If SQLite cannot open a file, check that the system temporary folder is writable and has free space. Keep the distribution together so the child process can import `planner.restart`.
- **Python cannot find a module.** Activate the environment in the series folder, check `python --version` and run `python -m pip check`. Keep the entire [planner package](../planner/graphs.py) alongside the labs.

## Submit and clean up

- Your config_for function and an example configuration for thread B.
- A table of A, B and C with restored data, new result and untouched thread count where available.
- An explanation of how the writer exits and the reader recovers state.

See the [10-point rubric](README.md). Save only your edited work and evidence. Exclude keys, personal details and the `.venv` folder.

Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close the terminal. Keep your extracted folder and environment if you plan to continue.

[Series guide](../README.md) · [Test record](../TESTING.md) · [Glossary](../GLOSSARY.md)
