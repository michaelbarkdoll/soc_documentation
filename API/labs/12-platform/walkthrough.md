# Lab 12. Enterprise AI service platform

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**20–40 hours**  Python classes, SQLite, transactions and unit tests.

You are building a shared AI service for two classmates. Trace who can see each answer and what happens if a worker stops. Extend the queue so interrupted work can recover and users can check progress.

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
py -3 run.py 12 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 12 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

Under Prefix a question, notice the word search before the campus question. This word tells the worker which service to use. Predict whose history should contain the answer.

![The Enterprise AI service platform practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Find the box beginning Prefix a question. Keep search How can I use a campus application from home? as the first request.
4. Open 12-platform/lab.py. Locate the four sample documents. Predict which document should help and whether another student should see this answer.

**Figure 1. The starting screen**

![The search request asks about using a campus application from home. Its prefix selects the service.](images/start.jpg)

## Who can see the completed job?

5. Select **Run experiment**. Under Initial queue, record how many jobs were waiting. Compare that count with the IDs under **Worker order**.
6. Find the first row in **Student history**. Record route, state and the document ID in answer. Verify its text against the sample document.
7. Under Administrator metrics, compare the completed count with the worker order. Identify the value shown for unreported tokens.
8. Read Isolation checks. Explain what the peer and the administrator can each see.

**Figure 2. The first result**

![Student history shows search job 1 as completed. Its answer cites D1 and recommends the campus VPN. Duration is unavailable.](images/result.jpg)

## Check your result

One search job completes and returns D1, the campus VPN passage. The peer’s history remains empty. A local search can finish successfully without generating any model usage data.

**In your notes**  Use one row per job. Include the owner, route, current state, visible result and reported usage. A missing value means you cannot measure that quantity.

## Follow two jobs through one queue

9. Open **Load a sample input** and choose **Two chat turns**. The vertical bar separates two jobs in the same submission. Select **Run experiment** once.
10. Check Initial queue for two waiting jobs and **Worker order** for 1 followed by 2. Compare both answers in **Student history**.
11. The second answer counts one earlier completed turn. Which part of the first job could help interpret the word it?
12. Submit just chat Give an example of it. in a new run. Check the earlier turn count again. Explain what starting a fresh database changed.

**Figure 3. Two chat turns in one submission**

![The initial queue contains two jobs. Worker order lists job 1 followed by job 2.](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Select Run experiment with the search request unchanged. Below Worker order, find Student history. Check which document ID appears in the answer.
2. Scroll past Administrator metrics to Isolation checks. Find Peer history empty and Student denied access to administrator dashboard.
3. Explain each result separately. Which check protects another student’s conversation? Which restricts access to the service totals?

![Isolation checks report an empty peer history and a denied student request for the administrator dashboard.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Return to the input box. Replace the entire request with `auto What is a Python list comprehension?` and select Run experiment.
2. Find Student history below Worker order. Read route and state. The service selected code and the job completed. The question remains visible in prompt.
3. Read the answer. This offline example counts zero earlier completed turns. Under Administrator metrics, verify that Jobs by service counts one code job.
4. Locate the keyword Python in the offline rule in route_request. Explain why an automatic request and a completed code job refer to the same queue entry.

![The automatic Python question becomes one completed code job with zero earlier turns. Duration is unavailable.](images/vm.jpg)

**Explain the difference.** Try “auto How can I use a campus application from home?” Predict which keyword will change the route. Compare the selected service and answer with the original search.

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 12 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 12 --web --live
```

13. If authorized, choose **Automatic routing**. D3-Nano selects a service before the selected model responds. Compare the route and call count with the local keyword rule.
14. Offline, also try **Read the dialog** and **Queue boundary test**. Record the model each would use. Mark any missing usage values as unknown.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 12 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 12 --test
```

15. In a copy of 12-platform/test_lab.py, follow the fake clock example. Check that an over-limit batch adds no jobs. Test the 60-second boundary and an independent peer submission during cooldown.
16. In lab.py, record claim time, attempt count and a unique claim ID. Restart a worker after a simulated interruption using a temporary database. Reject late writes and cap attempts.
17. Build a local status view with separate student history and administrator totals. Show queue depth, completions, failures, observed tokens and missing counts in text.
18. Run the tests. Mock a failure followed by success. Verify the failed turn stays out of chat. Compare the optional offline container with the native run or review the Dockerfile.

## Break the project into milestones

First draw the path from submission to the saved result. Then add the clock tests, simulate a worker stopping, and finally build the status view. At each step record what the student can see and what only the administrator can see.

## What to submit

- Your design diagram, service, status view, tests and run instructions.
- A table of model calls by job with missing values marked.
- An interrupted-worker trace showing the result of a late write.
- A failure analysis covering duplicate costs, privacy and limits before deployment.

## If you get stuck

If the second question forgets the first, use Two chat turns and submit both together. Each press of Run experiment creates a fresh demonstration database.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
