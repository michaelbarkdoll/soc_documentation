# Lab 07. Automated code review and testing

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**8–12 hours**  Python functions, tests, comparisons and code changes.

You are reviewing two proposed code changes. One affects grading and the other affects a catalog. Produce a review with small examples, then teach the checker to detect a problem it currently misses.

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
py -3 run.py 07 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 07 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

Check that the input box contains grades. In grades.before.txt, find the promise about a score of 70. Predict what a caller should receive when no feedback log is supplied.

![The Automated code review and testing practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Read 07-code-review/grades.before.txt and grades.after.txt as text. Predict who passes for scores 69, 70 and 71. What should happen when callers omit the log?
4. In Choose grades or catalog, optionally followed by clean for a control run, keep grades in the editor.

**Figure 1. The starting screen**

![The editor contains grades. The prompt also offers catalog and the option to add clean for a control run.](images/start.jpg)

## Can you reproduce the review finding?

5. Choose **Run experiment**. In Changes, find the lines marked with a minus and a plus. These show removed and added text.
6. Locate the comparison in **Current source**. Under Boundary tests, find the one input where Expected and Observed disagree. Record the input and line number.
7. In Static findings, identify the second warning. Trace two calls to feedback on paper, each with a different name and no explicit log. What could the second caller see?

**Figure 2. The first result**

![The checks for 69 and 71 pass. For 70, the expected result is True and the observed result is False.](images/result.jpg)

## Check your result

For a score of 70, the rule promises a pass but the revised function returns false. The comparison on line 3 explains the failed test. No submission needs to run.

**In your notes**  A finding should give someone enough information to reproduce the problem. Write the function, the input, what you expected and what the changed code would do.

## Test for missed problems and false alarms

8. Replace grades with catalog. Choose **Run experiment** and read the contract in **Current source**. How many results should a single left entry produce?
9. Trace left = [7] and right = [7, 7] on paper. Mark each time the append line would run. Compare with the contract.
10. Read **Static evaluation**. The checker catches two of three labeled issues. Which rule and function appear in Missed?
11. Run grades clean and catalog clean separately. Confirm that Changes reports an unchanged baseline. For a clean example, count false alarms directly.

**Figure 3. The grades clean control**

![In the clean grades run, all three checks pass. The observed results for 69, 70 and 71 are False, True and True.](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Select Run experiment. Under Experiment results, find Case and then Changes. The minus lines show the removed code and the plus lines show its replacement.
2. Compare the two return statements in passed. The comparison changes from >= 70 to > 70. Trace a score of exactly 70 through both expressions.
3. Find the revised feedback signature. It now supplies an empty list as the default log. Follow two calls on paper and decide whether the second caller starts with a fresh list.

![The grades comparison changes from >= 70 to > 70. The feedback function replaces its default of None with an empty list.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Replace grades with `catalog` and select Run experiment. In Current source, read the promise in common before checking its loops.
2. Trace left = [7] and right = [7, 7] on paper. The inner loop matches twice and appends twice. The function promises one result for this left entry.
3. Scroll past Branch estimate to Static evaluation. Find Missed. The entry duplicates/common identifies the rule and function that the checker overlooked.
4. Compare True positives and False positives. The two findings are correct, so precision is 1.0. Finding two of three known problems gives recall of 0.667.

![Static evaluation reports two true positives, no false positives and one miss, duplicates/common. Recall is 0.667.](images/vm.jpg)

**Explain the difference.** Reverse the inputs so the repeated ID is on the left. How many results should you keep now? Explain why removing all duplicate output values would break the promise.

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 07 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 07 --web --live
```

12. In live mode, repeat all four inputs. Qwen4 reviews the changes and numbered source. Compare accepted findings, rejected records and Combined evaluation. Count overlapping rule and function pairs once.
13. Offline, record the static findings. Leave the model columns untested and use your hand trace to explain the missed case.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 07 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 07 --test
```

14. Before editing, run the original tests. For each changed function, write its promise, the relevant line and a minimal input that exposes the problem. Never execute the text samples or model suggestions.
15. Compare the number of checks for lists of sizes n and m with the cost of building a lookup set. Explain the memory trade-off.
16. In a copy of 07-code-review/lab.py, extend static_checks to flag duplicates when a matching inner loop can append repeatedly. Leave the expected labels fixed.
17. Add positive and negative cases to test_lab.py, including a loop that stops after its first match. Update the old catalog expectation with justification. Rerun the suite and compare all four inputs.

## Build a review log

Use one row for each finding. Include the input name, line, predicted defect, expected label and reviewer. A clean input can expose a false alarm. If you ran only the local checker, leave the model result untested.

## What to submit

- A review with line numbers, minimal examples and a complexity explanation.
- Your new rule, positive and negative tests, and results before and after the change.
- A four-case reviewer comparison with false alarms and rejected records.
- A recommendation for automatic warnings and human review.

## If you get stuck

If Boundary tests is empty, check whether the function ends with a supported simple comparison. An empty list means that no probe ran.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
