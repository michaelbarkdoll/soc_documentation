# Lab 1A solution · Build your own AI programming tutor

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

The demo coaches a learner on the first failed example. This version picks the **largest error**, asks a more specific question each time the learner returns to the same case and checks the numbers in a proposed hint. Try the demo first. Keep a copy of your work so you can compare the two designs.

## 1. Three exercise repairs

Only the lines in the third column need changing. Keep the six scaffold lines around each exercise intact.

| Exercise | Starter | Correct line | Initial evidence |
| --- | --- | --- | --- |
| Passing scores | 3/6 | `if score >= 70:` | `[70]` expects 1, returns 0. The original condition is false and the counter stays at 0. |
| Cold days | 4/6 | `if temp < 0:` | `[0]` expects 0, returns 1. The original condition incorrectly counts zero. |
| Inventory | 2/6 | `total += 1` | `[3]` expects 1, returns 2. The condition is true, but a match adds too much. |

The corrected programs each pass six checks. The comparison `score > 69` would agree with `score >= 70` for integers. A fractional score of 69.5 shows why you should ask what values the program accepts.

### Which example gets a hint?

| Exercise | First failure in Demo | Largest error in Your build | Expected | Actual | Counter after each input |
| --- | --- | --- | ---: | ---: | --- |
| Passing scores | `[70]` | `[70, 70, 100]` | 3 | 1 | 0, 0, 1 |
| Cold days | `[0]` | `[-3, 0, 0, 2]` | 1 | 3 | 1, 2, 3, 3 |
| Inventory | `[3]` | `[4, 3, 1, 0]` | 3 | 6 | 0, 2, 4, 6 |

The demo looks at `[70]` first. Our version picks `[70, 70, 100]` because two scores were skipped. The same bug explains both failures. A bigger error may make the pattern more visible, while the smaller example may be easier for a beginner to trace.

## 2. Write the coaching functions

In a working copy of `API/labs/01a-build-a-tutor`, save these functions as `student.py`. They replace the three unfinished functions in the [starter](student.py). The exercise code in the browser stays separate.

```python
import re


def select_focus(rows):
    best_index = None
    largest_error = 0
    for i, row in enumerate(rows):
        error = abs(row["expected"] - row["actual"])
        if error > largest_error:
            best_index = i
            largest_error = error
    return best_index


def choose_level(case, history):
    if not history or history[-1]["case"] != case:
        return 1
    return min(3, history[-1]["level"] + 1)


def numbers_ok(question, allowed):
    matches = re.findall(r"-?[0-9]+", question)
    return all(int(number) in allowed for number in matches)
```

**Focus.** Use the absolute error to handle both overcounts and undercounts. Start at zero so a perfect run leaves the result at `None`. Update only on a strictly larger error. Given errors of 1, 3 and 3, the first maximum is at index 1. A single pass takes linear time and uses constant extra space.

**History.** Only the last turn determines whether to advance. Cases A, A, B, A give levels 1, 2, 1, 1. Cases A, A, A, A give 1, 2, 3, 3. When all checks pass, the focus changes to `extension` and its first hint starts at 1.

**Numbers.** Compare each signed integer as a unit. A question with no numbers passes this particular test. “Why should a score of 70 count as 0?” uses numbers from the trace but incorrectly suggests zero is right. You still need to check the meaning.

## 3. Add three tests

Save this example as `my_tests.py` next to `student.py`. The first test checks a tie. The second checks that an old case does not resume at its earlier level. The third prevents losing a minus sign or reading one valid digit as a complete value.

```python
import unittest
import student


class MyTutorTests(unittest.TestCase):
    def test_tied_overcount_before_undercount(self):
        rows = [
            {"expected": 2, "actual": 3},
            {"expected": 1, "actual": 6},
            {"expected": 5, "actual": 0},
        ]
        self.assertEqual(student.select_focus(rows), 1)

    def test_prior_success_does_not_follow_a_case_change(self):
        history = [{"case": "cold", "level": 3}, {"case": "stock", "level": 1}]
        self.assertEqual(student.choose_level("cold", history), 1)

    def test_signs_and_whole_numbers(self):
        allowed = {-7, 1, 9}
        self.assertTrue(student.numbers_ok("Compare -7 with 9?", allowed))
        self.assertFalse(student.numbers_ok("Compare 7 with 9?", allowed))
        self.assertFalse(student.numbers_ok("Compare -7 with 19?", allowed))


if __name__ == "__main__":
    unittest.main()
```

Try a fourth test where the very first row has the largest error. Both `None` and `0` are false in a Python conditional, so check for `None` explicitly when using the returned index.

## 4. Verify your tutor

Open a terminal in `API/labs/01a-build-a-tutor`. Use one column. Run the first five commands, then start your build. Stop a running server with **Ctrl+C** before you switch modes.

| Windows PowerShell | macOS, WSL or Linux | Expected result |
| --- | --- | --- |
| `py -3 tutor.py --test` | `python3 tutor.py --test` | 16 application tests pass. |
| `py -3 tutor.py --check 1` | `python3 tutor.py --check 1` | 6 focus checks pass. |
| `py -3 tutor.py --check 2` | `python3 tutor.py --check 2` | 6 history checks pass. |
| `py -3 tutor.py --check 3` | `python3 tutor.py --check 3` | 7 number checks pass. |
| `py -3 my_tests.py` | `python3 my_tests.py` | 3 independent tests pass. |
| `py -3 tutor.py --build` | `python3 tutor.py --build` | The browser shows **Your build / Offline**. |
| `py -3 tutor.py --build --simulate` | `python3 tutor.py --build --simulate` | The browser shows a simulated model source. |

1. Open the address printed by the build. Run the original **Passing scores** code. Verify the highlighted row against the table above. Ask twice and save both questions. Stop the server.
2. Start the simulation. Open its new address, run the original exercise and ask twice without editing. The first proposal mentions 999, outside the evidence. The source says **Offline fallback · unsupported number**. The second says **Local simulation**. No gateway request is needed.
3. Compare the second hints. The offline build asks “For [70, 70, 100], which comparisons are true and how does the counter change?” The simulated build asks “Which comparisons changed the counter in this trace?” Both use evidence, give the learner an action and leave the repair open. I would give each 3/3 and choose the first when the learner has several examples on screen because it names the list.

## 5. Compare a real model reply

For an optional live trial, follow the [gateway instructions](README.md#6-optional-live-comparison). Keep the input fixed. In one SIU Qwen4 test using low reasoning effort, the completed tutor accepted these questions in sequence.

| Hint level | Example reply | Why it helps |
| --- | --- | --- |
| 1 | How many of the values in this example should be counted toward the total? | Establish the expected answer before reading the trace. |
| 2 | What happens to the counter during the very first pass through the loop? | Compare the first before and after values. |
| 3 | Which assumption about the boundary value 70 should you check next? | Locate the rule that needs attention without giving the replacement code. |

Your wording may differ. Check the source label. A local fallback can be useful, but it cannot demonstrate what the model said. For an extension, design a second filter that recognizes a misleading question even if its numbers pass.
