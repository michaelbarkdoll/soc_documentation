# Series 4, Lab 09 solution. Replace and retire policies

[Illustrated walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [Worked code](solved.py) · [Series 4](../README.md)

**Retire two versioned IDs and add one.** The camera rule changes from 48 to 72 hours. The shuttle rule disappears without a replacement. Those edits require different responses from the assistant.

## 1. Reproduce the offline example

Finish the [series setup](../README.md), then open a terminal in `API/labs/series-04-rag`. The commands use `python` from the lab environment. Without activation, replace `python` with `.\.venv\Scripts\python.exe` in PowerShell or `.venv/bin/python` in Linux, WSL or macOS.

```text
python run.py 09 --solved
python run.py 09 --solved --change
```

Compare the active public records in [the version manifest](../campus/manifest.json). The first edition has `LOAN@1`, `ROOM@1`, `BUS@1` and `NOTICE@1`. The second has `ROOM@1`, `NOTICE@1` and `LOAN@2`.

| Check | First edition | Second edition |
| --- | --- | --- |
| Active public records | 4 | 3 |
| Removed records | 0 | 2 |
| Camera answer | 48 hours, [LOAN@1](../campus/sources/loans.html) | 72 hours, [LOAN@2](../campus/sources/loans-v2.html) |
| Evening shuttle | Fern Gate, [BUS@1](../campus/sources/shuttle.md) | No supported answer. |
| Stale hits | 0 | 0 |

In the changed run, [the update function](../engine.py) starts with the four first-edition records, deletes `BUS@1` and `LOAN@1`, inserts the revised camera text and updates the collection revision. The resulting count is 4 − 2 + 1 = 3. Unchanged source versions remain valid.

The assistant then reopens the local index. Compare its active IDs with the manifest, check every returned ID against the removal list and verify the new sentence. A top result of 72 hours alone would miss a second result still citing 48 hours. The absence of a current shuttle policy tells us only that this handbook no longer supports an answer. It cannot establish that the shuttle stopped running.

## 2. Implement the rule and test a boundary

Use set difference in the direction `stored - active`. The reverse expression lists records to add. Sort the unique obsolete IDs so two runs produce identical audit lists. Use `--change` to exercise the update rule. The first run shows the existing edition.

```python
def rule(stored, active):
    """Deduplicate obsolete IDs and sort them so the audit is repeatable."""
    return sorted(set(stored) - set(active))


old = ["LOAN@1", "ROOM@1", "BUS@1", "NOTICE@1"]
current = ["ROOM@1", "NOTICE@1", "LOAN@2"]
assert rule(old, current) == ["BUS@1", "LOAN@1"]
assert rule(old + ["BUS@1"], current) == ["BUS@1", "LOAN@1"]
assert rule(current, current) == []
```

Compare your [starter](starter.py) with [solved.py](solved.py). The assertions above are extra examples. Copy the function alone into `09-updates/starter.py` to reproduce the reference behavior, or keep your own implementation and test it against the same inputs.

```text
python run.py 09 --student --change
python run.py 09 --student --test
```

The [case file](data/cases.json) covers 4 inputs. The test command also exercises the offline lab. If a case fails, check the input and expected value before changing your rule.

## 3. Check the live SIU result

From campus or the SIU VPN, run `python run.py 09 --live --change`. Use the private terminal prompt if `SIU_AI_KEY` is unset. Keep keys and raw request headers out of your work.

For a live first-edition comparison, use `python run.py 09 --live`. Compare its observations with the changed command above. Inspect the SIU embedding and Qwen4 results for the revised source and the refusal on the withdrawn rule. Inspect the full `removed` list before concluding that stale hits are zero. A network error supplies no evidence of a correct refusal.

## 4. Worked challenge

For a hypothetical third edition, introduce `BUS@2` with “The evening shuttle leaves from Linden Court.” Mark BUS@1 active only in edition 1. Leave the shuttle absent in edition 2. Mark BUS@2 active only in edition 3. The active public IDs in edition 3 would be BUS@2, LOAN@2, ROOM@1 and NOTICE@1.

After reopening, check the active set and the actual passages for both the old and new stop names. The returned and prompted evidence must exclude BUS@1 and Fern Gate. A supported location answer must cite BUS@2 and Linden Court. This design exercise uses a new example and leaves the supplied fixtures intact.
