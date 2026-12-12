# Lab 12. Resume and approve a course plan

[Series guide](../README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

[Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides](instructor.pptx)

**After a restart, can the assistant approve the right proposal without changing another learner’s record?**

A has CS101, gets blocked on CS301 and proposes CS201 instead. B asks about an unknown course. The writer exits with A’s review pending. Reopen both histories, select the paused review and prove B’s state stays unchanged.

**Allow 100 minutes.** Use a text editor, Python 3.12 and a browser. The initial package installation needs internet access. You can finish the exercise without a gateway key.

**Prerequisites** · Labs 07–11. Be comfortable with conditional routes, SQLite checkpoints, interrupts and a short Python test.

## Your assignment

Restore a pending approval from SQLite while keeping two learners’ histories separate. The main deliverable is a working resume guard and a short demonstration with two histories and a reviewer decision. Use only the fictional Cedar College records.

- Reopen paused and completed threads after process exit.
- Require both the expected node and a pending interrupt.
- Demonstrate an approval, a rejection and a refused resume.

## Run the example

1. [Download the Series 3 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S03-Illustrated.zip) and extract it. Open `START-HERE.html` for the offline guides. If you already have a repository checkout, start from the folder containing `API`.
2. Follow the [illustrated setup](walkthrough.md) to create and activate a Python 3.12 environment in `API/labs/series-03-langchain`. Run `python -m pip install -r requirements.txt` and `python -m pip check` in that folder.
3. Predict the outcome before you start. A has a pending review. B has an unknown course. Write what should happen if a saved approval is accidentally addressed to B after restart.
4. Start the solved example below. In the browser, open the printed address and choose **Run case**. Try **Original**, **Change** and **Error**. Stop the browser server with Ctrl+C in the terminal.

```text
python run.py 12 --web
```

**For a terminal-only run**, use the commands below. Each one finishes immediately after reporting its result. The Error case deliberately exercises a failure.

```text
python run.py 12
python run.py 12 --case change
python run.py 12 --case error
```

## What the reference shows

| Case | Resume | Outcome |
| --- | --- | --- |
| Original | A | CS201 approved, B unchanged |
| Change | A | Rejected, B unchanged |
| Error | B | No permitted review or approved plan |

Why do you need a saved interrupt as well as a matching thread ID? Which evidence shows B did not inherit A’s approved plan?

## Make your change

Open [12-capstone/starter.py](starter.py) and find `can_resume`. Require `snapshot.next` to equal the one-item tuple `("review",)` and require at least one entry in `snapshot.interrupts`.

The unfinished starter refuses every review. After your edit Original must approve CS201, Change must reject it, and Error must refuse a command for B.

```text
python run.py 12 --starter
python run.py 12 --starter --case change
python run.py 12 --starter --case error
```

The [test module](tests.py) exercises the [solved reference](solved.py). Run `python verify.py --lab 12 --ui` to check its unit tests, command-line interface and browser cases. Compare the three starter results above with the expected evidence. The reference tests alone cannot grade your edit.

**Troubleshooting.** If the guard refuses A, check the comma in the one-item tuple and inspect snapshot.interrupts. The writer exits before the reader opens SQLite. Wait for the second process to finish.

## How the files fit together

- [Saved examples](data/cases.json) contain the inputs you can change in a working copy. The entries `normal`, `change` and `error` correspond to the three browser choices.
- [The writer](../planner/restart.py) creates the two histories. [The review graph](../planner/review.py) checks proposals and pauses eligible ones. [The review script](review.py) accepts keyboard choices.
- [The launcher](../run.py) selects the starter or solved reference. [The lesson outline](lesson.json) describes the goals, expected results and assessment.
- For terminology, see [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) and [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts).

## Optional comparison with the SIU model

Connect to campus or the SIU VPN. Review the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) and [Qwen4 settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md). Run `python run.py --models`, check for `Qwen4-35B-A3B-128K`, then run `python run.py 12 --live` once. The launcher reads `SIU_AI_KEY` if supplied or asks at a hidden terminal prompt. Keep the key out of files, screenshots and submissions.

Qwen4 contrasts the blocked request and the approved proposal using A’s history alone. Look for any reference to CS999 or a claim of enrollment. Neither is supported.

### Make a decision at the keyboard

The browser uses the saved answers in `data/cases.json`. The [keyboard interface](review.py) lets you type a different decision using the solved graph. Use it to collect your own review evidence. It stays offline and never enrolls anyone.

```text
python 12-capstone/review.py
```

1. Wait for the writer to exit. At the CS201 prompt type `edit CS210` and press Enter. At the new CS210 prompt type `approve`. Check that CS210 becomes the approved plan and B stays unchanged.
2. Run the script again. At the first prompt, type `reject`. The approved plan should now be empty. Compare B’s record with the previous run.
3. Record the exact answer you typed and the result. Label it as a typed review so a reader can distinguish it from the browser rehearsal.

## Challenge

Run [the keyboard interface](review.py) again and type `edit CS301`. Will your choice override the blocked prerequisite? Record the review result and compare B’s state with the previous run.

Use `python 12-capstone/review.py` from the series folder.

## What to submit

- Your can_resume function and a diagram of the two threads across restart.
- Evidence for the three scripted cases and one typed review.
- A short demonstration explaining the blocked prerequisite, unknown code and approved course.
- A critique of one draft or a proposed test that could catch a misleading claim.

Label evidence as offline or live. Keep your submission to the files you edited and your own observations. Exclude the environment folder, keys and personal information.

### Rubric · 10 points

| Points | Evidence for full credit |
| --- | --- |
| 3 | Shows two distinct checkpoint histories across process exit. |
| 3 | Distinguishes a blocked prerequisite from an unknown course. |
| 2 | Approves only a pending eligible proposal and handles rejection. |
| 2 | Verifies the untouched thread and explains a failure case. |

## Finish

Save your work. Stop a running server with Ctrl+C. If you activated the environment, run `deactivate`. Close your terminal. Keep the extracted folder for the other labs.

[Worked solution](solution.md) · [Series test record](../TESTING.md) · [PDF accessibility checks](../PDF-CHECKS.md)
