# Lab 03 walkthrough. Validate a typed course request

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 80 minutes** plus time for the first installation. Lab 02 or familiarity with Python dictionaries, functions and message templates.

**Should a planning assistant accept a credit limit written as a string of digits?**

A student asks for CS301 in the fall with a 12-credit limit. The next step expects a small record it can trust. Use Pydantic to check the shape, then compare the values with the original request.

You will define a small record for a course request and make the program reject invalid fields. Then you will test a record that follows every formatting rule while getting the student's request wrong.

**Learning objectives**

- Extract course, term and credit limit from a chat reply.
- Reject wrong types, extra fields and out-of-range values.
- Compare a validated record with the original question.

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

- **JSON** — A text format for structured values such as objects, lists, numbers and strings.
- **Pydantic** — A Python library that checks data against declared types and rules.
- **Schema** — A description of the allowed fields, types and values in a record.
- **Strict validation** — A check that rejects incompatible data types instead of converting them.

## 2. Predict and run the offline example

**Predict.** Compare the number 12 with the text “12”. Both look like twelve on screen. Which one should a strict integer field accept?

1. Run the first command below. Look for **Offline practice** and the lab title in your terminal. The second command starts a local web server. Leave that terminal open.

```text
python run.py 03
python run.py 03 --web
```

2. Copy the complete `http://127.0.0.1:` address printed by the second command, including the number after the colon. This number is the **port**, which identifies the server on your computer. Paste the address into your browser. In WSL, try your Windows browser. If forwarding is unavailable, use the terminal alternatives in step 5.
3. Verify **CEDAR COLLEGE / LAB 03**, **Offline practice** and the footer `solved.py`. Select **Original** under **Practice case**, then select **Run case**. This shows the reference program before you change any code.

### Read the three requested values

1. Read Question first and copy the course, term and number onto three lines.
2. Match each line with Course, Term and Credit limit.
3. Open `data/cases.json`. In the normal reply, look for 12 without quotation marks.
4. Read Validation. Then compare the extracted values with the labeled example to catch a change in meaning.

**Figure 1. The validated record preserves CS301, fall and the 12-credit limit.**

![The Original result pairs the fall request with CS301, a credit limit of 12 and an Accepted status.](images/original.jpg)

Compare the outcome with “Plan CS301 for fall with a maximum of 12 credits.” The number limits the total load the learner requested. It says nothing about how many credits CS301 is worth.

Open [the example file](data/cases.json) in your editor. Each case has a `question`, an `expected` record and a `reply` containing JSON text. Within `reply`, `\"` represents a quotation mark in the saved text. The normal reply ends the `max_credits` field with the number `12`.

**Checkpoint.** The assistant extracts CS301, fall and a credit limit of 12. Validation reads Accepted. Check all three against the original question.

## 3. Move the request to spring

1. Predict which result fields should stay the same. Select **Change**, then **Run case**.
2. Confirm that **Change result** appears. The request changes to spring and 9 credits. Validation still reads Accepted. CS301 stays the same.

**Figure 2. Changing two values tests that extraction follows the question.**

![The Change result shows CS301 in spring with a credit limit of 9. Validation is Accepted.](images/change.jpg)

Read the changed question first. Cover the result and write down which two values should differ. Check both against **Term** and **Credit limit**. This prevents a program that always returns the first example from appearing correct.

## 4. Try a quoted credit limit

1. Select **Error**, then **Run case**. This is an intentional test with a known input.
2. Look for **Error result**. The reply puts quotation marks around 12. Validation reads Rejected. The error names `max_credits` and `int_type` before any plan is built.

**Figure 3. The strict parser rejects a number sent as text.**

![The fall request fails validation. The warning identifies max_credits and the int_type error for the quoted limit.](images/error.jpg)

Compare the `normal` and `error` replies in the file. After the saved string is read, the bad JSON value is `"12"`. The field needs an integer, a whole number without quotation marks. In this exercise the correct response is to reject the malformed record.

## 5. Trace the program

Save your observations. Press **Ctrl+C** in the server terminal. If the browser is unavailable, these two offline commands reproduce the changed input and the intentional failure. The first command in step 2 already ran Original.

```text
python run.py 03 --case change
python run.py 03 --case error
```

1. In [starter.py](starter.py), find `CourseRequest`. It inherits from Pydantic's `BaseModel`, which uses Python type declarations to check values. The `course` pattern checks the spelling of a code. `Literal["fall", "spring"]` allows those two terms.
2. In `run`, follow the learner's question through a chat template and model to `StrOutputParser`. The parser returns raw text. `parse_request` calls `CourseRequest.model_validate_json` to interpret and validate that text.
3. Find `model_dump()`. It converts the accepted record to a dictionary for comparison with `expected`. A value can be legal under the schema and still differ from what the learner asked for.

## 6. Edit your starter

1. In your editor open [03-requests/starter.py](starter.py). Leave `solved.py` intact so you can compare against it.
2. Before editing, run all three commands below from `API/labs/series-03-langchain`.

```text
python run.py 03 --starter
python run.py 03 --starter --case change
python run.py 03 --starter --case error
```

