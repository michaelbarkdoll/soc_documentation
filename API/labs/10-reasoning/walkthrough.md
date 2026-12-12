# Lab 10. AI reasoning benchmark

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**8–12 hours**  Basic statistics, Python tests and binary search.

Your team wants to increase reasoning effort for every AI request. Build a small benchmark, separate accuracy from response time and write a recommendation that explains how much delay you would accept for a better answer.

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
py -3 run.py 10 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 10 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

Check for Offline practice above Task and repetitions. The text “search 1” requests one binary search trial at each of three reasoning settings.

![The AI reasoning benchmark practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Leave search 1 in Task and repetitions. This selects one search problem and one trial at each of three effort levels.
4. Open 10-reasoning/lab.py. Read the search question in BANK. With indices 0 through 14 and value twice the index, count midpoint checks until you find 18.

**Figure 1. The starting screen**

![The editor contains search 1. Each repetition would cost three live requests. Practice mode sends none.](images/start.jpg)

## What counts as a correct answer?

5. Select **Run experiment**. Check that Mode says Offline scorer demonstration. The program is grading supplied sample replies.
6. Under Observations, follow the search rows for low, high and xhigh. Scroll across the table to compare answer, format_ok and correct.
7. Check Questions for the reference answer. Compare your midpoint count with the reply.
8. In **Summary**, find live_replies and mean_s. Write down whether you have enough information to say which level was fastest.

**Figure 2. The first result**

![One task runs once at each of three effort levels. The offline scorer uses the same example for each and measures no model.](images/result.jpg)

## Check your result

The search visits values 14, 22 and 18. The answer is three probes. A reply of 9 gives the matching index instead. A valid integer can still be wrong.

**In your notes**  Keep one row for each effort. Record the proposed answer, the score and the reason. Separate a readable but wrong answer from one the scorer cannot parse.

## Compare low, high and xhigh

9. Open **Load a sample input**. Choose all 1, then select **Run experiment**. Check that Design shows six tasks and one trial at three efforts.
10. Under **Summary**, compare correct with attempts for low. Four correct tasks out of six give 66.7 percent accuracy. Repeat for high and xhigh.
11. Locate a code row in Observations. The sample passes two of six individual checks. Does that make the whole task correct?
12. Choose search 3 and run again. Track the first effort in each trial to see how the runner rotates order.

**Figure 3. Paired results for all 1**

![For the six offline tasks, high and xhigh each tie low six times. Neither comparison has a win or a loss.](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Select Run experiment with search 1 unchanged. Scroll below Summary to Paired comparisons.
2. Read the high and xhigh rows. Each compares one result with low and shows one tie, zero wins and zero losses.
3. Find the three search rows under Observations. Verify whether the tie came from correct or incorrect answers. With no wins or losses, sign_test_p is unavailable.

![High and xhigh each tie low once. Both have zero wins, losses and incomplete pairs. The sign test is unavailable.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Return to Task and repetitions. Enter `search 3` and select Run experiment.
2. Read Mode and Design just below Experiment results. One task times three trials times three efforts gives nine observations.
3. Scroll to Observations. Group rows by trial and record which effort appears first each time. Check the order against the rotation in lab.py.
4. Return to Paired comparisons. Expect three ties per row. Check that live_replies in Summary stays at zero before drawing conclusions about response times.

![Mode identifies offline scoring with sample replies. Design shows one task, three trials and three efforts.](images/vm.jpg)

**Explain the difference.** If one high-effort request failed, how many high versus low comparisons would remain complete? Explain how this would affect the accuracy denominator.

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 10 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 10 --web --live
```

13. With access, return to search 1 for three Qwen4 generations. Keep the prompt fixed. Record order, response, time and any reported tokens for each effort.
14. Offline, use the supplied replies to test the scoring rules. Leave time and token counts unknown. Equal sample scores cannot establish which effort performs best.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 10 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 10 --test
```

15. Write a hypothesis and a maximum acceptable delay. In a copy of 10-reasoning/lab.py, add one numeric task to BANK and a sample reply to FIXTURE. Derive the answer by hand. Reserve a second version for later.
16. In test_lab.py, test a correct number, a plausible mistake and a malformed reply. Update task counts. Run the suite and check the complete trial now plans 21 generations.
17. Pair high and xhigh separately with low by task and trial. Count wins, losses, ties and incomplete pairs. Explain how missing replies affect overall accuracy.
18. Plot accuracy against mean seconds. Include a text table. If offline, sketch labeled axes and identify the measurements you still need.

## Decide how to count a trial

Use one row per task, repetition and effort. Include planned order, response, verdict and time if measured. Use the same denominator when comparing efforts. Keep the supplied fixtures separate from any live trials.

## What to submit

- Your hypothesis, request budget, new task, derivation and scoring tests.
- A run log with planned and actual counts, paired comparisons and failures.
- A chart and equivalent text table, or the offline chart plan.
- A one-page decision memo explaining your evidence and one scoring limitation.

## If you get stuck

If your live count is unexpectedly large, stop before submitting again. The first word chooses a task and the number sets repetitions for all three efforts.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
