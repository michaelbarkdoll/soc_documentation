# Lab 02 solution · Label questions and protect the split

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Series 5](../README.md)

**Keep both versions of the apartment and home question in development.** A useful check asks whether two questions require the same underlying fact. A different sentence can still reveal the answer to the test.

## 1. Decide what counts as an answer

I use only the [frozen collection](../01-baseline/baseline/corpus.md). The speaker in D2 already has a key. An apartment means an off-campus home. When the collection cannot answer the question, my label is NONE, even if an answer might exist on another SIU page.

Read [questions.json](data/questions.json) before opening [labels.json](data/labels.json). Record D1 through D6 and freeze the labeling rule before trying H1 through H4. The reviews in the file are simulated examples for practice. For a project, have another person label the same questions independently and identify which decisions required discussion.

| Questions | Family | Final label | Evidence |
| --- | --- | --- | --- |
| D1, D2 | remote | A1 | A person connecting from home needs the VPN. |
| D3, D4 | parking | NONE | No passage describes permit sales. |
| D5, D6 | models | B1 | This paragraph gives the model listing request. |
| H1, H2 | endpoint | B2 | Both questions seek the versioned base URL. |
| H3, H4 | transit | NONE | The collection contains no bus schedules. |

D2 and D4 are disputed. D2’s first reviewer chose A2 because it mentions access. A2 is about getting a key. D4’s first reviewer chose A1 because it mentions campus. Neither selected passage resolves the stated question. The initial reviews agree on (10 − 2) / 10 = **8/10**. Four final labels are NONE. Agreement measures reviewer consistency. Both reviewers could still make the same mistake.

## 2. Demonstrate the leak

Run these from the series folder with the environment active.

```text
python runner.py 02
python runner.py 02 --change
python runner.py 02 --starter --change
```

The first run has six development rows, four held rows and no shared family. Moving D2 to the held group creates two groups of five. D1 remains in development, so both contain **remote**. The correct status is **Block**. The exact-text starter misses this because the strings differ. Review agreement remains 8/10 because no label changed.

In [starter.py](starter.py), replace `shared_families` as follows.

```python
def shared_families(dev, held):
    seen = {row["family"] for row in dev}
    reserved = {row["family"] for row in held}
    return seen & reserved
```

A set keeps each family once. Intersection returns only names present on both sides.

```text
python runner.py 02 --check
python -m pytest -q 02-labels
```

Both reports should match. See the [implementation](solved.py) and [tests](tests/test_02.py). The ordinary run reads the original file again, so D2 returns to development.

## 3. Design an alternative

For a different practice split, keep remote, parking and endpoint together in development. Reserve models and transit. The split is 6/4, with one unknown family on each side. The intersection is empty. I still cannot claim this as an unseen test after examining these labels. A release decision needs genuinely fresh questions.

## 4. Compare one proposed label

Run `python runner.py 02 --live` once on campus or VPN. Qwen4 receives D2 and candidate passages without the key to the exercise. A1 agrees with the frozen choice. A2 warrants a review of the credential assumption. A malformed response is a completed disagreement. A failed request produces no comparison. Record a single live agreement separately from the two simulated reviewers’ 8/10.
