# Lab 10 solution · AI reasoning benchmark

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**Would you wait an extra second for a better hint?** This worked experiment separates task accuracy, response format and delay. The supplied offline answers make the scoring process reproducible. All three effort levels receive identical answers, so the example cannot establish which one responds fastest.

[Runner](lab.py) · [Tests](test_lab.py)

From `API/labs`, run `python3 run.py 10 --text "all 1"` before changing anything. On Windows substitute `py -3` for `python3`. Keep a copy of the original table so you can compare it with the seven-task version.

## Experimental design

Before comparing outputs, I wrote down this hypothesis. “High effort improves exact task accuracy over low by at least 5 percentage points at an added mean delay of at most 1 second.” Both thresholds are sample design choices. Choose the limits for your own scenario before looking at the results. Compare xhigh to low separately.

Use one task and one trial as a matched set. Hold model, task wording, evaluator, output limit and deployment constant. Vary only effort. Rotate the order. For `search 3`, the three orders are low/high/xhigh, high/xhigh/low and xhigh/low/high. Other tasks start at different rotations. Repeating a prompt three times estimates variability on that prompt. It does not create three independent tasks.

A trial of one task plans 3 generations. Six tasks plan 18 or 54 for one or three trials. Seven plan 21 or 63. Retries can increase transport attempts. Stop on the built-in three-consecutive-failure guard and report the interruption. The offline fixtures require no key or gateway calls.

## Work out the original six answers by hand

| Task | Hand derivation | Reference | Offline answer and score |
| --- | --- | --- | --- |
| search | Bounds 0–14, 8–14, 8–10. Midpoints 7, 11, 9 give values 14, 22, 18. | 3 | 3, correct |
| math | 40 seconds serial plus 40/4 seconds parallel. | 50 | 20, wrong but formatted |
| logic | D must be last. Of ABC, only ABC, ACB and CAB put A before B. | 3 | 3, correct |
| queue | After two removals the queue is [6]. Insert 8 then rotate to [8, 6]. | 8 | 8, correct |
| debug | The range contributes 2, 5 and 8. | 15 | 15, correct |
| code | Successive squares differ by the next odd integer. Thus the sum is n². | `n*n` | `n+n` agrees only at 0 and 2 among the six inputs. |

On `all 1` each effort passes 4 tasks out of 6, or 66.7%. Five numeric tasks contribute 4 successful checks. The expression contributes 2 of 6, for 6 of 11 total checks. All six replies have valid syntax. The code task passes only if it clears every check. `3 probes` fails the numeric format. `9` is well formed but wrong for search.

## A. Extend the bank

In a copy of `10-reasoning/lab.py`, add this just below the `FIXTURE` declaration. The question contains only the prompt. The reference occupies the separate tuple field. The model receives the prompt alone.

```python
BANK["blocks"] = (
    "A file contains 29 records. Each block holds at most 4 records. "
    "How many blocks are needed to store every record?",
    "8",
)
FIXTURE["blocks"] = "8"
```

Seven full blocks store 28 records and the remaining record needs one more. A held-out variant uses 41 records and 5 slots per block, requiring 9 blocks. Keep the variant outside `BANK` until you have fixed the acceptance rules.

The design parser already reads the bank. Add the new choice to its input error text. If you want to expose the task in the browser's sample menu, append `"blocks 1"` to `PROMPTS`. The existing editor also accepts it if typed manually.

In the copied `test_lab.py`, update the original bank size assertions. The total rows for one and three trials are now 21 and 63. Replace both occurrences of 54 in the rotation test. The original expected pair `(66.7, 6)` becomes `(71.4, 7)`. There are now five correct tasks and seven passed checks out of twelve. Retain an independent six-task baseline by scoring the original task names separately if desired.

Save the next block as `test_blocks.py` in that copy and run `python3 -m unittest -v` there or `py -3 -m unittest -v` on Windows.

