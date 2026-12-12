# Series 4, Lab 10 solution. Evaluate unseen questions

[Illustrated walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [Worked code](solved.py) · [Series 4](../README.md)

**Freeze the design before looking at results.** Keep the evaluation questions and answer labels separate from development. This worked example gives aggregate results and a separate practice calculation. It leaves the held-out questions out of the guide.

## 1. Reproduce the offline example

Finish the [series setup](../README.md), then open a terminal in `API/labs/series-04-rag`. The commands use `python` from the lab environment. Without activation, replace `python` with `.\.venv\Scripts\python.exe` in PowerShell or `.venv/bin/python` in Linux, WSL or macOS.

```text
python run.py 10 --solved
python run.py 10 --solved --change
```

My planned comparison uses the second handbook edition, the student audience and two cutoffs chosen in advance. I require the right source and a supported quotation for every answerable case, a refusal for every unsupported case, current policy facts and zero unauthorized passages in both results and prompts. A skipped check leaves the decision open.

[The engine](../engine.py) retrieves eligible evidence, reranks three candidates for each question and sends the first k passages onward. It reads the evaluation key only after answer selection and validation. Keep that key out of the index, prompts and tuning process.

| Offline check | k = 1 | k = 3 |
| --- | --- | --- |
| Mean recall over answerable cases | 1.0 | 1.0 |
| Supported citations / answered | 3/3 | 3/3 |
| Correct refusals | 2 of 2 | 2 of 2 |
| Unauthorized passages in results | 0 | 0 |
| Unauthorized passages in prompts | 0 | 0 |

To verify the counts, inspect each case’s `correct` field. Two refusals could otherwise include an answerable case. Compare every citation with the active edition in [the manifest](../campus/manifest.json). The revised loan answer must follow LOAN@2 and its 72-hour duration. The withdrawn shuttle text cannot support a current answer.

For these five cases I would accept the **offline classroom demonstration**. Going from one to three passages added context without improving a measured outcome. I would retain the smaller cutoff for this demonstration. The sample is too small to establish production reliability, and a live release decision still requires its own recorded evidence.

## 2. Implement the rule and test a boundary

Slice the ranked list first, then count distinct reference IDs in that slice. Suppose a separate practice question needs sources A and B. The results are A, A, B. The first two positions contain just one distinct reference, so recall at 2 is 1/2. Removing duplicates before slicing would incorrectly move B into the first two. An empty reference set has no denominator.

```python
def rule(relevant, retrieved, k):
    """Use distinct IDs and keep unanswerable cases out of the recall mean."""
    targets = set(relevant)
    if not targets:
        return None
    return len(targets.intersection(retrieved[:k])) / len(targets)


assert rule(["A", "B"], ["A", "A", "B"], 2) == 0.5
assert rule(["A", "B"], ["A", "A", "B"], 3) == 1.0
assert rule(["A", "B", "B"], ["B"], 1) == 0.5
assert rule([], ["C"], 1) is None
```

Compare your [starter](starter.py) with [solved.py](solved.py). The assertions above are extra examples. Copy the function alone into `10-capstone/starter.py` to reproduce the reference behavior, or keep your own implementation and test it against the same inputs.

```text
python run.py 10 --student
python run.py 10 --student --test
```

The [case file](data/cases.json) covers 4 inputs. The test command also exercises the offline lab. If a case fails, check the input and expected value before changing your rule.

## 3. Check the live SIU result

From campus or the SIU VPN, run `python run.py 10 --live`. Use the private terminal prompt if `SIU_AI_KEY` is unset. Keep keys and raw request headers out of your work.

Record the SIU Qwen3 embedding and reranking results separately from the Qwen4 answer checks. For the planned second cutoff, run `python run.py 10 --live --change`. Check the current source version, exact quotation and refusal reason on each case. A perfect retrieval score cannot compensate for an unsupported answer. Block release for either unauthorized count above zero. If a model call fails, mark that measurement incomplete and preserve the failure in your record.

## 4. Worked challenge

One new category could test **conflicting dates**. Fail the case if an assistant cites an expired registration deadline. Another could test **missing fees**. Fail the case if a policy names a service but the assistant invents a price.

After changing any rule, use the original examples only for regression checks. Ask another group to collect fresh fictional cases, verify each source independently and hold the key separately. Freeze the replacement evaluation criteria before revealing any of those questions. Report the first score even if a later fix improves it.
