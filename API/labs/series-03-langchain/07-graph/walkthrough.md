# Lab 07 walkthrough. Build a course-checking graph

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**A tutor can write a convincing sentence without looking up the course. How would you prove which function actually ran?**

A fictional learner has completed CS101 and wants to take CS201. Build a LangGraph workflow that cleans the course code, checks prerequisites and explains the result. A record of visited steps makes a missing check visible.

**Allow 65 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Lab 04 or experience calling a LangChain tool. Know how Python functions return dictionaries.

- Describe the values exchanged by three graph nodes.
- Wire a typed workflow from START to END.
- Check the draft against a deterministic catalog decision.

## 1. Find your working folder

[Download all 12 labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract the entire ZIP. Open `START-HERE.html` for the offline directory. Keep the numbered folders together with `planner`, `requirements.txt` and `run.py`. A repository checkout uses the same path starting from the folder containing `API`.

You will **run commands** from `API/labs/series-03-langchain` and **edit one file** inside `07-graph`. Leave [solved.py](solved.py) intact so you can compare your version with the reference.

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

- **Graph.** A set of processing steps and the paths between them.
- **State.** The shared fields that carry a request and its results.
- **Node.** A function that reads the current state and returns updates.
- **Edge.** A connection that determines which node runs next.
- **Reducer.** A rule for combining an update with an existing field. Here, add appends each visited node to the path.

Join three functions so the assistant checks the catalog before drafting a reply. The request contains “ cs201 ” with spaces and lowercase letters. If a lookup uses that exact text, which catalog entry will it find? Write down when you would clean the code.

In a notebook, make three rows named Original, Change and Error. Use these column headings for the evidence you will collect.

**Course, Completed, Node order, Decision and Missing.**

Open the [sample requests](data/cases.json) and find `normal`. Its course value is `" cs201 "`. Find `read` in [solved.py](solved.py). The calls to `strip()` and `upper()` convert that input into the spelling used by the catalog. Scan `class Request` to find the shared fields. The `path` annotation uses `add` to append the name of each visited node.

## 3. Run Original offline

In your terminal, run the first command and read its output. Then run the second. Both use [solved.py](solved.py) with the [saved inputs](data/cases.json).

```text
python run.py 07
python run.py 07 --web
```

1. Look for **Offline practice** and the title **Build a course-checking graph**. The second command prints an address beginning with `http://127.0.0.1:`. The number after the colon can change.
2. Copy the printed address into your browser. Leave the terminal running. If you use WSL, use your Windows browser. In a Linux desktop virtual machine, use its own browser.
3. Verify **Cedar College / Lab 07** at the top. At the bottom, look for `solved.py`. If you see `starter.py`, stop the server and rerun the second command without `--starter`.
4. Select **Original**, then **Run case**. Wait for **Original result**.

Figure 1. Original. The check runs between cleaning the request and drafting an explanation.

![CS201 follows read, check and explain. Completed CS101 makes it eligible with no missing course.](images/original.jpg)

### Read the evidence

1. Read Course and Completed. Compare the cleaned code with the original text in 07-graph/data/cases.json.
2. Read Node order from left to right. Match each name to the function with that name in solved.py.
3. Find Decision and Missing. Look up CS201 in planner/catalog.py and confirm its prerequisite.
4. Read Draft last. Circle a claim you can verify without trusting the wording.

**Checkpoint.** The request becomes CS201. The path reads read → check → explain. CS101 satisfies the prerequisite, so Decision is eligible and Missing is none. Underline the part of your prediction that the result supports. Revise one detail if needed.

## 4. Change the example

1. Read the `change` entry in [data/cases.json](data/cases.json). Before you run it, predict one field that will change and one field that will stay the same.
2. In the browser, choose **Change**, then **Run case**. Look for **Change result**.
3. Fill in your second row. Underline CS101 in both runs. Look at the line for CS301 in [the catalog](../planner/catalog.py). It names CS201 as the direct prerequisite. A learner who can take CS201 has yet to finish it. Draw an arrow from the new request to the catalog record that rules it out.

Figure 2. Change. The same path now identifies a missing prerequisite for CS301.

![CS301 follows all three nodes. Decision is blocked and Missing is CS201.](images/change.jpg)

**Check your result.** The learner still has CS101 but asks about CS301. The same three nodes run. The catalog blocks CS301 because CS201 is missing.

## 5. Reproduce a failure

Select **Error** and choose **Run case**. This deliberate failure has its own sample input. It should produce a readable result with an Error row. A connection error or a Python traceback is a separate problem.

Figure 3. All three nodes ran, but the unknown ID prevented the assistant from drafting advice.

![CS999 returns unknown. Missing reads unverified. The warning asks the learner to check the catalog ID.](images/error.jpg)

CS999 has no catalog entry. Decision is unknown and Missing is unverified. The explanation step returns a warning without asking a model.

Read **Draft** together with **Node order**. The explain node still ran, but it returned a local warning. An unknown course gives the assistant no basis for naming a missing prerequisite. This warning is different from the unchecked result you will see in the starter.

Complete the last row in your notes. Press Ctrl+C in the terminal and close the local page. If you have only a terminal, `python run.py 07 --case change` and `python run.py 07 --case error` produce the same reference fields.

## 6. Repair the starter

Try the unfinished program before editing it.

```text
python run.py 07 --starter
```

Expect `read → explain`, Decision `unchecked` and Missing `unverified`. The path never reaches the function named `check`.

Open `API/labs/series-03-langchain/07-graph/starter.py` in a text editor. Keep a copy of the original file. Search for `def connect`.

1. Find `def connect(builder)`. Draw four arrows on paper from START through the three nodes to END. Mark the two arrows that already appear in `run`.
2. Compare how `run` registers `read` and `explain`. A node needs a string name and the function that runs when the graph reaches that name.
3. Remove the shortcut inside `connect`. Use the existing `check` function. Keep `run` responsible for building and compiling the graph.

Keep the existing indentation and save the file as `starter.py`.

### Verify your edit

Run the three starter cases from the series folder. Each command starts a fresh copy of your code.

```text
python run.py 07 --starter
python run.py 07 --starter --case change
python run.py 07 --starter --case error
```

Use the three observations to check your edits. The Error case should fail in the specific way shown below.

| Request | Node order | Catalog result |
| --- | --- | --- |
| CS201 | read → check → explain | eligible, none missing |
| CS301 | Same three nodes | blocked, CS201 missing |
| CS999 | Same three nodes | unknown, unverified |

The starter first says unchecked. After your edit, run it again. Node order must include check exactly once. Verify that Change still blocks CS301 and identifies CS201.

For a browser comparison, run `python run.py 07 --web --starter` and open the newly printed address. Confirm the footer now names `starter.py`. Restart this command if you make another edit. Use Ctrl+C to stop the server after testing.

### Check the supplied reference

```text
python verify.py --lab 07 --ui
```

Look for `07 PASS`. The verification script starts its own temporary server and submits the cases for you. Its unit tests target the reference program. Keep the separate evidence from your three starter commands.

Open [tests.py](tests.py) and find `test_misleading_draft_has_no_authority`. The test supplies a false claim about CS301. Check that the recorded decision stays blocked even though the draft says otherwise.

## 7. Compare a live SIU result if you have access

1. Connect to campus or the SIU VPN. Check the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the fictional data supplied for this lab.
2. Run `python run.py --models`. The launcher uses the private `SIU_AI_KEY` environment variable if present. Otherwise enter your assigned key at the hidden terminal prompt. No characters appear while you type. Keep keys out of files, commands, screenshots and reports.
3. Confirm `Qwen4-35B-A3B-128K` is listed. If access fails, label your work **Offline practice** and use the saved result. Do not describe a saved example as a live reply.
4. For one live Original comparison, run the command below. The terminal may prompt for the key again. The [gateway client](../planner/gateway.py) uses [low reasoning effort](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md).

```text
python run.py 07 --live
```

Qwen4 drafts one sentence from the checked fields. Underline the evidence for each claim. If the draft disagrees, keep the tool’s decision and mark the draft for review.

An answer that describes registration as guaranteed makes a claim that the checker never tested. Separate a statement about prerequisites from a statement about available seats. Record your own assessment. For an offline-only submission, critique the saved wording using the same standard.

## 8. Explain and extend

**Discuss.** What does the check node contribute that the explanation node cannot infer from a course title?

**Challenge.** With CS301 as the request, try a completed list of ["CS201"] in a copy of the Change case. Predict which two fields should switch and whether the recorded path should change. Restore the fixture afterward.

With your server stopped, keep a backup of `07-graph/data/cases.json`. Edit the working copy in a text editor. Use `python run.py 07 --starter --case change` to test the change, then restore the original file.

The saved draft stays fixed when you change a fixture. If its wording now conflicts with the result, identify the field you trust and explain which function supplied it.

Compare your work with the [worked solution](solution.md). Identify the first place where your evidence or implementation differs. For the framework behavior, consult [LangGraph graph API](https://docs.langchain.com/oss/python/langgraph/graph-api).

## Troubleshooting

- **The output differs from the screenshot.** Check the selected case, the source label and the filename in the footer. A live draft can vary even when a deterministic decision stays the same.
- **Your edit behaves unexpectedly.** If the path goes straight from read to explain, remove the shortcut. Adding a second outgoing edge while keeping the shortcut can run two paths in the same step.
- **The run still fails.** If Python reports an unknown node, check the spelling of the node name in both arrows and verify that the node was added before compilation.
- **Python cannot find a module.** Activate the environment in the series folder, check `python --version` and run `python -m pip check`. Keep the entire [planner package](../planner/graphs.py) alongside the labs.

## Submit and clean up

- The edited connect function and a sketch of its edges.
- Three rows comparing course, path, decision and missing prerequisite.
- One claim checked against the catalog and a short explanation of the unchecked starter.

See the [10-point rubric](README.md). Save only your edited work and evidence. Exclude keys, personal details and the `.venv` folder.

Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close the terminal. Keep your extracted folder and environment if you plan to continue.

[Series guide](../README.md) · [Test record](../TESTING.md) · [Glossary](../GLOSSARY.md)
