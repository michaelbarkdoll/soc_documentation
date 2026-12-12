# Lab 02. Compare prompts and streamed replies

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 70 minutes** plus time for the first installation. Lab 01 or equivalent experience with Python strings, loops and a chat client.

**What changes when you ask the same database question in a different style?**

A student needs a short explanation before class and a practice question afterward. Keep the course fixed. Change the instruction and reconstruct each answer as the text arrives.

You will repair a function that assembles a reply delivered in pieces. You will compare a complete response with its streamed equivalent, then catch an answer that contains only a space.

## What you will learn

- Separate the system instruction from the human question.
- Fill a LangChain message template with named values.
- Reconstruct streamed text and compare it with a complete reply.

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

**Predict first.** The system asks for a beginner sentence. The human asks about CS210. Which message should change if you want a question about the same course instead?

```text
python run.py 02
python run.py 02 --web
```

The first command prints the saved example's result. The second starts a local web page. Open the full address printed in your terminal. Choose **Original**, then **Run case**. Repeat with **Change** and **Error**. Compare your results with the [three illustrated examples](walkthrough.md). Press **Ctrl+C** in the terminal to stop the server.

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| Beginner style | `31` pieces | The sentence ends with a period and matches `invoke`. |
| Practice style | `31` pieces | The question ends with a question mark and matches `invoke`. |
| Space alone | `1` piece | `(blank)` and `Review` appear together. |

## 3. Implement and verify your change

Open [02-messages/starter.py](starter.py) in an editor. Run the three commands below before and after your edit. In `collect`, remove the slices that keep only the first piece. Count all nonempty pieces and join them in order with an empty separator.

```text
python run.py 02 --starter
python run.py 02 --starter --case change
python run.py 02 --starter --case error
```

**Checkpoint.** The starter shows C and Review. After editing, look for 31 pieces, a complete sentence and Same as `invoke`. The blank case must still report an error.

**If you get stuck.** If words run together, check whether you stripped each piece. Preserve spaces inside the reply. Strip the assembled text only when checking for a blank answer. The [walkthrough experiment](walkthrough.md) gives you additional inputs to test your own function.

Check the supplied reference, launcher and offline forms with `python verify.py --lab 02 --ui`. The test runner also starts the starter once. A passing summary alone cannot tell you whether your edit is correct. Compare your three starter results with the table above.

## 4. Compare a live result

**Live SIU exercise.** Stream one Qwen4 answer. Compare the number of pieces with the offline count. The live run uses one request and omits the extra whole-answer comparison.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside `Qwen4-35B-A3B-128K`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 02 --live
```

## 5. Explain what you found

Both saved replies have the same length. Why does that tell you little about their meaning or the number of pieces in a live stream?

**Challenge.** Test `collect` with the pieces My, a leading space followed by course, and an exclamation mark. Insert two empty pieces. Predict the count and show where the space belongs.

### What to submit

- A copy of `collect` with a three-piece test.
- The two styles and the human question they share.
- A short explanation of the blank result and the difference between saved and live streams.

Label each observation as offline or live. Use examples from Cedar College, a fictional catalog. The assistant never enrolls anyone.

### Rubric for 10 points

| Points | Evidence |
| ---: | --- |
| 3 | Distinguishes roles accurately. |
| 3 | Keeps the human question fixed between runs. |
| 2 | Preserves whitespace when rebuilding text. |
| 2 | Explains why piece count alone cannot validate an answer. |

## Find the files

| File or component | What to look for |
| --- | --- |
| [Starter](starter.py) | Make your change in `collect`. |
| [Practice cases](data/cases.json) | Compare `normal`, `change` and `error`. |
| [CS210 record](../planner/catalog.py) | Find the title and description used by the human message. |
| [Saved chat model](../planner/chains.py) | Find `FakeListChatModel` and trace the reply it receives. |
| [Gateway client](../planner/gateway.py) | Trace the live model configuration. |
| [Launcher](../run.py) | Select the lab, input and offline or live mode. |
| [Tests](tests.py) | Read the supplied examples and expected behavior. |
| [Reference program](solved.py) | Compare with your edit after trying the exercise. |
| [Lesson data](lesson.json) | Review the prompts, objectives and assessment criteria. |

## Finish your session

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try02.py`, keep it with your work or remove that one file when finished.

## Online references

[LangChain messages](https://docs.langchain.com/oss/python/langchain/messages) · [ChatPromptTemplate reference](https://reference.langchain.com/python/langchain-core/prompts/chat/ChatPromptTemplate) · [LangChain models and streaming](https://docs.langchain.com/oss/python/langchain/models) · [SIU Qwen4 model guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md)

## Continue

[Lab 01. Connect a course assistant to SIU Qwen4](../01-connect/README.md) · [Lab 03. Validate a typed course request](../03-requests/README.md)
