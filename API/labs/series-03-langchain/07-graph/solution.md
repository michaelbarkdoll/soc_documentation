# Lab 07 solution. Build a course-checking graph

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**Insert the catalog check before writing the explanation.** The starter cleans the ID and jumps to the last step. It has no evidence for a decision. The safe response is `unchecked`.

## 1. Replace the shortcut

In [starter.py](starter.py), replace the entire `connect` function. Keep the two edges attached to START and END in `run` as they are.

```python
def connect(builder) -> None:
    builder.add_node("check", check)
    builder.add_edge("read", "check")
    builder.add_edge("check", "explain")
```

The quoted name is how the graph identifies the node. The unquoted `check` is a Python function. Leaving the old edge in place would allow the explanation to run without waiting for this function. A node that requires another node’s output needs a path that supplies that output first.

## 2. Trace one request

[Original](data/cases.json) starts with `" cs201 "` and completed courses `["CS101"]`. Run the reference with `python run.py 07`.

| Step | What changes | Why it matters |
| --- | --- | --- |
| read | Course becomes CS201 | The catalog uses uppercase codes without extra spaces. |
| check | Decision becomes eligible and Missing becomes none | [CS201 requires CS101](../planner/catalog.py), which appears on the completed list. |
| explain | Draft contains one sentence | The sentence describes the decision already made by the tool. |

`Request` names the shared fields. Its `TypedDict` annotations help you read and type-check the program. They do not validate arbitrary values at runtime. The [tool](../planner/catalog.py) validates its arguments. The graph combines path updates with `add`, so each node contributes one name without erasing earlier names. See the [LangGraph graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) for how field updates are combined.

## 3. Check the alternatives

**Change.** CS301 requires CS201. The supplied list contains only CS101. Expect `blocked` and `CS201`. Completing the prerequisite of CS201 does not mean the learner has completed CS201.

**Error.** CS999 has no catalog entry. Expect `unknown` and `unverified`. The path still ends at explain, but the function returns a warning without a chat call. This differs from the starter, where the path skips the check entirely.

**Challenge.** In a temporary copy of the Change case, replace `["CS101"]` with `["CS201"]`. The direct prerequisite now matches. Decision changes to eligible and Missing changes to none. All three nodes still run in order. The offline draft is a prerecorded sentence for the original fixture, so its wording can disagree after a manual change. Restore the data before testing.

## 4. Audit the draft

For a live comparison, check the course, completed list and prerequisite against the tool output. A claim of guaranteed registration would go beyond the available evidence. The test `test_misleading_draft_has_no_authority` supplies a deliberately wrong sentence and confirms that the blocked result survives.

## Check your own work

Save `07-graph/starter.py`. In the activated environment, run these commands from `API/labs/series-03-langchain`. The first three exercise your changes. The final command tests the supplied reference and browser cases.

```text
python run.py 07 --starter
python run.py 07 --starter --case change
python run.py 07 --starter --case error
python verify.py --lab 07 --ui
```