```python
import unittest
import lab

class BlockTask(unittest.TestCase):
    def test_grade(self):
        for text, valid, correct in [
            ("8", True, True),
            ("7", True, False),
            ("8 blocks", False, False),
            ("08", False, False),
        ]:
            with self.subTest(text=text):
                row = lab.grade("blocks", text)
                self.assertEqual((row["format_ok"], row["correct"]), (valid, correct))

    def test_budget(self):
        self.assertEqual(len(list(lab.plan(*lab.design("all 1")))), 21)
        self.assertEqual(len(list(lab.plan(*lab.design("all 3")))), 63)
        for row in lab.run(None, "all 1")["Summary"]:
            self.assertEqual((row["correct"], row["attempts"]), (5, 7))
            self.assertEqual((row["checks_passed"], row["checks_total"]), (7, 12))
            self.assertEqual(row["live_replies"], 0)
```

You should see ten tests pass. From the copied `API/labs` folder, run `python3 run.py 10 --text "all 1"` again. In the **Observations** table find the three new rows for blocks. Check the expected answer 8 and three passing scores before looking at the accuracy total.

## B. Pair outcomes

For each effort above low, classify a win only when that effort is correct and low is wrong. A loss is the reverse. Equal correctness gives a tie. Any missing reply gives an incomplete pair. With the original offline bank both comparisons are 0 wins, 0 losses, 6 ties and 0 incomplete. The extended bank yields 7 ties. The two-sided sign test has no discordant pairs here, so its result is undefined.

A useful counterexample comes from `test_gaps_are_distinct_from_losses`. The low answer is 4 for search, high fails, and xhigh answers 3. The three accuracies for that trial are 0%, 0% and 100%. High versus low contributes one incomplete pair. Xhigh versus low contributes one win. With one discordant pair, the two-sided p-value is 1. For six wins and no losses the exact expression is 2 × (1/2)⁶ = 0.03125 under the independent-pair null. Correlated repetitions do not justify treating that example as a deployment result.

Failures count against attempted-task accuracy. A comparison that silently excludes failures can favor an unreliable effort by reporting only its completed cases. Check that each comparison’s four counts sum to the number of matched task/trial sets. Separately count planned trials that never started.

## C. Chart, table and decision

My offline chart would place mean seconds on the horizontal axis and task accuracy on a 0–100% vertical axis. Label each point by effort, give observed counts in text and leave the points unplotted until latency is measured. Never assign time zero to missing observations. The extended offline run plans 21 observations, records 21 fixture answers, has zero provider failures and makes zero network requests. No response times or provider token counts were measured.

| Effort | Attempts | Correct | Accuracy | Live replies | Mean seconds | Mean reported tokens |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| low | 7 | 5 | 71.4% | 0 | unknown | unknown |
| high | 7 | 5 | 71.4% | 0 | unknown | unknown |
| xhigh | 7 | 5 | 71.4% | 0 | unknown | unknown |

**Decision memo for a programming tutor**

“Keep the current setting while collecting evidence. All three rows reuse identical answers and cannot establish a speed or accuracy benefit. For our programming tutor, I would accept one additional second for an improvement of at least five percentage points on independently checked tasks. I would collect a larger held-out sample, rotate the effort order, count every failure and examine the longest waits. Six expression tests cannot establish correctness for every input.”

For a live run, record the actual date, model, task, effort, trial, order, reply status, compact answer, score and measured time. Show how many responses included token counts. One live question cannot justify a general ranking.

## Optional extension. Try low effort first

Suppose a tutor can check proposed counts against exercise tests. My policy runs low first, accepts it when all checks pass and otherwise asks once at high. I would use a separate exercise set to avoid tuning the policy to the benchmark. The example below supplies hypothetical outcomes for four fresh, independently checked exercises.

| Exercise | Low passes | High passes | Adaptive result | Adaptive calls |
| --- | --- | --- | --- | ---: |
| A | Yes | Yes | Keep low | 1 |
| B | No | Yes | Use high | 2 |
| C | Yes | No | Keep low | 1 |
| D | No | No | Withhold the hint | 2 |

Always choosing high scores 2/4 with four calls. The adaptive policy scores 3/4 with six calls. In general, N tasks and F low failures cost N + F calls before retries. Every additional retry belongs in the observed total. These hypothetical outcomes illustrate a trade-off. They provide no measured speed or accuracy claim about Qwen4.
