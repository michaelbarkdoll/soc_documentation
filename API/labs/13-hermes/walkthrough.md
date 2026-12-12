# Lab 13. Computer use with Hermes and Holo4

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**8–12 hours**  Python, JSON and basic virtual machine concepts.

A window changes while an assistant decides which button to press. You will examine a proposed click, extend a Python check to reject the wrong window and document what evidence would prove a real action occurred.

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
py -3 run.py 13 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 13 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

Open Inspect the sample screenshot and locate Save. Leave “save” in the Action box. This page simulates a proposed click without controlling your desktop.

![The Computer use with Hermes and Holo4 practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Open **Inspect the sample screenshot**. Find Cancel and Save. Decide which control would keep the draft.
4. Leave save in the Action box. The web exercise only simulates a decision. It cannot click anything on your computer.

**Figure 1. The starting screen**

![The action field contains save. The local experiment compares a proposal against simulated controls.](images/start.jpg)

## Would this proposal save the draft?

5. Select **Run experiment** and read Goal and Condition. Scroll to Snapshot. Find the index beside Save.
6. In Proposal, find the action and element in the arguments. Match the element number to the label under **Current controls**.
7. Return to Decision. Did the checks allow the proposal? Copy the text under After into your log.
8. Explain why a successful simulation alone cannot establish that an application changed or that a file exists.

**Figure 2. The first result**

![The snapshot lists Cancel at index 11 and Save at 17. The simulation validates the action without sending desktop input.](images/result.jpg)

## Check your result

Snapshot assigns Save index 17 in this example. The proposal matches, so After shows Mock draft saved. A real window can assign a different index to the same label.

**In your notes**  Copy three separate facts into your notes. What did the assistant propose? What was visible when the check ran? What change did the practice app report?

## Change the window before approval

9. Replace the input with save stale and select **Run experiment**. Compare Snapshot and **Current controls**. Find the instruction to recapture in Decision.
10. Even if the labels look identical, the window revision changed. Verify that After reads No change. Record which check stopped the proposal.
11. Run cancel missing and save duplicate separately. Count matching labels in each current list. What makes each choice unsafe?
12. Try cancel with no added condition. Check its element number and compare the result with the original save run.

**Figure 3. A stale Save proposal**

![The condition is stale. The decision reads, “Stop. Recapture the changed window.”](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Select Run experiment. In Snapshot, find the index beside Save. Compare it with the proposed element in Proposal and the label under Current controls.
2. Scroll below Current controls to After. Read Mock draft saved, then read Verification.
3. Record the simulated result separately from the proposed click. What evidence would you still need before saying that a real application changed?

![After reads Mock draft saved. Verification explains that the simulation only checks the proposed action.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Return to Action. Enter `save duplicate` and select Run experiment.
2. Read Decision above Snapshot. The message says the requested label is absent or ambiguous. In the original Snapshot, Save appears once at index 17.
3. Scroll past Proposal to Current controls. Count the Save labels at indices 17 and 25. Identify which part of the warning applies here.
4. Under After, verify No change. Explain why finding the proposed index in the current list is insufficient when two buttons share a label.

![Current controls lists two Save buttons at indices 17 and 25. After reads No change.](images/vm.jpg)

**Explain the difference.** Predict what “cancel missing” will show. Compare the warning with the duplicate case and explain how the current controls distinguish the two problems.

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 13 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 13 --web --live
```

13. With access, try save, cancel and save stale individually. Holo4 receives a fixed classroom image and proposes one action. Match each proposal with the current controls. Reject coordinates.
14. Offline, compare your simulations with 13-hermes/validation.json. Keep model requests, human approval and application events in separate columns.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 13 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 13 --test
```

15. In a copy of 13-hermes/lab.py, give the simulated snapshot and current window separate identities. Update gate to reject a different window even when index, label and revision match.
16. In test_lab.py, test an unchanged window, a second window reusing an index and two simultaneous proposals. Verify that rejected attempts leave the state unchanged.
17. Use the guide’s guest setup with an instructor. Keep Hermes and the practice app inside a disposable guest. Inspect once without clicking. If isolation or approvals are unavailable, record the blocker.
18. Use fresh sessions for Save and Cancel. Approve only one uniquely indexed action per trial. Check the label and log before any retry. End the sessions and reset the guest.

## Separate a proposal from an action

Make a log with columns for requested control, current window, current index, proposed index, decision and observable event. In the simulation, mark the event as simulated. In a guest, keep an unverified click marked unknown.

## What to submit

- Validator changes, focused tests and test results.
- One log row per trial with mode, guest platform, versions, goal, current index, decision, observed result and discrepancy.
- Explain a stale proposal and a blocked or uncertain action. Mark unperformed trials. Omit credentials and captures.

## If you get stuck

If the model reports success but the label seems unchanged, stop. Inspect the guest event log. A failed response can follow a completed action.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
