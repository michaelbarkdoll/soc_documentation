# Lab 03. Validate a typed course request

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 80 minutes** plus time for the first installation. Lab 02 or familiarity with Python dictionaries, functions and message templates.

**Should a planning assistant accept a credit limit written as a string of digits?**

A student asks for CS301 in the fall with a 12-credit limit. The next step expects a small record it can trust. Use Pydantic to check the shape, then compare the values with the original request.

You will define a small record for a course request and make the program reject invalid fields. Then you will test a record that follows every formatting rule while getting the student's request wrong.

## What you will learn

- Extract course, term and credit limit from a chat reply.
- Reject wrong types, extra fields and out-of-range values.
- Compare a validated record with the original question.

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

**Predict first.** Compare the number 12 with the text “12”. Both look like twelve on screen. Which one should a strict integer field accept?

```text
python run.py 03
python run.py 03 --web
```

The first command prints the saved example's result. The second starts a local web page. Open the full address printed in your terminal. Choose **Original**, then **Run case**. Repeat with **Change** and **Error**. Compare your results with the [three illustrated examples](walkthrough.md). Press **Ctrl+C** in the terminal to stop the server.

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| Fall, 12 | `Accepted` | All three fields agree with the question. |
| Spring, 9 | `Accepted` | The term and credit limit both change. |
| Fall, quoted 12 | `Rejected` | `max_credits` fails the `int_type` check. |

## 3. Implement and verify your change

Open [03-requests/starter.py](starter.py) in an editor. Run the three commands below before and after your edit. In `CourseRequest`, set `strict=True` and `extra="forbid"` inside `ConfigDict`. Give `max_credits` a `Field` with inclusive limits of 1 and 18.

```text
python run.py 03 --starter
python run.py 03 --starter --case change
python run.py 03 --starter --case error
```

**Checkpoint.** Before the edit, the starter accepts the quoted 12 in Error. After the edit it rejects that value while Original and Change still pass.

**If you get stuck.** If the quoted number is still accepted, check that `strict=True` is inside `model_config`. If 18 fails, use `le` for an inclusive upper limit. The [walkthrough experiment](walkthrough.md) gives you additional inputs to test your own function.

Check the supplied reference, launcher and offline forms with `python verify.py --lab 03 --ui`. The test runner also starts the starter once. A passing summary alone cannot tell you whether your edit is correct. Compare your three starter results with the table above.

## 4. Compare a live result

**Live SIU exercise.** Qwen4 extracts the three fields from one fictional question. Check the returned values against the question. A typed reply can still misread the term.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside `Qwen4-35B-A3B-128K`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 03 --live
```

## 5. Explain what you found

Would a request for CS999 in fall with 12 credits pass the type checks? Explain which separate step should decide whether the course exists.

**Challenge.** Try limits of 0, 1, 18 and 19. Then keep a valid credit limit and change only the extracted term to spring. Distinguish a type or range failure from a wrong but well-formed value.

### What to submit

- Your edited `CourseRequest` class.
- A table of the four boundary tests and one quoted number.
- One example of a valid record that misreads a request.

Label each observation as offline or live. Use examples from Cedar College, a fictional catalog. The assistant never enrolls anyone.

### Rubric for 10 points

| Points | Evidence |
| ---: | --- |
| 3 | Extracts all three fields. |
| 3 | Rejects incompatible types and extra fields. |
| 2 | Tests both endpoints and both out-of-range values. |
| 2 | Explains the separate meaning check. |

## Find the files

| File or component | What to look for |
| --- | --- |
| [Starter](starter.py) | Make your change in `CourseRequest`. |
| [Practice cases](data/cases.json) | Compare `normal`, `change` and `error`. |
| [Client and fixtures](../planner/chains.py) | Trace the supplied question and response. |
| [Catalog](../planner/catalog.py) | Check whether a code that passes the pattern actually exists. |
| [Gateway client](../planner/gateway.py) | Trace the live model configuration. |
| [Launcher](../run.py) | Select the lab, input and offline or live mode. |
| [Tests](tests.py) | Read the supplied examples and expected behavior. |
| [Reference program](solved.py) | Compare with your edit after trying the exercise. |
| [Lesson data](lesson.json) | Review the prompts, objectives and assessment criteria. |

## Finish your session

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try03.py`, keep it with your work or remove that one file when finished.

## Online references

[Pydantic strict mode](https://pydantic.dev/docs/validation/latest/concepts/strict_mode/) · [Pydantic field constraints](https://pydantic.dev/docs/validation/latest/concepts/fields/) · [LangChain message templates](https://reference.langchain.com/python/langchain-core/prompts/chat/ChatPromptTemplate) · [SIU Qwen4 model guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md)

## Continue

[Lab 02. Compare prompts and streamed replies](../02-messages/README.md) · [Lab 04. Check prerequisites with a read-only tool](../04-tools/README.md)
