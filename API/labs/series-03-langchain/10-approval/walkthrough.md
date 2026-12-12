# Lab 10 walkthrough. Pause a plan for human review

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**The reviewer sees an eligible plan for CS201 but wants CS210. Which checks and choices should happen before the plan changes?**

A student wants to change a plan from CS201 to CS210. The graph pauses for an answer, checks the replacement, then asks for a fresh decision. Rehearse with saved choices first, then type your own. Approval changes a fictional plan only.

**Allow 75 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Labs 07 and 09. Know how a thread ID locates saved state and how a conditional edge chooses a route.

- Pause an eligible plan using interrupt.
- Resume with an approval, edit or rejection.
- Recheck an edit before asking for a new decision.

## 1. Find your working folder

[Download all 12 labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract the entire ZIP. Open `START-HERE.html` for the offline directory. Keep the numbered folders together with `planner`, `requirements.txt` and `run.py`. A repository checkout uses the same path starting from the folder containing `API`.

You will **run commands** from `API/labs/series-03-langchain` and **edit one file** inside `10-approval`. Leave [solved.py](solved.py) intact so you can compare your version with the reference.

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

- **Interrupt.** A pause that stores work until a matching reply arrives.
- **Resume command.** A message that supplies the reviewer’s answer to a paused graph.
- **In-memory saver.** A temporary store that disappears when the program exits.
- **Approval.** A reviewer’s permission to keep a proposal in this exercise. It never enrolls anyone.

Send an edited course back to the catalog and require a fresh decision before accepting it. The learner completed CS101 and requests CS201. Predict how many decisions the reviewer must make to switch to CS210 and approve it.

In a notebook, make three rows named Original, Change and Error. Use these column headings for the evidence you will collect.

**Paused on, History, Responses, Decision and Approved plan.**

Open [the saved choices](data/cases.json). The first action edits the code and the second approves it. The browser replays this pair automatically. In the [review node](../planner/review.py), `interrupt` suspends work. The application passes the answer back through `Command(resume=answer)` using the same thread.

## 3. Run Original offline

In your terminal, run the first command and read its output. Then run the second. Both use [solved.py](solved.py) with the [saved inputs](data/cases.json).

```text
python run.py 10
python run.py 10 --web
```

1. Look for **Offline practice** and the title **Pause a plan for human review**. The second command prints an address beginning with `http://127.0.0.1:`. The number after the colon can change.
2. Copy the printed address into your browser. Leave the terminal running. If you use WSL, use your Windows browser. In a Linux desktop virtual machine, use its own browser.
3. Verify **Cedar College / Lab 10** at the top. At the bottom, look for `solved.py`. If you see `starter.py`, stop the server and rerun the second command without `--starter`.
4. Select **Original**, then **Run case**. Wait for **Original result**.

Figure 1. Original. The reviewer checks the edited course before approving it.

![History records CS201 eligible, edit CS210, CS210 eligible and approved. Two responses approve CS210.](images/original.jpg)

### Read the evidence

1. Read Paused on. The graph checks CS201 before asking the reviewer anything.
2. Confirm Choices says Scripted rehearsal. Open 10-approval/data/cases.json and find edit followed by approve.
3. Read History left to right. Find the second eligibility result between the edit and approval.
4. Compare Responses with Approved plan. One response requested a change. The other authorized CS210.

**Checkpoint.** The scripted reviewer edits CS201 to CS210. After a second eligibility check the graph pauses again. A separate approval selects CS210. Responses is 2. Underline the part of your prediction that the result supports. Revise one detail if needed.

## 4. Change the example

1. Read the `change` entry in [data/cases.json](data/cases.json). Before you run it, predict one field that will change and one field that will stay the same.
2. In the browser, choose **Change**, then **Run case**. Look for **Change result**.
3. Fill in your second row. Read **History** twice. The first event still says eligible, but the last event says rejected. Highlight the exact moment when a human decision can differ from the prerequisite check.

Figure 2. Change. An eligible proposal still requires the reviewer’s permission.

![The reviewer rejects CS201 after one response. Approved plan reads none.](images/change.jpg)

**Check your result.** A single rejection ends the review. History starts with CS201 eligible, yet Approved plan says none. Eligibility alone cannot approve a plan.

## 5. Reproduce a failure

Select **Error** and choose **Run case**. This deliberate failure has its own sample input. It should produce a readable result with an Error row. A connection error or a Python traceback is a separate problem.

Figure 3. A blocked replacement cannot reach a second approval prompt.

![The edit from CS201 to CS301 is blocked because CS201 is required. Approved plan reads none.](images/error.jpg)

The replacement CS301 requires CS201. The original proposal was never completed. The graph blocks the edit before a second review. No plan is approved.

Look at **Responses**. It stays at 1 because the proposed CS301 failed its check before the second review. Look up the CS301 rule in [the catalog](../planner/catalog.py). A proposal to take CS201 does not put it on the completed list.

Complete the last row in your notes. Press Ctrl+C in the terminal and close the local page. If you have only a terminal, `python run.py 10 --case change` and `python run.py 10 --case error` produce the same reference fields.

## 6. Repair the starter

Try the unfinished program before editing it.

```text
python run.py 10 --starter
```

History stops at `edit CS210`. Decision is `edited` and Approved plan is `none`. The graph stopped before a second check could run.

Open `API/labs/series-03-langchain/10-approval/starter.py` in a text editor. Keep a copy of the original file. Search for `def follow_up`.

1. Find `def follow_up(state: Plan)`. Its only return currently leads to END, regardless of what the reviewer chose.
2. In [planner/review.py](../planner/review.py), find the values returned for an edit, approval, rejection and invalid input. Only one needs another catalog lookup.
3. Route the edited decision by the registered node name `lookup`. Preserve the existing END constant on terminal paths. Leave the approval and validation code alone.

Keep the existing indentation and save the file as `starter.py`.

### Verify your edit

Run the three starter cases from the series folder. Each command starts a fresh copy of your code.

```text
python run.py 10 --starter
python run.py 10 --starter --case change
python run.py 10 --starter --case error
```

Use the three observations to check your edits. The Error case should fail in the specific way shown below.

| Case | Responses | Outcome |
| --- | --- | --- |
| Original | 2 | CS210 approved |
| Change | 1 | Rejected, no approved plan |
| Error | 1 | CS301 blocked, no approved plan |

The starter stops after editing. Your version must show CS210 eligible before approved. Confirm a rejection ends the graph and an edit to CS301 is blocked.

For a browser comparison, run `python run.py 10 --web --starter` and open the newly printed address. Confirm the footer now names `starter.py`. Restart this command if you make another edit. Use Ctrl+C to stop the server after testing.

### Make a decision at the keyboard

The browser uses the saved answers in `data/cases.json`. The [keyboard interface](review.py) lets you type a different decision using the solved graph. Use it to collect your own review evidence. It stays offline and never enrolls anyone.

```text
python 10-approval/review.py
```

1. At the CS201 prompt type `edit CS210` and press Enter. At the new CS210 prompt type `reject`. Confirm that the history contains a new CS210 eligibility check before the rejection.
2. Run the script again. Type `edit CS301`. The program should report a missing CS201 and end before a second prompt.
3. Record the exact answer you typed and the result. Label it as a typed review so a reader can distinguish it from the browser rehearsal.

### Check the supplied reference

```text
python verify.py --lab 10 --ui
```

Look for `10 PASS`. The verification script starts its own temporary server and submits the cases for you. Its unit tests target the reference program. Keep the separate evidence from your three starter commands.

Open [tests.py](tests.py) and find `test_edit_without_second_decision_remains_pending`. The test stops after a valid edit without submitting another answer. The graph should still be waiting. Approving immediately would erase the reviewer's opportunity to reject the change.

## 7. Compare a live SIU result if you have access

1. Connect to campus or the SIU VPN. Check the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the fictional data supplied for this lab.
2. Run `python run.py --models`. The launcher uses the private `SIU_AI_KEY` environment variable if present. Otherwise enter your assigned key at the hidden terminal prompt. No characters appear while you type. Keep keys out of files, commands, screenshots and reports.
3. Confirm `Qwen4-35B-A3B-128K` is listed. If access fails, label your work **Offline practice** and use the saved result. Do not describe a saved example as a live reply.
4. For one live Original comparison, run the command below. The terminal may prompt for the key again. The [gateway client](../planner/gateway.py) uses [low reasoning effort](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md).

```text
python run.py 10 --live
```

Qwen4 turns the decision history into one sentence. Check the direction of the edit and the approved course. The graph has already recorded the decision before drafting.

Check whether the sentence names the right replacement and attributes approval to the reviewer. The model sees a settled history. It cannot enroll anyone or authorize a new proposal. Record your own assessment. For an offline-only submission, critique the saved wording using the same standard.

## 8. Explain and extend

**Discuss.** What could go wrong if approval for the original plan automatically transferred to an edited course?

**Challenge.** Try two successive edits in [the keyboard interface](review.py). First type `edit CS210` and then `edit CS201`. Predict whether the second edit can count as approval. Confirm the result and explain your reasoning.

Use `python 10-approval/review.py` from the series folder.

The typed review uses the solved graph. Compare its history with your edited starter. Each run has a fresh in-memory store, so no previous answer carries over.

Compare your work with the [worked solution](solution.md). Identify the first place where your evidence or implementation differs. For the framework behavior, consult [LangGraph interrupts and review patterns](https://docs.langchain.com/oss/python/langgraph/interrupts).

## Troubleshooting

- **The output differs from the screenshot.** Check the selected case, the source label and the filename in the footer. A live draft can vary even when a deterministic decision stays the same.
- **Your edit behaves unexpectedly.** If a choice has no effect, check that the same thread ID accompanies the pause and the resume command. For typed choices use review.py. The three browser cases always replay saved answers.
- **The run still fails.** If the script reports an invalid choice, type just `approve` or `reject`. Only the edit command takes a course code. Two consecutive edits exhaust the review budget and leave the plan unapproved.
- **Python cannot find a module.** Activate the environment in the series folder, check `python --version` and run `python -m pip check`. Keep the entire [planner package](../planner/graphs.py) alongside the labs.

## Submit and clean up

- Your follow_up function and all three scripted histories.
- A transcript of a choice you typed in review.py using only fictional course codes.
- An explanation of the second check and the stopping rule for rejection.

See the [10-point rubric](README.md). Save only your edited work and evidence. Exclude keys, personal details and the `.venv` folder.

Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close the terminal. Keep your extracted folder and environment if you plan to continue.

[Series guide](../README.md) · [Test record](../TESTING.md) · [Glossary](../GLOSSARY.md)
