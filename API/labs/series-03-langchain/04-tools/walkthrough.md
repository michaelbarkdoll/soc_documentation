# Lab 04 walkthrough. Check prerequisites with a read-only tool

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 85 minutes** plus time for the first installation. Lab 03 or experience with typed records, Python lists and function calls.

**Who decides whether a student may take Algorithms?**

A learner has completed CS101 and wants CS301. Ask Qwen4 to propose a lookup. Validate the proposed arguments, then let a local catalog rule decide whether the learner meets the prerequisite.

You will protect a course lookup by checking a proposed tool call against a learner's trusted request. A valid call can still describe a different learner. The catalog decides eligibility only after the arguments pass both checks.

**Learning objectives**

- Identify the name and arguments in a native tool call.
- Reject malformed or altered requests before a lookup.
- Explain both decisions using the same catalog rule.

## 1. Set up your work area

[Download all 12 labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract the entire ZIP. If you already opened `START-HERE.html` from the extracted folder, use that copy. Start in the folder containing `API`, or at the repository root if you used Git. Keep the numbered folders together with `planner` and `run.py`.

Use [Python 3.12](https://www.python.org/downloads/). A **virtual environment** is a private folder for this project's Python packages. Use a separate `.venv` on each system. The [requirements file](../requirements.txt) pins exact package versions, including LangChain 1.6.0, langchain-openai 1.8.9 and Pydantic 2.14.4. The initial package installation needs internet access. After that, offline practice uses the supplied examples without an API key.

- **Windows.** Right-click the ZIP, choose **Extract All** and open the extracted folder containing `API`. Click the File Explorer address bar, type `powershell` and press Enter.
- **WSL Ubuntu.** Extract another copy in your Ubuntu home folder. Open the folder containing `API` in the Ubuntu terminal. Use the Linux commands. The Windows copy of `.venv` contains different executable files.
- **Linux or a Linux virtual machine.** Extract the ZIP in your Linux home folder. Use **Open in Terminal** in the folder containing `API`. Inside a desktop guest, use the guest's browser for the local exercise.
- **macOS.** Double-click the ZIP. In Terminal type `cd` followed by a space, drag the folder containing `API` to the terminal window and press Return.

Choose **one** command block below. If you already installed this series, open `API/labs/series-03-langchain` and run just the activation line for your system.

### Windows PowerShell

```powershell
cd API/labs/series-03-langchain
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, keep the policy unchanged. Replace `python` with `.\.venv\Scripts\python.exe` at the start of each remaining command.

### macOS, Linux and WSL Ubuntu

```bash
cd API/labs/series-03-langchain
python3.12 -m venv .venv
source .venv/bin/activate
```

### Check the environment

```text
python --version
python -m pip install -r requirements.txt
python -m pip check
```

Expect Python `3.12.x` and `No broken requirements found.` If you already installed these packages in this copy, skip the install line. Run all later commands from the **series folder** containing `run.py`.

### Before you start

Open a notes file beside your browser. Give each of the three cases a row with columns for your prediction, the actual result and the evidence that explains it. Use only the fictional Cedar College examples.

- **Tool** — A named function the application can make available to a model.
- **Argument** — A value supplied to a function, such as the list of completed courses.
- **Native tool call** — A structured request in the model response identifying a tool and its arguments.
- **Read-only** — A lookup that examines data without modifying courses or enrollment.

## 2. Predict and run the offline example

**Predict.** CS301 requires CS201. A learner has completed only CS101. Predict the decision and the missing course before asking for a lookup.

1. Run the first command below. Look for **Offline practice** and the lab title in your terminal. The second command starts a local web server. Leave that terminal open.

```text
python run.py 04
python run.py 04 --web
```

2. Copy the complete `http://127.0.0.1:` address printed by the second command, including the number after the colon. This number is the **port**, which identifies the server on your computer. Paste the address into your browser. In WSL, try your Windows browser. If forwarding is unavailable, use the terminal alternatives in step 5.
3. Verify **CEDAR COLLEGE / LAB 04**, **Offline practice** and the footer `solved.py`. Select **Original** under **Practice case**, then select **Run case**. This shows the reference program before you change any code.

### Find the missing prerequisite

1. Read Requested and Completed. Check the CS301 entry in `planner/catalog.py`.
2. Find Tool calls proposed. The program accepts exactly one well-formed call.
3. Check the Tool name. The application permits only `check_prerequisite`.
4. Compare Decision and Missing. Find the course that would change the decision.

**Figure 1. The read-only checker blocks CS301 when CS201 is missing.**

![The Original result shows one proposed lookup for CS301, completed CS101 and a Blocked decision with CS201 missing.](images/original.jpg)

A **prerequisite** is a course the learner must complete first. Open [the catalog](../planner/catalog.py). The `CS301` entry names `CS201` immediately after the title *Algorithms*. Compare that code with the one completed course shown in the browser.

The **Source** row says **Offline tool fixture**. The example supplies a saved proposal. The local checker still executes real Python. A count of one tells you how many calls were proposed. Look for **Decision** to see if a lookup actually ran.

**Checkpoint.** One call is proposed. The local tool returns Blocked and lists CS201 as missing. Its decision comes from the catalog rule.

## 3. Add the required course to the history

1. Predict which result fields should stay the same. Select **Change**, then **Run case**.
2. Confirm that **Change result** appears. The completed list now includes CS201. The requested course stays CS301. Decision changes to Eligible and Missing reads None.

**Figure 2. Completing CS201 changes the decision for the same course.**

![The Change result lists CS101 and CS201 as completed. CS301 is eligible with no missing prerequisite.](images/change.jpg)

In [the example file](data/cases.json), compare `normal.request` with `change.request`. The learner now reports CS201 as completed. Both the trusted request and the proposed arguments reflect this change. Explain why a proposed change alone would be different.

## 4. Pass a single string in place of a list

1. Select **Error**, then **Run case**. This is an intentional test with a known input.
2. Look for **Error result**. The proposal supplies a string where a list is required. Look for Invalid arguments. No eligibility decision appears.

**Figure 3. A malformed proposal stops before the tool can decide eligibility.**

![One lookup is proposed for CS301. The page reports invalid arguments and asks for a list of completed codes. No decision appears.](images/error.jpg)

Find `completed` under the `error` case. In `request` the value is `["CS101"]`. In `reply` it is `"CS101"`. A list with one entry and a string hold different kinds of data. Record this outcome as an invalid proposal. A blocked decision would require a successful lookup.

## 5. Trace the program

Save your observations. Press **Ctrl+C** in the server terminal. If the browser is unavailable, these two offline commands reproduce the changed input and the intentional failure. The first command in step 2 already ran Original.

```text
python run.py 04 --case change
python run.py 04 --case error
```

1. In [starter.py](starter.py), find `proposal`. The offline path builds an `AIMessage` with one entry in `tool_calls`. The live path uses `bind_tools` to tell Qwen4 the name and input requirements of the available checker.
2. Follow `dispatch`. It stops malformed, missing or multiple calls. It also verifies the tool name before it asks `matches_request` to inspect the proposed arguments.
3. In [planner/catalog.py](../planner/catalog.py), find `@tool`. This Python decorator makes the function available as a LangChain tool. `check_prerequisite.invoke(...)` reads the direct prerequisite and checks membership in the completed list. This rule is **deterministic**. The same catalog and inputs produce the same decision.

## 6. Edit your starter

1. In your editor open [04-tools/starter.py](starter.py). Leave `solved.py` intact so you can compare against it.
2. Before editing, run all three commands below from `API/labs/series-03-langchain`.

```text
python run.py 04 --starter
python run.py 04 --starter --case change
python run.py 04 --starter --case error
```

The unchanged starter declines both valid proposals because `matches_request` always returns `False`. Expect **The proposal differs from the request. No lookup.**

### Find `matches_request`

1. Inside `matches_request`, replace the line that returns `False`. Call `PrerequisiteInput.model_validate(proposed)` to check the field types. Let the existing `ValidationError` handler in `run` report malformed data.
2. Call `model_dump()` on the validated input. It returns a plain dictionary. Compare the entire dictionary to `expected` with `==` and return that Boolean result.
3. Leave `dispatch` responsible for the lookup. This keeps a failed validation from producing a decision. In this lab, the completed list must also retain its original order.

Save the file as `starter.py` in `04-tools`. Run the same three starter commands again and record what changed.

## 7. Verify your change

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| Only CS101 completed | `Blocked` | `Missing` shows CS201. |
| CS101 and CS201 completed | `Eligible` | `Missing` shows None. |
| String in place of list | `Invalid arguments` | There is no `Decision` field. |

The unfinished starter declines every lookup. After the edit, look for Blocked on Original, Eligible on Change and Invalid arguments on Error.

To see your own results in the browser, run `python run.py 04 --starter --web`. Open the **new** address. Check for `starter.py` in the footer. Run all three cases again and stop the server with **Ctrl+C**. Restart it after saving any further edits.

Check the supplied reference and its local form separately.

```text
python verify.py --lab 04 --ui
```

Look for `04 PASS` and the summary of unit tests and web cases. This checks the reference behavior and starts the starter once. Your three manual comparisons above test the change you made.

### If something looks wrong

- **Wrong result.** If a wrong proposal passes, compare both the requested course and the completed list. Checking the course alone lets the proposal change the learner’s history.
- **Python cannot open run.py.** Use `dir` in PowerShell or `ls` in a Unix shell. If you see `starter.py`, move up one folder with `cd ..`. Check for `run.py` and `planner`.
- **A package is missing.** Activate the environment for this copy and repeat the installation in step 1. Use the same Python executable for installation and the lab.
- **The old page no longer opens.** Start the web command again and use the latest address. Each launch may choose a different port.

## 8. Try invented history and an unrecognized tool

For a small offline test, create a plain text file named `try04.py` in the **series folder**, beside `run.py`. Paste the following code. The first two lines let Python import the `starter.py` you edited in `04-tools`. Predict the output before running it.

```python
import sys
sys.path.insert(0, "04-tools")
from starter import dispatch, fixture, proposal
import starter

data = fixture(starter.__file__, "normal")
changed = proposal(data, False)
changed.tool_calls[0]["args"]["completed"] = ["CS101", "CS201"]
renamed = proposal(fixture(starter.__file__, "normal"), False)
renamed.tool_calls[0]["name"] = "unlisted_tool"

for message in [changed, renamed]:
    try:
        print(dispatch(message, data["request"]))
    except ValueError as exc:
        print(exc)
```

Save the file, then run it in the same terminal.

```text
python try04.py
```

The first call must stop with `The proposal differs from the request. No lookup.` The second must report `Unknown tool.` The two proposals exist only in memory. Locate the separate line that rejects each one. Neither should print an eligibility result.

## 9. Compare with the live gateway

**Live SIU exercise.** Qwen4 proposes a native `check_prerequisite` call for CS301. Python validates the name, count and arguments, then runs the same read-only rule as the offline example.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside `Qwen4-35B-A3B-128K`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 04 --live
```

Look for **Qwen4 native tool call** under **Source**. Confirm one proposal, tool `check_prerequisite`, **Blocked** and missing **CS201**. This path reads the model's structured tool call directly. It never interprets a sentence as permission to run a function. If a proposal is missing or malformed, keep the rejection and record why it stopped.

If the launcher reports an access error, check your connection and individual access with SIU. If the service is busy, wait and check [model status](https://api.cs.siu.edu/soc/status) before trying again. Keep the offline observations even if live access is unavailable. Never submit a key, an authorization header or an actual student record.

## 10. Explain and submit

What would happen if the model added CS201 to the completed list? Explain why a correctly typed proposal can still be unsafe to use.

**Challenge.** Use the experiment in step 8 as a starting point. Make a copy of the normal fixture. Add CS201 only to the proposed completed list. Predict which check stops the lookup. Restore the fixture and test an unexpected tool name.

### What to submit

- Your `matches_request` implementation and one modified proposal.
- A three-case record including the missing course or rejection reason.
- A short explanation of who proposes the lookup and who decides eligibility.

Label each result as **offline** or **live**. Compare your reasoning with the [worked solution](solution.md) and use the [10-point rubric](README.md) to check your submission.

### Clean up

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try04.py`, keep it with your work or remove that one file when finished.

### Online references

[LangChain tools](https://docs.langchain.com/oss/python/langchain/tools) · [ChatOpenAI tool calling](https://docs.langchain.com/oss/python/integrations/chat/openai) · [Pydantic strict mode](https://pydantic.dev/docs/validation/latest/concepts/strict_mode/) · [SIU Qwen4 model guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md)

### Continue

[Lab 03. Validate a typed course request](../03-requests/README.md) · [Lab 05. Split a catalog and label the sources](../05-documents/README.md)
