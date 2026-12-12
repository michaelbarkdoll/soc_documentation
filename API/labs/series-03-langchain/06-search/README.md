# Lab 06. Retrieve, rerank and cite courses

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx)

**Allow 100 minutes** plus time for the first installation. Lab 05 or familiarity with document metadata, Python lists and basic arithmetic.

**What if the first search result is related to the question but teaches the wrong skill?**

A learner wants to join database tables. Search six descriptions for likely courses, rerank the best three and quote the selected record. Compare the result with the fictional catalog.

You will turn a list of search results into a verifiable course recommendation. The search first picks three candidates. Your code will apply a second ranking, locate the selected course and keep its quotation tied to its source.

## What you will learn

- Compare a question vector with six catalog records.
- Map a reranker’s positions back to the correct documents.
- Verify a citation and refuse an invalid ranking.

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

**Predict first.** The query mentions SQL joins. Which course should win, CS210 Databases or CS320 Data Visualization? If the reranker returns position 1, which item does that mean?

```text
python run.py 06
python run.py 06 --web
```

The first command prints the saved example's result. The second starts a local web page. Open the full address printed in your terminal. Choose **Original**, then **Run case**. Repeat with **Change** and **Error**. Compare your results with the [three illustrated examples](walkthrough.md). Press **Ctrl+C** in the terminal to stop the server.

| Offline input | Look for | Evidence to record |
| --- | --- | --- |
| SQL join | `[CS210] data/catalog.md` | The quotation describes joining tables. |
| Enrollment chart | `[CS320] data/catalog.md` | The quotation describes plotting a chart. |
| Positions 3, 1, 0 | No citation | The program reports an invalid ranking. |

## 3. Implement and verify your change

Open [06-search/starter.py](starter.py) in an editor. Run the three commands below before and after your edit. In `reorder`, use each returned position to look up a shortlist pair, then take its document at index 0. Return the documents in the reranker’s order.

```text
python run.py 06 --starter
python run.py 06 --starter --case change
python run.py 06 --starter --case error
```

**Checkpoint.** The starter cites CS320 for SQL and reports Review. After your edit, expect CS210 for SQL, CS320 for charts and no citation for invalid positions.

**If you get stuck.** If the citation is wrong, number the three shortlisted rows from zero. Look up each returned position there before reading the document metadata. The [walkthrough experiment](walkthrough.md) gives you additional inputs to test your own function.

Check the supplied reference, launcher and offline forms with `python verify.py --lab 06 --ui`. The test runner also starts the starter once. A passing summary alone cannot tell you whether your edit is correct. Compare your three starter results with the table above.

## 4. Compare a live result

**Live SIU exercise.** One SIU embedding request compares the question with six courses. A second request reranks three candidates. Live scores can differ. Check the citation against the requested skill.

Use only the fictional data. Connect on campus or through the SIU VPN and follow the [AI Gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php) for individual access. Enter your private key only at the hidden terminal prompt if asked. The launcher also accepts an existing `SIU_AI_KEY`. Keep the key out of files, command lines and screenshots.

```text
python run.py --models
```

This checks the model list at `https://api.cs.siu.edu/v1/models`. Look for `listed` beside both `Qwen3-Embedding-4B` and `Qwen3-Reranker-4B`. If the required model is missing, stop here and label your results **offline**. Otherwise run Original once. A new process may prompt for the key again.

```text
python run.py 06 --live
```

## 5. Explain what you found

Could reranking recover CS210 if it never reached the shortlist? Explain which step you would inspect first and how the quotation helps.

**Challenge.** Compare the correct citation with the starter’s first result. Reduce the shortlist on paper to just that first item. Record which answerable questions now lose the correct course.

### What to submit

- Your `reorder` function and the numbered shortlist for both questions.
- Two quotations traced to their source files.
- One invalid ranking and a short explanation of why no citation is safe.

Label each observation as offline or live. Use examples from Cedar College, a fictional catalog. The assistant never enrolls anyone.

### Rubric for 10 points

| Points | Evidence |
| ---: | --- |
| 3 | Explains how a shortlist is formed. |
| 3 | Maps positions without confusing them with catalog order. |
| 2 | Verifies both quotations against the source. |
| 2 | Rejects incomplete, repeated or out-of-range positions. |

## Find the files

| File or component | What to look for |
| --- | --- |
| [Starter](starter.py) | Make your change in `reorder`. |
| [Practice cases](data/cases.json) | Compare `normal`, `change` and `error`. |
| [Fictional bulletin](data/catalog.md) | Compare quotations with the selected course. |
| [Offline vectors](data/vectors.json) | Find one list of three numbers for each course. |
| [Catalog loader](../planner/chains.py) | See how text and source labels stay together. |
| [Gateway client](../planner/gateway.py) | Trace the live model configuration. |
| [Launcher](../run.py) | Select the lab, input and offline or live mode. |
| [Tests](tests.py) | Read the supplied examples and expected behavior. |
| [Reference program](solved.py) | Compare with your edit after trying the exercise. |
| [Lesson data](lesson.json) | Review the prompts, objectives and assessment criteria. |

## Finish your session

Save your notes and your edited `starter.py`. Press **Ctrl+C** in the terminal if the server is still running and close its browser tab. Run `deactivate` if you activated the environment. Close the terminal. Keep the extracted series folder for later labs. If you created `try06.py`, keep it with your work or remove that one file when finished.

## Online references

[LangChain OpenAIEmbeddings](https://docs.langchain.com/oss/python/integrations/embeddings/openai) · [SIU embedding guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md) · [SIU reranking guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-reranker-4b.md)

## Continue

[Lab 05. Split a catalog and label the sources](../05-documents/README.md) · [Lab 07. Build a course-checking graph](../07-graph/README.md)
