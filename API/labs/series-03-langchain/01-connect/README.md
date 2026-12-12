# Lab 01. Connect a course assistant to SIU Qwen4

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 60 minutes** plus time for the first installation. Basic Python strings, functions and dictionaries. No previous LangChain experience is required.

**How can you tell whether your assistant described the course you requested?**

A first-year student wants to know what CS101 covers. Start with a saved reply, then ask SIU Qwen4 for a fresh explanation. Verify the course code before passing the answer along.

You will connect two versions of a chat client to the same course lookup and write the check that decides when a reply needs review. A correct course code is one piece of evidence. You will also check the description by hand.

## What you will learn

- Connect ChatOpenAI to the SIU gateway using the provided client.
- Trace a course code from the catalog into a chat message.
- Check an answer for a missing or conflicting code.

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

**Predict first.** CS101 is Python Foundations. If an answer mentions CS101 and then describes CS301, should the code check pass? Write a reason before running the example.

```text
python run.py 01
python run.py 01 --web
```

The first command prints the saved example's result. The second starts a local web page. Open the full address printed in your terminal. Choose **Original**, then **Run case**. Repeat with **Change** and **Error**. Compare your results with the [three illustrated examples](walkthrough.md). Press **Ctrl+C** in the terminal to stop the server.

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| CS101 | `Match` | The answer names the requested course. |
| CS210 | `Match` | The catalog title is Databases. |
| CS999 | `No match` | The lookup stops with zero chat calls. |

## 3. Implement and verify your change

Open [01-connect/starter.py](starter.py) in an editor. Run the three commands below before and after your edit. In `names_course`, use `re.findall` to `collect` complete course codes from the uppercase answer. Require at least one code and check that each one matches the request.

```text
python run.py 01 --starter
python run.py 01 --starter --case change
python run.py 01 --starter --case error
```

**Checkpoint.** The unfinished starter flags CS101 for Review. After your edit both known courses show Match. An answer containing CS101 and CS301 must still fail the check.

**If you get stuck.** If a longer number passes as CS101, check the word boundaries on both sides of the identifier. If an empty answer passes, check that at least one identifier was found. The [walkthrough experiment](walkthrough.md) gives you additional inputs to test your own function.

Check the supplied reference, launcher and offline forms with `python verify.py --lab 01 --ui`. The test runner also starts the starter once. A passing summary alone cannot tell you whether your edit is correct. Compare your three starter results with the table above.

## 4. Compare a live result

**Live SIU exercise.** `ChatOpenAI` asks Qwen4 for one sentence about CS101. Check the code and compare every claim with the loops, functions and lists in the local catalog. The wording can vary.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside `Qwen4-35B-A3B-128K`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 01 --live
```

## 5. Explain what you found

Why can a sentence pass the code check while describing the wrong topic? Give an example and name the catalog field you would check.

**Challenge.** Try three strings with `names_course`. Include a lowercase code, CS1010 and an answer containing two different courses. Add a test for a misleading answer that has the correct code.

### What to submit

- The edited `names_course` function and three test inputs.
- A comparison of the two known courses and the unknown course.
- One sentence explaining what the live or saved answer got right or missed.

Label each observation as offline or live. Use examples from Cedar College, a fictional catalog. The assistant never enrolls anyone.

### Rubric for 10 points

| Points | Evidence |
| ---: | --- |
| 3 | Identifies the source of each reply. |
| 3 | Checks complete identifiers and rejects conflicting codes. |
| 2 | Shows that an unknown course needs no chat call. |
| 2 | Explains a limitation using a concrete example. |

## Find the files

| File or component | What to look for |
| --- | --- |
| [Starter](starter.py) | Make your change in `names_course`. |
| [Practice cases](data/cases.json) | Compare `normal`, `change` and `error`. |
| [Catalog and identifiers](../planner/catalog.py) | Find `COURSES` and compare `title` and `description`. |
| [LangChain client selection](../planner/chains.py) | Trace how `model` chooses the offline or live client. |
| [Gateway client](../planner/gateway.py) | Trace the live model configuration. |
| [Launcher](../run.py) | Select the lab, input and offline or live mode. |
| [Tests](tests.py) | Read the supplied examples and expected behavior. |
| [Reference program](solved.py) | Compare with your edit after trying the exercise. |
| [Lesson data](lesson.json) | Review the prompts, objectives and assessment criteria. |

## Finish your session

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try01.py`, keep it with your work or remove that one file when finished.

## Online references

[SIU LangChain quickstart](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/examples/langchain/quickstart.py) · [LangChain ChatOpenAI](https://docs.langchain.com/oss/python/integrations/chat/openai) · [LangChain messages](https://docs.langchain.com/oss/python/langchain/messages) · [SIU Qwen4 model guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md)

## Continue

[Series guide](../README.md) · [Lab 02. Compare prompts and streamed replies](../02-messages/README.md)
