# Lab 06 solution. Retrieve, rerank and cite courses

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**The returned position refers to the shortlist.** In both offline examples, the best evidence begins in the second shortlisted record. Returning the first record unchanged produces a plausible but incorrect citation.

## 1. Reproduce a toy score

The [offline vectors](data/vectors.json) are deliberately small teaching examples. The SQL query uses `[1, 0, 0]`. For CS320 the vector is `[1, 0.9, 0.1]`. Divide the dot product by the product of vector lengths. The result is `1 / sqrt(1.82)`, approximately 0.741. For CS210 the result is `0.8 / sqrt(1.32)`, approximately 0.696.

The higher offline similarity puts CS320 first. With a shortlist of one, CS210 would disappear before reranking. The exercise keeps three.

## 2. Use the returned order

Read [the ranking fixtures](data/cases.json). The first number in each pair selects a position in the existing shortlist. Keep the validation in `reorder` and replace its final return statement.

```python
return [shortlist[index][0] for index in positions]
```

Each shortlist entry is a pair containing a document and its cosine score. The first index selects a pair. The second index, zero, takes the document. The reranker gives a separate score for a different comparison, so avoid adding its score to cosine similarity.

| Question | Shortlist at positions 0, 1, 2 | Returned positions | First citation |
| --- | --- | --- | --- |
| SQL joins | CS320, CS210, CS201 | 1, 0, 2 | CS210 |
| Enrollment chart | ART100, CS320, CS301 | 1, 0, 2 | CS320 |

The [catalog](data/catalog.md) gives exact evidence for each. CS210 begins “Write a SQL query to join two database tables.” CS320 begins “Plot a chart comparing enrollment across terms.” Both questions lose their correct course when the first candidate alone survives.

## 3. Prevent an invalid citation

In **Error**, position 3 would require a fourth candidate. Sorting the returned positions should give exactly `[0, 1, 2]`. This check catches missing, repeated, negative and out-of-range positions. The code also rejects non-integer indices and non-finite scores.

The live path sends the question and six descriptions in one [SIU embedding request](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md). It sends three records to the [SIU reranker](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-reranker-4b.md). Live order and scores may differ from the toy values. The program quotes the local document so a reader can audit the selection.

## Check your own work

Use the activated environment in `API/labs/series-03-langchain`. Run these commands after saving `06-search/starter.py`. The first three exercise your edits. The last command checks the supplied reference and its browser forms.

```text
python run.py 06 --starter
python run.py 06 --starter --case change
python run.py 06 --starter --case error
python verify.py --lab 06 --ui
```
