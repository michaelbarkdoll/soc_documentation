# Lab 11. Operating systems simulator

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**12–18 hours**  Python functions, queues and basic operating systems.

A one-tick job sits in a queue while other jobs run. Use two timelines to explain the delay, then add a scheduling rule and test how the operating system simulator handles competing requests.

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
py -3 run.py 11 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 11 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

In Experiment, “rr 2” sets a two-tick turn for each ready job. Find P4 in the workload in lab.py and predict how soon it will run after arrival.

![The Operating systems simulator practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Find rr 2 in the Experiment box. Round Robin lets each ready job run for at most two ticks per turn.
4. Open 11-os-simulator/lab.py and locate the four jobs. P4 arrives at tick 4 and needs one tick. Predict when it first runs.

**Figure 1. The starting screen**

![The experiment starts with rr 2, which gives each ready job up to two ticks before the next turn.](images/start.jpg)

## How long did P4 wait?

5. Select **Run experiment**. Find P4 on the timeline, then locate its start and end values in the Timeline table.
6. In Workload, check P4’s arrival and burst. Subtract arrival from finish to get turnaround. Subtract burst from turnaround to get waiting time.
7. Compare both values with the P4 row in Per job. Response time is first start minus arrival.
8. Repeat for P2. Find a stretch after its first dispatch when it still needs another turn.

**Figure 2. The first result**

![Under Round Robin, P4 starts at tick 8. It has waited four ticks since arriving at tick 4.](images/result.jpg)

## Check your result

P4 runs from tick 8 to tick 9. It spent five ticks in the system and one on the CPU, leaving four ticks waiting for service.

**In your notes**  Mark arrival, first start and finish on a time axis. The first delay measures response time. A job that returns to the queue can wait more than once.

## Change the scheduling policy

9. Replace rr 2 with priority. Select **Run experiment**. Look for P4 in Timeline and compare its new start with the one in your notes.
10. P4 now starts at 12. Count the ticks since its arrival. Explain why P1 can run to completion even after a higher priority job arrives.
11. Run rr 8 and fcfs separately. Compare the two timelines and check that each accounts for 13 busy ticks.
12. Run sjf. Use **Mean ticks** to find two policies with the same mean wait but different mean response times.

**Figure 3. P4 under priority scheduling**

![Under priority scheduling, P4 first runs at tick 12. Its wait increases to eight ticks.](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Select Run experiment. Find Timeline below Workload. The Start and End columns mark each interval in ticks, starting at zero.
2. Find the row for P4. It starts at tick 8 and ends at tick 9. Subtract the start from the end to check how many ticks it ran.
3. Compare tick 8 with P4’s arrival at tick 4. Inspect the P3 and P1 rows to see which jobs occupied the intervening ticks.

![Timeline shows P3 using ticks 4 and 5, P1 using 6 and 7, then P4 running for one tick at 8.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Return to Experiment, replace rr 2 with `paging 3` and select Run experiment. The number now sets the number of page frames.
2. Under Frames, confirm three slots. Read Pages in order. In References, follow the first three rows as pages 1, 2 and 3 fill those slots.
3. At the fourth reference, which page disappears to make room for 4? Compare the two policies again at the eighth reference, where page 1 is already present.
4. Count True entries in FIFO miss and LRU miss. Compare your totals with FIFO faults and LRU faults above the table. They should be nine and ten.

![Three frames serve twelve page references. FIFO records nine faults and LRU records ten.](images/vm.jpg)

**Explain the difference.** Predict whether a fourth frame will always help. Try “paging 4” with the same list and find the first reference where the two FIFO runs disagree.

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 11 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 11 --web --live
```

13. Ask Qwen4 to explain one original schedule. Check a numerical claim against a specific row in Timeline. Recompute it before accepting the explanation.
14. Offline, open test_provider_only_explains in test_lab.py. Compare the deliberately false explanation against the simulator and state which evidence you trust and why. Cite the exact interval.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 11 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 11 --test
```

15. Run the custom A, B and C sample. Check what happens at tick 2 and when the CPU is idle.
16. Compare paging 3 with paging 4. Record faults under both policies and locate the first hit disagreement. Try the alternate sequence in the guide.
17. Follow the memory and deadlock examples in the guide. Draw the holes under both placement rules. Find a request only one can fit. Trace each wait chain.
18. In a copy of 11-os-simulator/lab.py, implement Highest Response Ratio Next. Maximize (wait + burst) divided by burst at dispatch. Preserve arrival order on ties.
19. In test_lab.py, distinguish it from shortest job first. Extend the seeded checks for service totals, legal starts and nonnegative waits. Run the tests.

## Record the policy as well as the result

Use one row per process. Include arrival, service time, first start, finish and total wait. Under each timeline, add a second line that names the decision at every switch. Use the full guide in README.md for the remaining simulator inputs.

## What to submit

- Your simulator changes, distinguishing example and invariant tests.
- Two CPU timelines with text tables, calculations and an explanation of the delay.
- Page fault counts, memory diagrams and wait chains.
- A checked explanation with its supporting row and one limit of the workload.

## If you get stuck

A dot in the text chart can mark time before arrival or after completion. Compute wait from finish, arrival and burst instead of counting dots.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
