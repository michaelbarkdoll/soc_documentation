# Lab 12 solution. Resume and approve a course plan

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**Only A has a pending review.** Both learners have stored histories, but B’s unknown course never reached a review. A saved record by itself is insufficient evidence that a reply is expected.

## 1. Guard the resume command

Replace `can_resume` in [starter.py](starter.py).

```python
def can_resume(snapshot) -> bool:
    return snapshot.next == ("review",) and bool(snapshot.interrupts)
```

The first condition requires the next node to be review. The comma in `("review",)` creates a tuple containing one string. Without it, parentheses just group a string. The second condition confirms there is an actual pending interruption. In this single-review graph the two conditions together describe the only state where a reply belongs.

## 2. Reconstruct the restart

Read [the two-session fixture](data/cases.json), [the writer](../planner/restart.py) and [the graph](../planner/review.py). The reference runs the following sequence.

| Moment | Thread A | Thread B |
| --- | --- | --- |
| Initial request | CS101 is complete. CS301 is blocked because CS201 is missing. | CS999 has no catalog entry. |
| Replacement proposal | CS201 requires CS101, so review pauses on CS201. | No pending review. |
| Writer exits | SQLite contains A’s history and interrupt. | SQLite contains the unknown result. |
| Reader resumes A | A separate approval selects CS201. | Saved values compare equal before and after review. |

A fresh Python process writes each rehearsal’s database, closes it and exits. The original launcher then opens a fresh graph using the saved SQLite file. The database is removed when that rehearsal ends. Inputs come from fictional records. The same thread label would be insufficient if the reader opened a different file.

See [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) and [interrupt handling](https://docs.langchain.com/oss/python/langgraph/interrupts).

## 3. Test the three outcomes

**Original.** A before review should read `CS301 blocked → CS201 eligible`. B before review should read `CS999 unknown`. Only CS201 receives local approval. A’s earlier denial stays visible. B after review reads unchanged because the application compares the complete saved values for B before and after the command.

**Change.** The same pending proposal receives a rejection. A remains eligible for CS201, but no plan is approved. B again stays unchanged.

**Error.** The fixture sends the response toward B. Its history exists but there is no pending review. The guard returns false. The test `test_no_command_for_wrong_thread` verifies the program never calls the function that submits the answer. A separate test verifies a completed review cannot be approved again.

## 4. Conduct a new review

From the activated series folder, run the offline [review script](review.py). This uses the solved graph with a real keyboard prompt.

```text
python 12-capstone/review.py
```

1. Wait for the writer to exit. The first prompt should identify CS201.
2. Type `edit CS210` and press Enter. CS210 requires the same completed course, CS101. Expect another prompt for CS210.
3. Type `approve` and press Enter. Confirm two responses, approval of CS210 and an unchanged B.
4. Run the command again and type `reject` at the first prompt. The run starts with a fresh copy of the same checkpoint exercise. It ends without approval.

## 5. Critique the model’s summary

One acceptable summary for Original is “The checker blocked CS301, but CS201 passed the prerequisite check and the reviewer approved that proposal.” The live prompt receives A’s history only. A draft naming CS999, claiming registration or adding completed courses would go beyond those facts. Compare the deterministic fields even when the sentence sounds confident. A thread label organizes these classroom records. A production service would additionally need permission checks for the current user.

## Check your own work

Save `12-capstone/starter.py`. In the activated environment, run these commands from `API/labs/series-03-langchain`. The first three exercise your changes. The final command tests the supplied reference and browser cases.

```text
python run.py 12 --starter
python run.py 12 --starter --case change
python run.py 12 --starter --case error
python verify.py --lab 12 --ui
```
