# Lab 08. Ask for a missing course code

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**Should a reply on the last allowed try still count?**

A learner asks about prerequisites without naming a course. Route incomplete requests to a question, accept the last valid answer and stop after two unanswered attempts. The sample replies come from a file so everyone can trace the same conversation.

**Allow 60 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Lab 07 or familiarity with nodes and shared state. Know how Python if statements choose a branch.

## Your assignment

Choose when to ask a clarifying question, when to check a course and when to stop. The main deliverable is a routing function and a table of decisions at the two-attempt boundary. Use only the fictional Cedar College records.

- Route based on a missing field.
- Bound repeated questions to two attempts.
- Distinguish an unresolved question from a failed prerequisite.

## Run the example

1. [Download the Series 3 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract it. Open `START-HERE.html` for the offline guides. If you already have a repository checkout, start from the folder containing `API`.
2. Follow the [illustrated setup](walkthrough.md) to create and activate a Python 3.12 environment in `API/labs/series-03-langchain`. Run `python -m pip install -r requirements.txt` and `python -m pip check` in that folder.
3. Predict the outcome before you start. The first reply is blank. The second gives CS201. Decide whether the graph should check the course or stop when Attempts reaches 2.
4. Start the solved example below. In the browser, open the printed address and choose **Run case**. Try **Original**, **Change** and **Error**. Stop the browser server with Ctrl+C in the terminal.

```text
python run.py 08 --web
```

**For a terminal-only run**, use the commands below. Each one finishes immediately after reporting its result. The Error case deliberately exercises a failure.

```text
python run.py 08
python run.py 08 --case change
python run.py 08 --case error
```

## What the reference shows

| Case | Attempts | Last node and result |
| --- | --- | --- |
| Original | 2 | check, eligible |
| Change | 0 | check, blocked |
| Error | 2 | stop, unresolved |

Why can testing the limit before testing for a code discard a useful final reply?

## Make your change

Open [08-routing/starter.py](starter.py) and find `route`. Send a nonempty code to `check` first. With an empty code, ask only while `attempts` is below 2. Otherwise stop.

Before the edit, Original stops after one attempt. Afterward it accepts CS201 on attempt 2. Error must still stop at 2, and Change must use zero attempts.

```text
python run.py 08 --starter
python run.py 08 --starter --case change
python run.py 08 --starter --case error
```

The [test module](tests.py) exercises the [solved reference](solved.py). Run `python verify.py --lab 08 --ui` to check its unit tests, command-line interface and browser cases. Compare the three starter results above with the expected evidence. The reference tests alone cannot grade your edit.

**Troubleshooting.** If Original stops on CS201, move the code check above the limit check. If a blank reply loops, inspect the increment in clarify and the less-than comparison in route.

## How the files fit together

- [Saved examples](data/cases.json) contain the inputs you can change in a working copy. The entries `normal`, `change` and `error` correspond to the three browser choices.
- The [sample conversations](data/cases.json) provide the learner’s replies. [Graph helpers](../planner/graphs.py) supply the question and the local prerequisite check.
- [The launcher](../run.py) selects the starter or solved reference. [The lesson outline](lesson.json) describes the goals, expected results and assessment.
- For terminology, see [LangGraph graph API and conditional edges](https://docs.langchain.com/oss/python/langgraph/graph-api).

## Optional comparison with the SIU model

Connect to campus or the SIU VPN. Review the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) and [Qwen4 settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md). Run `python run.py --models`, check for `Qwen4-35B-A3B-128K`, then run `python run.py 08 --live` once. The launcher reads `SIU_AI_KEY` if supplied or asks at a hidden terminal prompt. Keep the key out of files, screenshots and submissions.

Ask Qwen4 to write a single clarification question. Check that it requests a course code without suggesting an answer. One generated question serves both attempts.

## Challenge

In a copy of the Original case, make the first reply CS210. Predict the route, run it and count how often inspect executes. Restore the original replies.

With your server stopped, keep a backup of `08-routing/data/cases.json`. Edit the working copy in a text editor. Use `python run.py 08 --starter` to test the change, then restore the original file.

## What to submit

- The edited route function.
- A trace of all three cases with question count and final node.
- A short argument for the order of the two conditions.

Label evidence as offline or live. Keep your submission to the files you edited and your own observations. Exclude the environment folder, keys and personal information.

### Rubric · 10 points

| Points | Evidence for full credit |
| --- | --- |
| 3 | Accepts a valid final reply. |
| 3 | Stops after two blank replies. |
| 2 | Skips questions for a complete request. |
| 2 | Explains the difference between blocked and unresolved. |

## Finish

Save your work. Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close your terminal. Keep the extracted folder for the other labs.

[Worked solution](solution.md) · [Series test record](../TESTING.md) · [PDF accessibility checks](../PDF-CHECKS.md)
