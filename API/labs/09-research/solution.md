# Lab 09 solution · Multi-agent research assistant

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**Does caching always save time?** A warm cache helped repeated requests in one study. A cold cache slowed down distinct requests in another. Follow the evidence through the program, then write a check that catches a reversed numerical claim even when both values occur in the source.

[Study cards](studies.json) · [Starter tests](test_lab.py)

## Check the evidence trail

From `API/labs`, run `python3 run.py 09 --web` or `py -3 run.py 09 --web` on Windows. The assistant uses separate workflow stages. In offline mode the planner matches words, the retriever ranks term-count vectors, the reviewer uses a fixed caution and the writer quotes source cards. A live supported request normally uses embedding, reranking and two Qwen4 generations. Keep the offline example separate from any model responses you collect.

For the default question about caching, latency and freshness, record the following.

1. Plan requires S1, S2 and S3. S1 and S3 examine different query patterns. S2 adds a separate outcome.
2. The **offline** order is S8, S1, S2, S3, S5, S4, S6, S7. A window-resize study shares the word latency but fails the topic test. The analyst keeps S1 from the first two cards. Recall at two is 1/3.
3. The first coverage check reports S2 and S3 missing. The second uses all eight entries in the saved ranking, admits S1, S2 and S3 and verifies the exact findings and limitations. Final coverage is 3/3. At most one expansion is possible.
4. If a final check fails, withhold the report. If the source set passes but the generated **draft** fails its reference or number checks, quote the checked evidence directly. These are separate decisions.
5. In a live run, reranker indices refer to the five-item shortlist. For example, in the supplied fake provider test, original card indices 0–4 give S1–S5. Reranker order 1, 2, 0, 3, 4 moves S2 then S3 ahead of S1. The lookup is `cards[shortlist[local]]`. A score from one model cannot be compared numerically with another model’s cosine score.

## Five-question evaluation

This table is additional to the default trace. Reproduce it with the exact text shown. Identify the correct answer set independently before inspecting Plan. Use “undefined” when the correct answer set is empty.

| Question | Human reference | Initial IDs | Recall at two | Final evidence and interpretation |
| --- | --- | --- | --- | --- |
| Does a cache always reduce latency? | S1, S3 | S3, S1 | 2/2 | 2/2. The cold case refutes “always.” |
| How does reranking affect speed and quality? | S4, S5 | S4, S7 | 1/2 | 2/2 after expansion. Top relevance improves, median response time grows. |
| Does caching improve student grades? | None | No search | Undefined | Correct abstention. |
| Do warm buffers shorten turnaround? | Outside the declared vocabulary | No search | Undefined | The vocabulary misses a possible caching question. Ask the user to clarify what a buffer means. |
| Does caching reduce the latency of a window resize? | None | S8, S5 | Undefined | False match. The planner requests S1 and S3 and eventually returns both. Neither tested window resizing. |

For the final row the automated planner’s own metrics would read 0/2 then 2/2. That apparent success measures compliance with a flawed plan. Write your own reference set before the run. Otherwise the planner gets to decide what counts as a correct answer to its own question.

## Detect a reversed claim

Read S1, then try the claim “Median latency rose from 260 ms to 840 ms [S1].” The baseline tests membership of IDs and numbers across a whole report. Reversing the numbers does not change these sets. In a copy of `09-research/lab.py` add the following code after `audit_draft`. Keep the baseline function and test. This new check takes one sentence and a single finding string. A wrapper selects that finding using the citation and the set of accepted evidence. Unclear comparisons go to human review.

```python
CHANGE = re.compile(
    r"\bfrom\s+(\d+(?:\.\d+)?)\s*([a-z%]*)\s+to\s+"
    r"(\d+(?:\.\d+)?)(?:\s*(ms|s|mb|gb|%)(?![a-z]))?(?![\d.]\d)",
    re.I,
)

def check_direction(sentence, finding):
    claim, source = CHANGE.findall(sentence), CHANGE.findall(finding)
    if len(claim) != 1 or len(source) != 1:
        return "needs review"
    left, right = claim[0], source[0]
    if left[0::2] == right[0::2][::-1] and right[0] != right[2]:
        return "reversal"
    if left[0::2] != right[0::2]:
        return "different values"
    if left[1::2] != right[1::2]:
        return "changed units"
    return "matches ordered values"

def check_cited(sentence, evidence):
    refs = re.findall(r"\[(S\d+)\]", sentence)
    if len(refs) != 1:
        return "needs review"
    by_id = {row["ID"]: row["finding"] for row in evidence}
    if refs[0] not in by_id:
        return "unknown citation"
    return check_direction(sentence, by_id[refs[0]])
```

