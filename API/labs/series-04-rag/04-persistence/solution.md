# Series 4, Lab 04 solution. Reopen a local Chroma index

[Illustrated walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [Worked code](solved.py) · [Series 4](../README.md)

**A count of four does not prove compatibility.** The local index can contain the right number of records yet describe vectors from a different model or an earlier edition.

## 1. Reproduce the offline example

Finish the [series setup](../README.md), then open a terminal in `API/labs/series-04-rag`. The commands use `python` from the lab environment. Without activation, replace `python` with `.\.venv\Scripts\python.exe` in PowerShell or `.venv/bin/python` in Linux, WSL or macOS.

```text
python run.py 04 --solved
python run.py 04 --solved --change
```

Look in [the persistence experiment](../engine.py) for the two separate `local_db` blocks. The first creates a Chroma collection with precomputed embeddings, source metadata and a configuration. It closes the client. The next block opens a client on the same disk path, reads the stored settings and checks them before querying.

| Offline run | Stored dimensions | Requested dimensions | Rebuilt | Reopened count |
| --- | --- | --- | --- | --- |
| First | 2560 | 2560 | no | 4 |
| Change | 2561 | 2560 | yes | 4 |

Both runs use `Qwen3-Embedding-4B` and handbook revision 1. The changed run deliberately alters the *metadata* in its isolated collection. It leaves the actual 2,560-value vectors intact. Once the mismatch triggers a rebuild, the final Dimensions field again reports 2560. Look in the trace for the original `stored` and `current` tuples.

The offline collections live under `.s04/04/offline/chroma`. The two runs use different collection names. Each demonstrates closing and reopening within a single experiment. The first retrieved loan record points to [loans.html](../campus/sources/loans.html), main text. Check the ID as well as the count.

[The storage code](../campus/search.py) explicitly sets `embedding_function=None` when creating and reopening collections. It supplies numeric vectors to the query. That keeps embedding choice separate from local storage.

## 2. Implement the rule and test a boundary

A tuple compares field by field in order. Reusing a collection requires all three values to agree. Comparing only width would silently allow other models with equally long vectors.

```python
def rule(stored, current):
    """Compare the entire tuple, including the revision."""
    return stored == current


old = ("Qwen3-Embedding-4B", 2560, 1)
assert rule(old, old)
assert not rule(old, ("another-model", 2560, 1))
assert not rule(old, ("Qwen3-Embedding-4B", 2560, 2))
```

Compare your [starter](starter.py) with [solved.py](solved.py). The assertions above are extra examples. Copy the function alone into `04-persistence/starter.py` to reproduce the reference behavior, or keep your own implementation and test it against the same inputs.

```text
python run.py 04 --student
python run.py 04 --student --test
```

The [case file](data/cases.json) covers 4 inputs. The test command also exercises the offline lab. If a case fails, check the input and expected value before changing your rule.

## 3. Check the live SIU result

From campus or the SIU VPN, run `python run.py 04 --live`. Use the private terminal prompt if `SIU_AI_KEY` is unset. Keep keys and raw request headers out of your work.

Use the SIU embeddings and verify the stored width against the query width after reopening. Check one source ID, file and locator. Your live index lives under `.s04/04/live/chroma`. The model call prepares vectors, while Chroma handles the local disk operations. A live gateway error should never trigger a switch to a default external embedder.

## 4. Worked challenge

The last assertion changes only revision 1 to revision 2. The answer is False. In a service, I would keep the last verified collection while building its replacement under a separate name. I would check the signature, active IDs and representative queries after reopening, then switch readers to the new collection only after those checks pass. This is a proposed deployment design beyond the classroom rebuild.
