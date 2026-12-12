# Lab 05 walkthrough. Split a catalog and label the sources

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 80 minutes** plus time for the first installation. Python lists, dictionaries and file paths. Lab 02 provides the message template background.

**When one course description becomes several excerpts, how can a reader find each one?**

A catalog page contains six courses. Load each as a LangChain document, split the text into short excerpts and label each excerpt with its source. Ask Qwen4 to identify the first excerpt’s topic.

You will label excerpts from a fictional bulletin so another reader can find each passage. Two excerpts from one course need distinct locations. Your labels will combine the course code with a character position.

**Learning objectives**

- Load a catalog into LangChain Document objects.
- Split text while preserving the course code and source path.
- Use character offsets to verify an excerpt against its source.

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

- **Document** — A LangChain object that carries text and facts about its source.
- **Metadata** — Information about text, such as a course code or a file path.
- **Chunk** — A smaller excerpt produced by a text splitter.
- **Offset** — The number of characters before an excerpt. The first character is at offset zero.

## 2. Predict and run the offline example

**Predict.** The first two lines about CS210 fit together in 90 characters. What happens to the number of excerpts if the limit falls to 55?

1. Run the first command below. Look for **Offline practice** and the lab title in your terminal. The second command starts a local web server. Leave that terminal open.

```text
python run.py 05
python run.py 05 --web
```

2. Copy the complete `http://127.0.0.1:` address printed by the second command, including the number after the colon. This number is the **port**, which identifies the server on your computer. Paste the address into your browser. In WSL, try your Windows browser. If forwarding is unavailable, use the terminal alternatives in step 5.
3. Verify **CEDAR COLLEGE / LAB 05**, **Offline practice** and the footer `solved.py`. Select **Original** under **Practice case**, then select **Run case**. This shows the reference program before you change any code.

### Locate the first excerpt in the bulletin

1. Open `data/catalog.md` and count the six course headings.
2. Find CS210. Read its three lines below the heading and compare the first two with First excerpt.
3. Read IDs from left to right. The number after @ counts characters from the start of the course body.
4. Compare Topic with the first sentence. The topic describes content while the ID locates evidence.

**Figure 1. The SQL course splits into two excerpts with different starting offsets.**

![The Original result shows six documents, a 90-character limit and CS210 chunks starting at 0 and 86.](images/original.jpg)

Open [the catalog text](data/catalog.md) in a text editor. Under `## CS210 | Databases`, the first line starts with “Write a SQL query” and the next with “Match a course code”. SQL is a language for querying databases.

The first line has 46 characters and the next has 38. Count one character for the newline between them. These 85 characters fit under the 90-character limit. The next newline puts the third sentence at position 86. The browser displays each newline in **First excerpt** as a space.

**Checkpoint.** Six documents load. CS210 has two chunks at offsets 0 and 86. The first excerpt includes two lines of text and its topic is SQL.

## 3. Reduce the limit to 55 characters

1. Predict which result fields should stay the same. Select **Change**, then **Run case**.
2. Confirm that **Change result** appears. At 55 characters, CS210 has three chunks at offsets 0, 47 and 86. The first contains just the SQL sentence. Its source file stays the same.

**Figure 2. A smaller size limit adds a new excerpt beginning at offset 47.**

![The Change result shows the 55-character limit and three CS210 chunk offsets of 0, 47 and 86.](images/change.jpg)

Why does the new ID end in `47`? Count the first 46 characters and the newline that follows. Compare the words shown for `CS210@0` in both runs. This ID identifies a starting point even when the amount of quoted text changes.

## 4. Try a bulletin with two CS210 headings

1. Select **Error**, then **Run case**. This is an intentional test with a known input.
2. Look for **Error result**. The broken file repeats CS210. Load reports Stopped and Chat calls stays at 0. Duplicate course IDs would make citations ambiguous.

**Figure 3. A duplicate heading stops the loader before classification.**

![The source is data/broken.md. Loading stops with zero chat calls and a warning that each source needs a unique course, title and body.](images/error.jpg)

Open [broken.md](data/broken.md) and find both headings. If two records could both issue `CS210@0`, which sentence should a reader open? Leave the broken example intact. In a real data source you would reconcile the duplicate records before splitting.

## 5. Trace the program

Save your observations. Press **Ctrl+C** in the server terminal. If the browser is unavailable, these two offline commands reproduce the changed input and the intentional failure. The first command in step 2 already ran Original.

```text
python run.py 05 --case change
python run.py 05 --case error
```

1. Open [planner/chains.py](../planner/chains.py) and find `CatalogLoader.lazy_load`. This loader reads the bulletin one section at a time. It puts the heading information into `metadata` and the course body into `page_content`.
2. In [starter.py](starter.py), read `split_sources`. `RecursiveCharacterTextSplitter` tries to keep natural units of text together. `chunk_overlap=0` asks it to avoid repeating text across neighboring excerpts. `add_start_index=True` records where each excerpt begins.
3. Find `selected` in `run`. The program chooses CS210 after splitting all six courses. It asks the chat client to label the first selected excerpt. That topic label and the excerpt ID serve different purposes.

## 6. Edit your starter

