# Lab 05 solution · SIU knowledge assistant

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**A citation can point to a real passage and still answer the wrong question.** This assistant handles the five reference questions correctly offline. A question about a parking budget exposes the weakness of trusting one shared word.

From `API/labs`, run `py -3 run.py 05 --web` on Windows or `python3 run.py 05 --web` on macOS or Linux. Open the address printed in the terminal. These examples work offline.

## 1. Follow a quotation back to its source

Open [corpus.md](corpus.md) and [lab.py](lab.py). The assistant reads its 12 passages from the local collection. It keeps a source link so you can check each quotation against the guide.

Section A's first paragraph maps to A1 and retains the source link for gateway setup. The local query terms include “connect” and “home.” The top cosine is 0.5185. A1 says to use the SIU VPN first when connecting from home. Compare the text before the appended [A1] with the local paragraph. The linked guide may express the same rule differently.

Now enter “Where can I buy a parking pass?” For that question, all local scores are zero. A stable sort keeps the first four passages, so A1 appears first. The overlap check rejects it. Source reports that no content term is shared. The answer indicates insufficient evidence and Selected ID is NONE. The existence of a candidate alone does not support an answer.

## 2. Compare shortlists of four and two

Offline reranking is off. The first row of Evidence is identical to the first candidate. First run all five samples with four candidates. In a working copy, set `TOP_K = 2` in `lab.py`, restart the browser exercise and repeat. The initial order now contains just the first two entries in each row. Restore 4 before running all original tests because their simulated reranker uses four indices.

| Exact sample | Original order at four | First with two | Final at four and two | Reference |
| --- | --- | --- | --- | --- |
| Home access | A1, A2, B1, B2 | A1 | A1 | A1 |
| Qwen4 reasoning | C1, D2, C2, A1 | C1 | C1 | C1 |
| List models | B1, A2, D2, A1 | B1 | B1 | B1 |
| HTTP 429 | E1, E2, C1, A1 | E1 | E1 | E1 |
| Parking pass | A1, A2, B1, B2 | A1 | NONE | NONE |

Recall at four and recall at two are both 4/4. Count only answerable queries for retrieval. Final agreement is 5/5 at both sizes. The single intended refusal succeeds once out of one. The offline selector takes the first passage. Removing the last two candidates leaves that choice unchanged. A live reranker could lose the correct candidate. Never compare a cosine score directly with a reranking score. Measure the same part of the program in both trials.

I timed 21 calls to `lab.run(None, q)` for each question and shortlist length. These are the median times in seconds. The measurement includes reading the passages and producing the report. It excludes starting Python, opening a browser and any network requests.

| Question | Four candidates | Two candidates |
| --- | ---: | ---: |
| Home access | 0.000518 | 0.000520 |
| Qwen4 reasoning | 0.000499 | 0.000516 |
| List models | 0.000502 | 0.000509 |
| HTTP 429 | 0.000525 | 0.000518 |
| Parking pass | 0.000613 | 0.000436 |

There is no consistent speed advantage here. Both runs score all 12 passages before taking a slice. Your times will vary.

To repeat this measurement, save the following as `time_search.py` beside `lab.py` in a working copy. From that folder run `py -3 time_search.py` on Windows or `python3 time_search.py` on macOS or Linux. This script changes the shortlist length in memory only.

```python
from statistics import median
from time import perf_counter
import lab

for k in (4, 2):
    lab.TOP_K = k
    for q in lab.CASES:
        elapsed = []
        for _ in range(21):
            start = perf_counter()
            result = lab.run(None, q)
            elapsed.append(perf_counter() - start)
        print(k, q, result["Selected ID"], round(median(elapsed), 6))
```

**Live observations.** The recorded gateway home query produced initial order A1, D1, B2, E2, then A1 first in Evidence and final A1. The reasoning query returned C1, D2, C2, D1 and selected C1. This is evidence for two questions only. The embedding stage searches 12 passages. The reranker returns shortlist positions. Qwen4 chooses a supplied ID or NONE. A passage gets displayed only if the final evidence check passes. Unknown or unlisted IDs cannot supply a quotation.

## 3. Choose one failure to fix

I labeled three new questions using the collection. I worked on the first two, then checked the third with both the original and revised code after the rule was fixed.

| Split | Question | Reference | Before | After |
| --- | --- | --- | --- | --- |
| Development | How do I reach the gateway when telecommuting? | A1 | NONE | A1 |
| Development | What about my parking budget? | NONE | E1 | E1 |
| Held back | Which reasoning options work for Qwen4? | C1 | C1 | C1 |

The first question lacks an exact content match. For the second, “budget” selects the rate-limit passage even though it does not cover parking. A small, reviewable fix is to map the remote-work synonym to the known word “home.” Add the tests below before applying the change. Then replace `terms` in [lab.py](lab.py) with the following.

```python
def terms(text):
    aliases = {"telecommuting": "home"}
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [aliases.get(word, word) for word in words if word not in STOP]
```

This changes both local vectorization and the final overlap rule. Live neural retrieval still sees the original question. A1 must first reach the live shortlist and be selected before this overlap fix can help. The change leaves the accidental parking match unresolved.

## 4. Protect the original refusal

Add these methods to `Retrieval` in [test_lab.py](test_lab.py). They use the existing import of `lab`.

```python
    def test_remote_work_word(self):
        q = "How do I reach the gateway when telecommuting?"
        answer = lab.run(None, q)
        self.assertEqual(answer["Selected ID"], "A1")
        self.assertIn("VPN", answer["Answer"])

    def test_parking_still_refused(self):
        q = "Where can I buy a parking pass?"
        answer = lab.run(None, q)
        self.assertEqual(answer["Selected ID"], "NONE")
        self.assertNotIn("https://", answer["Source"])
```

## Check your result

From `API/labs`, run `py -3 run.py 05 --test` on Windows or `python3 run.py 05 --test` on macOS or Linux. With the two new tests and the original `terms`, the remote-work test fails. After the change, the 12 original tests and two new ones pass. Restart the browser exercise to use the revised code.

**Remaining limitation.** The parking budget example still returns E1. The article concerns gateway usage, so that citation is irrelevant. Next I would test a rule that checks the topic as well as the word match. I would include a genuine gateway budget question to make sure the new rule still lets useful answers through.
