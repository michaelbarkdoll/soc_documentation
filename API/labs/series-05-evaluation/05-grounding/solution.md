# Lab 05 solution · Audit citations, support and refusals

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Series 5](../README.md)

**G2 cites the right passage but the wrong quantity.** The model answer in this synthetic exercise treats the suggested output budget of 4,096 tokens as the size of the context window. Paragraph C2 states 131,072 tokens for the whole context.

## 1. Check each decision

Run `python runner.py 05` from the series directory with the environment active. Open [answers.json](data/answers.json) and compare each answer with the [frozen paragraphs](../01-baseline/baseline/corpus.md). For an answer, the cited ID must be on the given list, the text must copy its first sentence exactly and the ID must answer this question.

| Case | Citation available | Quote supported | Correct overall | Why |
| --- | --- | --- | --- | --- |
| G1 | Yes | Yes | Yes | A1 directly addresses connecting from home. |
| G2 | Yes | No | No | The quoted number differs from C2. |
| G3 | No | No | No | The text resembles B1 but cites an unavailable C2. |
| G4 | Refusal | Refusal | Yes | The collection has no permit sales information. |
| G5 | Yes | Yes | No | A2 gives genuine key advice for a parking question. |
| G6 | Refusal | Refusal | No | E1 could have answered the question. |

G1 and G4 give **2/6** correct overall. Four responses attempted an answer. Of those, **3/4** have a permitted citation and **2/4** have a supported quotation. G4 and G5 are the two intended refusals. Only G4 was refused, so the correct refusal rate is **1/2**. G6 is an unnecessary refusal.

## 2. Repair the support check

The [starter](starter.py) accepts a single matching word. Replace that test with a first-sentence comparison for this exercise.

```python
def supported(quotation, paragraph):
    first, boundary, _ = paragraph.partition(". ")
    expected = first + "." if boundary else paragraph
    return quotation == expected
```

The period followed by a space marks the end of the first sentence in these examples. This simple rule would need review for abbreviations. A truthful paraphrase can fail the exact-copy requirement. A perfect copy can still fail relevance, as G5 shows.

```text
python runner.py 05 --starter
python runner.py 05 --change
python runner.py 05 --check
python -m pytest -q 05-grounding
```

Correcting G2 to **131,072** changes the quote score to **3/4** and the overall result to **3/6**. The citation and refusal results stay fixed. The [full scorer](solved.py) records why G3, G5 and G6 still fail. The [tests](tests/test_05.py) include an ineligible denominator.

## 3. Repair the second unknown

After correcting G2, replace the G5 reply with `NONE` in a working copy. Run `python runner.py 05 --change` again. G5 becomes a correct refusal. Four of six cases pass overall. There are now three attempted answers, two valid citations and two supported quotations. Both answer-only scores become **2/3**. The correct refusal rate improves to **2/2**. A previously supported but irrelevant quote has left the denominator. Restore the G5 fixture before running the original tests.

## 4. Compare live evidence

Run `python runner.py 05 --live` on campus or VPN. Only G2 is sent to Qwen4 with its two paragraphs. A full pass requires this exact response.

> The Qwen4 context window holds 131,072 tokens across the prompt, history and answer. [C2]

Use that target to judge the response you receive. G2 is answerable, so no unknown is eligible for the refusal rate. A failed API call leaves the live trial unscored. Keep the six-case synthetic results in a separate row.
