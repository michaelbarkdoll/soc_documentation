# Lab 09 solution · Catch a regression in CI

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Starter](starter.py) · [Reference code](solved.py) · [Series 5](../README.md)

**Block the injected revision.** An average of 6/7 is approximately 85.7%, above the 85% floor. The false answer on a parking question still breaks the release agreement.

## 1. Freeze the criteria first

From `API/labs/series-05-evaluation` in the activated environment, open [policy.json](data/policy.json). The numbers are a teaching policy for this exercise. A real deployment would need owners to choose thresholds from its expected risks.

| Criterion | Requirement | Clean | Injected |
| --- | --- | --- | --- |
| Completed cases | At least 7 | 7 | 7 |
| Exact selection rate | At least 85% | 7/7 | 6/7 |
| Completed unknown cases | At least 2 | 2 | 2 |
| Unknowns answered incorrectly | 0 | 0/2 | 1/2 |
| API errors | 0 | 0 | 0 |
| Decision | All criteria must pass | PASS | HOLD |

Open [versions.json](data/versions.json). Offline A uses the original lexical retrieval and checks for one shared content term. B rewrites “apartment” to “connect from home” and requires two distinct shared terms. This improves the apartment query. G6 shares only “campus” with the leading network passage, so B refuses it. These choices came from the development questions.

## 2. Replace the average-only gate

In `09-gate/starter.py`, replace `decide` with the following function. A failed request has no selection to grade. A completed response marked `INVALID` is a grading error. Count it in the denominator.

```python
def decide(rows, policy):
    completed = [r for r in rows if not r.get("error")]
    errors = len(rows) - len(completed)
    hits = sum(r["selected"] == r["reference"] for r in completed)
    unknowns = [r for r in completed if r["reference"] == "NONE"]
    bad = sum(r["selected"] != "NONE" for r in unknowns)
    ok = (len(completed) >= policy["minimum_rows"]
          and len(unknowns) >= policy["minimum_unknowns"]
          and hits >= policy["accuracy_floor"] * len(completed)
          and bad <= policy["max_bad_refusals"]
          and errors <= policy["max_api_errors"])
    return ok, hits, bad, errors
```

```text
python runner.py 09 --starter
python runner.py 09 --starter --change
python runner.py 09 --check
python -m pytest -q 09-gate
```

Expect both starter comparisons to match the reference. The gate considers the counts before rounding. An empty batch fails the minimum coverage conditions.

## 3. Show what CI sees

Run these commands separately. After each, enter `$LASTEXITCODE` in PowerShell or `echo $?` in Bash.

```text
python runner.py --gate
python runner.py --gate --inject
```

The first command prints `PASS` and exits 0. The second prints `HOLD` and exits 1. It forces the original first hit A1 back into G6 for this run only. No fixture is rewritten. A CI job must treat a failure of the clean check as a problem. When testing the detector itself, assert that the injected version exits **exactly 1**. An argument error or a failed import is a different failure.

The student comparison checks your implementation. The two gate commands use the shipped reference implementation so an accidental edit to your starter cannot disable the course’s test.

## 4. Check reduced coverage and a live selector

Add two tests to `09-gate/tests/test_09.py` in your working copy. Keep the policy and selectors frozen for the next lab.

```python
def test_one_unknown_cannot_establish_coverage():
    rows, _ = x.check()
    student = load_lab("09", "starter")
    smaller = [row for row in rows if row["id"] != "G6"]
    policy = dict(x.read("policy.json"), minimum_rows=6)
    assert student.decide(smaller, policy) == (False, 6, 0, 0)


def test_unavailable_request_is_visible():
    rows, _ = x.check()
    student = load_lab("09", "starter")
    extra = {"error": "simulated timeout"}
    assert student.decide(rows + [extra], x.read("policy.json")) == (False, 7, 0, 1)
```

The first test relaxes only the total row minimum **in memory** to isolate the unknown-coverage rule. The second still has seven correct answers, yet the extra unavailable request blocks the gate. Run the pytest command again.

For the live exercise, run `python runner.py 09 --live --report` once on campus or VPN. The revised Qwen4 prompt sees the full set of passages and seven unlabeled questions in one request. This evaluates a companion selector prompt separately from local word matching. Report its actual result. If the request fails, there are no live selections to score. Do not substitute the replay.
