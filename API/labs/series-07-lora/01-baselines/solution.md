# Lab 01 solution

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved source](solved.py) · [Reference inputs](data.json)

## Worked example

Try a password issue before taking on a full training run. Each method made three correct predictions. A more complicated method could only tie here. In a real evaluation, collect more representative examples and compare effort and errors before changing the system.

The following values use the [recorded fixture](fixture.json). Run `python run.py 01 --fixture` from `series-07-lora`. [Setup](../SETUP.md) gives the exact interpreter paths.

| Ticket | Expected | Qwen4 | With retrieval | D3-Nano |
| --- | --- | --- | --- | --- |
| V01 | access | access | access | access |
| V03 | network | network | network | network |
| V04 | printing | printing | printing | printing |

## Change and verify

Show the three retrieved training tickets alongside the validation IDs. Replay the comparison with `python run.py 01 --fixture --change`.

| Probe | Match | Training example |
| --- | --- | --- |
| V01 | T15 | I forgot the password for my online class. |
| V03 | T11 | The study room wireless network vanished. |
| V04 | T03 | Print jobs are stuck in the printer queue. |

**Interpretation.** V01 asks about a forgotten password. T15 describes a similar class login. Both point to access. All three methods got three correct, so the tie gives no measured reason to add retrieval here.

## Coding exercise

The first pair shares `forgot` and `password` as well as several common words. For the smaller coding example, the two sets share `reset` and `password`. Their union is `reset`, `email`, `class` and `password`. Two divided by four gives 0.5. Set membership prevents repeated words from receiving extra credit.

```python
def overlap(left, right):
    """Return the fraction of distinct words shared by two lowercase, space-separated strings. Return 0 for an empty union."""
    a, b = set(left.split()), set(right.split())
    return len(a & b) / len(a | b) if a | b else 0.0
```

Run `python 01-baselines/solved.py` to see the first case. Run `python 01-baselines/tests.py` to check the reference implementation and `python 01-baselines/tests.py --student` for your version. Both should pass the same cases after your edits.

## Live comparison

Label three tickets before SIU replies. One plain Qwen4 batch, one batch with three retrieved examples and three D3-Nano decisions use the same three validation texts.

Use `python run.py 01 --live` with [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). This operation requests predictions only. If your result differs, record the ID and output, check the mode label and explain the difference. Do not replace observations with the reference scores.

## One answer to the challenge

Route the mixed example to network first. The same account works on cellular data, so the change in connection is informative. If the service later reported an expired password on both networks, revisit access.

**Limit.** A three-ticket tie cannot establish how either system handles ambiguous requests.

[Next lab. Keep related tickets together](../02-split/walkthrough.md)
