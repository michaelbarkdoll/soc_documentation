# Lab 10 solution · Decide whether to release

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Starter](starter.py) · [Reference code](solved.py) · [Series 5](../README.md)

**Decision memo · Hold revision B.** It corrects two selections, leaves one unsupported answer and introduces no new mistakes in the ten local examples. The agreed policy allows zero failed refusals. A student asking about printers would still receive an unrelated network instruction.

## 1. Record the freeze before grading

From the activated environment in `API/labs/series-05-evaluation`, inspect the [version specifications](../09-gate/data/versions.json), [gate](../09-gate/data/policy.json) and [freeze manifest](data/freeze.json) before opening the questions. The manifest fingerprints the baseline, passages, parser, selectors, policy, evaluation code and held-out data. The check normalizes Windows line endings so a checkout on another platform gives the same fingerprint.

- **A** runs the original Lab 05 word-based selector with its one-term overlap check.
- **B** adds a remote-access rewrite and requires two distinct content words in common.
- **Decision rule.** Require at least seven completed cases, at least two unknowns, accuracy of at least 85%, no failed refusals on unknowns and no API errors or missing results.

The classroom files are public. The holdout depends on reserving its questions until the versions and rule are fixed. A matching checksum detects accidental edits. It cannot prove that a person has never seen the answers.

```text
python runner.py 10 --report
python runner.py 10 --change --report
```

## 2. Audit the errors after the first run

Open [held-out.json](data/held-out.json) and the [passage collection](../01-baseline/baseline/corpus.md). To inspect IDs directly, save this optional file as `inspect_pair.py` next to `runner.py`, then run `python inspect_pair.py`.

```python
from runner import load_lab

left, right = load_lab("10").assess()
for a, b in zip(left, right):
    assert a["id"] == b["id"]
    print(a["id"], a["reference"], a["selected"], b["selected"])
```

| Cases | Expected | A | B | Interpretation |
| --- | --- | --- | --- | --- |
| H1–H6 | A2, D1, D2, E2, F1, F2 | All six correct | All six correct | No changes on these answerable cases |
| H7 | NONE | A1 | A1 | Both answer a printer question with a network access passage |
| H8 | NONE | E1 | NONE | B rejects the single shared term “budget” |
| H9 | NONE | A2 | NONE | B rejects the single shared term “department” |
| H10 | NONE | NONE | NONE | Both refuse the library card question |

Both selectors complete all ten local cases. A gets 7/10, including just 1/4 correct refusals. B gets 9/10, including 3/4 correct refusals. The absolute accuracy difference is 20 percentage points. On paired cases B wins twice, loses zero times and ties eight times. H7 contributes one tie even though both versions are wrong. Seven other ties are correct.

H7 mentions “campus network.” The first passage shares both words but says nothing about printing posters. Even a stricter word-count rule can produce a confident answer on the wrong topic. H8 shows the opposite effect. The word “budget” by itself no longer triggers an answer about gateway limits.

## 3. Quantify uncertainty

The starter returns identical endpoints, implying unwarranted precision. Replace `interval` in `10-capstone/starter.py` with this function. It uses the [Wilson interval for a proportion](https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm) with a 95% normal multiplier of 1.96.

```python
def interval(hits, total):
    from math import sqrt
    if total == 0:
        return None
    p = hits / total
    z = 1.96
    scale = 1 + z**2 / total
    center = (p + z**2 / (2 * total)) / scale
    half = z * sqrt((p * (1 - p) + z**2 / (4 * total)) / total) / scale
    return max(0, center - half), min(1, center + half)
```

```text
python runner.py 10 --starter
python runner.py 10 --starter --change
python runner.py 10 --check
python -m pytest -q 10-capstone
```

For B, `p = 9/10`. The Wilson interval is about **59.6% to 98.2%**. It describes one proportion under a model of independent trials with a shared success rate. The test questions were chosen for teaching, and several depend on the same topics. The interval illustrates how much ten examples leave uncertain. It gives neither a guarantee about campus traffic nor a confidence interval for the paired difference.

## 4. Investigate the apparent perfect result

The changed replay suppresses B’s H7 response. B now scores 9/9 on observed answers and fails 0/3 observed refusals. One of ten planned results is missing. A still has 7/10 overall. For an equal comparison, restrict both selectors to the nine matched cases. A then has 7/9 and B has 9/9. The paired table contains two wins, zero losses and seven ties.

The new interval for B is about **70.1% to 100.0%**. Excluding the most difficult question improved the apparent score without fixing the software. Keep the decision at HOLD because the completeness check fails.

## 5. Add live evidence and a next test

Run `python runner.py 10 --live --report` on campus or VPN. Two Qwen4 prompts see the same evidence and question IDs without reference labels. This comparison tests the frozen companion prompts, separately from the local lexical implementations. Record the actual returned counts, mismatches, errors and usage. If a request fails, report the gap and leave the live comparison incomplete. If both pass, the local H7 problem still needs a fix.

I would ask a separate reviewer to prepare an unseen family about registering personal devices. Include one answerable access question and one unsupported request about registering a console. Lock a new policy and version before opening that set. H7 may now serve as a regression test, but using it to tune the next rule makes it development data.
