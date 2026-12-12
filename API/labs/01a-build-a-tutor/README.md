# Lab 1A. Build your own AI programming tutor

[All labs](../README.md) · [Start with Lab 1](../01-tutor/README.md) · [Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Starter file](student.py) · [Stage checks](milestones.py)

[PDF handout](handout.pdf) · [Word handout](handout.docx) · [Instructor slides](instructor.pptx)

**Allow 4–6 hours.** You should be comfortable with Python loops, functions, lists and dictionaries. Complete Lab 1 first if a trace table is new to you. The entire assignment can run offline.

## What will I build?

Two tests fail. One answer is off by one and another is off by three. Which example should a programming tutor bring to a beginner's attention first? If the learner asks again, how much information should the tutor give? What if the model refers to a number that never appeared in the evidence?

You will implement these three decisions in a small browser application. The starter includes the user interface, a restricted Python interpreter, six checks per exercise, a conversation panel and progress tracking. Your version will choose the biggest counting error, adapt each hint to the current example and reject hints that cite unsupported numbers.

**There are two places to work.** The browser is where you play the learner and repair three example programs. Your text editor is where you play the developer and complete [student.py](student.py). Changing a comparison in the browser fixes one exercise. Saving a change in `student.py` changes how the tutor coaches every exercise after you restart your build.

## 1. Start a working demo

