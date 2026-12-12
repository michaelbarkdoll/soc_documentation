# Lab 05. Split a catalog and label the sources

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 80 minutes** plus time for the first installation. Python lists, dictionaries and file paths. Lab 02 provides the message template background.

**When one course description becomes several excerpts, how can a reader find each one?**

A catalog page contains six courses. Load each as a LangChain document, split the text into short excerpts and label each excerpt with its source. Ask Qwen4 to identify the first excerpt’s topic.

You will label excerpts from a fictional bulletin so another reader can find each passage. Two excerpts from one course need distinct locations. Your labels will combine the course code with a character position.

## What you will learn

- Load a catalog into LangChain Document objects.
- Split text while preserving the course code and source path.
- Use character offsets to verify an excerpt against its source.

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

**Predict first.** The first two lines about CS210 fit together in 90 characters. What happens to the number of excerpts if the limit falls to 55?

```text
python run.py 05
python run.py 05 --web
```

The first command prints the saved example's result. The second starts a local web page. Open the full address printed in your terminal. Choose **Original**, then **Run case**. Repeat with **Change** and **Error**. Compare your results with the [three illustrated examples](walkthrough.md). Press **Ctrl+C** in the terminal to stop the server.

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| 90 characters | `CS210@0, CS210@86` | The first excerpt covers two source lines. |
| 55 characters | `CS210@0, CS210@47, CS210@86` | Three shorter excerpts point to the same file. |
| Duplicate CS210 | `Stopped` | The loader stops before any chat call. |

## 3. Implement and verify your change

Open [05-documents/starter.py](starter.py) in an editor. Run the three commands below before and after your edit. In `split_sources`, replace the repeated course-only ID with the course code, an @ sign and the chunk’s `start_index`. Use an f-string to combine the values.

```text
python run.py 05 --starter
python run.py 05 --starter --case change
python run.py 05 --starter --case error
```

**Checkpoint.** The starter repeats CS210 for both excerpts. After editing, expect CS210@0 and CS210@86. The smaller limit adds CS210@47.

**If you get stuck.** If a start index is missing, check `add_start_index=True` and use `split_documents` so each chunk carries its source information. The [walkthrough experiment](walkthrough.md) gives you additional inputs to test your own function.

Check the supplied reference, launcher and offline forms with `python verify.py --lab 05 --ui`. The test runner also starts the starter once. A passing summary alone cannot tell you whether your edit is correct. Compare your three starter results with the table above.

## 4. Compare a live result

**Live SIU exercise.** Qwen4 reads the first CS210 excerpt and selects a topic from four labels. Check SQL against the source. Python assigns the source identifier before the model sees the excerpt.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside `Qwen4-35B-A3B-128K`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 05 --live
```

## 5. Explain what you found

How can the first chunk keep the same ID when its text changes? Explain what else a reader needs to reproduce a quotation.

**Challenge.** Repeat the split at 45 characters. Find one sentence cut across chunks. Compare the character offset and exact source text, then restore the original limit.

### What to submit

- Your edited ID assignment and two recovered excerpts.
- A comparison of the 90- and 55-character runs.
- One reason to keep the source version with each citation.

Label each observation as offline or live. Use examples from Cedar College, a fictional catalog. The assistant never enrolls anyone.

### Rubric for 10 points

| Points | Evidence |
| ---: | --- |
| 3 | Loads one document per course. |
| 3 | Assigns distinct, recoverable IDs. |
| 2 | Explains the size change with actual offsets. |
| 2 | Rejects ambiguous source data before asking a model. |

## Find the files

| File or component | What to look for |
| --- | --- |
| [Starter](starter.py) | Make your change in `split_sources`. |
| [Practice cases](data/cases.json) | Compare `normal`, `change` and `error`. |
| [Fictional bulletin](data/catalog.md) | Count the headings and read CS210. |
| [Duplicate example](data/broken.md) | Locate the two headings with the same code. |
| [Catalog loader](../planner/chains.py) | See how `CatalogLoader` labels each document. |
| [Gateway client](../planner/gateway.py) | Trace the live model configuration. |
| [Launcher](../run.py) | Select the lab, input and offline or live mode. |
| [Tests](tests.py) | Read the supplied examples and expected behavior. |
| [Reference program](solved.py) | Compare with your edit after trying the exercise. |
| [Lesson data](lesson.json) | Review the prompts, objectives and assessment criteria. |

## Finish your session

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try05.py`, keep it with your work or remove that one file when finished.

## Online references

[LangChain recursive text splitter](https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter) · [LangChain ChatOpenAI](https://docs.langchain.com/oss/python/integrations/chat/openai) · [SIU Qwen4 model guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md)

## Continue

[Lab 04. Check prerequisites with a read-only tool](../04-tools/README.md) · [Lab 06. Retrieve, rerank and cite courses](../06-search/README.md)
