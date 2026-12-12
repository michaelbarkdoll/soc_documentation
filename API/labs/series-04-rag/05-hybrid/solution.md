# Series 4, Lab 05 solution. Compare three search methods

[Illustrated walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [Worked code](solved.py) · [Series 4](../README.md)

**Keyword search misses the workstation at rank 1. Dense and hybrid search both find it.** A second result raises keyword recall because the right source already occupied second place.

## 1. Reproduce the offline example

Finish the [series setup](../README.md), then open a terminal in `API/labs/series-04-rag`. The commands use `python` from the lab environment. Without activation, replace `python` with `.\.venv\Scripts\python.exe` in PowerShell or `.venv/bin/python` in Linux, WSL or macOS.

```text
python run.py 05 --solved
python run.py 05 --solved --change
```

Use [the first three development queries](../campus/dev.json) without changing their wording. Each has one reference source. For that case, recall at k is 1 when the first k positions contain the reference and 0 otherwise. Average the three values to compare methods.

| Query | Reference | First two by keyword | First two by dense search | First two by hybrid search |
| --- | --- | --- | --- | --- |
| Camera | LOAN@1 | LOAN@1, ROOM@1 | LOAN@1, ROOM@1 | LOAN@1, ROOM@1 |
| Workstation | ROOM@1 | LOAN@1, ROOM@1 | ROOM@1, LOAN@1 | ROOM@1, LOAN@1 |
| Shuttle | BUS@1 | BUS@1, LOAN@1 | BUS@1, NOTICE@1 | BUS@1, NOTICE@1 |

For the first result only, keyword recall is (1 + 0 + 1) / 3 = 0.667 after rounding. Both other methods score 1. At two results all three methods score 1.

Look closely at “Where can I book a video workstation?” The [PDF](../campus/sources/rooms.pdf) says “Reserve an editing suite at the Alder desk.” None of the remaining search terms matches the policy vocabulary. The tied keyword scores leave the camera source first in manifest order. The recorded SIU vectors put the room first.

Hybrid search uses reciprocal rank fusion. The room ranks second by word and first by vector. Its score is 1/62 + 1/61, about 0.032522. The camera has the reverse positions and exactly the same sum. [The tie rule](../campus/search.py) favors the better dense rank. ROOM@1 wins.

## 2. Implement the rule and test a boundary

Each list starts at rank 1. Add 60 inside each denominator, take the two reciprocals and add them. Keep the full value until display. Raw keyword counts and vector similarities use different units. Their ranks share one scale.

```python
def rule(keyword_rank, dense_rank):
    """The first place in either list has rank 1. Both lists have equal weight."""
    if keyword_rank < 1 or dense_rank < 1:
        raise ValueError("Ranks start at 1.")
    return 1 / (60 + keyword_rank) + 1 / (60 + dense_rank)


assert rule(1, 2) == rule(2, 1)
assert rule(2, 2) > rule(1, 4)
try:
    rule(0, 1)
except ValueError:
    pass
else:
    raise AssertionError("Rank zero should be invalid.")
```

Compare your [starter](starter.py) with [solved.py](solved.py). The assertions above are extra examples. Copy the function alone into `05-hybrid/starter.py` to reproduce the reference behavior, or keep your own implementation and test it against the same inputs.

```text
python run.py 05 --student
python run.py 05 --student --test
```

The [case file](data/cases.json) covers 5 inputs. The test command also exercises the offline lab. If a case fails, check the input and expected value before changing your rule.

## 3. Check the live SIU result

From campus or the SIU VPN, run `python run.py 05 --live`. Use the private terminal prompt if `SIU_AI_KEY` is unset. Keep keys and raw request headers out of your work.

Inspect the Qwen3 ranking for the workstation question. Find `keyword_rank`, `dense_rank` and `fusion` in its retrieval trace. Recompute the winner using the two ranks. A larger cutoff can recover missed evidence but it also consumes more of the answer writer’s context. I would first check how often extra passages introduce irrelevant details.

## 4. Worked challenge

Ranks 1 and 4 yield 1/61 + 1/64 = 0.032018 after rounding. Ranks 2 and 2 yield 2/62 = 0.032258. The second candidate wins by about 0.000240. Here consistent second place outweighs one first and one fourth. Three queries are too few to establish that this method will always perform best.
