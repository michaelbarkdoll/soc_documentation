# Lab 09 solution. Restore two sessions from SQLite

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**Use the requested thread ID to retrieve the matching history.** A and B can ask the same question because the graph supplies different saved facts to the same checker.

## 1. Select a thread

Replace `config_for` in [starter.py](starter.py).

```python
def config_for(name: str) -> dict:
    return {"configurable": {"thread_id": name}}
```

For B, the exact configuration is `{"configurable": {"thread_id": "B"}}`. The starter always asks for `new`, a thread the writer never created. Using a constant ID of A instead would appear to fix Original while assigning A’s history to everyone.

## 2. Prove that the state survives process exit

Open [planner/restart.py](../planner/restart.py). The function `write_sessions` runs a separate Python interpreter. Its `seed` function creates a SQLite saver, stores A and B and closes the connection. The parent waits for the process to exit and opens the file again with a fresh instance of the [memory graph](../planner/graphs.py).

The essential read is shown below. The complete [source](solved.py) creates the database and validates the restored state before submitting another request.

```python
with SqliteSaver.from_conn_string(str(db)) as saver:
    graph = memory_graph(saver)
    config = config_for("A")
    saved = graph.get_state(config).values
    assert saved["completed"] == ["CS101"]
    result = graph.invoke({"course": "CS201"}, config=config)
```

Only the course appears in the new input. An in-memory dictionary in the writer could not supply CS101 to a separate process after exit. The SQLite file can. A fresh temporary directory keeps each rehearsal independent. When the run ends, the program closes the reader and removes that directory. This example demonstrates a restart within each run. It does not preserve records across separate launches from the terminal.

See [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) and the [SQLite saver context manager](https://reference.langchain.com/python/langgraph.checkpoint.sqlite/SqliteSaver/from_conn_string).

## 3. Compare the same request

| Thread | Restored state | CS201 result | Other history |
| --- | --- | --- | --- |
| A | Completed CS101 | Eligible | B keeps one event |
| B | Saved empty list | Blocked, needs CS101 | A keeps one event |
| C | No saved record | No check | Neither thread receives a new question |

B’s state includes a key called `completed` with the value `[]` and an earlier `saved` event. C has no saved fields. That is why testing only whether the completed list is empty would be misleading. Look at History and Error along with Restored.

**Challenge.** Giving B a completion list of `["CS101"]` in a temporary copy makes B eligible while A keeps one event. A prerecorded offline draft may still refer to the old result. Check the history and restore the sample data.

## 4. Limit the evidence

A live summary should describe only the restored learner and the requested course. A thread ID locates saved data. A real multiuser service would also need an authenticated user and a check that the user can access that thread. This classroom example uses fictional records only.

## Check your own work

Save `09-memory/starter.py`. In the activated environment, run these commands from `API/labs/series-03-langchain`. The first three exercise your changes. The final command tests the supplied reference and browser cases.

```text
python run.py 09 --starter
python run.py 09 --starter --case change
python run.py 09 --starter --case error
python verify.py --lab 09 --ui
```
