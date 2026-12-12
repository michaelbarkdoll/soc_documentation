# Lab 04. Check prerequisites with a read-only tool

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 85 minutes** plus time for the first installation. Lab 03 or experience with typed records, Python lists and function calls.

**Who decides whether a student may take Algorithms?**

A learner has completed CS101 and wants CS301. Ask Qwen4 to propose a lookup. Validate the proposed arguments, then let a local catalog rule decide whether the learner meets the prerequisite.

You will protect a course lookup by checking a proposed tool call against a learner's trusted request. A valid call can still describe a different learner. The catalog decides eligibility only after the arguments pass both checks.

## What you will learn

- Identify the name and arguments in a native tool call.
- Reject malformed or altered requests before a lookup.
- Explain both decisions using the same catalog rule.

## 1. Set up the project

[Download all 12 labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract the entire ZIP. If you already opened `START-HERE.html` from the extracted folder, use that copy. Start in the folder containing `API`, or at the repository root if you used Git. Keep the numbered folders together with `planner` and `run.py`.

Use [Python 3.12](https://www.python.org/downloads/). A **virtual environment** is a private folder for this project's Python packages. Use a separate `.venv` on each system. The [requirements file](../requirements.txt) pins exact package versions, including LangChain 1.6.0, langchain-openai 1.8.9 and Pydantic 2.14.4. Install once with internet access. On WSL Ubuntu and in a Linux virtual machine, extract a separate copy in your Linux home folder.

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

## 2. Try the reference offline

**Predict first.** CS301 requires CS201. A learner has completed only CS101. Predict the decision and the missing course before asking for a lookup.

```text
python run.py 04
python run.py 04 --web
```

The first command prints the saved example's result. The second starts a local web page. Open the full address printed in your terminal. Choose **Original**, then **Run case**. Repeat with **Change** and **Error**. Compare your results with the [three illustrated examples](walkthrough.md). Press **Ctrl+C** in the terminal to stop the server.

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| Only CS101 completed | `Blocked` | `Missing` shows CS201. |
| CS101 and CS201 completed | `Eligible` | `Missing` shows None. |
| String in place of list | `Invalid arguments` | There is no `Decision` field. |

## 3. Implement and verify your change

Open [04-tools/starter.py](starter.py) in an editor. Run the three commands below before and after your edit. In `matches_request`, validate proposed with `PrerequisiteInput.model_validate`. Convert the result with `model_dump` and compare it with expected.

```text
python run.py 04 --starter
python run.py 04 --starter --case change
python run.py 04 --starter --case error
```

**Checkpoint.** The unfinished starter declines every lookup. After the edit, look for Blocked on Original, Eligible on Change and Invalid arguments on Error.

**If you get stuck.** If a wrong proposal passes, compare both the requested course and the completed list. Checking the course alone lets the proposal change the learner’s history. The [walkthrough experiment](walkthrough.md) gives you additional inputs to test your own function.

Check the supplied reference, launcher and offline forms with `python verify.py --lab 04 --ui`. The test runner also starts the starter once. A passing summary alone cannot tell you whether your edit is correct. Compare your three starter results with the table above.

## 4. Compare a live result

**Live SIU exercise.** Qwen4 proposes a native `check_prerequisite` call for CS301. Python validates the name, count and arguments, then runs the same read-only rule as the offline example.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside `Qwen4-35B-A3B-128K`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 04 --live
```

## 5. Explain what you found

What would happen if the model added CS201 to the completed list? Explain why a correctly typed proposal can still be unsafe to use.

**Challenge.** Make a copy of the normal fixture. Add CS201 only to the proposed completed list. Predict which check stops the lookup. Restore the fixture and test an unexpected tool name.

### What to submit

- Your `matches_request` implementation and one modified proposal.
- A three-case record including the missing course or rejection reason.
- A short explanation of who proposes the lookup and who decides eligibility.

Label each observation as offline or live. Use examples from Cedar College, a fictional catalog. The assistant never enrolls anyone.

### Rubric for 10 points

| Points | Evidence |
| ---: | --- |
| 3 | Checks the call name and count. |
| 3 | Validates argument types and matches the request. |
| 2 | Explains both catalog outcomes. |
| 2 | Demonstrates a rejected proposal without an eligibility decision. |

## Find the files

| File or component | What to look for |
| --- | --- |
| [Starter](starter.py) | Make your change in `matches_request`. |
| [Practice cases](data/cases.json) | Compare `normal`, `change` and `error`. |
| [Checker and input types](../planner/catalog.py) | Trace `PrerequisiteInput` and the direct prerequisite rule. |
| [Fixture loader](../planner/chains.py) | See how the program reads one repeatable case. |
| [Gateway client](../planner/gateway.py) | Trace the live model configuration. |
| [Launcher](../run.py) | Select the lab, input and offline or live mode. |
| [Tests](tests.py) | Read the supplied examples and expected behavior. |
| [Reference program](solved.py) | Compare with your edit after trying the exercise. |
| [Lesson data](lesson.json) | Review the prompts, objectives and assessment criteria. |

## Finish your session

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try04.py`, keep it with your work or remove that one file when finished.

## Online references

[LangChain tools](https://docs.langchain.com/oss/python/langchain/tools) · [ChatOpenAI tool calling](https://docs.langchain.com/oss/python/integrations/chat/openai) · [Pydantic strict mode](https://pydantic.dev/docs/validation/latest/concepts/strict_mode/) · [SIU Qwen4 model guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md)

## Continue

[Lab 03. Validate a typed course request](../03-requests/README.md) · [Lab 05. Split a catalog and label the sources](../05-documents/README.md)
