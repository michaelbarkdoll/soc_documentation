# Lab 01 walkthrough. Connect a course assistant to SIU Qwen4

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 60 minutes** plus time for the first installation. Basic Python strings, functions and dictionaries. No previous LangChain experience is required.

**How can you tell whether your assistant described the course you requested?**

A first-year student wants to know what CS101 covers. Start with a saved reply, then ask SIU Qwen4 for a fresh explanation. Verify the course code before passing the answer along.

You will connect two versions of a chat client to the same course lookup and write the check that decides when a reply needs review. A correct course code is one piece of evidence. You will also check the description by hand.

**Learning objectives**

- Connect ChatOpenAI to the SIU gateway using the provided client.
- Trace a course code from the catalog into a chat message.
- Check an answer for a missing or conflicting code.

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

- **LangChain** — A Python toolkit for connecting prompts, models and other steps in a program.
- **Gateway** — The SIU service that accepts authorized requests and routes them to models.
- **Client** — The Python object that sends a request and receives a reply.
- **Fixture** — Saved example data that lets you repeat a test without contacting a service.

## 2. Predict and run the offline example

**Predict.** CS101 is Python Foundations. If an answer mentions CS101 and then describes CS301, should the code check pass? Write a reason before running the example.

1. Run the first command below. Look for **Offline practice** and the lab title in your terminal. The second command starts a local web server. Leave that terminal open.

```text
python run.py 01
python run.py 01 --web
```

2. Copy the complete `http://127.0.0.1:` address printed by the second command, including the number after the colon. This number is the **port**, which identifies the server on your computer. Paste the address into your browser. In WSL, try your Windows browser. If forwarding is unavailable, use the terminal alternatives in step 5.
3. Verify **CEDAR COLLEGE / LAB 01**, **Offline practice** and the footer `solved.py`. Select **Original** under **Practice case**, then select **Run case**. This shows the reference program before you change any code.

### Compare the request and the answer

1. Read Course and Title together. Find the same pair in `planner/catalog.py`.
2. Look at Client. `FakeListChatModel` reads the reply stored in `data/cases.json`.
3. Underline each course code in Answer and compare it with Course.
4. Read Code check. Match means every detected code agrees with the requested one.

**Figure 1. The offline reply names CS101 and the code check finds a match.**

![The Original result shows CS101, Python Foundations, FakeListChatModel and a matching course code.](images/original.jpg)

Open [the fictional catalog](../planner/catalog.py) beside the browser. Find `CS101` under `COURSES`. Its title is *Python Foundations*. The description lists loops, functions and lists. Compare these facts with “CS101 introduces Python through short programs.” Which facts did the sentence omit?

Open [the saved replies](data/cases.json). The value of `reply` under `normal` matches **Answer** word for word. LangChain's `FakeListChatModel` replays that line. A saved reply lets you test the wiring independently of the gateway.

**Checkpoint.** CS101 resolves to Python Foundations. The saved answer includes CS101 and Code check reads Match.

## 3. Request Databases instead

1. Predict which result fields should stay the same. Select **Change**, then **Run case**.
2. Confirm that **Change result** appears. CS210 now appears beside Databases. Check that the answer switched to database queries and that Code check still reads Match.

**Figure 2. Changing the request to CS210 changes both the title and the answer.**

![The Change result pairs CS210 with Databases. The saved answer names CS210 and passes the code check.](images/change.jpg)

Find “organize and query information” in **Answer**. A database query asks a database for information. Circle the first word of each answer. If you swapped those two answers while leaving the requests alone, what should the checker do?

## 4. Try a code missing from the catalog

1. Select **Error**, then **Run case**. This is an intentional test with a known input.
2. Look for **Error result**. CS999 has no catalog entry. Lookup reads No match and Chat calls stays at 0. The assistant can stop before asking a model.

**Figure 3. The CS999 lookup stops before the program creates a chat client.**

![CS999 has no match in the fictional catalog. Chat calls is 0 and the page asks the learner to check the code.](images/error.jpg)

Find `row = COURSES.get(course)` in `run`. A failed lookup returns `None`. Follow the next `return` statement. It runs before `model(...)`. Check the spelling against the catalog when this happens with a new input.

## 5. Trace the program

Save your observations. Press **Ctrl+C** in the server terminal. If the browser is unavailable, these two offline commands reproduce the changed input and the intentional failure. The first command in step 2 already ran Original.

```text
python run.py 01 --case change
python run.py 01 --case error
```

1. Open [starter.py](starter.py). Find `messages` in `run`. `SystemMessage` asks for one short sentence with a course code. `HumanMessage` supplies the code, title and description. Together they form the **prompt**, the input to the model.
2. Read `client | StrOutputParser()`. The vertical bar connects two steps. The client produces a message and the parser extracts its text. `invoke(messages)` runs those steps.
3. Follow `model` in [planner/chains.py](../planner/chains.py). With live mode enabled, it calls `chat()` in [planner/gateway.py](../planner/gateway.py). Compare that function with the [SIU LangChain quickstart](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/examples/langchain/quickstart.py). The lab supplies the model name, sets reasoning effort to `low` and turns off automatic retries. No edit to the shared client is needed.

