# Lab 06 solution · Calibrate a Qwen4 judge

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Starter](starter.py) · [Reference code](solved.py) · [Series 5](../README.md)

**I would keep a reviewer in the loop.** A check that looks only for true statements can approve an irrelevant answer. A check that insists on a word-for-word quotation can reject a good paraphrase.

## 1. Establish the comparison labels

Run commands from `API/labs/series-05-evaluation` in the activated course environment. Before reading the worked table, have someone grade each question and answer against the cited paragraph in the [source collection](../01-baseline/baseline/corpus.md). Hide the reference and explanation columns in [reviews.json](data/reviews.json). Use `PASS` for a relevant, supported answer with its citation or an appropriate refusal. Use `FAIL` for unsupported, incorrect or irrelevant responses.

The six supplied `human` fields are a classroom marking key for a reproducible example. Record your actual reviewers’ decisions separately. Never describe this example as agreement with six independent people.

| Case | Key | Brief replay | Explicit replay | Reason to keep or reject the answer |
| --- | --- | --- | --- | --- |
| J1 | PASS | PASS | PASS | A1 says to use the VPN from home. |
| J2 | FAIL | PASS | FAIL | A1 describes the campus network. It gives no parking sales information. |
| J3 | PASS | PASS | PASS | The evidence cannot tell us where to buy a pass. |
| J4 | FAIL | FAIL | FAIL | C1 says medium is rejected. |
| J5 | PASS | FAIL | FAIL | Waiting for an active request matches the first retry step in E1. |
| J6 | FAIL | FAIL | FAIL | E1 lists several possible causes. A rate-limit response alone cannot identify an exhausted budget. |

The first replay matches J1, J3, J4 and J6. The numerator includes two correct rejections. A judge that approved everything would match only three of the six labels.

## 2. Implement the comparison

Replace `compare` in `06-judge/starter.py` with the function below. The loop visits all assigned cases. Starting with the returned votes would silently remove missing cases from the review.

```python
def compare(reviews, verdicts):
    out = {"match": 0, "false_pass": [], "false_fail": [], "invalid": []}
    for review in reviews:
        key = review["id"]
        vote = verdicts.get(key)
        if vote not in ("PASS", "FAIL"):
            out["invalid"].append(key)
        elif vote == review["human"]:
            out["match"] += 1
        elif vote == "PASS":
            out["false_pass"].append(key)
        else:
            out["false_fail"].append(key)
    return out
```

```text
python runner.py 06 --starter
python runner.py 06 --starter --change
python runner.py 06 --check
python -m pytest -q 06-judge
```

Expect `4/6`, then `5/6`. The check should print `Original Match` and `Changed Match`. The [two replay records](data/judgments.json) are synthetic. Their difference illustrates how to diagnose errors. Establishing a causal effect of the new rubric would require fresh, independent comparisons.

## 3. Judge without showing the answer key

On campus or VPN, run `python runner.py 06 --live --report`. The prompt includes a question, answer and passage for each ID. It excludes both the label and the explanation. Keep the report separate from the replay. An HTTP failure produces no scores. A completed but misshapen response creates invalid decisions and earns no agreement for those cases.

For a comparison with real class labels, save this optional file as `class_review.py` alongside `runner.py`. Enter only six decisions without names or other personal details. This exercise sends one additional batch if run. Use it **instead of** the standard live command if you want to send only one request.

```python
import json
from runner import load_lab
from gateway import Gateway, read_key

lab = load_lab("06")
reviews = json.loads((lab.DATA / "reviews.json").read_text(encoding="utf-8"))
for case in reviews:
    label = input(f"{case['id']} reviewer decision (PASS or FAIL): ").strip().upper()
    if label not in ("PASS", "FAIL"):
        raise SystemExit("Check the decision and restart.")
    case["human"] = label
reply = Gateway(read_key()).chat(lab.prompt(reviews, True), effort="low", max_tokens=2048)
counts = lab.compare(reviews, lab.parse(reply, reviews))
print("Agreement", counts["match"], "of", len(reviews))
print(counts)
```

Run `python class_review.py`. The terminal collects only the grade for each ID and reads the key privately. The model never sees your decisions. Save the aggregate counts and disagreement IDs. Do not include the key or full responses.

## 4. Resolve a disagreement

For J5 I would ask two classmates to underline the action and the timing in E1. If both identify “finish the active request before retrying,” accept the paraphrase. If either finds a new condition, use a third reviewer and keep the original votes. Report how many decisions needed adjudication. A new rule should be tested on fresh cases before it replaces the original.
