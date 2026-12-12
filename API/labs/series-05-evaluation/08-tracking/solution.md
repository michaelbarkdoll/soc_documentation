# Lab 08 solution · Trace a decision in MLflow

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Starter](starter.py) · [Reference code](solved.py) · [Series 5](../README.md)

**The local trace can explain the decision using seven approved fields.** T1 identifies the example. Its question, the reviewer’s private note, the answer history and credentials have no job in the run record.

## 1. Choose what crosses the boundary

In the activated environment, start from `API/labs/series-05-evaluation`. Open [example.json](data/example.json). The supplied expected answer is A1, which gives the VPN instruction. The A replay selects A2, about requesting a key. The B replay selects A1.

The first draft projects only two fields. Run `python runner.py 08 --starter`. Expect five missing fields and no log. Replace `project` in `08-tracking/starter.py` with this function.

```python
def project(row):
    return {
        "case_id": row["case_id"],
        "version": row["version"],
        "dataset": row["dataset"],
        "source": row["source"],
        "selected": row["selected"],
        "correct": int(row["selected"] == row["reference"]),
        "version_hash": row["version_hash"],
    }
```

The last field fingerprints the selector configuration from [versions.json](../09-gate/data/versions.json). The hash identifies the settings used for this case. It cannot prove that a provider’s model weights or the entire application stayed unchanged.

A list of approved fields is safer here than copying the input and deleting known private keys. A future reviewer could add a new note field. The projection would ignore it automatically. [The logging guard](solved.py) also checks permitted values before it starts the child process.

## 2. Inspect both runs

```text
python runner.py 08 --starter
python runner.py 08 --starter --change
python runner.py 08 --check
python -m pytest -q 08-tracking
python 08-tracking/view.py
```

The first launch may create tables. Wait until the process is listening, then open `http://127.0.0.1:5055` on the same computer. The comparison command repeats the two runs for each implementation. If several rows have the same name, use the most recent pair or compare their hashes.

1. Open **Experiments** and select **SIU S05**. Choose **Model training** and then **Runs**. Open **replay-A**, then inspect the `version` and `version_hash` parameters and `exact_match` metric. The trace ID appears in the tags.
2. Repeat with **replay-B**. Compare the following hash prefixes, which are the first twelve characters of each stored hash.
3. In **Traces**, click an input with case T1 and inspect **score-selector**. Its input contains the case ID and version. Its output contains the selection and correctness flag. Match the `evaluation_run` tag to the run ID if several traces share the name.
4. Close the viewer tab. Press **Ctrl+C** in the server terminal. A stopped viewer leaves the local records available for later inspection.

| Run | Selector hash prefix | Selected | Exact match |
| --- | --- | --- | --- |
| replay-A | `2a88f22b269d` | A2 | 0/1 |
| replay-B | `ed206d988dbb` | A1 | 1/1 |

Seven fields describe the evaluation across the run and trace. MLflow also maintains its own metadata, including identifiers, timestamps and local paths. Keep the database private and submit only the requested counts and evidence. The [tracker](tracker.py) reads back the stored metric, hash, trace link and selection before displaying a receipt.

## 3. Check redaction and reproduce an error

Add this independent test to `08-tracking/tests/test_08.py` in your working copy.

```python
def test_future_note_is_excluded():
    student = load_lab("08", "starter")
    row = {
        "case_id": "T1", "version": "B", "dataset": "remote-1",
        "source": "replay", "selected": "A1", "reference": "A1",
        "version_hash": x.digest("B"), "new_note": "CLASSROOM-CANARY"
    }
    safe = student.project(row)
    assert safe["correct"] == 1 and len(safe) == 7
    assert "new_note" not in safe
    assert "CLASSROOM-CANARY" not in json.dumps(safe)
```

Run `python -m pytest -q 08-tracking` again. The new test checks a possible future note. The supplied round-trip test also searches an isolated store for fictional markers. These checks cover specific examples. Never put an actual credential into a test.

## 4. Compare one live run and clean up

With SIU access, run `python runner.py 08 --live --report`. One request uses the A prompt. The MLflow child receives only a validated projection and an environment without the SIU key. Reopen the viewer and find the run beginning with the Qwen4 model ID. Keep the live selection separate from the replay. One observed hit would show only that T1 succeeded once.

If the viewer says it cannot find the database, run the completed exercise before launching the viewer. If port 5055 is already occupied by your earlier viewer, stop it in its original terminal. To discard practice records after the exercise, stop the viewer, then remove only the generated `08-tracking/.tracking` folder in your extracted copy. Preserve the source and data folders.

The implementation follows MLflow’s [local SQLite tracking guide](https://www.mlflow.org/docs/latest/ml/tracking/tutorials/local-database/) and [tracing guide](https://mlflow.org/docs/latest/genai/tracing/faq). It binds the viewer to the loopback address and disables telemetry for the exercise using the documented [environment settings](https://mlflow.org/docs/latest/api_reference/python_api/mlflow.environment_variables.html).
