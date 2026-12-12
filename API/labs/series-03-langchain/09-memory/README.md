# Lab 09. Restore two sessions from SQLite

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**How can the same course request produce two correct answers after a restart?**

A has completed CS101. B has completed no courses. A short-lived Python process saves both fictional records in one SQLite file and exits. A fresh graph opens the file and receives only a course code. The thread ID selects whose history it should use.

**Allow 70 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Lab 07 and Python dictionaries. Familiarity with a database file helps, but no SQL is required.

## Your assignment

Restore the right learner’s history from a saved database before checking a course. The main deliverable is a configuration function and a comparison of two saved records with one missing record. Use only the fictional Cedar College records.

- Store two independent thread histories in SQLite.
- Recover state after the writer process exits.
- Distinguish an empty completion list from an absent record.

## Run the example

1. [Download the Series 3 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract it. Open `START-HERE.html` for the offline guides. If you already have a repository checkout, start from the folder containing `API`.
2. Follow the [illustrated setup](walkthrough.md) to create and activate a Python 3.12 environment in `API/labs/series-03-langchain`. Run `python -m pip install -r requirements.txt` and `python -m pip check` in that folder.
3. Predict the outcome before you start. A and B each ask for CS201. Write which thread should be eligible and name the one fact the program must recover to decide.
4. Start the solved example below. In the browser, open the printed address and choose **Run case**. Try **Original**, **Change** and **Error**. Stop the browser server with Ctrl+C in the terminal.

```text
python run.py 09 --web
```

**For a terminal-only run**, use the commands below. Each one finishes immediately after reporting its result. The Error case deliberately exercises a failure.

```text
python run.py 09
python run.py 09 --case change
python run.py 09 --case error
```

## What the reference shows

| Thread | Restored | Evidence |
| --- | --- | --- |
| A | CS101 | CS201 eligible, B keeps one event |
| B | none | CS201 blocked, A keeps one event |
| C | none | No checkpoint, no new decision |

What observable difference distinguishes a saved record with no completed courses from a thread that has never existed?

## Make your change

Open [09-memory/starter.py](starter.py) and find `config_for`. Replace the constant thread ID with the requested name. Keep `thread_id` inside `configurable`.

The starter initially looks for new and reports no checkpoint. After your edit, A restores CS101, B restores an empty list, and C still reports a missing checkpoint.

```text
python run.py 09 --starter
python run.py 09 --starter --case change
python run.py 09 --starter --case error
```

The [test module](tests.py) exercises the [solved reference](solved.py). Run `python verify.py --lab 09 --ui` to check its unit tests, command-line interface and browser cases. Compare the three starter results above with the expected evidence. The reference tests alone cannot grade your edit.

**Troubleshooting.** A missing checkpoint for A usually means the ID differs between writing and reading. Compare config_for with planner/graphs.py. Each run uses a new temporary file and removes it when the run ends.

## How the files fit together

- [Saved examples](data/cases.json) contain the inputs you can change in a working copy. The entries `normal`, `change` and `error` correspond to the three browser choices.
- [The writer](../planner/restart.py) starts a separate Python process. [The memory graph](../planner/graphs.py) stores a completed list and appends a decision to the history.
- [The launcher](../run.py) selects the starter or solved reference. [The lesson outline](lesson.json) describes the goals, expected results and assessment.
- For terminology, see [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) and [SQLite saver](https://reference.langchain.com/python/langgraph.checkpoint.sqlite/SqliteSaver/from_conn_string).

## Optional comparison with the SIU model

Connect to campus or the SIU VPN. Review the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) and [Qwen4 settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md). Run `python run.py --models`, check for `Qwen4-35B-A3B-128K`, then run `python run.py 09 --live` once. The launcher reads `SIU_AI_KEY` if supplied or asks at a hidden terminal prompt. Keep the key out of files, screenshots and submissions.

Qwen4 summarizes the next step using only the selected thread’s completed courses and decision. Check that the draft addresses A and draws no conclusions about B.

## Challenge

In a temporary copy of the Change case, give B a completed list of ["CS101"]. Predict B’s decision and A’s event count before you rerun. Restore the file afterward.

With your server stopped, keep a backup of `09-memory/data/cases.json`. Edit the working copy in a text editor. Use `python run.py 09 --starter --case change` to test the change, then restore the original file.

## What to submit

- Your config_for function and an example configuration for thread B.
- A table of A, B and C with restored data, new result and untouched thread count where available.
- An explanation of how the writer exits and the reader recovers state.

Label evidence as offline or live. Keep your submission to the files you edited and your own observations. Exclude the environment folder, keys and personal information.

### Rubric · 10 points

| Points | Evidence for full credit |
| --- | --- |
| 3 | Uses the requested ID under configurable. |
| 3 | Demonstrates a process restart. |
| 2 | Keeps histories independent. |
| 2 | Distinguishes B’s empty record from C’s missing record. |

## Finish

Save your work. Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close your terminal. Keep the extracted folder for the other labs.

[Worked solution](solution.md) · [Series test record](../TESTING.md) · [PDF accessibility checks](../PDF-CHECKS.md)
