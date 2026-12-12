# Lab 04 solution. Check prerequisites with a read-only tool

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**CS301 is blocked for a learner who has completed only CS101.** The local catalog requires CS201. Qwen4 can propose a lookup, but the program checks the proposal and computes eligibility itself.

## 1. Follow the proposal

Open [planner/catalog.py](../planner/catalog.py). The `@tool` decorator exposes a read-only Python function with a typed input. In a live run, [solved.py](solved.py) binds just this function and requests a native tool call.

```python
client = chat().bind_tools(
    [check_prerequisite], tool_choice="check_prerequisite"
)
message = client.invoke(data["question"])
```

The reply contains proposed arguments. A [saved offline example](data/cases.json) constructs the equivalent `AIMessage` for repeatable tests. The program rejects malformed calls, a count other than one and an unexpected tool name before it can run a lookup.

## 2. Match the request exactly

Replace `matches_request` in `starter.py`.

```python
def matches_request(proposed, expected):
    values = PrerequisiteInput.model_validate(proposed).model_dump()
    return values == expected
```

First, Pydantic checks the types and forbids unexpected properties. Then dictionary equality checks the course and completed list against the trusted input. This exercise also requires the same order in the list. A production system could compare validated sets after explicitly rejecting duplicates.

## 3. Check the deterministic decision

| Proposed completed courses | Trusted list | Outcome |
| --- | --- | --- |
| `["CS101"]` | `["CS101"]` | Blocked, missing CS201 |
| `["CS101", "CS201"]` | `["CS101", "CS201"]` | Eligible |
| `"CS101"` | `["CS101"]` | Invalid argument type |
| `["CS101", "CS201"]` | `["CS101"]` | Changed learner history, no lookup |

The fourth row explains why checking the schema alone is insufficient. Both lists contain valid codes. The proposed list adds a course the learner never reported.

For an accepted proposal, `check_prerequisite.invoke(call["args"])` looks up the direct prerequisite and checks membership in the completed list. The result describes this fictional rule only. No step writes enrollment records. See [LangChain's tool documentation](https://docs.langchain.com/oss/python/langchain/tools) for the distinction between describing and executing a tool.

## Check your own work

Use the activated environment in `API/labs/series-03-langchain`. Run these commands after saving `04-tools/starter.py`. The first three exercise your edits. The last command checks the supplied reference and its browser forms.

```text
python run.py 04 --starter
python run.py 04 --starter --case change
python run.py 04 --starter --case error
python verify.py --lab 04 --ui
```
