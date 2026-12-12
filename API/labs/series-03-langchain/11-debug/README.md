# Lab 11. Trace a failed catalog lookup

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**When should an assistant try again instead of asking for a different course code?**

The catalog tool simulates a timeout without waiting for a real service outage. Watch the graph react to one temporary failure, a missing course and two failures in a row. Use the trace to tell what the assistant actually learned.

**Allow 65 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Labs 04 and 08. Understand a read-only tool, a conditional edge and a Python exception.

## Your assignment

Retry one temporary catalog failure and use an ordered trace to explain the outcome. The main deliverable is a retry function and a new test that distinguishes unknown courses from failed lookups. Use only the fictional Cedar College records.

- Read graph updates as an ordered trace.
- Retry one simulated tool failure.
- Separate missing data from unavailable evidence.

## Run the example

1. [Download the Series 3 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract it. Open `START-HERE.html` for the offline guides. If you already have a repository checkout, start from the folder containing `API`.
2. Follow the [illustrated setup](walkthrough.md) to create and activate a Python 3.12 environment in `API/labs/series-03-langchain`. Run `python -m pip install -r requirements.txt` and `python -m pip check` in that folder.
3. Predict the outcome before you start. The first lookup times out. A second would find CS201. Predict how the final answer would differ if the program treated the first timeout as a missing prerequisite.
4. Start the solved example below. In the browser, open the printed address and choose **Run case**. Try **Original**, **Change** and **Error**. Stop the browser server with Ctrl+C in the terminal.

```text
python run.py 11 --web
```

**For a terminal-only run**, use the commands below. Each one finishes immediately after reporting its result. The Error case deliberately exercises a failure.

```text
python run.py 11
python run.py 11 --case change
python run.py 11 --case error
```

## What the reference shows

| Case | Trace | Conclusion |
| --- | --- | --- |
| Original | 1 timeout → 2 eligible | Eligible |
| Change | 1 unknown | Check the code |
| Error | 1 timeout → 2 timeout | Leave unverified |

Why is an unknown course different from an unavailable catalog? What evidence would you need before saying the learner lacks a prerequisite?

## Make your change

Open [11-debug/starter.py](starter.py) and find `route`. Return `lookup` only for a timeout with fewer than two attempts. Return `END` for every other condition.

Initially Original ends at 1 timeout. With your change it reaches 2 eligible. An unknown ID must stop after one attempt. Two timeouts must still stop the graph.

```text
python run.py 11 --starter
python run.py 11 --starter --case change
python run.py 11 --starter --case error
```

The [test module](tests.py) exercises the [solved reference](solved.py). Run `python verify.py --lab 11 --ui` to check its unit tests, command-line interface and browser cases. Compare the three starter results above with the expected evidence. The reference tests alone cannot grade your edit.

**Troubleshooting.** If you see extra attempts for CS999, check that the retry condition requires both timeout and remaining budget. The local test raises ToolException intentionally. You do not need to disconnect your network.

## How the files fit together

- [Saved examples](data/cases.json) contain the inputs you can change in a working copy. The entries `normal`, `change` and `error` correspond to the three browser choices.
- [The probe tool](solved.py) simulates a timeout. [Graph helpers](../planner/graphs.py) invoke the actual local catalog whenever a lookup succeeds.
- [The launcher](../run.py) selects the starter or solved reference. [The lesson outline](lesson.json) describes the goals, expected results and assessment.
- For terminology, see [LangGraph streaming](https://docs.langchain.com/oss/python/langgraph/streaming) and [testing](https://docs.langchain.com/oss/python/langgraph/test).

## Optional comparison with the SIU model

Connect to campus or the SIU VPN. Review the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) and [Qwen4 settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md). Run `python run.py --models`, check for `Qwen4-35B-A3B-128K`, then run `python run.py 11 --live` once. The launcher reads `SIU_AI_KEY` if supplied or asks at a hidden terminal prompt. Keep the key out of files, screenshots and submissions.

Qwen4 summarizes the two attempts and suggests a next step. Compare each claim with the local trace. The temporary lookup failure is simulated even in live mode.

## Challenge

In a copy of the Change case, set timeouts to 1 and leave CS999 in place. Predict both events and verify the final status. Restore the fixture afterward.

With your server stopped, keep a backup of `11-debug/data/cases.json`. Edit the working copy in a text editor. Use `python run.py 11 --starter --case change` to test the change, then restore the original file.

## What to submit

- Your route function and a trace for each of the three cases.
- One new test covering a timeout followed by an unknown course.
- A short explanation of the status a student should see when both attempts fail.

Label evidence as offline or live. Keep your submission to the files you edited and your own observations. Exclude the environment folder, keys and personal information.

### Rubric · 10 points

| Points | Evidence for full credit |
| --- | --- |
| 3 | Retries the first timeout only. |
| 3 | Stops immediately for an unknown code. |
| 2 | Keeps unverified eligibility separate from blocked eligibility. |
| 2 | Uses an additional trace to justify the policy. |

## Finish

Save your work. Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close your terminal. Keep the extracted folder for the other labs.

[Worked solution](solution.md) · [Series test record](../TESTING.md) · [PDF accessibility checks](../PDF-CHECKS.md)
