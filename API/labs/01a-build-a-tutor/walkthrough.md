# Lab 1A. Build your own AI programming tutor

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**4–6 hours**  Python functions, lists and dictionaries. Try Lab 1 first if traces are new to you.

A learner has two wrong answers. One is off by one, the other by three. Which should the tutor discuss first? You will build the part that chooses a test, adapts a hint and rejects unsupported numbers.

## Before you begin

[Download the illustrated labs ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-Labs-Illustrated.zip) and extract the entire folder. If you opened `START-HERE.html` from the extracted ZIP, you already have the files. Keep the `API` folder together. Start a notes file for your predictions, observations and changes.

**Pick one environment.** The screenshots show examples from different systems so you can compare what you see. Follow the offline steps on one computer. The first run uses no API key.

Use [Python 3.10 or newer](https://www.python.org/downloads/). The offline examples use the standard library. The commands below start in the folder that contains `API`. Running a command from inside a ZIP will not work.

- **Windows.** Choose **Extract All**. In the extracted folder, click the File Explorer address bar, type `powershell` and press Enter. Run `py -3 --version`. If only `python` works and reports a supported version, use it in place of `py -3`.
- **WSL on Windows.** Open the extracted folder in PowerShell and run `wsl`. In Ubuntu, run `pwd` and `ls`. Look for `API`. If your shell opened elsewhere, use `cd` with the extracted folder’s Linux path under `/mnt/c/`. Run `python3 --version`. Use the Linux commands below and open the printed address in your Windows browser.
- **Linux desktop or VirtualBox.** Extract the ZIP inside Linux. Open a terminal in the extracted folder, run `ls` and `python3 --version`. In a desktop guest, keep both terminal and browser inside the guest. The address points back to the computer running the app. Leave the lab bound to its local address.
- **macOS.** Double-click the ZIP. In Terminal, type `cd ` with a trailing space, drag the folder containing `API` into the window and press Return. Run `ls` and `python3 --version`. Use the Linux commands below.

If you already see `tutor.py` in your `01a-build-a-tutor` folder, skip the directory change in step 1. If a command reports that it cannot open a file, run `dir` on Windows or `ls` on Linux or macOS. Check that `tutor.py` is in the current directory.

## Start the offline demo

1. Open a terminal as described above. From the folder that contains `API`, run `cd API/labs/01a-build-a-tutor` once. Run the command for your platform below.

**Windows PowerShell**

```powershell
py -3 tutor.py
```

**macOS, WSL or Linux**

```bash
python3 tutor.py
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

Find Demo / Offline above the three exercises. The counter starts at 0 of 3 complete. You can switch exercises without leaving the page.

![The offline tutor starts at zero completed exercises. Choose Passing scores, Cold days or Inventory.](images/windows.jpg)

## Find the two places where you will work

3. In the browser, find **Demo / Offline** and **Passing scores**. This editor changes the learner’s program. Predict how the loop handles a single score of 70.
4. In a text editor, open student.py. These three unfinished functions will change how the tutor coaches a learner. Leave them alone until you have tried the demo.

**Figure 1. The learner’s editor**

![Passing scores asks for a count of scores at or above 70. The program starts with a strict greater-than comparison.](images/start.jpg)

## Watch the demo choose a failure

5. Leave the starter unchanged. Select **Run checks**. The loop passes three of six tests. Find the first highlighted mismatch in **Test results**.
6. Under Trace for [70], compare Before, Condition and After. Copy that row into your notes. What should the counter do at exactly 70?

**Figure 2. The first failing example**

![Three of six tests pass. For \[70\], the expected count is 1. The trace shows a false condition and a count that stays at 0.](images/result.jpg)

## Ask twice about the same mistake

7. In **Tutor conversation**, type “Where should I start?” under Your question and select **Ask for a hint**. Record the source, level and one thing the question asks you to inspect.
8. Ask again without editing the loop. Compare the two hints. The offline tutor uses the evidence and the hint level. It does not interpret your wording.

**Figure 3. The first coaching question**

![The student asks, “Where should I start?” The level 1 offline tutor replies, “What should the count be for \[70\]?”](images/compare.jpg)

## Repair the three practice programs

9. In the browser, change one comparison in **Python exercise**. Select **Run checks**. Look for six passing tests and one completed exercise. If needed, use **Load starter** to reset this exercise and its conversation.
10. For **Cold days** and **Inventory**, predict a result, run the checks and ask for a hint. In one loop, investigate the boundary. In the other, follow the amount added to the counter.

**Figure 4. The repaired score counter**

![All six checks pass. The message asks you to explain the change, then try another exercise or design a seventh test.](images/repair.jpg)

**Checkpoint**  For each exercise, save your prediction, the first failed input, expected and actual counts, trace, edit and new result. Stop when all three are complete.

11. Press **Ctrl+C** in the terminal. A restart clears the demo’s progress. Test the supplied app from the same folder. Expect 16 passing tests.

**Windows**

```powershell
py -3 tutor.py --test
```

**macOS, WSL or Linux**

```bash
python3 tutor.py --test
```

These 16 tests check the supplied app. The next three checks grade your work in student.py. An unfinished function produces a message until you implement it.

## Try two more exercises

Restart the demo with the command at the top of this guide if you stopped it. Use the original programs in a fresh session. Save your notes before stopping the server again.

### Read the evidence · Ubuntu on WSL

1. Select Cold days. Predict whether a temperature of exactly zero is below freezing before you select Run checks.
2. Find the highlighted row for [0]. Expected is 0 but Actual is 1. Below the table, trace the change from 0 to 1. The comparison allowed the boundary through.
3. Ask for a hint and correct the comparison. Run the checks again and explain why a negative temperature still counts.

![Cold days passes four of six checks. For \[0\] the condition is true and the counter increases to one.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Switch to Inventory. Leave the starter untouched and select Run checks. Two of the six tests pass.
2. Read the highlighted row for [3]. The condition is true. The trace shows the total jumping from 0 to 2 when only one item qualified.
3. Compare [3] with [4, 3, 1, 0]. Three values qualify in the longer list. Why is the actual count six?
4. Change the amount added to the counter. Keep the comparison unchanged. Run the checks and look for 6/6.

![Inventory passes two of six checks. One qualifying item changes the count from zero to two.](images/vm.jpg)

**Explain the difference.** Which example would you use to teach the difference between a bad comparison and a bad update? Explain how the trace would change.

## Build the three coaching rules

Open student.py. Keep each function name and parameters. Replace its raise NotImplementedError line, save and run the matching check. Read milestones.py for the failing input if a check fails.

## Which test should the tutor show?

In select_focus(rows), use the expected and actual counts. Return the zero-based index of the first row with the largest absolute error. For an empty or perfect run return None. Keep the rows unchanged. Test a tie. Expect six checks to pass.

**Windows**

```powershell
py -3 tutor.py --check 1
```

**macOS, WSL or Linux**

```bash
python3 tutor.py --check 1
```

## How specific should the next hint be?

In choose_level(case, history), begin at 1. If the most recent turn is about this case, advance one level up to 3. A new case starts at 1. Predict the levels for A, A, B, A. Expect six checks to pass.

**Windows**

```powershell
py -3 tutor.py --check 2
```

**macOS, WSL or Linux**

```bash
python3 tutor.py --check 2
```

## Does the proposed question invent a number?

In numbers_ok(question, allowed), find signed integers with the supplied pattern. The matches are strings. Compare integer values with the evidence set. Every number must be supported. A question with no numbers passes this check. Expect seven checks to pass.

**Windows**

```powershell
py -3 tutor.py --check 3
```

**macOS, WSL or Linux**

```bash
python3 tutor.py --check 3
```

**Debugging**  If a stage fails, copy one example onto paper. Trace your function by hand and identify the first value that differs from your prediction. Test this case again before moving on.

## Compare your tutor with the demo

**Windows**

```powershell
py -3 tutor.py --build
```

**macOS, WSL or Linux**

```bash
python3 tutor.py --build
```

12. Open the new address. Check for **Your build / Offline**. Run the original **Passing scores** starter. Both tutors see 3/6. Which failing row does yours choose? Explain why one bug can have a larger effect on a longer list.
13. Ask three times without editing the code. Copy the wording, source and level of each hint before stopping. Repair the loop, run the checks and ask once more. Explain the change in coaching.
14. Press **Ctrl+C**. Start a simulated model using the next command. This works offline.

**Windows**

```powershell
py -3 tutor.py --build --simulate
```

**macOS, WSL or Linux**

```bash
python3 tutor.py --build --simulate
```

15. Open the new address. Run the unchanged **Passing scores** starter and ask twice. Copy both questions and their source labels. The first proposal introduces a number outside the evidence. Which question does the learner actually receive?
16. Give one example of a misleading question that contains only allowed numbers. Explain how a person could catch that mistake. Stop the server with **Ctrl+C**.

## Optional comparison with Qwen4

On campus or SIU VPN, start the live build. Enter your SIU key only at the terminal prompt. Use the supplied example and no personal data. Each hint can spend gateway budget even if the app falls back to local coaching.

**Windows**

```powershell
py -3 tutor.py --build --live
```

**macOS, WSL or Linux**

```bash
python3 tutor.py --build --live
```

Run the same checks. Ask for one hint. Copy the hint and its source, Qwen4 or local. Save your notes and stop the server. If you stayed offline, use the simulation in your comparison.

## Test your own design

17. Create my_tests.py beside student.py. Copy the unittest example from README.md and replace its arithmetic example with three independent tests. Give each method a name beginning with test_.
18. For select_focus, use two equally large errors in different directions. For choose_level, change cases and then return to an earlier case. For numbers_ok, include a negative integer and a larger number containing a valid digit.
19. Write down the expected outcome before each test. Explain what mistake each test would catch. Save and run your three tests.

**Windows**

```powershell
py -3 my_tests.py
```

**macOS, WSL or Linux**

```bash
python3 my_tests.py
```

## Decide which hint helped more

Compare the second offline and simulated hints on the same failure. If you used Qwen4, compare the first offline hint with the first live hint instead. Give one point each for matching the evidence, suggesting a useful next step and leaving the repair to the learner. Quote the words behind each point. Label the source of both questions.

## What to submit

- Your student.py and my_tests.py with the 19 stage results and three independent test results.
- Three predictions, traces and repairs. Show one failure and its revision in a short demonstration or annotated notes.
- Your two scored hints, their sources and a limitation of the number check. Exclude credentials, personal details and raw chats.

## If your edits do not appear

Save student.py, stop the old server and start with --build. Plain tutor.py always opens the demo.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
