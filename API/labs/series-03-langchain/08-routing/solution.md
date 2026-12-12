# Lab 08 solution. Ask for a missing course code

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**Accept a supplied course code before checking whether another question is allowed.** A budget limits future questions. It does not invalidate the last reply.

## 1. Fix the routing function

Replace `route` in [starter.py](starter.py).

```python
def route(state: Request) -> str:
    if state["course"]:
        return "check"
    return "ask" if state["attempts"] < 2 else "stop"
```

The `inspect` node trims spaces and capitalizes the code. After that step a string of spaces becomes an empty string, which Python treats as false in an `if` statement. The route function chooses one of three destinations. The [conditional edge](https://docs.langchain.com/oss/python/langgraph/graph-api) follows that selection.

## 2. Follow the last valid reply

Read the [two scripted replies](data/cases.json). Original uses `["", "CS201"]`.

| Visit to inspect | Code after cleaning | Attempts used | Next node |
| --- | --- | ---: | --- |
| Start | Empty | 0 | ask |
| After first reply | Empty | 1 | ask |
| After second reply | CS201 | 2 | check |

The second reply names a valid course. The learner has CS101, so the check ends at eligible. An implementation that first returns stop whenever attempts reaches two would discard this reply.

The first question comes from the fixed offline example or a single live Qwen4 call. The next pass reuses `state["question"]`. Two attempts therefore do not imply two live calls. The graph’s recursion limit is a separate safeguard against runaway execution. The branch condition defines the user-facing policy.

## 3. Compare the stopping rules

- **Change** begins with CS301. It needs zero questions. The checker sees CS101 but requires CS201, so the request is blocked.
- **Error** receives two blank replies. The last destination is stop. Calling the checker with a guessed course would claim knowledge the assistant does not have.
- **Challenge** changes the first reply to CS210. Expect `inspect → ask → inspect → check`, one attempt and two visits to inspect. CS101 also satisfies CS210. The second reply is never consumed. Undo the fixture edit afterward.

## 4. Defend the model boundary

A useful question is “Which course code should I check?” A question such as “You want CS301, right?” leads the student toward an unsupported code. In a live run evaluate the question separately from the routing logic. The sample replies are fixed; the text of the model’s question cannot change the budget or supply a course on the learner’s behalf.

## Check your own work

Save `08-routing/starter.py`. In the activated environment, run these commands from `API/labs/series-03-langchain`. The first three exercise your changes. The final command tests the supplied reference and browser cases.

```text
python run.py 08 --starter
python run.py 08 --starter --case change
python run.py 08 --starter --case error
python verify.py --lab 08 --ui
```
