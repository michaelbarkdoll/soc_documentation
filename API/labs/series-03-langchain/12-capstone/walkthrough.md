# Lab 12 walkthrough. Resume and approve a course plan

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**The saved database contains two learners. How can you prove an approval reaches the pending proposal without changing the other record?**

A has CS101, gets blocked on CS301 and proposes CS201 instead. B asks about an unknown course. The writer exits with A’s review pending. Reopen both histories, select the paused review and prove B’s state stays unchanged.

**Allow 100 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Labs 07–11. Be comfortable with conditional routes, SQLite checkpoints, interrupts and a short Python test.

- Reopen paused and completed threads after process exit.
- Require both the expected node and a pending interrupt.
- Demonstrate an approval, a rejection and a refused resume.

## 1. Find your working folder

[Download all 12 labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract the entire ZIP. Open `START-HERE.html` for the offline directory. Keep the numbered folders together with `planner`, `requirements.txt` and `run.py`. A repository checkout uses the same path starting from the folder containing `API`.

You will **run commands** from `API/labs/series-03-langchain` and **edit one file** inside `12-capstone`. Leave [solved.py](solved.py) intact so you can compare your version with the reference.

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

- **Capstone.** A project that combines several earlier skills.
- **Snapshot.** A view of saved graph values, pending work and interrupts for one thread.
- **Guard.** A condition checked before allowing an action.
- **Isolation.** Updating one thread leaves the other thread’s saved values intact.

Restore a pending approval from SQLite while keeping two learners’ histories separate. A has a pending review. B has an unknown course. Write what should happen if a saved approval is accidentally addressed to B after restart.

In a notebook, make three rows named Original, Change and Error. Use these column headings for the evidence you will collect.

**A before review, B before review, Resume, B after review, Review and Approved plan.**

Open [the records](data/cases.json). A has completed CS101. B has no completed courses. The [writer process](../planner/restart.py) records a blocked CS301 request for A, an unknown CS999 request for B and an eligible CS201 proposal for A. A pauses for review. After the writer exits, the launcher reopens the SQLite database.

## 3. Run Original offline

In your terminal, run the first command and read its output. Then run the second. Both use [solved.py](solved.py) with the [saved inputs](data/cases.json).

```text
python run.py 12
python run.py 12 --web
```

1. Look for **Offline practice** and the title **Resume and approve a course plan**. The second command prints an address beginning with `http://127.0.0.1:`. The number after the colon can change.
2. Copy the printed address into your browser. Leave the terminal running. If you use WSL, use your Windows browser. In a Linux desktop virtual machine, use its own browser.
3. Verify **Cedar College / Lab 12** at the top. At the bottom, look for `solved.py`. If you see `starter.py`, stop the server and rerun the second command without `--starter`.
4. Select **Original**, then **Run case**. Wait for **Original result**.

Figure 1. Original. A’s pending proposal survives restart and receives approval.

![A moves from blocked CS301 to eligible CS201. B has unknown CS999. Only CS201 is approved. B stays unchanged.](images/original.jpg)

### Read the evidence

1. Read Restart and both histories. Identify a missing prerequisite in A and a missing catalog entry in B.
2. Check Resume and Choices. Original directs a scripted approval to A only.
3. Find Review and Approved plan. Confirm the course was eligible before approval. The blocked request must never appear as the approved plan.
4. Find B after review. The program compares B’s saved values before and after A’s review.

**Checkpoint.** A’s history preserves the blocked CS301 request and eligible CS201 replacement. B has CS999 unknown. After reopening SQLite, the reviewer approves CS201. B stays unchanged. Underline the part of your prediction that the result supports. Revise one detail if needed.

## 4. Change the example

1. Read the `change` entry in [data/cases.json](data/cases.json). Before you run it, predict one field that will change and one field that will stay the same.
2. In the browser, choose **Change**, then **Run case**. Look for **Change result**.
3. Fill in your second row. Compare **A before review** and **B before review** with Original. They should match exactly. The only changed action is the scripted reviewer’s answer. Read **B after review** and explain why a rejection should also leave B alone.

Figure 2. Change. Restoring the same checkpoint also permits rejection.

![After restart the reviewer rejects A’s proposal. Approved plan reads none. B is unchanged.](images/change.jpg)

**Check your result.** The same two histories are restored, but the reviewer rejects A’s proposal. B stays unchanged and Approved plan reads none.

## 5. Reproduce a failure

Select **Error** and choose **Run case**. This deliberate failure has its own sample input. It should produce a readable result with an Error row. A connection error or a Python traceback is a separate problem.

Figure 3. The reader refuses an approval addressed to the thread with no pending review.

![Resume is B. B has CS999 unknown. Approved plan is none and the error requests a pending node and interrupt.](images/error.jpg)

The program selects B, which has no pending review. It sends no approval command. An existing record alone is insufficient to accept a decision.

The request now points to B. Read **Resume** before reading the error. B exists but its unknown course never reached the review node. A valid guard should refuse to submit any answer. No approved plan is expected.

Complete the last row in your notes. Press Ctrl+C in the terminal and close the local page. If you have only a terminal, `python run.py 12 --case change` and `python run.py 12 --case error` produce the same reference fields.

## 6. Repair the starter

Try the unfinished program before editing it.

```text
python run.py 12 --starter
```

The starter always refuses review. Verify that it still restores both histories and selects A before reporting the error. The missing logic is a decision about when to resume.

Open `API/labs/series-03-langchain/12-capstone/starter.py` in a text editor. Keep a copy of the original file. Search for `def can_resume`.

1. Find `def can_resume(snapshot)`. In `experiment`, identify the selected thread and the line that reads its saved snapshot.
2. Check the next node and the pending interrupts separately. The expected next node is a tuple containing one name. Include the comma after that name.
3. Combine both requirements. Keep the caller’s early return if the guard fails. Read the final comparison with B’s original values to see how the application checks isolation.

Keep the existing indentation and save the file as `starter.py`.

### Verify your edit

Run the three starter cases from the series folder. Each command starts a fresh copy of your code.

```text
python run.py 12 --starter
python run.py 12 --starter --case change
python run.py 12 --starter --case error
```

Use the three observations to check your edits. The Error case should fail in the specific way shown below.

| Case | Resume | Outcome |
| --- | --- | --- |
| Original | A | CS201 approved, B unchanged |
| Change | A | Rejected, B unchanged |
| Error | B | No permitted review or approved plan |

The unfinished starter refuses every review. After your edit Original must approve CS201, Change must reject it, and Error must refuse a command for B.

For a browser comparison, run `python run.py 12 --web --starter` and open the newly printed address. Confirm the footer now names `starter.py`. Restart this command if you make another edit. Use Ctrl+C to stop the server after testing.

### Make a decision at the keyboard

The browser uses the saved answers in `data/cases.json`. The [keyboard interface](review.py) lets you type a different decision using the solved graph. Use it to collect your own review evidence. It stays offline and never enrolls anyone.

```text
python 12-capstone/review.py
```

1. Wait for the writer to exit. At the CS201 prompt type `edit CS210` and press Enter. At the new CS210 prompt type `approve`. Check that CS210 becomes the approved plan and B stays unchanged.
2. Run the script again. At the first prompt, type `reject`. The approved plan should now be empty. Compare B’s record with the previous run.
3. Record the exact answer you typed and the result. Label it as a typed review so a reader can distinguish it from the browser rehearsal.

### Check the supplied reference

```text
python verify.py --lab 12 --ui
```

Look for `12 PASS`. The verification script starts its own temporary server and submits the cases for you. Its unit tests target the reference program. Keep the separate evidence from your three starter commands.

Open [tests.py](tests.py) and find `test_no_second_approval_after_completion`. This test completes a valid review and then attempts to resume again. The second attempt must consume zero answers. That protects a completed decision from a duplicate reply.

## 7. Compare a live SIU result if you have access

1. Connect to campus or the SIU VPN. Check the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the fictional data supplied for this lab.
2. Run `python run.py --models`. The launcher uses the private `SIU_AI_KEY` environment variable if present. Otherwise enter your assigned key at the hidden terminal prompt. No characters appear while you type. Keep keys out of files, commands, screenshots and reports.
3. Confirm `Qwen4-35B-A3B-128K` is listed. If access fails, label your work **Offline practice** and use the saved result. Do not describe a saved example as a live reply.
4. For one live Original comparison, run the command below. The terminal may prompt for the key again. The [gateway client](../planner/gateway.py) uses [low reasoning effort](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md).

```text
python run.py 12 --live
```

Qwen4 contrasts the blocked request and the approved proposal using A’s history alone. Look for any reference to CS999 or a claim of enrollment. Neither is supported.

Check that CS301 appears only as the blocked request and CS201 as the approved plan. If the draft mentions B’s course CS999, flag it. The live request receives A’s history only. Record your own assessment. For an offline-only submission, critique the saved wording using the same standard.

## 8. Explain and extend

**Discuss.** Why do you need a saved interrupt as well as a matching thread ID? Which evidence shows B did not inherit A’s approved plan?

**Challenge.** Run [the keyboard interface](review.py) again and type `edit CS301`. Will your choice override the blocked prerequisite? Record the review result and compare B’s state with the previous run.

Use `python 12-capstone/review.py` from the series folder.

Keep your demonstration under three minutes. Show the two saved histories, the restored proposal, your typed response and the unchanged B record. Explain why the fresh database created for each rehearsal does not carry a previous run’s answer forward.

Compare your work with the [worked solution](solution.md). Identify the first place where your evidence or implementation differs. For the framework behavior, consult [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) and [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts).

## Troubleshooting

- **The output differs from the screenshot.** Check the selected case, the source label and the filename in the footer. A live draft can vary even when a deterministic decision stays the same.
- **Your edit behaves unexpectedly.** If the guard refuses A, check the comma in the one-item tuple and inspect snapshot.interrupts. The writer exits before the reader opens SQLite. Wait for the second process to finish.
- **The run still fails.** If the reader appears to pause during startup, wait for the separate writer process to exit. It creates a temporary SQLite database for this rehearsal. The reader removes it at the end. Do not try to resume an earlier run by typing a different thread name.
- **Python cannot find a module.** Activate the environment in the series folder, check `python --version` and run `python -m pip check`. Keep the entire [planner package](../planner/graphs.py) alongside the labs.

## Submit and clean up

- Your can_resume function and a diagram of the two threads across restart.
- Evidence for the three scripted cases and one typed review.
- A short demonstration explaining the blocked prerequisite, unknown code and approved course.
- A critique of one draft or a proposed test that could catch a misleading claim.

See the [10-point rubric](README.md). Save only your edited work and evidence. Exclude keys, personal details and the `.venv` folder.

Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close the terminal. Keep your extracted folder and environment if you plan to continue.

[Series guide](../README.md) · [Test record](../TESTING.md) · [Glossary](../GLOSSARY.md)
