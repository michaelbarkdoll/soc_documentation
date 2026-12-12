# Lab 06 solution · Computer vision and accessibility

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**Reversing Save and Cancel leaves F1 at 1.0.** Both labels are present, so the count-based score is perfect. A reader following the description could still look in the wrong place. We need to check both the labels and their order.

From `API/labs`, run `py -3 run.py 06 --web` on Windows or `python3 run.py 06 --web` on macOS or Linux. Open the address printed in the terminal. These examples work offline.

## 1. Read the dialog and draft a text alternative

Compare the [sample image](dialog.png) with [reference.json](reference.json). The lab reviews a supplied image. It never operates a real desktop.

The image is 720 by 316 pixels. The heading is “Save changes?” and the message is “Your draft has unsaved changes.” The visible order is Cancel, then Save. Preserve punctuation in the transcription. Here is my text alternative.

> The “Save changes?” dialog warns that your draft has unsaved changes. Cancel is on the left and Save is on the right.

The title and message establish the decision. The two labels establish the available choices. I would leave out any claim about the default button or where keyboard focus starts. The picture does not establish those facts.

## 2. Count matches, omissions and extras

Enter `compare Save, Cancel` and choose **Run experiment**. Then repeat with each other nonempty row below, prefixing it with `compare` and a space. Test an empty prediction directly in Python.

Let H be the number of label occurrences matched at most once, P the number predicted and R the number expected. The lab uses `H/P` for precision, `H/R` for recall and `2H/(P+R)` for F1 when the denominators are positive. The last column below is the proposed order score from the worked change.

| Prediction | H/P | H/R | F1 | Exact order | Order score |
| --- | ---: | ---: | ---: | --- | ---: |
| Cancel, Save | 2/2 | 2/2 | 1.000 | True | 1.0 |
| Save, Cancel | 2/2 | 2/2 | 1.000 | False | 0.5 |
| Save | 1/1 | 1/2 | 0.667 | False | 0.5 |
| Cancel, Save, Help | 2/3 | 2/2 | 0.800 | False | 1.0 |
| Save, Save | 1/2 | 1/2 | 0.500 | False | 0.5 |
| Empty list in test | 0/0, scored 0 | 0/2 | 0.000 | False | 0.0 |

The correct pair has no label error. Reversal can send a reader to the wrong visual location. A missing Cancel hides an alternative. A spurious Help promises a control that does not exist. The repeated Save counts only once because the reference contains one Save. It both misses Cancel and reports an extra Save. For that row, `H = 1`, `P = 2` and `R = 2`, so `F1 = 2 × 1 / (2 + 2) = 0.5`. A set would discard the extra occurrence.

## 3. Find the first error

For live `audit` or `alt`, compare Holo4's Observed fields with the annotation before reading the Qwen4 draft. If observations reverse the controls and the draft preserves the reversal, detection was the first failure. If observations match but the draft says Save is focused, the writer introduced an unsupported claim. The recorded SIU audit and alternative both matched the reference labels and order. Their description lengths differed. Comparing length alone cannot prove the shorter prompt improved accuracy. Manual `compare` trials use no model.

Check exact prose yourself. A “Save” in the title can mask the absence of a Save button from the draft's substring check. A high message similarity can survive a meaning-changing edit.

## 4. Add a measure of order

I used the length of the longest common subsequence divided by the number of expected labels. A subsequence keeps the original order but can skip unrelated labels.

Add this helper before `measure` in a copy of [lab.py](lab.py). It accepts the two normalized label lists that `measure` already creates. For each label, keep the best sequence lengths for prefixes of the reference. A match extends the previous diagonal, and a mismatch keeps the better neighbor.

```python
def ordered_recall(expected, seen):
    if not expected:
        return 1.0 if not seen else 0.0
    previous = [0] * (len(expected) + 1)
    for label in seen:
        current = [0]
        for j, target in enumerate(expected, start=1):
            if label == target:
                current.append(previous[j - 1] + 1)
            else:
                current.append(max(previous[j], current[-1]))
        previous = current
    return round(previous[-1] / len(expected), 3)
```

Add this entry to the returned dictionary in `measure` beside Exact order. Keep precision and recall.

```python
"Ordered recall": ordered_recall(expected, seen),
```

The score measures how much of the reference survives in order. Inserting Help after a correct pair leaves a longest shared sequence of length two. Precision and Exact order still catch the extra label. Reversing two distinct labels preserves only one of them in order.

## 5. Test the change

Add the following methods to `Vision` in [test_lab.py](test_lab.py).

```python
    def test_order_reversed(self):
        scores = lab.run(None, "compare Save, Cancel")["Scores"]
        self.assertEqual(scores["Ordered recall"], 0.5)
        self.assertEqual(scores["F1"], 1.0)

    def test_order_duplicate(self):
        scores = lab.run(None, "compare Save, Save")["Scores"]
        self.assertEqual(scores["Ordered recall"], 0.5)
        self.assertEqual(scores["Extra"], ["save"])

    def test_order_empty(self):
        scores = lab.measure(dict(lab.BASELINE, buttons=[]), lab.BASELINE)
        self.assertEqual(scores["Ordered recall"], 0.0)
```

## Check your result

From `API/labs`, run `py -3 run.py 06 --test` on Windows or `python3 run.py 06 --test` on macOS or Linux. Expect the 12 original tests and the three new ones to pass. Restart the browser exercise and compare the two order measures on the reversed and extra-label cases.

## 6. Plan the manual accessibility checks

The image review is complete. The following checks remain pending until a working version of the dialog is available.

1. Open a disposable unsaved draft. Record the initial focus and check the visible focus path with Tab and Shift+Tab.
2. Use a screen reader to listen for the dialog title, message, button names and roles. Compare what you hear with the visible text.
3. Try each supported activation key on a fresh sample. Verify whether the draft is preserved or saved as the application promises.
4. Confirm that focus returns to the expected control after closing the dialog. Record the platform, assistive technology, expected result, observed behavior and anything you could not test.
