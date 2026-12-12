# Lab 06 walkthrough. Retrieve, rerank and cite courses

[Series guide](../README.md) · [Assignment and rubric](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 100 minutes** plus time for the first installation. Lab 05 or familiarity with document metadata, Python lists and basic arithmetic.

**What if the first search result is related to the question but teaches the wrong skill?**

A learner wants to join database tables. Search six descriptions for likely courses, rerank the best three and quote the selected record. Compare the result with the fictional catalog.

You will turn a list of search results into a verifiable course recommendation. The search first picks three candidates. Your code will apply a second ranking, locate the selected course and keep its quotation tied to its source.

**Learning objectives**

- Compare a question vector with six catalog records.
- Map a reranker’s positions back to the correct documents.
- Verify a citation and refuse an invalid ranking.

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

- **Embedding** — A list of numbers representing a piece of text for comparison.
- **Cosine similarity** — A score for the alignment of two vectors. Larger scores mean more similar directions.
- **Reranker** — A model that compares a query with each shortlisted text and returns a new order.
- **Citation** — A pointer that lets a reader locate and check a claim against its source.

## 2. Predict and run the offline example

**Predict.** The query mentions SQL joins. Which course should win, CS210 Databases or CS320 Data Visualization? If the reranker returns position 1, which item does that mean?

1. Run the first command below. Look for **Offline practice** and the lab title in your terminal. The second command starts a local web server. Leave that terminal open.

```text
python run.py 06
python run.py 06 --web
```

2. Copy the complete `http://127.0.0.1:` address printed by the second command, including the number after the colon. This number is the **port**, which identifies the server on your computer. Paste the address into your browser. In WSL, try your Windows browser. If forwarding is unavailable, use the terminal alternatives in step 5.
3. Verify **CEDAR COLLEGE / LAB 06**, **Offline practice** and the footer `solved.py`. Select **Original** under **Practice case**, then select **Run case**. This shows the reference program before you change any code.

### Number the candidates for a SQL question

1. Read Question. Write down the skill the student wants to learn.
2. Number the courses in Shortlist from zero. The scores in parentheses measure vector similarity.
3. Read Positions. Look up each position in your numbered list and compare with Reranked.
4. Open `data/catalog.md` at the course named in Citation. Check the exact Quote before accepting Target.

**Figure 1. Reranking selects CS210 for a question about joining tables.**

![The Original result moves CS210 ahead of CS320 and quotes the SQL sentence from data/catalog.md.](images/original.jpg)

SQL is a language for querying databases. A *join* combines information from related tables. A learner asks which course teaches this skill. The exercise uses a **vector**, a list of numbers, to represent each question and course.

Write `0` beside CS320 (0.741), `1` beside CS210 (0.696) and `2` beside CS201 (0.483). The scores measure similarity to the question. The reranker returns `1, 0, 2`. Move the second candidate to the top. Compare **Quote** with “Write a SQL query to join two database tables.” under CS210 in [the bulletin](data/catalog.md).

**Checkpoint.** CS320 leads the initial shortlist. Position 1 moves CS210 to the top. The citation points to CS210 and the quote mentions joining two database tables.

## 3. Search for a course on enrollment charts

1. Predict which result fields should stay the same. Select **Change**, then **Run case**.
2. Confirm that **Change result** appears. The new question asks about an enrollment chart. ART100 starts first. Position 1 selects CS320, whose first line describes plotting the chart.

**Figure 2. A chart question selects CS320 even though ART100 ranks first initially.**

![The Change result moves CS320 ahead of ART100 and cites its sentence about plotting enrollment.](images/change.jpg)

Write down the new shortlist in order. Its first two records, ART100 and CS320, both involve visual work. Locate the sentence “Plot a chart comparing enrollment across terms.” Which course actually teaches the requested skill? Use the displayed **Citation** and **Quote** to justify your answer.

## 4. Test an impossible position

1. Select **Error**, then **Run case**. This is an intentional test with a known input.
2. Look for **Error result**. Position 3 is invalid for a three-item shortlist numbered 0, 1 and 2. The application refuses to issue a citation.

**Figure 3. Position 3 would require a fourth candidate.**

![The shortlist contains three courses. Returned positions are 3, 1 and 0. The error reports invalid positions or scores and withholds the citation.](images/error.jpg)

Read the first pair in the `error` ranking in [cases.json](data/cases.json). The proposed position is `3` and the score is `0.99`. A high score cannot create a fourth document. Refuse the ranking before trying to read a course or issue a citation.

## 5. Trace the program

Save your observations. Press **Ctrl+C** in the server terminal. If the browser is unavailable, these two offline commands reproduce the changed input and the intentional failure. The first command in step 2 already ran Original.

```text
python run.py 06 --case change
python run.py 06 --case error
```

1. In [starter.py](starter.py), find `retrieve`. Offline, it reads small teaching vectors from [vectors.json](data/vectors.json). Live, it asks SIU to turn the question and course descriptions into vectors. These paths share the same `cosine` comparison.
2. Trace `search.invoke(documents)` in `run`. `RunnableLambda` wraps a Python function as a LangChain step. `retrieve` returns the three highest-scoring pairs. Each pair holds a document followed by its similarity score.
3. Compare a shortlist pair with a `ranking` pair in [cases.json](data/cases.json). A ranking pair holds a shortlist position followed by a new relevance score. Those scores answer different questions. Use the returned order to select documents.

## 6. Edit your starter

1. In your editor open [06-search/starter.py](starter.py). Leave `solved.py` intact so you can compare against it.
2. Before editing, run all three commands below from `API/labs/series-03-langchain`.

```text
python run.py 06 --starter
python run.py 06 --starter --case change
python run.py 06 --starter --case error
```

The unfinished function ignores the returned positions. For the SQL question it keeps CS320 first, quotes a line about a chart and displays **Review**. Copy that quotation before editing.

### Find `reorder`

1. Inside `reorder`, keep the existing validation. A valid ranking must include every shortlist position exactly once, with a usable score.
2. Find the last `return` in `reorder`. Build a new list by visiting the entries in `positions` in their current order. For each `index`, use `shortlist[index]` to obtain a pair.
3. Take item `[0]` from that pair to keep the document. Return the list of documents. Preserve the metadata so `run` can read the selected code, source and quotation.

Save the file as `starter.py` in `06-search`. Run the same three starter commands again and record what changed.

## 7. Verify your change

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| SQL join | `[CS210] data/catalog.md` | The quotation describes joining tables. |
| Enrollment chart | `[CS320] data/catalog.md` | The quotation describes plotting a chart. |
| Positions 3, 1, 0 | No citation | The program reports an invalid ranking. |

The starter cites CS320 for SQL and reports Review. After your edit, expect CS210 for SQL, CS320 for charts and no citation for invalid positions.

To see your own results in the browser, run `python run.py 06 --starter --web`. Open the **new** address. Check for `starter.py` in the footer. Run all three cases again and stop the server with **Ctrl+C**. Restart it after saving any further edits.

Check the supplied reference and its local form separately.

```text
python verify.py --lab 06 --ui
```

Look for `06 PASS` and the summary of unit tests and web cases. This checks the reference behavior and starts the starter once. Your three manual comparisons above test the change you made.

### If something looks wrong

- **Wrong result.** If the citation is wrong, number the three shortlisted rows from zero. Look up each returned position there before reading the document metadata.
- **Python cannot open run.py.** Use `dir` in PowerShell or `ls` in a Unix shell. If you see `starter.py`, move up one folder with `cd ..`. Check for `run.py` and `planner`.
- **A package is missing.** Activate the environment for this copy and repeat the installation in step 1. Use the same Python executable for installation and the lab.
- **The old page no longer opens.** Start the web command again and use the latest address. Each launch may choose a different port.

## 8. Test a repeated position and a missing one

For a small offline test, create a plain text file named `try06.py` in the **series folder**, beside `run.py`. Paste the following code. The first two lines let Python import the `starter.py` you edited in `06-search`. Predict the output before running it.

```python
import sys
sys.path.insert(0, "06-search")
from langchain_core.documents import Document
from starter import reorder

codes = ["CS320", "CS210", "CS201"]
shortlist = [(Document(page_content=code), 0.5) for code in codes]
for order in [[1, 0, 2], [1, 1, 2], [1, 0]]:
    ranking = [(i, 0.8) for i in order]
    try:
        docs = reorder(shortlist, ranking)
        print([doc.page_content for doc in docs])
    except ValueError as exc:
        print(exc)
```

Save the file, then run it in the same terminal.

```text
python try06.py
```

Expect `['CS210', 'CS320', 'CS201']` followed by two invalid-position errors. The tiny documents here contain only course codes so you can see the order directly. For each real question, consider the result if only the first course had reached the reranker.

## 9. Compare with the live gateway

**Live SIU exercise.** One SIU embedding request compares the question with six courses. A second request reranks three candidates. Live scores can differ. Check the citation against the requested skill.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside both `Qwen3-Embedding-4B` and `Qwen3-Reranker-4B`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 06 --live
```

Look for **SIU embeddings and reranker** in **Models**. The first request uses `OpenAIEmbeddings` with the SIU base URL. Python computes similarities locally. The next request sends the question and three shortlisted records to `/v1/rerank`. Number the actual live shortlist from zero. Verify **Quote** under the cited heading even if **Target** says **Match**.

If the launcher reports an access error, check your connection and individual access with SIU. If the service is busy, wait and check [model status](https://api.cs.siu.edu/soc/status) before trying again. Keep the offline observations even if live access is unavailable. Never submit a key, an authorization header or an actual student record.

## 10. Explain and submit

Could reranking recover CS210 if it never reached the shortlist? Explain which step you would inspect first and how the quotation helps.

**Challenge.** Use the experiment in step 8 as a starting point. Compare the correct citation with the starter’s first result. Reduce the shortlist on paper to just that first item. Record which answerable questions now lose the correct course.

### What to submit

- Your `reorder` function and the numbered shortlist for both questions.
- Two quotations traced to their source files.
- One invalid ranking and a short explanation of why no citation is safe.

Label each result as **offline** or **live**. Compare your reasoning with the [worked solution](solution.md) and use the [10-point rubric](README.md) to check your submission.

### Clean up

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try06.py`, keep it with your work or remove that one file when finished.

### Online references

[LangChain OpenAIEmbeddings](https://docs.langchain.com/oss/python/integrations/embeddings/openai) · [SIU embedding guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md) · [SIU reranking guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-reranker-4b.md)

### Continue

[Lab 05. Split a catalog and label the sources](../05-documents/README.md) · [Lab 07. Build a course-checking graph](../07-graph/README.md)
