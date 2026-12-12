# Series 4, Lab 07 solution. Answer with evidence or decline

[Illustrated walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [Worked code](solved.py) · [Series 4](../README.md)

**Quote the complete sentence for the loan. Decline to invent a parking fee.** A retrieved passage gives the assistant material to inspect. It still needs to establish the requested fact.

## 1. Reproduce the offline example

Finish the [series setup](../README.md), then open a terminal in `API/labs/series-04-rag`. The commands use `python` from the lab environment. Without activation, replace `python` with `.\.venv\Scripts\python.exe` in PowerShell or `.venv/bin/python` in Linux, WSL or macOS.

```text
python run.py 07 --solved
python run.py 07 --solved --change
```

In the initial run, search returns the public loan policy. The evidence in the prompt includes [LOAN@1](../campus/sources/loans.html). The answer appears exactly as a complete sentence in the main text.

> Student camera kits may be borrowed for 48 hours.

The changed question asks for the cost of weekend parking. No authorized passage gives such a price. The offline assistant returns `No supported answer.` with no source.

| Offline decision | Answered | Declined | Supported citations |
| --- | --- | --- | --- |
| Camera duration | 1 | 0 | 1 |
| Parking price | 0 | 1 | 0 |

The only answered question has support. The parking refusal is a separate success. There is no citation to grade for that refusal.

Follow [the validator](../campus/answers.py) from `validate` to `on_topic`. It checks that the cited ID belongs to the evidence supplied for this question. The quotation must be nonempty, occur verbatim and form a complete sentence. A further check looks for the question’s topic and rejects instruction-like text. This finite topic list is a classroom guard. A human still needs to check whether the sentence answers the specific question.

## 2. Implement the rule and test a boundary

Strip the outer whitespace of the proposed quotation. Keep the passage, internal spacing, case and punctuation unchanged. An empty quotation would match every string in Python, so test that condition separately.

```python
def rule(quote, passage):
    """Discard surrounding whitespace but preserve the actual wording."""
    phrase = quote.strip()
    return bool(phrase) and phrase in passage


policy = "Student camera kits may be borrowed for 48 hours."
assert rule(" 48 hours ", policy)
assert not rule("48 HOURS", policy)
assert not rule("    ", policy)
# A valid substring is only one part of the full validator.
assert rule("camera kits", policy)
```

Compare your [starter](starter.py) with [solved.py](solved.py). The assertions above are extra examples. Copy the function alone into `07-citations/starter.py` to reproduce the reference behavior, or keep your own implementation and test it against the same inputs.

```text
python run.py 07 --student
python run.py 07 --student --test
```

The [case file](data/cases.json) covers 4 inputs. The test command also exercises the offline lab. If a case fails, check the input and expected value before changing your rule.

## 3. Check the live SIU result

From campus or the SIU VPN, run `python run.py 07 --live`. Use the private terminal prompt if `SIU_AI_KEY` is unset. Keep keys and raw request headers out of your work.

Check whether the Qwen4 proposal names an ID in `trace` under the question’s `prompt.evidence`. Compare the answer with the actual source text. Look at the decision field to distinguish the model selecting no answer from the program rejecting an unsupported citation. If you make the changed comparison, record whether the model declined or the validator blocked the reply.

## 4. Worked challenge

“How long may I borrow a camera kit?” has a direct answer, 48 hours, from LOAN@1. “How much does a late camera return cost?” calls for “No supported answer.” A quotation of the duration would pass the text check yet establish no fee. Even a topic test can miss that error because both questions discuss cameras. A reviewer has to check the requested quantity and unit.
