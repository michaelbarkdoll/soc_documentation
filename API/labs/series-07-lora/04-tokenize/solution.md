# Lab 04 solution

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved source](solved.py) · [Reference inputs](data.json)

## Worked example

V01 has eleven tokens including punctuation and markers. The base predicts printing instead of access. V04 has twelve tokens and the base predicts network instead of printing. Across nine validation tickets the base gets four right and Qwen4 gets nine. Changing the highlighted case leaves both denominators alone.

The following values use the [recorded fixture](fixture.json). Run `python run.py 04 --fixture` from `series-07-lora`. [Setup](../SETUP.md) gives the exact interpreter paths.

| Model | Prediction | Correct | Macro F1 |
| --- | --- | --- | --- |
| Base | printing | 4/9 | 0.357 |
| Qwen4 | access | 9/9 | 1.000 |

## Change and verify

Inspect V04 instead of V01. Keep the nine-ticket benchmark unchanged. Replay the comparison with `python run.py 04 --fixture --change`.

| Model | Prediction | Correct | Macro F1 |
| --- | --- | --- | --- |
| Base | network | 4/9 | 0.357 |
| Qwen4 | printing | 9/9 | 1.000 |

**Interpretation.** Changing the displayed ticket changes the token sequence. The benchmark uses all nine rows again, so both aggregate scores stay fixed. A seeded random head is a weak baseline.

## Coding exercise

At a four-token limit, subtract two positions for the markers. Keep `my` and `log`. The continuation `##in` falls beyond the cut. Return `[CLS] my log [SEP]`. Reject a limit of one because both markers cannot fit.

```python
def clip(pieces, limit):
    """Reserve two positions for [CLS] and [SEP]. Keep leading pieces that fit. Raise ValueError if limit is below two."""
    if limit < 2:
        raise ValueError("Need space for two markers.")
    return ["[CLS]"] + pieces[:limit - 2] + ["[SEP]"]
```

Run `python 04-tokenize/solved.py` to see the first case. Run `python 04-tokenize/tests.py` to check the reference implementation and `python 04-tokenize/tests.py --student` for your version. Both should pass the same cases after your edits.

## Live comparison

The chat model receives only the nine validation texts keyed by ID. Check that it returns one route per ID. Record whether it corrects the local error on V01.

Use `python run.py 04 --live` with [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). This operation requests predictions only. If your result differs, record the ID and output, check the mode label and explain the difference. Do not replace observations with the reference scores.

## One answer to the challenge

The words `booklet` and `print` make a printing interpretation plausible. The word `queue` alone is ambiguous. A cutoff that hides the most diagnostic words changes the evidence available to a model.

**Limit.** The pretrained encoder has learned language patterns. Its new ticket classifier still starts with random weights.

[Next lab. Train a small LoRA adapter](../05-train/walkthrough.md)
