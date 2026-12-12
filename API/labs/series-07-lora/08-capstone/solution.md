# Lab 08 solution

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved source](solved.py) · [Reference inputs](data.json)

## Worked example

The frozen rank 2 model routes H06, a courtyard Wi-Fi disconnect, to access. That is a network false negative and an access false positive. The base is correct on 3/9 and the adapter on 8/9. Both hosted services are correct on 9/9. An independent dataset would be needed before making a stronger recommendation.

The following values use the [recorded fixture](fixture.json). Run `python run.py 08 --fixture` from `series-07-lora`. [Setup](../SETUP.md) gives the exact interpreter paths.

| System | Correct | Macro F1 |
| --- | --- | --- |
| Base | 3/9 | 0.259 |
| Adapter | 8/9 | 0.886 |
| Qwen4 | 9/9 | 1.000 |
| D3-Nano | 9/9 | 1.000 |

## Change and verify

Show F1 for each route instead of the aggregate score. Use the same saved predictions and keep the selection fixed. Replay the comparison with `python run.py 08 --fixture --change`.

| System | Access F1 | Network F1 | Printing F1 |
| --- | --- | --- | --- |
| Base | 0.000 | 0.333 | 0.444 |
| Adapter | 0.857 | 0.800 | 1.000 |
| Qwen4 | 1.000 | 1.000 | 1.000 |
| D3-Nano | 1.000 | 1.000 | 1.000 |

**Interpretation.** One miss changes perfect class recall from 3/3 to 2/3. Record each method’s results even if the adapter loses. Keep this as a teaching model and retain a tested rollback.

## Coding exercise

Network has two true positives, no false positives and one false negative. F1 is 4/5 = 0.800. Access has three true positives and one false positive, giving 6/7. Printing has F1 of 1. The mean of the three unrounded scores is about 0.886.

```python
def f1(tp, fp, fn):
    """Return the class F1 from counts of true positives, false positives and false negatives. Use zero when the denominator is zero. Reject negative counts with ValueError."""
    if min(tp, fp, fn) < 0:
        raise ValueError("Counts must be nonnegative.")
    denominator = 2 * tp + fp + fn
    return 2 * tp / denominator if denominator else 0.0
```

Run `python 08-capstone/solved.py` to see the first case. Run `python 08-capstone/tests.py` to check the reference implementation and `python 08-capstone/tests.py --student` for your version. Both should pass the same cases after your edits.

## Live comparison

Run the live command once after freezing the plan. One Qwen4 batch and nine D3-Nano choices address the same H IDs. Comparing stored and live results is a reproducibility check. Never tune from these scores.

Use `python run.py 08 --live` with [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). This operation requests predictions only. If your result differs, record the ID and output, check the mode label and explain the difference. Do not replace observations with the reference scores.

## One answer to the challenge

Recall falls from 1 to 2/3. A person could wait longer because the login team needs to forward the request to networking. Keep human routing in place. Check [the worked model card](MODEL-CARD.md) only after writing your own.

**Limit.** The small synthetic test does not establish reliability on real support tickets. Once inspected, it cannot guide another tuning round.

[Return to the series](../README.md)