Production use would need better unit parsing. This exercise recognizes the explicit “from X to Y” form on the supplied cards, with a small second-unit vocabulary. It cannot prove causality, identify swapped experimental conditions or even catch a misleading verb when the numbers stay in the right order. For example, “In a cold cache [S1] median latency fell from 840 ms to 260 ms” passes the direction check but misstates the workload. Ask for a human review before accepting a report.

Save the following as `test_direction.py` beside that copy. In that folder run `python3 -m unittest -v` on macOS/Linux or `py -3 -m unittest -v` on Windows.

```python
import unittest
import lab

class Direction(unittest.TestCase):
    def test_cases(self):
        rows = lab.run(None, lab.DEFAULT)["Evidence"]
        cases = [
            ("[S1] Median latency fell from 840 ms to 260 ms.", "matches ordered values"),
            ("[S1] Median latency rose from 260 ms to 840 ms.", "reversal"),
            ("[S1] Median latency fell from 840 s to 260 s.", "changed units"),
            ("[S3] Median latency fell from 840 ms to 260 ms.", "different values"),
            ("[S4] Median latency fell from 840 ms to 260 ms.", "unknown citation"),
            ("[S1] Repeated queries were faster.", "needs review"),
        ]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(lab.check_cited(text, rows), expected)

    def test_original_checker_blind_spot(self):
        card = lab.load_cards()[0]
        evidence = [{"ID": "S1", "finding": card["finding"],
                     "limitation": card["limit"]}]
        text = "[S1] Median latency rose from 260 ms to 840 ms."
        self.assertFalse(any(lab.audit_draft(text, evidence).values()))
        self.assertEqual(lab.check_cited(text, evidence), "reversal")
```

You should see ten tests pass, including the original test that demonstrates why the old checker misses a reversal. Keeping both tests lets you reproduce the original failure and show which decision changed.

## Example cited report

For the fictional warm cache, median latency fell from 840 ms to 260 ms over 120 repeated queries [S1]. Distinct requests were excluded. In the cold experiment, 120 distinct queries took 860 ms at the median versus 810 ms without the cache [S3]. A simulated update produced 9 stale answers per 100 cached requests and 0 per 100 direct lookups [S2]. The update exceeded the size of a normal correction. A team should measure its own repeat rate and acceptable staleness before adopting caching. The cards cannot predict the benefit for a new workload.

Classify a hypothetical statement such as “Caching always improves performance [S1]” as contradicted by S3. “Caching improved grades [S1]” is unverified. An accurate condition-specific numeric quote is supported. For each judgment, record the card ID, the claim and the exact condition that supports or contradicts it.

## Optional extension. What if two experiments disagree?

Save this as `conflict.py` beside `lab.py`. Run `python3 conflict.py` or `py -3 conflict.py` on Windows. It creates two extra cards in memory. Both report a repeat of the same warm-cache experiment. I chose four reference IDs for the question before running retrieval, independently of the planner.

```python
import lab

question = "Does a cache always reduce latency?"
reference = {"S1", "S3", "S9", "S10"}
cards = lab.load_cards()
for study, end in [("S9", 260), ("S10", 900)]:
    cards.append({
        "id": study, "topic": "cache", "facet": "latency",
        "title": "Warm cache replication",
        "finding": f"With a warm cache, median latency went from 840 ms to {end} ms.",
        "limit": "One run of the same 120 repeated queries."
    })
ranked = lab.retriever(None, question, cards)
for width in (2, len(cards)):
    found = {row["ID"] for row in ranked[:width]} & reference
    print(width, sorted(found), len(found) / len(reference))
```

At width two, at most half of the four required cards can appear. Expanding once to all ten finds all four. Even perfect coverage cannot resolve the conflict. S9 reports a decrease of 580 ms and S10 an increase of 60 ms. I would inspect the measurement procedure and ask for repetitions under controlled load before drawing a conclusion.
