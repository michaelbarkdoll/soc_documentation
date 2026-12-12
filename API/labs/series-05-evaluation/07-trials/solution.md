# Lab 07 solution · Compare reasoning efforts

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Starter](starter.py) · [Reference code](solved.py) · [Series 5](../README.md)

**I would test high again on more questions.** In the synthetic replay it fixes both mistakes made at low. The two repeated questions cannot tell us how often this will happen for other students.

## 1. Put the calls into pairs

Use the activated environment in `API/labs/series-05-evaluation`. Read [questions.json](data/questions.json) before opening [trials.json](data/trials.json). T1 needs the VPN guidance in A1. T2 asks about campus parking, which no passage answers. Its correct selection is `NONE`.

Each row below is one call covering two questions. Reversing the order in block 2 gives low and xhigh an early and a late position. High remains in the middle. This design does not eliminate all timing effects.

| Block | Effort | T1 | T2 | Hits | Total tokens | Seconds |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | low | A2 | NONE | 1/2 | 115 | 1.0 |
| 1 | high | A1 | NONE | 2/2 | 300 | 2.4 |
| 1 | xhigh | A1 | NONE | 2/2 | 500 | 4.2 |
| 2 | xhigh | A1 | A1 | 1/2 | 520 | 5.0 |
| 2 | high | A1 | NONE | 2/2 | 350 | 2.8 |
| 2 | low | A1 | A1 | 1/2 | 125 | 1.4 |

## 2. Keep only comparable blocks

Replace `paired` in `07-trials/starter.py` with this version. The function knows the request status but does not consult correctness. Excluding a wrong reply because it looks bad would bias the comparison.

```python
def paired(rows):
    levels = ("low", "high", "xhigh")
    groups = {}
    for row in rows:
        group = groups.setdefault(row["block"], {})
        level = row["effort"]
        if level not in levels or level in group:
            raise ValueError("Unexpected or duplicate setting.")
        group[level] = row
    kept = []
    for group in groups.values():
        complete = all(level in group for level in levels)
        if complete and not any(row.get("error") for row in group.values()):
            kept.extend(group[level] for level in levels)
    return kept
```

```text
python runner.py 07 --starter
python runner.py 07 --starter --change
python runner.py 07 --check
python -m pytest -q 07-trials
```

Expect both comparisons to match. A solution that drops only the timeout will leave four scored answers at low and high but just two at xhigh. The changed case catches that mistake.

## 3. Reconstruct the metrics

| Effort | All paired hits | Total tokens | Median seconds | After the timeout |
| --- | --- | --- | --- | --- |
| low | 2/4 | 240 | 1.20 | 1/2, 115 tokens, 1.00 s |
| high | 4/4 | 650 | 2.60 | 2/2, 300 tokens, 2.40 s |
| xhigh | 3/4 | 1,020 | 4.60 | 2/2, 500 tokens, 4.20 s |

For high, add 300 and 350 tokens. With two times, the median is the average of the middle two values, so (2.4 + 2.8) / 2 = 2.60 seconds. Each request covers both questions. Dividing its duration by two would give a different measure.

The second xhigh call times out in the changed exercise. Five of six calls return, including two successful partners that no longer have a complete comparison. Report one API failure, one usable block out of two and two scored answers at each level. A completed reply with an invalid selection is still a model response. A missing token count is reported as `n/a`.

## 4. Run the live comparison and make a recommendation

Run `python runner.py 07 --live --report` once on campus or VPN. This sends six sequential requests to Qwen4. Record every available level’s hits, denominators, total tokens and median latency. If no block finishes, the comparison is unavailable. Keep the synthetic values in their own table.

The replay gains two correct selections for 650 − 240 = 410 extra tokens. That is 2 × 100 / 410 = **0.49 additional correct selections per 100 extra tokens** in this small trial. Median latency also rises by 1.40 seconds. I would add fresh question families and rotate high through every position before recommending a default. The model settings are documented in the [SIU Qwen4 guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md).
