# Lab 03 solution · Semantic search engine

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**For the home-access question, choose `vpn.1`.** It explains how to connect off campus. The leading keyword result, `center.1`, contains the exact phrase “university resources” but offers a list of equipment to borrow.

From `API/labs`, run `py -3 run.py 03 --web` on Windows or `python3 run.py 03 --web` on macOS or Linux. Open the address printed in the terminal. These examples work offline.

## 1. Trace the first two results

Open the [campus handbook](corpus.json) alongside [the ranking code](lab.py). Select **Run experiment**.

Five documents each contribute two paragraphs. A result such as `vpn.1` is the first paragraph of document `vpn`. The default question “How do I use university resources from home?” aims at remote access.

- The `terms` function lowercases the question, splits it into words and drops common words in `STOP`. The remaining words are university, resources and home. The keyword vocabulary has 98 dimensions, all fitted to passage text. “Home” is absent. “University” and “resources” appear together in both learning-center passages. With 10 chunks and document frequency 2, each weight is `1 + ln(11/3) ≈ 2.2993`. More common terms have smaller weights. The shorter normalized match `center.1` scores 0.3720, followed by `center.2` at 0.3554. The first lends equipment, so it misses the point of the question.
- The five hand-built dimensions include a remote group containing home, VPN and tunnel. The question points along that dimension. Both VPN passages score 1.0. The tie breaks by chunk ID, so `vpn.1` precedes `vpn.2`. The first explains how to start a VPN off campus. The second describes a disconnection.
- Do not compare 1.0 and 0.3720 as probabilities. The models represent different features. Read the leading passage to establish whether it answers the question.

## 2. Check the vector calculation

For `[3, 4]` and `[6, 8]` the dot product is 18 + 32 = 50. Their lengths are 5 and 10. Dividing gives 1, so the directions match. Orthogonal unit vectors give 0. The lab explicitly returns 0 for a zero-length vector so it can discard unsupported local matches.

The following standalone Python check uses the same calculation for these nonzero vectors.

```python
from math import hypot

a, b = [3, 4], [6, 8]
dot = sum(x * y for x, y in zip(a, b))
similarity = dot / (hypot(*a) * hypot(*b))
print(dot, hypot(*a), hypot(*b), similarity)
# 50 5.0 10.0 1.0
```

## 3. Score the five fixed questions

Use the first matching **document** in the entire ranking, allowing either paragraph. For a target first found in position `r`, use `1 / r`. A miss contributes zero and stays in the denominator. A keyword miss can still have search results if those results all come from other documents. These are example ranks for the five fixed questions, with the live column taken from the recorded SIU run.

| Target | Keyword | Hand-built | Qwen3 embedding example |
| --- | ---: | ---: | ---: |
| vpn | Miss | 1 | 3 |
| print | Miss | 1 | 1 |
| books | Miss | 1 | 1 |
| center | 1 | 1 | 1 |
| git | Miss | 1 | 1 |
| First place | 1/5 | 5/5 | 4/5 |
| Mean reciprocal rank | 0.200 | 1.000 | 0.867 |

The keyword mean is `(0 + 0 + 0 + 1 + 0) / 5 = 0.2`. The live mean is `(1/3 + 1 + 1 + 1 + 1) / 5`. The offline concept dictionary contains wording selected from this tiny exercise. It therefore has an advantage on these examples. No general ranking of methods follows.

**Wording trials.** “How can I connect to the VPN?” puts `vpn.2` ahead of `vpn.1` for keyword search, while concepts still put `vpn.1` first. “I need access from my apartment.” finds `vpn.1` through “access” in the keyword index and “apartment” in the remote concept group. A related word can work even when the exact query word is absent from a passage.

## 4. Test two fresh questions

Before searching, I chose the document that should answer each question. I kept this pair separate from the five built-in questions.

| Question | Label | Keyword first hit | Concept first hit |
| --- | --- | --- | --- |
| Who lends headphones? | center | center.1 at 1 | Miss |
| May I extend my textbook loan? | books | books.1 at 1 | books.1 at 1 |

The two-query keyword mean is `(1 + 1) / 2 = 1`. The concept mean is `(0 + 1) / 2 = 0.5`. The built-in headline still uses five questions. To inspect deeper results in a working copy, expand the slice in `summarize` from three to ten. Offline, the ranker drops zero scores. A query can return fewer than ten matches even after this change.

## 5. Decide when to withhold an answer

“Where can I buy printer ink for my home?” produces `print.1` first in both offline methods. The passage explains releasing a print job. It never provides a vendor or purchasing process. A reasonable display rule is to withhold an answer to a purchasing question unless a candidate supplies purchase instructions. A simple literal check for “buy” could reject a useful passage saying “order supplies.” I would try both phrasings on fresh purchasing questions before adopting that rule.

**My recommendation.** Use the concept groups for the familiar remote-access wording, while keeping a keyword search available for specific items such as headphones. Validate each passage before displaying an answer. With only two new questions, the next step is to collect a larger independent set that includes questions with no answer.

**Live scope.** One SIU embedding call handles the five known questions and ten passages. A new query adds one more vector to that batch. Reuse comparable representation dimensions within each method. Never infer a live result from the offline concept score.

## Check your result

From `API/labs`, run `py -3 run.py 03 --test` on Windows or `python3 run.py 03 --test` on macOS or Linux. Expect seven passing tests. Verify that changing the search box changes your search results while leaving the five fixed questions and their scores intact.
