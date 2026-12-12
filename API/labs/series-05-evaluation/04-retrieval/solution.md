# Lab 04 solution · Measure retrieval before and after reranking

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Series 5](../README.md)

**Reranking improves the average here, but R2 gets worse and R4 remains unsolved.** These figures come from a synthetic exercise. They are useful for checking the arithmetic before measuring the SIU service.

## 1. Recover the reranked positions

From the series directory with the environment active, run `python runner.py 04` and inspect [rankings.json](data/rankings.json). For R1 the initial shortlist is A2, A1, B1, B2. The returned positions are 1, 0, 3, 2. Python position 1 means the second candidate in this particular list. Reading those positions gives A1, A2, B2, B1. The target A1 moves from second to first.

| Case | Target | Initial rank | New rank | Initial reciprocal | New reciprocal |
| --- | --- | ---: | ---: | ---: | ---: |
| R1 | A1 | 2 | 1 | 0.50 | 1.00 |
| R2 | B1 | 1 | 2 | 1.00 | 0.50 |
| R3 | E1 | 4 | 1 | 0.25 | 1.00 |
| R4 | C1 | Missing | Missing | 0.00 | 0.00 |

R5 is a parking question with no correct passage. Exclude it from retrieval scoring. R4 has an answer in the collection, so it counts as a miss. Excluding it would overstate both methods.

## 2. Check both cutoffs

At one, only R2 succeeds before reranking. R1 and R3 succeed afterward. Recall rises from **1/4 to 2/4**. Run `python runner.py 04 --change` for a cutoff of two. R1 and R2 now succeed before, while R1, R2 and R3 succeed after. That is **2/4 to 3/4**.

MRR uses the four-position list in both runs. Divide the sum of reciprocal ranks by four answerable questions.

- Before, (0.50 + 1.00 + 0.25 + 0) / 4 = **0.4375**.
- After, (1.00 + 0.50 + 1.00 + 0) / 4 = **0.6250**.

A change of 0.1875 in the mean does not mean every student got a better answer.

## 3. Implement the score

The [starter](starter.py) gives credit only for first place. Replace its function with the implementation below.

```python
def reciprocal_rank(order, target):
    if target not in order:
        return 0.0
    position = order.index(target) + 1
    return 1 / position
```

Add one because Python counts from zero and the first rank earns 1/1. Run these checks.

```text
python runner.py 04 --starter --change
python runner.py 04 --check
python -m pytest -q 04-retrieval
```

The [worked implementation](solved.py) expects a complete permutation of the shortlist. The [tests](tests/test_04.py) reject missing, repeated and invalid indices. A partial return cannot support the same paired comparison.

## 4. Raise the cutoff to four

Three of four targets appear somewhere in each list, so recall at four is **3/4 before and after**. R4 lacks C1. Reordering existing candidates cannot insert C1. I would test a larger candidate pool or different query representation next.

## 5. Find the live target

Run `python runner.py 04 --live` on campus or VPN. The client uses Qwen3 embeddings to retrieve four candidates for the apartment question and sends only those candidates for reranking. Score A1 in both orders. If A1 is absent from the full shortlist, the reciprocal rank is zero for that completed query. A failed embedding or incomplete ranking leaves the trial unscored. Keep this one live pair separate from the four fictional comparisons.