Pay particular attention to **Error**. The starter turns `"12"` into `12` and reports **Accepted**. That automatic conversion is what you are changing.

### Find `CourseRequest`

1. Inside `CourseRequest`, find `model_config = ConfigDict()`. Add `strict=True` and `extra="forbid"` as arguments. These settings reject unwanted conversions and additional fields.
2. Leave `course` and `term` unchanged. On `max_credits`, retain the `int` annotation and add a `Field` with `ge=1` and `le=18`. The two limits mean greater than or equal to 1 and less than or equal to 18.
3. Keep the field declarations aligned at the same indentation. The range is a rule of this fictional exercise.

Save the file as `starter.py` in `03-requests`. Run the same three starter commands again and record what changed.

## 7. Verify your change

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| Fall, 12 | `Accepted` | All three fields agree with the question. |
| Spring, 9 | `Accepted` | The term and credit limit both change. |
| Fall, quoted 12 | `Rejected` | `max_credits` fails the `int_type` check. |

Before the edit, the starter accepts the quoted 12 in Error. After the edit it rejects that value while Original and Change still pass.

To see your own results in the browser, run `python run.py 03 --starter --web`. Open the **new** address. Check for `starter.py` in the footer. Run all three cases again and stop the server with **Ctrl+C**. Restart it after saving any further edits.

Check the supplied reference and its local form separately.

```text
python verify.py --lab 03 --ui
```

Look for `03 PASS` and the summary of unit tests and web cases. This checks the reference behavior and starts the starter once. Your three manual comparisons above test the change you made.

### If something looks wrong

- **Wrong result.** If the quoted number is still accepted, check that `strict=True` is inside `model_config`. If 18 fails, use `le` for an inclusive upper limit.
- **Python cannot open run.py.** Use `dir` in PowerShell or `ls` in a Unix shell. If you see `starter.py`, move up one folder with `cd ..`. Check for `run.py` and `planner`.
- **A package is missing.** Activate the environment for this copy and repeat the installation in step 1. Use the same Python executable for installation and the lab.
- **The old page no longer opens.** Start the web command again and use the latest address. Each launch may choose a different port.

## 8. Test both ends of the allowed range

For a small offline test, create a plain text file named `try03.py` in the **series folder**, beside `run.py`. Paste the following code. The first two lines let Python import the `starter.py` you edited in `03-requests`. Predict the output before running it.

```python
import sys
sys.path.insert(0, "03-requests")
from pydantic import ValidationError
from starter import CourseRequest

base = {"course": "CS301", "term": "fall"}
for limit in [0, 1, 18, 19, "12"]:
    try:
        CourseRequest(**base, max_credits=limit)
        print(repr(limit), "accepted")
    except ValidationError as exc:
        print(repr(limit), exc.errors()[0]["type"])

proposal = CourseRequest(course="CS301", term="spring", max_credits=12)
print("Matches fall request?", proposal.term == base["term"])
```

Save the file, then run it in the same terminal.

```text
python try03.py
```

Expect failures for `0`, `19` and `'12'`. Both `1` and `18` pass. The final record passes validation but the comparison prints `False`. Repeat once with an extra key by adding `"enroll": True` to `base`. Even the two previously valid limits should now produce `extra_forbidden`.

## 9. Compare with the live gateway

**Live SIU exercise.** Qwen4 extracts the three fields from one fictional question. Check the returned values against the question. A typed reply can still misread the term.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside `Qwen4-35B-A3B-128K`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 03 --live
```

Expect **Client** to show `ChatOpenAI`. Review **Course**, **Term** and **Credit limit** individually. If the model sends an invalid reply, record the failing field instead. A model formatting mistake is useful evidence for the need for validation.

If the launcher reports an access error, check your connection and individual access with SIU. If the service is busy, wait and check [model status](https://api.cs.siu.edu/soc/status) before trying again. Keep the offline observations even if live access is unavailable. Never submit a key, an authorization header or an actual student record.

## 10. Explain and submit

Would a request for CS999 in fall with 12 credits pass the type checks? Explain which separate step should decide whether the course exists.

**Challenge.** Use the experiment in step 8 as a starting point. Try limits of 0, 1, 18 and 19. Then keep a valid credit limit and change only the extracted term to spring. Distinguish a type or range failure from a wrong but well-formed value.

### What to submit

- Your edited `CourseRequest` class.
- A table of the four boundary tests and one quoted number.
- One example of a valid record that misreads a request.

Label each result as **offline** or **live**. Compare your reasoning with the [worked solution](solution.md) and use the [10-point rubric](README.md) to check your submission.

### Clean up

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try03.py`, keep it with your work or remove that one file when finished.

### Online references

[Pydantic strict mode](https://pydantic.dev/docs/validation/latest/concepts/strict_mode/) · [Pydantic field constraints](https://pydantic.dev/docs/validation/latest/concepts/fields/) · [LangChain message templates](https://reference.langchain.com/python/langchain-core/prompts/chat/ChatPromptTemplate) · [SIU Qwen4 model guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md)

### Continue

[Lab 02. Compare prompts and streamed replies](../02-messages/README.md) · [Lab 04. Check prerequisites with a read-only tool](../04-tools/README.md)
