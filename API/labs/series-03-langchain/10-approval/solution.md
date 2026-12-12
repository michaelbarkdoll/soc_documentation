# Lab 10 solution. Pause a plan for human review

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**Treat an edit as a new proposal.** The first approval prompt names CS201. Replacing that course with CS210 changes what the reviewer must evaluate.

## 1. Repair the edge after review

Replace `follow_up` in [starter.py](starter.py).

```python
def follow_up(state: Plan) -> str:
    return "lookup" if state["decision"] == "edited" else END
```

Look at [planner/review.py](../planner/review.py). The `lookup` function performs the deterministic prerequisite check. Only an eligible proposal reaches `review`. The node calls `interrupt` with a small description of the proposed course.

A reply enters the graph as `Command(resume=answer)` with the same thread configuration. LangGraph restarts the review node and returns that reply from the interrupted call. Code before the pause may run again. Here it simply reads the current course. Keeping external changes out of that part of the node prevents duplicate work. The [interrupt guide](https://docs.langchain.com/oss/python/langgraph/interrupts) explains this restart behavior.

## 2. Work through the three outcomes

| Case | First decision | Check after the edit | Final plan |
| --- | --- | --- | --- |
| Original | Edit CS201 to CS210 | CS101 satisfies CS210 | CS210 after a separate approval |
| Change | Reject CS201 | No edit | None |
| Error | Edit CS201 to CS301 | CS301 requires CS201 | None |

In Error, the learner has completed only CS101. A pending proposal for CS201 does not add it to completed courses. The replacement fails the catalog check. Asking for approval anyway would allow the review to bypass that rule.

The starter ends after the first edit. Its History omits the second check, so Decision remains edited. After the repair, two eligible courses should appear in the Original history and Responses should be 2.

## 3. Type your own decision

The three browser examples replay choices from [cases.json](data/cases.json). For the independent exercise, run the offline [review script](review.py) from the series folder. It uses the solved graph and waits for your keyboard input.

```text
python 10-approval/review.py
```

1. At the CS201 prompt, type `edit CS210` and press Enter.
2. At the CS210 prompt, type `reject` and press Enter.
3. Expect `CS201 eligible → edit CS210 → CS210 eligible → rejected`. Approved plan remains none.
4. Run the same command again. Type `edit CS301`. Expect one response and a blocked plan. There is no second prompt.

For another boundary test, enter `approve CS301`. The response schema rejects extra course data with an approval. Use `edit` to change a course. Two consecutive edits also leave the proposal unapproved because this practice session accepts at most two responses.

## 4. Review the summary

An accurate live sentence distinguishes the first proposal from the final choice. A claim that the student enrolled would be incorrect. The graph only changes the fictional plan, and the model drafts its summary after that change.

## Check your own work

Save `10-approval/starter.py`. In the activated environment, run these commands from `API/labs/series-03-langchain`. The first three exercise your changes. The final command tests the supplied reference and browser cases.

```text
python run.py 10 --starter
python run.py 10 --starter --case change
python run.py 10 --starter --case error
python verify.py --lab 10 --ui
```
