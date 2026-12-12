# Lab 08 walkthrough. Ask for a missing course code

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**A learner replies with a course code on the second and final try. Can the program honor that reply without asking a third question?**

A learner asks about prerequisites without naming a course. Route incomplete requests to a question, accept the last valid answer and stop after two unanswered attempts. The sample replies come from a file so everyone can trace the same conversation.

**Allow 60 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Lab 07 or familiarity with nodes and shared state. Know how Python if statements choose a branch.

- Route based on a missing field.
- Bound repeated questions to two attempts.
- Distinguish an unresolved question from a failed prerequisite.

## 1. Find your working folder

[Download all 12 labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract the entire ZIP. Open `START-HERE.html` for the offline directory. Keep the numbered folders together with `planner`, `requirements.txt` and `run.py`. A repository checkout uses the same path starting from the folder containing `API`.

You will **run commands** from `API/labs/series-03-langchain` and **edit one file** inside `08-routing`. Leave [solved.py](solved.py) intact so you can compare your version with the reference.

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

- **Conditional edge.** A connection that chooses the next node using a function of the current state.
- **Clarification.** A question that asks for information missing from a request.
- **Attempt budget.** The largest number of times a step may ask for a reply.
- **Fixture.** Fixed sample data that makes a test repeatable.

Choose when to ask a clarifying question, when to check a course and when to stop. The first reply is blank. The second gives CS201. Decide whether the graph should check the course or stop when Attempts reaches 2.

In a notebook, make three rows named Original, Change and Error. Use these column headings for the evidence you will collect.

**Initial code, Replies, Attempts, final node in Route and Decision.**

Find `normal` in [cases.json](data/cases.json). The first entry in `replies` is an empty string and the second is CS201. This demonstration feeds those replies into the graph for you. You will see one question in the result because the second attempt reuses it.

## 3. Run Original offline

In your terminal, run the first command and read its output. Then run the second. Both use [solved.py](solved.py) with the [saved inputs](data/cases.json).

```text
python run.py 08
python run.py 08 --web
```

1. Look for **Offline practice** and the title **Ask for a missing course code**. The second command prints an address beginning with `http://127.0.0.1:`. The number after the colon can change.
2. Copy the printed address into your browser. Leave the terminal running. If you use WSL, use your Windows browser. In a Linux desktop virtual machine, use its own browser.
3. Verify **Cedar College / Lab 08** at the top. At the bottom, look for `solved.py`. If you see `starter.py`, stop the server and rerun the second command without `--starter`.
4. Select **Original**, then **Run case**. Wait for **Original result**.

Figure 1. Original. The last permitted reply supplies the code and reaches the checker.

![Replies are blank then CS201. Attempts is 2. The route finishes at check and the decision is eligible.](images/original.jpg)

### Read the evidence

1. Find Initial code. A blank means the learner has supplied no course to check.
2. Read Question and Replies in order. Each slash separates two simulated turns.
3. Count ask in Route. Check that the count matches Attempts. Each return to inspect reevaluates the newest reply.
4. Find Decision. The checker can evaluate the answer only once it has a code.

**Checkpoint.** The graph asks twice, reusing one question. The second reply supplies CS201. The last step is check and the decision is eligible. Underline the part of your prediction that the result supports. Revise one detail if needed.

## 4. Change the example

1. Read the `change` entry in [data/cases.json](data/cases.json). Before you run it, predict one field that will change and one field that will stay the same.
2. In the browser, choose **Change**, then **Run case**. Look for **Change result**.
3. Fill in your second row. Compare the first and last entries in **Route**. When the initial code is complete the graph still inspects it. It never enters ask. Explain how a complete question can lead to a blocked course.

Figure 2. Change. A complete request skips both clarification attempts.

![CS301 goes directly from inspect to check. With zero attempts the result is blocked for missing CS201.](images/change.jpg)

**Check your result.** CS301 is present from the start. The route goes from inspect to check with zero questions. The learner lacks CS201, so the request is blocked.

## 5. Reproduce a failure

Select **Error** and choose **Run case**. This deliberate failure has its own sample input. It should produce a readable result with an Error row. A connection error or a Python traceback is a separate problem.

Figure 3. Two unanswered questions end the request before any prerequisite check.

![Both replies are blank. The route ends at stop after two attempts. Decision reads unresolved.](images/error.jpg)

Both replies are blank. At two attempts the final step is stop. The decision is unresolved and the checker never runs.

Compare the last two visits to inspect with Original. Each run uses two attempts. Only the last reply differs. Circle the final node in each route and write down why the error path has no evidence for a missing prerequisite.

Complete the last row in your notes. Press Ctrl+C in the terminal and close the local page. If you have only a terminal, `python run.py 08 --case change` and `python run.py 08 --case error` produce the same reference fields.

## 6. Repair the starter

Try the unfinished program before editing it.

```text
python run.py 08 --starter
```

The starter stops after one blank reply. Look for Attempts `1` and Decision `unresolved`. Compare that result with the second reply waiting in the fixture.

Open `API/labs/series-03-langchain/08-routing/starter.py` in a text editor. Keep a copy of the original file. Search for `def route`.

1. Find `def route(state: Request)` and its two returns. Draw a decision table with columns for code present, attempts used and next node.
2. Include a row with CS201 and two attempts. Include a second row with an empty code and two attempts. Which field differs?
3. Use the strings registered by `add_conditional_edges`. Keep the increment inside `clarify`. The route only chooses a destination.

Keep the existing indentation and save the file as `starter.py`.

### Verify your edit

Run the three starter cases from the series folder. Each command starts a fresh copy of your code.

```text
python run.py 08 --starter
python run.py 08 --starter --case change
python run.py 08 --starter --case error
```

Use the three observations to check your edits. The Error case should fail in the specific way shown below.

| Case | Attempts | Last node and result |
| --- | --- | --- |
| Original | 2 | check, eligible |
| Change | 0 | check, blocked |
| Error | 2 | stop, unresolved |

Before the edit, Original stops after one attempt. Afterward it accepts CS201 on attempt 2. Error must still stop at 2, and Change must use zero attempts.

For a browser comparison, run `python run.py 08 --web --starter` and open the newly printed address. Confirm the footer now names `starter.py`. Restart this command if you make another edit. Use Ctrl+C to stop the server after testing.

### Check the supplied reference

```text
python verify.py --lab 08 --ui
```

Look for `08 PASS`. The verification script starts its own temporary server and submits the cases for you. Its unit tests target the reference program. Keep the separate evidence from your three starter commands.

Open [tests.py](tests.py) and find `test_two_blanks_stop_before_tool`. The test replaces the checking function with an observer and verifies that two blanks lead to zero checker calls.

## 7. Compare a live SIU result if you have access

1. Connect to campus or the SIU VPN. Check the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the fictional data supplied for this lab.
2. Run `python run.py --models`. The launcher uses the private `SIU_AI_KEY` environment variable if present. Otherwise enter your assigned key at the hidden terminal prompt. No characters appear while you type. Keep keys out of files, commands, screenshots and reports.
3. Confirm `Qwen4-35B-A3B-128K` is listed. If access fails, label your work **Offline practice** and use the saved result. Do not describe a saved example as a live reply.
4. For one live Original comparison, run the command below. The terminal may prompt for the key again. The [gateway client](../planner/gateway.py) uses [low reasoning effort](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md).

```text
python run.py 08 --live
```

Ask Qwen4 to write a single clarification question. Check that it requests a course code without suggesting an answer. One generated question serves both attempts.

Compare “Which course code should I check?” with “Do you mean CS301?” The first lets the learner supply the missing fact. Check where your model’s question falls between those examples. Record your own assessment. For an offline-only submission, critique the saved wording using the same standard.

## 8. Explain and extend

**Discuss.** Why can testing the limit before testing for a code discard a useful final reply?

**Challenge.** In a copy of the Original case, make the first reply CS210. Predict the route, run it and count how often inspect executes. Restore the original replies.

With your server stopped, keep a backup of `08-routing/data/cases.json`. Edit the working copy in a text editor. Use `python run.py 08 --starter` to test the change, then restore the original file.

Try a second prediction for a first reply made up of spaces. Read the cleaning step in `inspect` and explain whether it treats spaces as a code.

Compare your work with the [worked solution](solution.md). Identify the first place where your evidence or implementation differs. For the framework behavior, consult [LangGraph graph API and conditional edges](https://docs.langchain.com/oss/python/langgraph/graph-api).

## Troubleshooting

- **The output differs from the screenshot.** Check the selected case, the source label and the filename in the footer. A live draft can vary even when a deterministic decision stays the same.
- **Your edit behaves unexpectedly.** If Original stops on CS201, move the code check above the limit check. If a blank reply loops, inspect the increment in clarify and the less-than comparison in route.
- **The run still fails.** A recursion-limit message means the graph kept revisiting a node. Trace the increment and stop condition before changing the limit. The limit is a safeguard, while the two-question policy belongs in your route.
- **Python cannot find a module.** Activate the environment in the series folder, check `python --version` and run `python -m pip check`. Keep the entire [planner package](../planner/graphs.py) alongside the labs.

## Submit and clean up

- The edited route function.
- A trace of all three cases with question count and final node.
- A short argument for the order of the two conditions.

See the [10-point rubric](README.md). Save only your edited work and evidence. Exclude keys, personal details and the `.venv` folder.

Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close the terminal. Keep your extracted folder and environment if you plan to continue.

[Series guide](../README.md) · [Test record](../TESTING.md) · [Glossary](../GLOSSARY.md)
