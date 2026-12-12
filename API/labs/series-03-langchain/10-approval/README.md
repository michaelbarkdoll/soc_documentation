# Lab 10. Pause a plan for human review

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**If a learner edits an eligible proposal, is the replacement automatically eligible?**

A student wants to change a plan from CS201 to CS210. The graph pauses for an answer, checks the replacement, then asks for a fresh decision. Rehearse with saved choices first, then type your own. Approval changes a fictional plan only.

**Allow 75 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Labs 07 and 09. Know how a thread ID locates saved state and how a conditional edge chooses a route.

## Your assignment

Send an edited course back to the catalog and require a fresh decision before accepting it. The main deliverable is a conditional edge, three recorded histories and a review you complete at the keyboard. Use only the fictional Cedar College records.

- Pause an eligible plan using interrupt.
- Resume with an approval, edit or rejection.
- Recheck an edit before asking for a new decision.

## Run the example

1. [Download the Series 3 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract it. Open `START-HERE.html` for the offline guides. If you already have a repository checkout, start from the folder containing `API`.
2. Follow the [illustrated setup](walkthrough.md) to create and activate a Python 3.12 environment in `API/labs/series-03-langchain`. Run `python -m pip install -r requirements.txt` and `python -m pip check` in that folder.
3. Predict the outcome before you start. The learner completed CS101 and requests CS201. Predict how many decisions the reviewer must make to switch to CS210 and approve it.
4. Start the solved example below. In the browser, open the printed address and choose **Run case**. Try **Original**, **Change** and **Error**. Stop the browser server with Ctrl+C in the terminal.

```text
python run.py 10 --web
```

**For a terminal-only run**, use the commands below. Each one finishes immediately after reporting its result. The Error case deliberately exercises a failure.

```text
python run.py 10
python run.py 10 --case change
python run.py 10 --case error
```

## What the reference shows

| Case | Responses | Outcome |
| --- | --- | --- |
| Original | 2 | CS210 approved |
| Change | 1 | Rejected, no approved plan |
| Error | 1 | CS301 blocked, no approved plan |

What could go wrong if approval for the original plan automatically transferred to an edited course?

## Make your change

Open [10-approval/starter.py](starter.py) and find `follow_up`. Return `lookup` for the edited decision so a replacement gets checked. Return `END` for every other decision.

The starter stops after editing. Your version must show CS210 eligible before approved. Confirm a rejection ends the graph and an edit to CS301 is blocked.

```text
python run.py 10 --starter
python run.py 10 --starter --case change
python run.py 10 --starter --case error
```

The [test module](tests.py) exercises the [solved reference](solved.py). Run `python verify.py --lab 10 --ui` to check its unit tests, command-line interface and browser cases. Compare the three starter results above with the expected evidence. The reference tests alone cannot grade your edit.

**Troubleshooting.** If a choice has no effect, check that the same thread ID accompanies the pause and the resume command. For typed choices use review.py. The three browser cases always replay saved answers.

## How the files fit together

- [Saved examples](data/cases.json) contain the inputs you can change in a working copy. The entries `normal`, `change` and `error` correspond to the three browser choices.
- [The review graph](../planner/review.py) defines the choice schema and the interrupt. [The review script](review.py) accepts your own decisions in the terminal.
- [The launcher](../run.py) selects the starter or solved reference. [The lesson outline](lesson.json) describes the goals, expected results and assessment.
- For terminology, see [LangGraph interrupts and review patterns](https://docs.langchain.com/oss/python/langgraph/interrupts).

## Optional comparison with the SIU model

Connect to campus or the SIU VPN. Review the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) and [Qwen4 settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md). Run `python run.py --models`, check for `Qwen4-35B-A3B-128K`, then run `python run.py 10 --live` once. The launcher reads `SIU_AI_KEY` if supplied or asks at a hidden terminal prompt. Keep the key out of files, screenshots and submissions.

Qwen4 turns the decision history into one sentence. Check the direction of the edit and the approved course. The graph has already recorded the decision before drafting.

### Make a decision at the keyboard

The browser uses the saved answers in `data/cases.json`. The [keyboard interface](review.py) lets you type a different decision using the solved graph. Use it to collect your own review evidence. It stays offline and never enrolls anyone.

```text
python 10-approval/review.py
```

1. At the CS201 prompt type `edit CS210` and press Enter. At the new CS210 prompt type `reject`. Confirm that the history contains a new CS210 eligibility check before the rejection.
2. Run the script again. Type `edit CS301`. The program should report a missing CS201 and end before a second prompt.
3. Record the exact answer you typed and the result. Label it as a typed review so a reader can distinguish it from the browser rehearsal.

## Challenge

Try two successive edits in [the keyboard interface](review.py). First type `edit CS210` and then `edit CS201`. Predict whether the second edit can count as approval. Confirm the result and explain your reasoning.

Use `python 10-approval/review.py` from the series folder.

## What to submit

- Your follow_up function and all three scripted histories.
- A transcript of a choice you typed in review.py using only fictional course codes.
- An explanation of the second check and the stopping rule for rejection.

Label evidence as offline or live. Keep your submission to the files you edited and your own observations. Exclude the environment folder, keys and personal information.

### Rubric · 10 points

| Points | Evidence for full credit |
| --- | --- |
| 3 | Routes edits through a fresh check. |
| 3 | Requires a separate approval for an eligible replacement. |
| 2 | Leaves blocked or rejected plans empty. |
| 2 | Distinguishes the scripted rehearsal from a typed choice. |

## Finish

Save your work. Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close your terminal. Keep the extracted folder for the other labs.

[Worked solution](solution.md) · [Series test record](../TESTING.md) · [PDF accessibility checks](../PDF-CHECKS.md)
