# Lab 03 solution

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved source](solved.py) · [Reference inputs](data.json)

## Worked example

A02 and A05 passed the initial label review but repeat training language too closely. A07 copies A01 in uppercase. A08 repeats validation text to demonstrate the guard. A09 has a network label on an access source. These three audit examples were deliberately inserted and were never eligible training sources.

The following values use the [recorded fixture](fixture.json). Run `python run.py 03 --fixture` from `series-07-lora`. [Setup](../SETUP.md) gives the exact interpreter paths.

| Review outcome | Count | IDs |
| --- | --- | --- |
| accepted | 4 | A01, A03, A04, A06 |
| duplicate | 3 | A02, A05, A07 |
| protected overlap | 1 | A08 |
| label or source mismatch | 1 | A09 |

## Change and verify

Withhold approval for A01. Recalculate the count without changing the frozen training copy. Replay the comparison with `python run.py 03 --fixture --change`.

| Review outcome | Count | IDs |
| --- | --- | --- |
| needs review | 2 | A01, A07 |
| duplicate | 2 | A02, A05 |
| accepted | 3 | A03, A04, A06 |
| protected overlap | 1 | A08 |
| label or source mismatch | 1 | A09 |

**Interpretation.** Of six proposals, A02 and A05 are near duplicates. The review keeps A01, A03, A04 and A06. Three extra audit cases are rejected. Holding A01 reduces 34 training rows to 33.

## Coding exercise

Convert characters to lowercase before extracting runs of letters and digits. Join the runs with one space. `Reset: MAIL 42!!` becomes `reset mail 42`. That catches punctuation changes without collapsing two separate words. Similarity follows normalization, so check both rules.

```python
def normalize(text):
    """Return lowercase ASCII words and digits separated by single spaces. Treat punctuation as space."""
    import re
    return " ".join(re.findall("[a-z0-9]+", text.lower()))
```

Run `python 03-augment/solved.py` to see the first case. Run `python 03-augment/tests.py` to check the reference implementation and `python 03-augment/tests.py --student` for your version. Both should pass the same cases after your edits.

## Live comparison

Fresh replies appear under Inspect all evidence as unreviewed candidates. Compare two with their training sources and record accept, revise or reject in your own notes. The reproducible run uses the reviewed four additions only.

Use `python run.py 03 --live` with [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). This operation requests predictions only. If your result differs, record the ID and output, check the mode label and explain the difference. Do not replace observations with the reference scores.

## One answer to the challenge

A threshold of 0.95 catches fewer near duplicates. Evaluate that trade-off with invented training-only pairs whose duplicate status you can justify. Never tune the threshold by reading test text.

**Limit.** Sharing a label is insufficient. A proposal can repeat a validation example or describe another issue.

[Next lab. Inspect tokens and a local baseline](../04-tokenize/walkthrough.md)
