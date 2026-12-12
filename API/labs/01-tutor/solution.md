# Lab 01 solution · AI programming tutor

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**The counter skips every score of exactly 70.** The tutor shows where the count first goes wrong. Your job in this exercise is to repair the comparison and prove that it works. In [Lab 1A](../01a-build-a-tutor/README.md), you build the tutoring logic itself.

From `API/labs`, run `py -3 run.py 01 --web` on Windows or `python3 run.py 01 --web` on macOS or Linux. Open the address printed in the terminal. These examples work offline.

## 1. Find the smallest failing input

Select **Run experiment** with the starter unchanged. Three of six lists get the right count. Look at the **At cutoff** row before reading the hint. The only score is 70, so there is just one decision to trace.

Count every integer at least 70, once per occurrence. An empty class has zero passes. For `[69, 70, 71]` the correct count is two. The starter counts just one.

| Score | Starter before | Starter condition | Starter after | Revised before | Revised condition | Revised after |
| ---: | ---: | --- | ---: | ---: | --- | ---: |
| 69 | 0 | False | 0 | 0 | False | 0 |
| 70 | 0 | False | 0 | 0 | True | 1 |
| 71 | 0 | True | 1 | 1 | True | 2 |

The web trace shows the first failing case `[70]` in isolation. Its initial and final totals are zero because `70 > 70` is false. Equality should qualify.

## 2. Change one comparison

In the editor, leave the initial total, loop, increment and return alone. Replace `if score > 70:` with `if score >= 70:`.

```python
def count_passes(scores):
    total = 0
    for score in scores:
        if score >= 70:
            total += 1
    return total
```

For the stated integer domain, `score > 69` is equivalent. Using `>= 70` puts the exact cutoff in the code and keeps the rule correct even if you later allow fractional scores. A solution that increases the initial total to one fixes the single 70 by accident and fails the empty input.

| Exercise case | Expected | Starter | Revised |
| --- | ---: | ---: | ---: |
| [] | 0 | 0 | 0 |
| [69] | 0 | 0 | 0 |
| [70] | 1 | 0 | 1 |
| [71] | 1 | 1 | 1 |
| [70, 70, 100] | 3 | 1 | 3 |
| [90, 40, 70, 69, 88] | 3 | 2 | 3 |

Select **Run experiment** again. The counts change from 3/6 to 6/6. On success the trace covers the mixed class. Its totals after each element are 1, 1, 2, 2, 3. An added 70 must always increase the result by one.

**Syntax trial.** Removing the colon from the condition in the supplied sample produces a syntax error on line 7 with the three preference lines intact. Line numbers shift if you change those comments. Parsing fails before there is a plan to check. The original comparison was valid syntax and represented the wrong policy. The [interpreter](lab.py) recognizes a small set of operations in the syntax tree, then applies those operations to the test inputs.

## 3. Test whether order matters

In a copy of [test_lab.py](test_lab.py), place this method inside `TutorTests`. Keep its four-space indentation. The existing imports suffice.

```python
    def test_reordered_four_scores(self):
        fixed = DEFAULT.replace("score > 70", "score >= 70")
        plan = inspect_function(fixed)
        for values in ([70, 12, 70, 98], [98, 70, 12, 70]):
            with self.subTest(values=values):
                self.assertEqual(evaluate(plan, values)[0], 3)
```

Three scores qualify in both orders. The uncorrected version would return one for each. A test comparing just the two outputs would accept two wrong answers.

From `API/labs` run `py -3 run.py 01 --test` on Windows or `python3 run.py 01 --test` on macOS or Linux. Expect seven original tutor tests plus this new one. Leave `DEFAULT` unchanged in the source. One test deliberately verifies that the starter fails at equality.

## 4. Compare two hints

Choose **Default** and run the original example. Then load **Second hint with history**. Its `# prior:` note and the new exchange produce two rows in **Conversation**. For each hint, count one point for accuracy, one for a useful next action and one for leaving you to discover the repair.

| Source | Question | Why I scored it this way |
| --- | --- | --- |
| Offline, level 1 | What happens for just [70]? | 3/3. The input fails, takes one step to trace and leaves the operator open. |
| Offline, level 2 | For that input, which branch ran and what happened to total? | 3/3. The branch determines the count. This question directs me to two trace columns without giving the fix. |

I would choose level 2 once I had found the failing row. Level 1 helped me narrow the input, but level 2 helped me explain the mistake.

In a recorded gateway trial, Qwen4 asked whether the rejected score should count given the expected value of 1. Another trial used a local question because the generated draft failed the format check. Always record **Tutor**. To compare `low` and `high` effort, keep the program, history, question and hint level fixed. The two offline hints above illustrate coaching levels only.

**Why can all the tutor tests pass while the page shows 3/6?** The test suite verifies that the tutor catches a known bug. The six rows on the page check the function currently in the editor.
