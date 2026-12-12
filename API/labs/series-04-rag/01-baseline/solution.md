# Series 4, Lab 01 solution. Measure unaided answers

[Illustrated walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [Worked code](solved.py) · [Series 4](../README.md)

**One correct phrase in two replies gives a 50% baseline.** The program can count matching words without knowing whether Qwen4 saw a policy. Keep the trusted answers on the grading side of this experiment.

## 1. Reproduce the offline example

Finish the [series setup](../README.md), then open a terminal in `API/labs/series-04-rag`. The commands use `python` from the lab environment. Without activation, replace `python` with `.\.venv\Scripts\python.exe` in PowerShell or `.venv/bin/python` in Linux, WSL or macOS.

```text
python run.py 01 --solved
python run.py 01 --solved --change
```

Read the first two entries in [the development questions](../campus/dev.json) and look up their answers in the first edition of the Juniper Ridge College handbook. The changed run adds question C. These replies come from [authored offline fixtures](../campus/fixtures.json), so they measure the scoring rule. A live baseline requires a separate model run.

| Case | Evidence for grading | Offline reply | Phrase score |
| --- | --- | --- | --- |
| A. Camera loan | [LOAN@1](../campus/sources/loans.html) says 48 hours. | 24 hours | 0 |
| B. Video workstation | [ROOM@1, page 1](../campus/sources/rooms.pdf) names the Alder desk. | Alder desk | 1 |
| C. Shuttle stop | [BUS@1, paragraph 1](../campus/sources/shuttle.md) names Fern Gate. | I do not know. | 0 |

The first two scores sum to 1. Divide by 2 to get 0.5. After adding C, divide that same 1 by 3 to get about 0.333. The extra question changes the denominator. A reader should also distinguish a wrong duration from an honest refusal.

For a separate practice set, ask where students return a camera kit (Juniper Hall, LOAN@1), what they bring to collect a key (campus card, ROOM@1) and what weekend parking costs (no supporting policy). The last item needs a refusal check. Leave it out of the phrase-match average for answerable questions.

## 2. Implement the rule and test a boundary

`casefold()` makes capitalization comparable. Splitting on whitespace and joining with one space removes accidental tabs and repeated spaces. Require a nonempty reference because every string contains the empty string.

```python
def rule(answer, expected):
    """Ignore case and whitespace, while rejecting a blank reference."""
    reference = " ".join(expected.casefold().split())
    response = " ".join(answer.casefold().split())
    return bool(reference) and reference in response


assert rule("Return it within 48   HOURS.", "48 hours")
assert not rule("24 hours", "48 hours")
assert not rule("Anything", "  ")
# A matching phrase can still occur in a bad answer.
assert rule("A kit costs 48 hours of service.", "48 hours")
assert rule("Bring both batteries.", "both batteries")
```

Compare your [starter](starter.py) with [solved.py](solved.py). The assertions above are extra examples. Copy the function alone into `01-baseline/starter.py` to reproduce the reference behavior, or keep your own implementation and test it against the same inputs.

```text
python run.py 01 --student
python run.py 01 --student --test
```

The [case file](data/cases.json) covers 4 inputs. The test command also exercises the offline lab. If a case fails, check the input and expected value before changing your rule.

## 3. Check the live SIU result

From campus or the SIU VPN, run `python run.py 01 --live`. Use the private terminal prompt if `SIU_AI_KEY` is unset. Keep keys and raw request headers out of your work.

Check [the baseline function](../engine.py) before calling Qwen4. It sends only question IDs and text with a request for short replies. Neither the answer phrases nor the handbook travel with the questions. Record the matches and refusals you actually receive. “Do not return it after 48 hours” contains the phrase but leaves the precise return obligation to interpretation. Compare the meaning against the policy separately.

## 4. Worked challenge

My question is “Which accessories must I return with a camera kit?” The second sentence of LOAN@1 requires **both batteries and the original charging cable**. “Bring both batteries” earns a phrase hit if the reference is only “both batteries.” It omits the cable, so I would mark the answer incomplete. The last assertion demonstrates why one short phrase cannot prove completeness.
