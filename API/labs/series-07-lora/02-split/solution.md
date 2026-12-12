# Lab 02 solution

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved source](solved.py) · [Reference inputs](data.json)

## Worked example

The 30 training messages represent 15 underlying scenarios. Splitting those rows at random would allow the same incident to appear twice. The nine validation and nine held-out examples have separate groups. The blocked run changes only a temporary copy. A valid rerun still has the original counts.

The following values use the [recorded fixture](fixture.json). Run `python run.py 02 --fixture` from `series-07-lora`. [Setup](../SETUP.md) gives the exact interpreter paths.

| Split | Tickets | Groups | Use |
| --- | --- | --- | --- |
| Train | 30 | 15 | Learn |
| Validation | 9 | 9 | Choose rank |
| Test | 9 | 9 | Evaluate once |

## Change and verify

Add mail to validation in memory while it still belongs to training. The audit must block the split. Replay the comparison with `python run.py 02 --fixture --change`.

| Probe | Qwen4 match | Same group? |
| --- | --- | --- |
| T13 | T14 | True |
| T01 | T19 | True |
| T08 | T22 | True |

**Interpretation.** Thirty training rows cover 15 groups. Nine validation and nine test rows each have nine different groups. T13 and T14 both describe mail access, so they stay together.

## Coding exercise

The first code example has mail twice on the training side and once on the validation side. Converting to sets removes repetition. Intersection returns one shared name, `mail`. Removing that name from validation resolves the conflict. Changing punctuation alone does not fix the split.

```python
def shared_groups(train, validation):
    """Return a set of group names present in both lists, even if each appears several times."""
    return set(train) & set(validation)
```

Run `python 02-split/solved.py` to see the first case. Run `python 02-split/tests.py` to check the reference implementation and `python 02-split/tests.py --student` for your version. Both should pass the same cases after your edits.

## Live comparison

Qwen4 sees six training messages with IDs. Expected pairs are T13–T14, T01–T19 and T08–T22. The approved groups decide membership even when the model disagrees.

Use `python run.py 02 --live` with [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). This operation requests predictions only. If your result differs, record the ID and output, check the mode label and explain the difference. Do not replace observations with the reference scores.

## One answer to the challenge

A third version stays with its training source. If a scenario really needs to be held out, move all its variants together before the review and create a fresh split. Repeating an old evaluation after changing its test group would answer a different question.

**Limit.** Randomly splitting individual rows can place paraphrases of the same incident on both sides.

[Next lab. Review generated training tickets](../03-augment/walkthrough.md)
