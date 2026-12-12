# Lab 01 solution · Reproduce the knowledge assistant

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Series 5](../README.md)

**I would hold the revision for further testing.** All five familiar questions pass. Two small changes expose two ways to send someone to the wrong place. This is a finding about the local reference search, before any new model call.

## 1. Reproduce the five answers

Use the activated environment in the series directory. The first command runs the original 12 regression tests, preserved as [checks.py](baseline/checks.py) to keep them separate from the series tests. The next two run the unchanged [Lab 05 source](baseline/lab.py) over its [12 paragraphs](baseline/corpus.md).

```text
python 01-baseline/baseline/checks.py
python runner.py 01
python runner.py 01 --change
```

The reference bundle comes from `API/labs/05-knowledge` at revision `04f0576`. The series tests check the search and corpus hashes with line endings normalized. Neither the first nor the changed exercise needs the older repository or an API key.

| Question | Expected | Selected | Penalty |
| --- | --- | --- | ---: |
| Connect from home | A1 | A1 | 0 |
| Reasoning settings | C1 | C1 | 0 |
| List models | B1 | B1 | 0 |
| HTTP 429 | E1 | E1 | 0 |
| Buy a parking pass | NONE | NONE | 0 |
| Buy a parking pass on campus | NONE | A1 | 5 |
| Access from an apartment | A1 | A2 | 3 |

The last two rows come from [development.json](data/development.json). I use those for debugging. I cannot later present them as an independent release test.

## 2. Explain the two errors

For “Where can I buy a parking pass?” the top similarity is zero. A1 appears first because of a tie. The final overlap check finds no shared content word, so the program returns NONE. Adding “on campus” gives A1 a match on **campus**. A1 explains network access. It says nothing about buying a permit.

For “I need access from my apartment.” the word **access** points to A2, about API keys. Our scenario specifies someone who already has a key and needs to connect from home. That makes A1 the intended passage. A1 was on the shortlist, just behind A2. In a real conversation I would ask whether the person needs credentials or a network connection.

## 3. Apply the risk rubric

My rubric gives the highest penalty to inventing an answer beyond the collection. A wrong passage for an answerable request also wastes time. Asking a student to seek help is less serious here. Those are classroom weights, open to revision before a new evaluation.

Replace `cost` in [starter.py](starter.py) with this version.

```python
def cost(reference, selected):
    if selected == reference:
        return 0
    if reference == "NONE":
        return 5
    if selected == "NONE":
        return 1
    return 3
```

Checking agreement first protects a correct refusal. A single error counter would give 2 points. The weighted rule gives 5 + 3 = **8 risk points**. Exact agreement drops from 5/5 to **5/7**. The count of false answers on unknowns is one out of two.

```text
python runner.py 01 --starter --change
python runner.py 01 --check
python -m pytest -q 01-baseline
```

Look for `Original Match` and `Changed Match`. The comparison covers the displayed examples. The [tests](tests/test_01.py) also exercise failure handling and a simulated gateway. Compare the complete [worked implementation](solved.py).

## 4. Test the penalty change

Raising an unnecessary refusal from 1 point to 2 changes none of the seven rows. All five answerable requests received a passage. I would add the pair `("A1", "NONE")` for a home question and verify that this pair alone moves from 1 to 2. If included as an eighth case, the total moves from 9 to 10.

## 5. Keep live evidence separate

With campus or VPN access, run `python runner.py 01 --live` once. This uses the original embedding search, reranking and passage selection for the home question. Record whether A1 made the shortlist, where it ranked and the final selection. A completed correct trial earns 1/1. A completed wrong selection earns 0/1. An interrupted request has no score. Keep the 5/7 offline result in its own row.