1. In your editor open [05-documents/starter.py](starter.py). Leave `solved.py` intact so you can compare against it.
2. Before editing, run all three commands below from `API/labs/series-03-langchain`.

```text
python run.py 05 --starter
python run.py 05 --starter --case change
python run.py 05 --starter --case error
```

Look for **IDs**. Original shows `CS210, CS210`. Both labels refer to the same course, so a reader cannot distinguish their starting positions.

### Find `split_sources`

1. Find the loop `for chunk in chunks`. The variable `meta` refers to this chunk's metadata. Keep that assignment and the surrounding loop.
2. Replace the right side of `meta["id"] = meta["course"]` with an **f-string**, a Python string beginning with `f` that inserts values inside braces.
3. Insert `meta['course']` in one pair of braces, then a literal `@`, then `meta['start_index']` in another pair. Enclose the entire string in double quotes. Leave `return chunks` outside the loop.

Save the file as `starter.py` in `05-documents`. Run the same three starter commands again and record what changed.

## 7. Verify your change

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| 90 characters | `CS210@0, CS210@86` | The first excerpt covers two source lines. |
| 55 characters | `CS210@0, CS210@47, CS210@86` | Three shorter excerpts point to the same file. |
| Duplicate CS210 | `Stopped` | The loader stops before any chat call. |

The starter repeats CS210 for both excerpts. After editing, expect CS210@0 and CS210@86. The smaller limit adds CS210@47.

To see your own results in the browser, run `python run.py 05 --starter --web`. Open the **new** address. Check for `starter.py` in the footer. Run all three cases again and stop the server with **Ctrl+C**. Restart it after saving any further edits.

Check the supplied reference and its local form separately.

```text
python verify.py --lab 05 --ui
```

Look for `05 PASS` and the summary of unit tests and web cases. This checks the reference behavior and starts the starter once. Your three manual comparisons above test the change you made.

### If something looks wrong

- **Wrong result.** If a start index is missing, check `add_start_index=True` and use `split_documents` so each chunk carries its source information.
- **Python cannot open run.py.** Use `dir` in PowerShell or `ls` in a Unix shell. If you see `starter.py`, move up one folder with `cd ..`. Check for `run.py` and `planner`.
- **A package is missing.** Activate the environment for this copy and repeat the installation in step 1. Use the same Python executable for installation and the lab.
- **The old page no longer opens.** Start the web command again and use the latest address. Each launch may choose a different port.

## 8. Recover exact quotations and shorten the limit again

For a small offline test, create a plain text file named `try05.py` in the **series folder**, beside `run.py`. Paste the following code. The first two lines let Python import the `starter.py` you edited in `05-documents`. Predict the output before running it.

```python
import sys
sys.path.insert(0, "05-documents")
from pathlib import Path
from planner.chains import CatalogLoader
from starter import split_sources

docs = CatalogLoader(Path("05-documents/data/catalog.md")).load()
course = next(d for d in docs if d.metadata["course"] == "CS210")
for size in [90, 55, 45]:
    for part in split_sources([course], size):
        label = part.metadata["id"]
        start = int(label.split("@")[1])
        text = part.page_content
        found = course.page_content[start:].startswith(text)
        print(size, label, found, repr(text))
```

Save the file, then run it in the same terminal.

```text
python try05.py
```

Every recovered excerpt should print `True`. At 45 characters the first sentence exceeds the limit. Find the word at the start of the second excerpt. Copy two IDs and quotations into your notes. The experiment leaves the saved limits unchanged.

## 9. Compare with the live gateway

**Live SIU exercise.** Qwen4 reads the first CS210 excerpt and selects a topic from four labels. Check SQL against the source. Python assigns the source identifier before the model sees the excerpt.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside `Qwen4-35B-A3B-128K`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 05 --live
```

The allowed topic labels are `SQL`, `PYTHON`, `DESIGN` and `OTHER`. Circle the words that support your preferred label before comparing it with **Topic**. The source and offsets should agree with Original regardless of the proposed topic.

If the launcher reports an access error, check your connection and individual access with SIU. If the service is busy, wait and check [model status](https://api.cs.siu.edu/soc/status) before trying again. Keep the offline observations even if live access is unavailable. Never submit a key, an authorization header or an actual student record.

## 10. Explain and submit

How can the first chunk keep the same ID when its text changes? Explain what else a reader needs to reproduce a quotation.

**Challenge.** Use the experiment in step 8 as a starting point. Repeat the split at 45 characters. Find one sentence cut across chunks. Compare the character offset and exact source text, then restore the original limit.

### What to submit

- Your edited ID assignment and two recovered excerpts.
- A comparison of the 90- and 55-character runs.
- One reason to keep the source version with each citation.

Label each result as **offline** or **live**. Compare your reasoning with the [worked solution](solution.md) and use the [10-point rubric](README.md) to check your submission.

### Clean up

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try05.py`, keep it with your work or remove that one file when finished.

### Online references

[LangChain recursive text splitter](https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter) · [LangChain ChatOpenAI](https://docs.langchain.com/oss/python/integrations/chat/openai) · [SIU Qwen4 model guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md)

### Continue

[Lab 04. Check prerequisites with a read-only tool](../04-tools/README.md) · [Lab 06. Retrieve, rerank and cite courses](../06-search/README.md)
