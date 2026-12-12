# Lab 07. Build a course-checking graph

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**If the assistant skips a step, could a fluent answer hide the mistake?**

A fictional learner has completed CS101 and wants to take CS201. Build a LangGraph workflow that cleans the course code, checks prerequisites and explains the result. A record of visited steps makes a missing check visible.

**Allow 65 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Lab 04 or experience calling a LangChain tool. Know how Python functions return dictionaries.

## Your assignment

Join three functions so the assistant checks the catalog before drafting a reply. The main deliverable is a sketch of the graph and the function that connects its nodes. Use only the fictional Cedar College records.

- Describe the values exchanged by three graph nodes.
- Wire a typed workflow from START to END.
- Check the draft against a deterministic catalog decision.

## Run the example

1. [Download the Series 3 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract it. Open `START-HERE.html` for the offline guides. If you already have a repository checkout, start from the folder containing `API`.
2. Follow the [illustrated setup](walkthrough.md) to create and activate a Python 3.12 environment in `API/labs/series-03-langchain`. Run `python -m pip install -r requirements.txt` and `python -m pip check` in that folder.
3. Predict the outcome before you start. The request contains “ cs201 ” with spaces and lowercase letters. If a lookup uses that exact text, which catalog entry will it find? Write down when you would clean the code.
4. Start the solved example below. In the browser, open the printed address and choose **Run case**. Try **Original**, **Change** and **Error**. Stop the browser server with Ctrl+C in the terminal.

```text
python run.py 07 --web
```

**For a terminal-only run**, use the commands below. Each one finishes immediately after reporting its result. The Error case deliberately exercises a failure.

```text
python run.py 07
python run.py 07 --case change
python run.py 07 --case error
```

## What the reference shows

| Request | Node order | Catalog result |
| --- | --- | --- |
| CS201 | read → check → explain | eligible, none missing |
| CS301 | Same three nodes | blocked, CS201 missing |
| CS999 | Same three nodes | unknown, unverified |

What does the check node contribute that the explanation node cannot infer from a course title?

## Make your change

Open [07-graph/starter.py](starter.py) and find `connect`. Remove the direct edge from `read` to `explain`. Register `check` as a node and place it between those two steps.

The starter first says unchecked. After your edit, run it again. Node order must include check exactly once. Verify that Change still blocks CS301 and identifies CS201.

```text
python run.py 07 --starter
python run.py 07 --starter --case change
python run.py 07 --starter --case error
```

The [test module](tests.py) exercises the [solved reference](solved.py). Run `python verify.py --lab 07 --ui` to check its unit tests, command-line interface and browser cases. Compare the three starter results above with the expected evidence. The reference tests alone cannot grade your edit.

**Troubleshooting.** If the path goes straight from read to explain, remove the shortcut. Adding a second outgoing edge while keeping the shortcut can run two paths in the same step.

## How the files fit together

- [Saved examples](data/cases.json) contain the inputs you can change in a working copy. The entries `normal`, `change` and `error` correspond to the three browser choices.
- The [catalog tool](../planner/catalog.py) checks the prerequisite. [Graph helpers](../planner/graphs.py) turn the tool result into a decision and use a LangChain prompt to draft one sentence.
- [The launcher](../run.py) selects the starter or solved reference. [The lesson outline](lesson.json) describes the goals, expected results and assessment.
- For terminology, see [LangGraph graph API](https://docs.langchain.com/oss/python/langgraph/graph-api).

## Optional comparison with the SIU model

Connect to campus or the SIU VPN. Review the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) and [Qwen4 settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md). Run `python run.py --models`, check for `Qwen4-35B-A3B-128K`, then run `python run.py 07 --live` once. The launcher reads `SIU_AI_KEY` if supplied or asks at a hidden terminal prompt. Keep the key out of files, screenshots and submissions.

Qwen4 drafts one sentence from the checked fields. Underline the evidence for each claim. If the draft disagrees, keep the tool’s decision and mark the draft for review.

## Challenge

With CS301 as the request, try a completed list of ["CS201"] in a copy of the Change case. Predict which two fields should switch and whether the recorded path should change. Restore the fixture afterward.

With your server stopped, keep a backup of `07-graph/data/cases.json`. Edit the working copy in a text editor. Use `python run.py 07 --starter --case change` to test the change, then restore the original file.

## What to submit

- The edited connect function and a sketch of its edges.
- Three rows comparing course, path, decision and missing prerequisite.
- One claim checked against the catalog and a short explanation of the unchecked starter.

Label evidence as offline or live. Keep your submission to the files you edited and your own observations. Exclude the environment folder, keys and personal information.

### Rubric · 10 points

| Points | Evidence for full credit |
| --- | --- |
| 3 | Connects all three nodes in order. |
| 3 | Distinguishes eligible, blocked and unknown outcomes. |
| 2 | Uses the catalog to verify a claim. |
| 2 | Explains how the trace exposes the skipped check. |

## Finish

Save your work. Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close your terminal. Keep the extracted folder for the other labs.

[Worked solution](solution.md) · [Series test record](../TESTING.md) · [PDF accessibility checks](../PDF-CHECKS.md)
