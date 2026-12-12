# Lab 02 walkthrough. Compare prompts and streamed replies

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 70 minutes** plus time for the first installation. Lab 01 or equivalent experience with Python strings, loops and a chat client.

**What changes when you ask the same database question in a different style?**

A student needs a short explanation before class and a practice question afterward. Keep the course fixed. Change the instruction and reconstruct each answer as the text arrives.

You will repair a function that assembles a reply delivered in pieces. You will compare a complete response with its streamed equivalent, then catch an answer that contains only a space.

**Learning objectives**

- Separate the system instruction from the human question.
- Fill a LangChain message template with named values.
- Reconstruct streamed text and compare it with a complete reply.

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

- **Role** — A label that tells the model who supplied each message.
- **Template** — A reusable message with named spaces for values such as the course code.
- **Stream** — A sequence of answer pieces delivered as they become available.
- **Invoke** — A method that runs a step and returns its complete result.

## 2. Predict and run the offline example

**Predict.** The system asks for a beginner sentence. The human asks about CS210. Which message should change if you want a question about the same course instead?

1. Run the first command below. Look for **Offline practice** and the lab title in your terminal. The second command starts a local web server. Leave that terminal open.

```text
python run.py 02
python run.py 02 --web
```

2. Copy the complete `http://127.0.0.1:` address printed by the second command, including the number after the colon. This number is the **port**, which identifies the server on your computer. Paste the address into your browser. In WSL, try your Windows browser. If forwarding is unavailable, use the terminal alternatives in step 5.
3. Verify **CEDAR COLLEGE / LAB 02**, **Offline practice** and the footer `solved.py`. Select **Original** under **Practice case**, then select **Run case**. This shows the reference program before you change any code.

### Identify the two message roles

1. Read Roles in order. The system message sets the style and the human message asks about the course.
2. Compare Style with Question. Find the style and course placeholders in `PROMPT`.
3. Read the complete Stream aloud. Count its spaces and punctuation as characters.
4. Find Comparison. The offline run replays the same answer once with `invoke` and once with stream.

**Figure 1. The stream rebuilds the CS210 sentence from 31 saved pieces.**

![The Original result lists system then human and 31 text pieces. The complete sentence matches invoke.](images/original.jpg)

The result shows `system then human`. Read **Style** as the system instruction. The **Question** row shows the first part of the human message, “What will I learn in CS210?” The template also supplies the title and description from [the catalog](../planner/catalog.py).

In [the saved examples](data/cases.json), count the characters in “CS210 teaches database queries.” Include spaces and the period. The test model sends each character separately. The browser reports the completed stream after Python has assembled it.

**Checkpoint.** Roles reads system then human. The offline stream delivers 31 pieces. Combining them gives the same sentence as invoke.

## 3. Turn the explanation into a practice question

1. Predict which result fields should stay the same. Select **Change**, then **Run case**.
2. Confirm that **Change result** appears. The human question still asks about CS210. The new style produces a practice question ending in a question mark. The offline replay also has 31 pieces.

**Figure 2. The style asks for a practice question while the course stays fixed.**

![The Change result keeps the CS210 question and returns a new question about querying a table.](images/change.jpg)

Compare **Style** and **Question** with your first notes. Under **Stream** you should now see “Can you query a table in CS210?” Read the two `reply` values in the fixture. Both are scripted examples, so this run illustrates the desired style change without measuring a live model.

## 4. Distinguish a piece of text from a useful answer

1. Select **Error**, then **Run case**. This is an intentional test with a known input.
2. Look for **Error result**. One space arrives. Text pieces reads 1 but Stream reads (blank). Comparison reports Review because there is no readable answer.

**Figure 3. One space counts as a piece but leaves the learner with no answer.**

![The error case receives one text piece. Stream shows blank, Comparison shows Review and the warning says only whitespace arrived.](images/error.jpg)

Inspect the `error` entry in `data/cases.json`. Its reply is `" "`, a string with one space. The comparison requires a match and some readable content. A blank reply needs review even if the complete and streamed versions are identical.

## 5. Trace the program

Save your observations. Press **Ctrl+C** in the server terminal. If the browser is unavailable, these two offline commands reproduce the changed input and the intentional failure. The first command in step 2 already ran Original.

```text
python run.py 02 --case change
python run.py 02 --case error
```

1. Find `PROMPT` in [starter.py](starter.py). A **placeholder** is a name in braces that will be replaced with a value. Locate `{style}` in the system message and `{course}` in the human message.
2. Find `fields` in `run`. Follow `style` and `course` from the case file, then `title` and `description` from the catalog. `PROMPT.invoke(fields).to_messages()` fills the template and creates two messages.
3. Read `PROMPT | client | StrOutputParser()` from left to right. The template builds the input, the model responds and the parser returns text. The offline run uses `invoke` for the complete text and `stream` for the pieces.

## 6. Edit your starter

