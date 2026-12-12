# Lab 02. Intelligent IT help desk

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**4–6 hours**  Python dictionaries, conditions and basic SQL.

You are on a campus help desk. Decide which requests can go to a specialist and which need staff review. Recommend a threshold using a queue audit and a checked draft reply.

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
py -3 run.py 02 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 02 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

Find Enter one fictional support request. The sample asks which VPN connection reaches the lab network from home. Predict a team and decide whether the message suggests a group outage.

![The Intelligent IT help desk practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Read the request in Enter one fictional support request. Which team should handle a student connecting to the lab from home?
4. Predict two things separately. Is the request clear? Does it sound like a whole class has lost service?

**Figure 1. The starting screen**

![The support request asks which VPN connection to use to reach the lab network from home.](images/start.jpg)

## Where did ticket 9 go?

5. Choose **Run experiment**. Find Ticket 9 and confirm that Classifier for this ticket says Keyword rules. The other eight requests are fixed examples.
6. Write down Proposed team, Single clear issue score and **Group outage score**. Compare the proposal with Final queue and Priority.
7. Find Source and Evidence. Underline one instruction in Draft for staff review that the article supports.
8. Under Open queue including new ticket, add the Open values. Then count the rows in Labeled examples with keyword routing.

**Figure 2. The first result**

![The VPN ticket goes to the network queue with Normal priority.](images/result.jpg)

## Check your result

The VPN request goes to network with normal priority and article N-07. The queue has nine tickets, but only eight have labels. Score routing accuracy on those eight.

**In your notes**  Keep a row for each request. Separate the topic, priority and decision to ask a human. A clear topic can still involve many people.

## Test the rule for human review

9. Return to the editor, open **Load a sample input** and select **Classroom outage**. Predict the priority, then choose **Run experiment**.
10. Find **Group outage score**. At 0.70 or above, the policy sends the request to review with high priority, even if the issue is clear.
11. Load **Vague request** and run again. Check that this ticket reaches review at normal priority. Which score explains the difference?
12. Select **Strict print threshold**. Keep the print request unchanged. Run with # threshold: 0.50, then 0.80 and 0.98 on the first line. Count review rows only in the labeled table.

**Figure 3. Classroom outage**

![The classroom outage goes to the review queue with High priority.](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Choose Run experiment. Under Experiment results, find Ticket 9. Scroll past Classifier for this ticket to Proposed team. The keyword rules propose network.
2. Read the next three fields. Single clear issue score is 0.93, Group outage score is 0.04 and Clarity threshold is 0.8.
3. The clarity score meets the threshold and the outage score is below 0.70. Scroll to Final queue and Priority to confirm network and Normal.

![The proposed team is network. Clarity is 0.93, the group outage score is 0.04 and the clarity threshold is 0.8.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Return to the request box. Replace the entire message with `I need help.` You can also open Load a sample input and choose Vague request.
2. Choose Run experiment. Under Proposed team, compare the new clarity score of 0.15 with the same threshold of 0.8.
3. Scroll to Final queue. It now says review. Check Priority and Routing reason. Priority is Normal because the message is unclear and gives no sign of a group outage.
4. Read Draft for staff review. Explain why asking a person to check this request is more useful than sending VPN instructions.

![The final queue is review with Normal priority. The routing reason says the issue is below the clarity threshold.](images/vm.jpg)

**Explain the difference.** If the clarity score stayed at 0.15 but the outage score reached exactly 0.70, which priority would you expect? Read the first condition in route to check.

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 02 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 02 --web --live
```

13. In live mode, D3-Nano proposes a topic and two scores for ticket 9. Qwen4 drafts a reply only for routine requests. Compare Evidence with each instruction.
14. Offline, audit the supplied article and keyword route. Mark live routing as untested. Both modes use the same eight local examples.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 02 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 02 --test
```

15. Read route in 02-help-desk/lab.py. With clarity and threshold both 0.80, predict the outcome for outage 0.69 and again for 0.70. Explain which check takes precedence.
16. For each print threshold, record review count, matched labels out of eight and the ticket IDs whose routes changed. Keep ticket 9 separate.
17. Write four new fictional requests. Label each before testing. Include an ambiguous request with two equally plausible topics. Run them individually offline and, if available, live.
18. Compare your labels with the final queues. Recommend one threshold and weigh the cost of missing a group outage against reviewing too many routine questions.

## Keep a routing log

Use one row per request. Give the row columns for your label, the predicted team, clarity, outage score, final queue and priority. If you have no model draft, write your own two-sentence reply from the article and mark it as yours.

## What to submit

- Three threshold rows with counts and a short explanation of the two boundary cases.
- Four labeled requests, observed routes and one difficult decision.
- One draft marked against its article ID and evidence.
- A recommendation that explains the cost of both kinds of error.

## If you get stuck

If every request goes to review, check the first line. A threshold of 0.98 exceeds even the clearest offline example. Try 0.80.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
