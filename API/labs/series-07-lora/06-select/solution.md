# Lab 06 solution

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved source](solved.py) · [Reference inputs](data.json)

## Worked example

Both declared candidates reach 1.000, so rank 2 wins. Adding rank 8 produces a third perfect score. It trains 8,579 values and still loses the resource tie. The exploratory option never changes the release plan.

The following values use the [recorded fixture](fixture.json). Run `python run.py 06 --fixture` from `series-07-lora`. [Setup](../SETUP.md) gives the exact interpreter paths.

| Rank | Trainable | Correct | Macro F1 |
| --- | --- | --- | --- |
| 2 | 2435 | 9/9 | 1.000 |
| 4 | 4483 | 9/9 | 1.000 |

## Change and verify

Add rank 8 in a separate exploratory comparison. The frozen release rule still considers only ranks 2 and 4. Replay the comparison with `python run.py 06 --fixture --change`.

| Rank | Trainable | Correct | Macro F1 |
| --- | --- | --- | --- |
| 2 | 2435 | 9/9 | 1.000 |
| 4 | 4483 | 9/9 | 1.000 |
| 8 | 8579 | 9/9 | 1.000 |

**Interpretation.** Compare the unrounded macro F1 values. Break exact ties with fewer trainable values. The rank 8 result is exploratory and cannot silently replace the declared plan.

## Coding exercise

For equal scores, the pair (1.0, -2) is greater than (1.0, -4). Use the score before comparing ranks, so a smaller model cannot win when it actually scores lower. Check the result after reversing dictionary order.

```python
def choose(scores):
    """Given a dict mapping integer ranks to validation macro F1, return the rank with the highest score. Prefer smaller ranks on ties. Raise ValueError for empty input."""
    if not scores:
        raise ValueError("No validation scores.")
    return max(scores, key=lambda r: (scores[r], -r))
```

Run `python 06-select/solved.py` to see the first case. Run `python 06-select/tests.py` to check the reference implementation and `python 06-select/tests.py --student` for your version. Both should pass the same cases after your edits.

## Live comparison

Read the returned pattern as a hypothesis. Compare it with the actual prediction rows and identify an exception. A generated suggestion is neither a gold label nor permission to revisit the test.

Use `python run.py 06 --live` with [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). This operation requests predictions only. If your result differs, record the ID and output, check the mode label and explain the difference. Do not replace observations with the reference scores.

## One answer to the challenge

The saved analysis groups sign-in and code problems together. The base routes V08, a student who cannot sign in, to printing. It sends V02, an expired verification code, to network. V08 never mentions a code, so it cannot support a claim that code problems consistently go to printing. Try a new, independently labeled validation example about a PIN that fails on an otherwise connected computer. Keep the final test closed.

**Limit.** Looking at the final test scores while choosing a rank turns the test into another validation set.

[Next lab. Reload and roll back an adapter](../07-reload/walkthrough.md)
