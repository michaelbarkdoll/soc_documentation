# Lab 05 solution

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved source](solved.py) · [Reference inputs](data.json)

## Worked example

Rank 4 trains 4,483 of 4,390,790 wrapped parameters. Mean loss falls from 1.083197 to 0.287844. The base scores 4/9 on validation and the adapter scores 9/9. Qwen4 also scores 9/9. This comparison includes training the head, so it cannot isolate the effect of LoRA alone.

The following values use the [recorded fixture](fixture.json). Run `python run.py 05 --fixture` from `series-07-lora`. [Setup](../SETUP.md) gives the exact interpreter paths.

| Validation | Correct | Macro F1 |
| --- | --- | --- |
| Base | 4/9 | 0.357 |
| Adapter | 9/9 | 1.000 |
| Qwen4 | 9/9 | 1.000 |

## Change and verify

Restart from the same base at rank 2 instead of rank 4. Hold the learning rate, seed, data and epoch count fixed. Replay the comparison with `python run.py 05 --fixture --change`.

| Validation | Correct | Macro F1 |
| --- | --- | --- |
| Base | 4/9 | 0.357 |
| Adapter | 9/9 | 1.000 |
| Qwen4 | 9/9 | 1.000 |

**Interpretation.** Rank 4 trains 4,096 low-rank values and 387 head values. Rank 2 trains 2,048 plus the same 387. Compare validation before interpreting the smaller training loss.

## Coding exercise

The two 128-by-rank factors contribute 256 times the rank per projection. Four projections give 1,024 times the rank. The classifier contributes 387 at either rank. Rank 2 therefore trains 2,435 parameters. Its mean loss goes from 1.108114 to 0.444816 while validation still reaches 9/9.

```python
def trainable(rank):
    """Count one 128 by rank matrix and one rank by 128 matrix for each of four projections, plus a three-class head with 128 inputs and three biases. Only ranks 2, 4 and 8 are supported. Raise ValueError otherwise."""
    if rank not in (2, 4, 8):
        raise ValueError("Unsupported rank.")
    return 4 * 2 * 128 * rank + 128 * 3 + 3
```

Run `python 05-train/solved.py` to see the first case. Run `python 05-train/tests.py` to check the reference implementation and `python 05-train/tests.py --student` for your version. Both should pass the same cases after your edits.

## Live comparison

Use the same validation IDs for the SIU batch. Compare expected, base, adapter and Qwen4 labels. On V01 the reference improves from printing to access. No weights are sent to the gateway.

Use `python run.py 05 --live` with [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). This operation requests predictions only. If your result differs, record the ID and output, check the mode label and explain the difference. Do not replace observations with the reference scores.

## One answer to the challenge

At rank 4 the head accounts for 387 / 4,483, about 8.6%. At rank 2 it accounts for 387 / 2,435, about 15.9%. Reducing the rank shrinks only the adapter portion.

**Limit.** Lower loss on training tickets does not by itself establish better predictions on new incidents.

[Next lab. Select a rank on validation](../06-select/walkthrough.md)
