# Lab 01. AI programming tutor

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**3–5 hours**  Python loops, conditions and functions.

You are helping a classmate debug a grade counter. A score of 70 should pass, but the counter misses some students. Produce a corrected function and show which tutoring question helped you find the mistake.

## Before you begin

[Download the illustrated labs ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-Labs-Illustrated.zip) and extract the entire folder. If you opened `START-HERE.html` from the extracted ZIP, you already have the files. Keep the `API` folder together. Start a notes file for your predictions, observations and changes.

**Pick one environment.** The screenshots show examples from different systems so you can compare what you see. Follow the offline steps on one computer. The first run uses no API key.

Use [Python 3.10 or newer](https://www.python.org/downloads/). The offline examples use the standard library. The commands below start in the folder that contains `API`. Running a command from inside a ZIP will not work.

- **Windows.** Choose **Extract All**. In the extracted folder, click the File Explorer address bar, type `powershell` and press Enter. Run `py -3 --version`. If only `python` works and reports a supported version, use it in place of `py -3`.
- **WSL on Windows.** Open the extracted folder in PowerShell and run `wsl`. In Ubuntu, run `pwd` and `ls`. Look for `API`. If your shell opened elsewhere, use `cd` with the extracted folder’s Linux path under `/mnt/c/`. Run `python3 --version`. Use the Linux commands below and open the printed address in your Windows browser.
- **Linux desktop or VirtualBox.** Extract the ZIP inside Linux. Open a terminal in the extracted folder, run `ls` and `python3 --version`. In a desktop guest, keep both terminal and browser inside the guest. The address points back to the computer running the app. Leave the lab bound to its local address.
- **macOS.** Double-click the ZIP. In Terminal, type `cd ` with a trailing space, drag the folder containing `API` into the window and press Return. Run `ls` and `python3 --version`. Use the Linux commands below.

If you already see `run.py` in your `labs` folder, skip the directory change in step 1. If a command reports that it cannot open a file, run `dir` on Windows or `ls` on Linux or macOS. Check that `run.py` is in the current directory.

## Open the lab offline

1. Open a terminal as described above. From the folder that contains `API`, run `cd API/labs` once. Run the command for your platform below.

**Windows PowerShell**

```powershell
py -3 run.py 01 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 01 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

Look for Offline practice and the count_passes function. The three lines beginning with # set the hint preferences. Leave them alone and find the line that decides whether to count a score.

![The AI programming tutor practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Write down how many students should pass with scores of 69, 70 and 71. Now count how many the starter would pass.
4. In Edit the Python function and hint preferences, find the line beginning with if score. Leave the function and the three comment lines unchanged for your first run.

**Figure 1. The starting screen**

![The count_passes editor starts with hint 1, low effort and the condition score > 70. Run experiment is below the editor.](images/start.jpg)

## Why did the counter skip 70?

5. Choose **Run experiment**. Under **Tests passed**, expect 3/6. The starter contains a deliberate counting error. The tutor checks the same six lists each time.
6. Read Tests. Find **At cutoff**, where the only score is 70. Copy the Expected and Actual counts into your notes.
7. In Trace, read Before, Condition true and After in order. Did the counter move? Read Hint and describe what the question asks you to investigate.

**Figure 2. The first result**

![All three lists containing 70 fail. The At cutoff row shows one expected pass for \[70\] and zero actual passes.](images/result.jpg)

## Check your result

For [70], the expected count is 1 and the actual count is 0. The condition is false, so the counter stays at zero. The trace shows exactly where the point was lost.

**In your notes**  Each test checks a whole list of scores. A result of 3/6 means three lists had the right count. It does not tell you how many students passed.

**Next project**  This tutor already works. Your job here is to fix the grade counter. In Lab 1A you will program the tutor itself.

## Ask for another hint, then fix the counter

8. Scroll back to the editor. Open **Load a sample input** and choose **Second hint with history**. The sample replaces the editor contents.
9. Choose **Run experiment** again. Check for Hint level 2 and two Conversation rows. The earlier note comes from the line starting with # prior.
10. Compare the new Hint with the first. Which would help you trace a single score? Write down your reason.
11. Choose **Default** under **Load a sample input**. Change one comparison in the editor so a score of exactly 70 counts. Run again and aim for 6/6.

**Figure 3. Second hint with history**

![The second hint asks, “For that input, which branch ran and what happened to total?”](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Select Run experiment below the editor. In Experiment results, find Tests passed. The starter passes three of six lists. The first failure, At cutoff, contains only [70].
2. Scroll past the Tests table to Trace for. Read the row under Trace from left to right. For score 70, Before is 0, Condition true is False and After is 0.
3. Compare that row with the rule that 70 counts as a pass. The loop visited 70 but skipped the increment. Which part of the comparison excludes the cutoff?

![The At cutoff trace shows score 70, a starting count of 0, a false condition and an ending count of 0.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Return to the editor. The starter counts only scores strictly above 70. Replace `if score > 70:` with `if score >= 70:` to include equality. Keep the indentation and leave the rest of the function alone.
2. Select Run experiment. Look just below Experiment results for Tests passed. Expect 6/6.
3. In Tests, check the At cutoff row. Expected and Actual should both be 1. Then find Repeated cutoff. Both occurrences of 70 count, so [70, 70, 100] gives 3.
4. Check No scores as well. The empty list still returns 0. This rules out the shortcut of starting the total at 1.

![All six tests pass. The repaired counter returns 1 for \[70\], 3 for \[70, 70, 100\] and 0 for the empty list.](images/vm.jpg)

**Explain the difference.** Predict the count for [70, 69, 70, 71]. Would reversing the list change the answer? Trace the running total in each order to explain your prediction.

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 01 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 01 --web --live
```

12. In live mode, run the unchanged starter twice. Keep the question and hint level fixed. Change only # effort: low to # effort: high.
13. Qwen4 receives the test evidence and your question. Check Tutor for a local fallback. Offline, compare levels 1 and 2 instead and label both as local.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 01 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 01 --test
```

14. Save both versions of the function in your notes. Explain what your repair does for 69, 70 and 71. Leave the starter in 01-tutor/lab.py unchanged.
15. Try the **Syntax error** sample. Record the line and explain why this attempt produces no test table. Restore **Default**.
16. In a working copy of 01-tutor/test_lab.py, add a test method to TutorTests. Use inspect_function on your repaired code and evaluate the same four scores in two different orders. Assert the expected count twice.
17. Run the suite. It checks the tutor itself, separately from your six exercise cases. Award each coaching question one point each for accuracy, a useful next step and leaving the fix to you.

## Try one new list

Choose four scores, including 70 twice. Predict the count by hand. Start a method named test_my_order in TutorTests. Use evaluate(plan, scores)[0] for the returned count. What should stay the same if you reverse the list?

## What to submit

- Original and revised functions with your predicted count for each.
- An annotated trace for 70, the six-case results and the syntax diagnosis.
- Your new test and its result in both orders.
- Two tutoring questions, their sources and a reason for each score.

## If you get stuck

If the editor reports a format problem, restore Default and change only the comparison. Keep the original indentation, function name and variable names.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