1. In your editor open [02-messages/starter.py](starter.py). Leave `solved.py` intact so you can compare against it.
2. Before editing, run all three commands below from `API/labs/series-03-langchain`.

```text
python run.py 02 --starter
python run.py 02 --starter --case change
python run.py 02 --starter --case error
```

The stream contains a single `C` and **Comparison** reads **Review**. Count how many times the starter uses the slice `[:1]`, which keeps just the first element.

### Find `collect`

1. Find `collect(stream)`. Keep the line that builds `pieces`. An empty string can be skipped, but a single space can separate two words.
2. Remove both `[:1]` slices from the return line. Count the whole list with `len`.
3. Join the same list using an empty string as the separator. Preserve punctuation and spaces in each piece. The blank check happens later, after assembly.

Save the file as `starter.py` in `02-messages`. Run the same three starter commands again and record what changed.

## 7. Verify your change

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| Beginner style | `31` pieces | The sentence ends with a period and matches `invoke`. |
| Practice style | `31` pieces | The question ends with a question mark and matches `invoke`. |
| Space alone | `1` piece | `(blank)` and `Review` appear together. |

The starter shows C and Review. After editing, look for 31 pieces, a complete sentence and Same as `invoke`. The blank case must still report an error.

To see your own results in the browser, run `python run.py 02 --starter --web`. Open the **new** address. Check for `starter.py` in the footer. Run all three cases again and stop the server with **Ctrl+C**. Restart it after saving any further edits.

Check the supplied reference and its local form separately.

```text
python verify.py --lab 02 --ui
```

Look for `02 PASS` and the summary of unit tests and web cases. This checks the reference behavior and starts the starter once. Your three manual comparisons above test the change you made.

### If something looks wrong

- **Wrong result.** If words run together, check whether you stripped each piece. Preserve spaces inside the reply. Strip the assembled text only when checking for a blank answer.
- **Python cannot open run.py.** Use `dir` in PowerShell or `ls` in a Unix shell. If you see `starter.py`, move up one folder with `cd ..`. Check for `run.py` and `planner`.
- **A package is missing.** Activate the environment for this copy and repeat the installation in step 1. Use the same Python executable for installation and the lab.
- **The old page no longer opens.** Start the web command again and use the latest address. Each launch may choose a different port.

## 8. Reconstruct words from uneven pieces

For a small offline test, create a plain text file named `try02.py` in the **series folder**, beside `run.py`. Paste the following code. The first two lines let Python import the `starter.py` you edited in `02-messages`. Predict the output before running it.

```python
import sys
sys.path.insert(0, "02-messages")
from starter import collect

print(collect(["My", "", " course", "!", ""]))
print(collect(["My", " ", "course", "!"]))
print(collect(["", ""]))
```

Save the file, then run it in the same terminal.

```text
python try02.py
```

Expect `(3, 'My course!')`, `(4, 'My course!')` and `(0, '')`. The first two lists give the same sentence. Point to the space in each input and explain why the counts differ.

## 9. Compare with the live gateway

**Live SIU exercise.** Stream one Qwen4 answer. Compare the number of pieces with the offline count. The live run uses one request and omits the extra whole-answer comparison.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside `Qwen4-35B-A3B-128K`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 02 --live
```

Look for **Live stream only** under **Comparison**. A live piece can contain several characters. Compare the tone and course facts with the prompt before comparing the count. The browser and terminal both show a completed result, so the program's count records what arrived.

If the launcher reports an access error, check your connection and individual access with SIU. If the service is busy, wait and check [model status](https://api.cs.siu.edu/soc/status) before trying again. Keep the offline observations even if live access is unavailable. Never submit a key, an authorization header or an actual student record.

## 10. Explain and submit

Both saved replies have the same length. Why does that tell you little about their meaning or the number of pieces in a live stream?

**Challenge.** Use the experiment in step 8 as a starting point. Test `collect` with the pieces My, a leading space followed by course, and an exclamation mark. Insert two empty pieces. Predict the count and show where the space belongs.

### What to submit

- A copy of `collect` with a three-piece test.
- The two styles and the human question they share.
- A short explanation of the blank result and the difference between saved and live streams.

Label each result as **offline** or **live**. Compare your reasoning with the [worked solution](solution.md) and use the [10-point rubric](README.md) to check your submission.

### Clean up

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try02.py`, keep it with your work or remove that one file when finished.

### Online references

[LangChain messages](https://docs.langchain.com/oss/python/langchain/messages) · [ChatPromptTemplate reference](https://reference.langchain.com/python/langchain-core/prompts/chat/ChatPromptTemplate) · [LangChain models and streaming](https://docs.langchain.com/oss/python/langchain/models) · [SIU Qwen4 model guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md)

### Continue

[Lab 01. Connect a course assistant to SIU Qwen4](../01-connect/README.md) · [Lab 03. Validate a typed course request](../03-requests/README.md)
