# Lab 11 solution. Trace a failed catalog lookup

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**Retry a temporary timeout once. Stop immediately when the catalog returns a valid answer, including an unknown code.** The distinction is whether the checker received usable evidence.

## 1. Add the retry condition

Replace `route` in [starter.py](starter.py).

```python
def route(state: Trace) -> str:
    if state["status"] == "timeout" and state["attempts"] < 2:
        return "lookup"
    return END
```

The node increments attempts before it publishes an update. The first timeout therefore arrives with attempts equal to 1. A second timeout arrives with attempts equal to 2 and ends the graph. Using `<= 2` would allow an unintended third lookup.

## 2. Read the evidence in order

The [probe tool](solved.py) raises a controlled `ToolException` when the fixture calls for a timeout. No real service needs to fail. The graph records a short status and the attempt count. It never copies credentials or raw exception text into the trace.

| Case | Trace | Conclusion |
| --- | --- | --- |
| Original | 1 timeout → 2 eligible | The first call failed. The second verified CS201. |
| Change | 1 unknown | The catalog answered. CS999 has no entry. |
| Error | 1 timeout → 2 timeout | There is no verified answer. |

The loop over `graph.stream(..., stream_mode="updates")` receives each node’s changes as the graph advances. Read `update["lookup"]` for the status and attempt number. An isolated final result of eligible would not reveal that the first call timed out. See the [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming).

**What if the learner really lacks a prerequisite?** Set the course to CS301 and completed to `["CS101"]` with no simulated timeouts in a temporary copy. The tool reaches a definite blocked result. It can name CS201 as the missing course, unlike either timeout.

## 3. Test a failure followed by an unknown course

Add the following method inside `TraceTests` in a working copy of [tests.py](tests.py). The file already imports the required helpers. The temporary replacement supplies the test data without changing the saved fixtures.

```python
    def test_unknown_after_timeout(self):
        sample = {
            "course": "CS999", "completed": ["CS101"],
            "timeouts": 1, "reply": "Check the ID.",
        }
        with patch.object(solved, "fixture", return_value=sample):
            out = solved.run("change", False, Path("."))
        self.assertEqual(out["Trace"], "1 timeout → 2 unknown")
        self.assertEqual(out["Missing"], "unverified")
```

Run `python verify.py --lab 11 --ui`. This added method tests the solved reference. To exercise your starter with the same data, change `timeouts` to 1 in the Change fixture, run the starter with Change, then restore the original zero.

## 4. Evaluate a live explanation

Qwen4 receives the trace after the tool has finished. The live sentence should say a second lookup succeeded. A claim that the student fixed a prerequisite between calls invents a change that never occurred. When both attempts time out, the application leaves the result unverified and skips the drafting step.

## Check your own work

Save `11-debug/starter.py`. In the activated environment, run these commands from `API/labs/series-03-langchain`. The first three exercise your changes. The final command tests the supplied reference and browser cases.

```text
python run.py 11 --starter
python run.py 11 --starter --case change
python run.py 11 --starter --case error
python verify.py --lab 11 --ui
```