1. Download and extract the [repository ZIP](https://github.com/michaelbarkdoll/soc_documentation/archive/refs/heads/master.zip) or use your instructor's copy. Keep the `API/labs` directory together. Use Python 3.10 or newer. No packages are required.
2. Open PowerShell on Windows or Terminal on macOS or Linux. In the extracted folder that contains `API`, run `cd API/labs/01a-build-a-tutor`. If you are already in `API/labs`, run `cd 01a-build-a-tutor`.
3. Run the first command below. **16 tests should pass.** This checks the supplied app. Your three starter functions are still unfinished. Then run the second command.

| Task | Windows PowerShell | macOS or Linux |
| --- | --- | --- |
| Check the demo | `py -3 tutor.py --test` | `python3 tutor.py --test` |
| Start the demo | `py -3 tutor.py` | `python3 tutor.py` |

4. The terminal prints an address beginning with `http://127.0.0.1:`. Copy the complete address, including its port, into your browser. Keep the terminal open. The banner should say **Demo / Offline**. You should see **Passing scores**, **Cold days** and **Inventory**.
5. Create a notes file outside the lab folder. Make columns for exercise, prediction, expected count, actual count, first hint, change and revised count. Save your observations as you go. Closing the server clears its progress.

## 2. Try the tutor as a learner

1. In **Passing scores**, leave the code unchanged. Predict the result of a class containing a single score of 70. Select **Run checks**.
2. Find **Test results**. The starter passes **3/6**. The highlighted row shows `[70]`. Compare **Expected** and **Actual**. Under **Trace for [70]**, follow the counter from **Before** through **Condition** to **After**.
3. In **Tutor conversation**, enter “Where should I start?” under **Your question** or leave the field blank for the default. Select **Ask for a hint**. Read the source and level above the reply. Ask a second time without changing the code. Save the wording, source and level of each hint before stopping the server. Offline replies follow the test evidence and the hint level. They do not interpret your wording.
4. Change one comparison in **Python exercise** and select **Run checks**. Aim for **6/6 passed** and **1 of 3 complete**. If you changed the wrong line, select **Load starter** to restore this exercise and clear its conversation. The completion count remembers earlier successes within this session.
5. Repeat the process on **Cold days** and **Inventory**. In one, the boundary matters. In the other, check how much the counter increases each time the comparison succeeds. Write down the first failing input and your correction for each. Stop when the header says **3 of 3 complete**.
6. Copy your evidence to your notes. In the terminal, press **Ctrl+C** to stop the server. Keep the browser tab only as a reference. Each new server prints a new address.

The browser accepts changes to the comparison, threshold and increment in the supplied loop. The app reads the Python syntax tree, checks its shape and calculates the six counts itself. It never executes the text entered in the exercise editor. Your local `student.py` file is regular Python and runs on your machine. Write and review that file yourself.

## 3. Build the tutor's decision rules

Open `student.py` in a text editor. Preserve the function names and parameters. For each stage, replace the corresponding `raise NotImplementedError(...)` line with your implementation. Save the file, run the matching check in your terminal and read any failing example in [milestones.py](milestones.py). An unfinished stage deliberately exits with a message.

| Stage | Windows PowerShell | macOS or Linux | Goal |
| --- | --- | --- | --- |
| 1 | `py -3 tutor.py --check 1` | `python3 tutor.py --check 1` | 6/6 |
| 2 | `py -3 tutor.py --check 2` | `python3 tutor.py --check 2` | 6/6 |
| 3 | `py -3 tutor.py --check 3` | `python3 tutor.py --check 3` | 7/7 |

### Stage 1. Choose the most useful failure

Open `select_focus(rows)`. Each dictionary contains `expected` and `actual` integers. A tutor can undercount or overcount. Measure the size of each difference without regard to its sign. Return the **zero-based index** of the first row with the largest nonzero difference. Return `None` for an empty list or a perfect run. Preserve the original row order and contents.

Try this reasoning exercise before coding. A teacher expected counts of 2, 4 and 1. The program reported 1, 1 and 4. Two rows tie for the largest difference. Which one comes first? How would sorting affect your answer? Use this reasoning to design a new test.

### Stage 2. Choose a hint level

Open `choose_level(case, history)`. A case is the name of the current example. The list contains earlier turns in chronological order. Each dictionary includes a `case` string and a `level` integer.

Use level 1 when there is no history or when the example changes. Advance by one when the most recent turn is about the same example. Stop at level 3. Return a single integer. The application stores the new turn.

Trace the sequence A, A, B, A on paper. Compare your last level with the one you would get if you scanned the whole conversation for any earlier mention of A.

### Stage 3. Check a proposed AI question

Open `numbers_ok(question, allowed)`. A model might mention a test score that the student never saw. Return `True` only when every integer in the question belongs to the supplied set. A question without numbers passes this particular check.

Use `re.findall` with the supplied pattern `r'-?[0-9]+'` to locate signed integers. The matches are strings and the evidence set contains integers. Think through a repeated value, a negative value and a value embedded in a larger number. A passed number check leaves factual accuracy and teaching quality for a human to judge.

## 4. Compare the demo with your build

| Task | Windows PowerShell | macOS or Linux |
| --- | --- | --- |
| Start your tutor | `py -3 tutor.py --build` | `python3 tutor.py --build` |
| Simulate a model locally | `py -3 tutor.py --build --simulate` | `python3 tutor.py --build --simulate` |

1. Start your tutor. Open the newly printed address and confirm **Your build / Offline**. If a stage fails, the terminal lists what to revisit before opening a server.
2. Run the original **Passing scores** starter. Compare the highlighted row with your demo notes. The program still passes 3/6. Which row now has the largest counting error? Use **Trace** to explain why the same bug can matter more on a longer list.
3. Ask three times on that example. Compare levels and the type of help each question offers. Change the program until every example passes, run the checks and ask again. Record the level used for the extension question.
4. Stop the server and start the local simulation. Run the original **Passing scores** starter and ask twice without editing it. The first proposed hint contains a fabricated number. Compare the two source labels and explain why the app substituted a local question on one turn. No SIU request occurs.
5. Write down one example of a question that uses only valid numbers but could still mislead a learner. Propose a way to detect or review that type of mistake.

## 5. Add independent tests

Create `my_tests.py` beside `student.py`. Start from this pattern. Its arithmetic example demonstrates the testing framework. Replace that example with three tests of your own functions.

```python
import unittest
import student


class MyTutorTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(abs(-4), 4)


if __name__ == "__main__":
    unittest.main()
```

Use a new input for each policy. Consider a tie involving an overcount, a switch back to an earlier example and two signed numbers in the same question. Set the expected result before running the test. Run `py -3 my_tests.py` on Windows or `python3 my_tests.py` on macOS or Linux. Submit the three tests and their results.

## 6. Optional live comparison

Only use this route when your instructor authorizes gateway access. Stop the offline server. Connect to the SIU network or VPN and read the [gateway guide](../../README.md). The interpreter, tests and progress tracker remain local.

1. From this folder run `py -3 tutor.py --build --live` on Windows or `python3 tutor.py --build --live` on macOS or Linux.
2. Enter your assigned key at the hidden terminal prompt. If `SIU_AI_KEY` is already set the client uses it. Never enter a key in a browser field or save one in a file you submit.
3. Confirm **Your build / SIU gateway**. Run the unchanged **Passing scores** exercise. Checking the code does not contact SIU.
4. Select **Ask for a hint** once. This uses the shared client and your gateway budget. It sends the rule, selected evidence, hint level, allowed numbers, your question and up to two earlier turns. The exercise source stays local. Use only fictional data.
5. Compare the new hint with your offline question on the same failing input. The source label distinguishes **Qwen4** from a local fallback. Qwen4 uses low reasoning effort. A failed request or rejected response can still consume budget. Stop after the comparison and close the server.

Compare each question on three criteria. Give one point for matching the test evidence, one for offering a useful next step and one for leaving the repair to the learner. Cite the words that justify each score. If you stayed offline, compare your build’s second offline hint with the second simulated reply for the same input. State that no model was contacted.

## What to submit

| Evidence | Points |
| --- | ---: |
| Three exercise repairs with a prediction and a trace for each | 15 |
| Stage 1 chooses the focus and handles ties and perfect runs | 15 |
| Stage 2 respects history, case changes and the level limit | 15 |
| Stage 3 checks signed integers and rejects unsupported evidence | 15 |
| `my_tests.py` includes three independent tests and explanations | 15 |
| Comparison of two hints, source labels and a limitation of the filter | 15 |
| Short demonstration of your build, including a failed example and its revision | 10 |
| **Total** | **100** |

Submit `student.py`, `my_tests.py`, your written evidence and either a short classroom demonstration or an annotated sequence of observations. Include the 19 stage checks and three new test results. Personal details, keys and raw chats should stay out of submissions.

## If something goes wrong

- **The address stopped working.** Restart the server and use the new address. Leave the terminal running while you use the browser.
- **Your changes do not appear.** Save `student.py`, stop the old server and start with `--build`. Plain `tutor.py` always launches the baseline demo.
- **The hint button is unavailable.** Select **Run checks**. If you changed the code after a check, run it again before requesting a hint.
- **The editor rejects your code.** Use **Load starter**, then make one small change. Keep variable names, the initial counter and the loop structure intact.
- **A page reports an old version.** Return to the current tab or reload the printed address. This prevents sending a duplicate hint request.
- **The live gateway is unavailable.** Finish with `--build --simulate`. Report whether the hint was local, simulated or generated by the live model.

## How the parts fit together

| File | Role |
| --- | --- |
| [tutor.py](tutor.py) | Starts the server on the local machine and checks form submissions. |
| [studio.py](studio.py) | Interprets the restricted exercise, evaluates the cases and tracks the conversation. |
| [view.py](view.py) and [tutor.css](tutor.css) | Draw the editor, results, hint history and progress in the browser. |
| [student.py](student.py) | Holds the three policies you implement. |
| [milestones.py](milestones.py) | Describes each stage's expected behavior. |
| [test_tutor.py](test_tutor.py) | Checks the supplied app offline, including local form requests and a simulated model. |
| [gateway.py](../gateway.py) | Supplies the optional SIU model connection. |
