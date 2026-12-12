# Series 4, Lab 03 solution. Choose passage boundaries

[Illustrated walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [Worked code](solved.py) · [Series 4](../README.md)

**An eight-word passage ends at 48. The next word supplies the unit.** Increasing overlap lets a short passage carry the full fact, but the best vector match can still miss the unit.

## 1. Reproduce the offline example

Finish the [series setup](../README.md), then open a terminal in `API/labs/series-04-rag`. The commands use `python` from the lab environment. Without activation, replace `python` with `.\.venv\Scripts\python.exe` in PowerShell or `.venv/bin/python` in Linux, WSL or macOS.

```text
python run.py 03 --solved
python run.py 03 --solved --change
```

Number the 24 words in [LOAN@1](../campus/sources/loans.html) starting at 1. The first sentence reads “Student camera kits may be borrowed for 48 hours.” The number is word 8 and the unit is word 9. A span covers the full answer only when it includes both positions.

| Size in words | Overlap | Stride | Inclusive spans | Complete spans |
| --- | --- | --- | --- | --- |
| 8 | 0 | 8 | 1–8, 9–16, 17–24 | None |
| 16 | 0 | 16 | 1–16, 17–24 | 1–16 |
| 8 | 4 | 4 | 1–8, 5–12, 9–16, 13–20, 17–24 | 5–12 |
| 16 | 4 | 12 | 1–16, 13–24 | 1–16 |

Zero overlap produces five chunks across the two sizes. One contains “48 hours”. Four words of overlap produce seven chunks and two complete spans. The program [stops at the final word](../campus/handbook.py) even when the last span is shorter than the target size.

In the recorded Qwen3 example, words 1–8 have cosine similarity 0.7712 and words 5–12 have 0.5899. Cosine compares the directions of the question and passage vectors. The preferred short passage mentions the camera, yet its last word is the number alone. The 16-word span starting at 1 scores 0.7914 and keeps the full fact. For this question I would choose that longer span and check other questions before adopting the setting.

## 2. Implement the rule and test a boundary

The stride is the number of new positions between starts. If the overlap equals the size, the next passage starts at the same place. A negative overlap introduces a gap. Reject both cases.

```python
def rule(size, overlap):
    """Require forward progress with no gap between consecutive windows."""
    if not 0 <= overlap < size:
        raise ValueError("Overlap must be at least zero and smaller than the window.")
    return size - overlap


assert rule(16, 4) == 12
assert rule(10, 2) == 8
try:
    rule(8, 8)
except ValueError:
    pass
else:
    raise AssertionError("A full overlap would stall the window.")
```

Compare your [starter](starter.py) with [solved.py](solved.py). The assertions above are extra examples. Copy the function alone into `03-chunks/starter.py` to reproduce the reference behavior, or keep your own implementation and test it against the same inputs.

```text
python run.py 03 --student
python run.py 03 --student --test
```

The [case file](data/cases.json) covers 5 inputs. The test command also exercises the offline lab. If a case fails, check the input and expected value before changing your rule.

## 3. Check the live SIU result

From campus or the SIU VPN, run `python run.py 03 --live`. Use the private terminal prompt if `SIU_AI_KEY` is unset. Keep keys and raw request headers out of your work.

The [vector client](../campus/search.py) uses SIU Qwen3 embeddings for the supplied text and question in live mode. Compare the top span of each size with its words. Record the cosine and phrase coverage separately. The offline vectors correspond to exact text, so restore the original passages before trying to reproduce the stored results.

## 4. Worked challenge

At size 10 with overlap 2, the stride is 8. The starts are 1, 9 and 17. The inclusive spans are 1–10, 9–18 and 17–24. Only the first includes both words 8 and 9. Although the second starts at “hours.”, it omits the number.