## 6. Edit your starter

1. In your editor open [01-connect/starter.py](starter.py). Leave `solved.py` intact so you can compare against it.
2. Before editing, run all three commands below from `API/labs/series-03-langchain`.

```text
python run.py 01 --starter
python run.py 01 --starter --case change
python run.py 01 --starter --case error
```

Find **Code check**. The unfinished function returns `False` for every answer, even the saved sentence about CS101. Expect **Review**.

### Find `names_course`

1. Leave the two parameters `answer` and `course` intact. Replace the single `return False` inside `names_course`.
2. A **regular expression** is a pattern for matching text. Use the raw string `r"\b[A-Z]{2,5}[0-9]{3}\b"` as the pattern. Each `\b` marks a word boundary. The middle requires two to five letters and three digits.
3. Collect matches from `answer.upper()` with `re.findall`. Require a nonempty list before using `all` to compare each match with `course`. Otherwise an answer with no code could pass.

Save the file as `starter.py` in `01-connect`. Run the same three starter commands again and record what changed.

## 7. Verify your change

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| CS101 | `Match` | The answer names the requested course. |
| CS210 | `Match` | The catalog title is Databases. |
| CS999 | `No match` | The lookup stops with zero chat calls. |

The unfinished starter flags CS101 for Review. After your edit both known courses show Match. An answer containing CS101 and CS301 must still fail the check.

To see your own results in the browser, run `python run.py 01 --starter --web`. Open the **new** address. Check for `starter.py` in the footer. Run all three cases again and stop the server with **Ctrl+C**. Restart it after saving any further edits.

Check the supplied reference and its local form separately.

```text
python verify.py --lab 01 --ui
```

Look for `01 PASS` and the summary of unit tests and web cases. This checks the reference behavior and starts the starter once. Your three manual comparisons above test the change you made.

### If something looks wrong

- **Wrong result.** If a longer number passes as CS101, check the word boundaries on both sides of the identifier. If an empty answer passes, check that at least one identifier was found.
- **Python cannot open run.py.** Use `dir` in PowerShell or `ls` in a Unix shell. If you see `starter.py`, move up one folder with `cd ..`. Check for `run.py` and `planner`.
- **A package is missing.** Activate the environment for this copy and repeat the installation in step 1. Use the same Python executable for installation and the lab.
- **The old page no longer opens.** Start the web command again and use the latest address. Each launch may choose a different port.

## 8. Check four answers for a CS101 request

For a small offline test, create a plain text file named `try01.py` in the **series folder**, beside `run.py`. Paste the following code. The first two lines let Python import the `starter.py` you edited in `01-connect`. Predict the output before running it.

```python
import sys
sys.path.insert(0, "01-connect")
from starter import names_course

answers = [
    "Try cs101.",
    "Try CS1010.",
    "Take CS101 or CS301.",
    "CS101 is about shortest path algorithms.",
]
for answer in answers:
    print(names_course(answer, "CS101"), answer)
```

Save the file, then run it in the same terminal.

```text
python try01.py
```

Expect `True`, `False`, `False`, `True` in that order. The last sentence passes the identifier check. Find the course in `planner/catalog.py` that actually mentions shortest paths. Write one more test with no identifier and explain its result.

## 9. Compare with the live gateway

**Live SIU exercise.** `ChatOpenAI` asks Qwen4 for one sentence about CS101. Check the code and compare every claim with the loops, functions and lists in the local catalog. The wording can vary.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside `Qwen4-35B-A3B-128K`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 01 --live
```

Check that **Client** has changed to `ChatOpenAI`. Compare the answer with the saved one. Would a first-year learner leave with an accurate idea of what they will practice? Record one supporting phrase from the catalog.

If the launcher reports an access error, check your connection and individual access with SIU. If the service is busy, wait and check [model status](https://api.cs.siu.edu/soc/status) before trying again. Keep the offline observations even if live access is unavailable. Never submit a key, an authorization header or an actual student record.

## 10. Explain and submit

Why can a sentence pass the code check while describing the wrong topic? Give an example and name the catalog field you would check.

**Challenge.** Use the experiment in step 8 as a starting point. Try three strings with `names_course`. Include a lowercase code, CS1010 and an answer containing two different courses. Add a test for a misleading answer that has the correct code.

### What to submit

- The edited `names_course` function and three test inputs.
- A comparison of the two known courses and the unknown course.
- One sentence explaining what the live or saved answer got right or missed.

Label each result as **offline** or **live**. Compare your reasoning with the [worked solution](solution.md) and use the [10-point rubric](README.md) to check your submission.

### Clean up

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try01.py`, keep it with your work or remove that one file when finished.

### Online references

[SIU LangChain quickstart](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/examples/langchain/quickstart.py) · [LangChain ChatOpenAI](https://docs.langchain.com/oss/python/integrations/chat/openai) · [LangChain messages](https://docs.langchain.com/oss/python/langchain/messages) · [SIU Qwen4 model guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md)

### Continue

[Series guide](../README.md) · [Lab 02. Compare prompts and streamed replies](../02-messages/README.md)
