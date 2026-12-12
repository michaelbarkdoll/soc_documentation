# Lab 07 solution

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved source](solved.py) · [Reference inputs](data.json)

## Worked example

Each of the nine saved labels must equal its reloaded and re-enabled counterpart. Disabled predictions must equal the nine original base predictions in the same order. Re-enabling returns to 9/9. Disabling restores the 4/9 baseline. Qwen4 scored 9/9 on the same validation inputs.

The following values use the [recorded fixture](fixture.json). Run `python run.py 07 --fixture` from `series-07-lora`. [Setup](../SETUP.md) gives the exact interpreter paths.

| Mode | Correct | Macro F1 |
| --- | --- | --- |
| Reloaded | 9/9 | 1.000 |
| Qwen4 | 9/9 | 1.000 |

## Change and verify

Display disabled predictions instead of the reloaded adapter. Compare them with the original baseline. Replay the comparison with `python run.py 07 --fixture --change`.

| Mode | Correct | Macro F1 |
| --- | --- | --- |
| Disabled | 4/9 | 0.357 |
| Qwen4 | 9/9 | 1.000 |

**Interpretation.** The reloaded and re-enabled labels must equal the trained labels for every validation input. Disabled labels must equal the fresh base. Identical labels alone cannot prove identical weights.

## Coding exercise

Check nonempty, equally long lists first. The first case has original labels a,n and trained labels n,p. A valid reload gives n,p. Disabling must recover a,n. Sorting the predictions before comparison could hide a swap between tickets.

```python
def matches(base, trained, reloaded, disabled):
    """Return True only for four equally long, nonempty lists when reloaded equals trained and disabled equals base in order."""
    return bool(base) and len(base) == len(trained) and trained == reloaded and base == disabled
```

Run `python 07-reload/solved.py` to see the first case. Run `python 07-reload/tests.py` to check the reference implementation and `python 07-reload/tests.py --student` for your version. Both should pass the same cases after your edits.

## Live comparison

Record V01 from the reloaded and disabled outputs and compare both with the SIU route. A correct Qwen4 prediction does not prove the adapter was restored. The equality assertions do.

Use `python run.py 07 --live` with [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). This operation requests predictions only. If your result differs, record the ID and output, check the mode label and explain the difference. Do not replace observations with the reference scores.

## One answer to the challenge

Matching labels can hide different probabilities. Compare class scores for each ID in the same order with a stated numerical tolerance, such as an absolute gap of 0.00001. Label equivalence is the guarantee actually measured here.

**Limit.** Seeing a saved file proves only that something was written. Verify every output after loading.

[Next lab. Publish a ticket classifier model card](../08-capstone/walkthrough.md)
