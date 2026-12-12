# Series 4, Lab 06 solution. Trace a reranked passage

[Illustrated walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [Worked code](solved.py) · [Series 4](../README.md)

**Use the returned index to identify the source.** An index points into the original shortlist. The displayed rank describes the new order after reranking.

## 1. Reproduce the offline example

Finish the [series setup](../README.md), then open a terminal in `API/labs/series-04-rag`. The commands use `python` from the lab environment. Without activation, replace `python` with `.\.venv\Scripts\python.exe` in PowerShell or `.venv/bin/python` in Linux, WSL or macOS.

```text
python run.py 06 --solved
python run.py 06 --solved --change
```

Read `Index`, `Rank`, `Source` and `Origin` together. The original camera shortlist, ordered by **input position**, is `[LOAN@1, ROOM@1, NOTICE@1]`. The recorded Qwen3 reranker changes the second and third positions.

| Final rank | Original index | Source | Recorded score | Locator |
| --- | --- | --- | --- | --- |
| 1 | 0 | LOAN@1 | 0.999722 | [loans.html](../campus/sources/loans.html), main |
| 2 | 2 | NOTICE@1 | 0.000441 | [notice.html](../campus/sources/notice.html), main |
| 3 | 1 | ROOM@1 | 0.000314 | [rooms.pdf](../campus/sources/rooms.pdf), page 1 |

The new second result has index 2. Reading `ids[2]` produces NOTICE@1. Treating its final rank as a one-based array position would give `ids[1]` and falsely cite the editing suite. The top camera passage supports the answer with “Student camera kits may be borrowed for 48 hours.”

The changed question asks about a video workstation. Its original order is now `[ROOM@1, LOAN@1, NOTICE@1]`. The top score is 0.977167 at index 0. Open page 1 of the PDF to confirm “Reserve an editing suite at the Alder desk.” Index 0 identified a different source in the first request. Preserve a separate input list for each call.

## 2. Implement the rule and test a boundary

[The reranker](../campus/search.py) returns zero-based positions. Python allows negative indexes, so an explicit lower bound matters. There are three candidates and positions 0, 1 and 2 are valid. Position 3 is already outside the list.

```python
def rule(index, ids):
    """Reject negative positions, even though Python permits them in lists."""
    if not 0 <= index < len(ids):
        raise ValueError("The reranker position is outside the candidate list.")
    return ids[index]


ids = ["LOAN@1", "ROOM@1", "NOTICE@1"]
assert rule(2, ids) == "NOTICE@1"
for bad in (-1, 3):
    try:
        rule(bad, ids)
    except ValueError:
        continue
    raise AssertionError("Invalid position accepted")
```

Compare your [starter](starter.py) with [solved.py](solved.py). The assertions above are extra examples. Copy the function alone into `06-rerank/starter.py` to reproduce the reference behavior, or keep your own implementation and test it against the same inputs.

```text
python run.py 06 --student
python run.py 06 --student --test
```

The [case file](data/cases.json) covers 4 inputs. The test command also exercises the offline lab. If a case fails, check the input and expected value before changing your rule.

## 3. Check the live SIU result

From campus or the SIU VPN, run `python run.py 06 --live`. Use the private terminal prompt if `SIU_AI_KEY` is unset. Keep keys and raw request headers out of your work.

Use the ordered inputs from the live search. Record each returned index with its source ID before comparing scores. Inspect the sentence in the winning source. A relevance score ranks candidates for one question. It gives no direct probability that an answer is correct. If a relevant document never enters the shortlist, reranking cannot restore it.

## 4. Worked challenge

Swap the first and last camera IDs on paper. The altered list is `[NOTICE@1, ROOM@1, LOAN@1]`. Reusing index 0 now attaches a media notice to a camera duration. Compare the text or digest saved for the original position with the text at the mapped ID. Reject a mismatch before generating the citation.
