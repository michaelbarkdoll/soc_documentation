# SIU AI Gateway Labs

[Open the lab directory](https://www2.cs.siu.edu/~mbarkdoll/labs/) or start with [Scenario 0](https://www2.cs.siu.edu/~mbarkdoll/labs/scenario-0/). You’ll run a short Python program, ask Qwen4 to explain the result and change the input to check the explanation.

## Choose a scenario

Select a title for the guided lesson. To work on your computer, download that scenario’s ZIP, extract it into a fresh folder named after the ZIP and open `START-HERE.html` inside. Keep the other files together. The **Files** column lets you read the same code and examples on GitHub.

| Scenario | What you’ll do | Download | Files |
| --- | --- | --- | --- |
| [0. Ask AI to explain Python code](https://www2.cs.siu.edu/~mbarkdoll/labs/scenario-0/) | Check Qwen4’s explanation against what Python prints. | [Code-Explainer ZIP](https://raw.githubusercontent.com/michaelbarkdoll/soc_documentation/master/API/downloads/SIU-Code-Explainer.zip) | [Scenario 0 files](scenarios/SIU-Code-Explainer/) |
| [1. Clear the help-desk backlog](https://www2.cs.siu.edu/~mbarkdoll/labs/projects/scenario-1/) | Turn tickets into a CSV and prove every ticket appears once. | [Backlog ZIP](https://raw.githubusercontent.com/michaelbarkdoll/soc_documentation/master/API/downloads/SIU-Backlog.zip) | [Scenario 1 files](scenarios/SIU-Backlog/) |
| [2. Route the next ticket](https://www2.cs.siu.edu/~mbarkdoll/labs/projects/scenario-2/) | Use n8n to flag urgent requests and draft replies from a handbook. | [Ticket-Router ZIP](https://raw.githubusercontent.com/michaelbarkdoll/soc_documentation/master/API/downloads/SIU-Ticket-Router.zip) | [Scenario 2 files](scenarios/SIU-Ticket-Router/) |
| [3. Recover a broken game build](https://www2.cs.siu.edu/~mbarkdoll/labs/projects/scenario-3/) | Catch a repair that fixes the menu but breaks controller input. | [Game-Recovery ZIP](https://raw.githubusercontent.com/michaelbarkdoll/soc_documentation/master/API/downloads/SIU-Game-Recovery.zip) | [Scenario 3 files](scenarios/SIU-Game-Recovery/) |
| [4. Build an SIU campus assistant](https://www2.cs.siu.edu/~mbarkdoll/labs/projects/scenario-4/) | Find the current library rule and cite it in the answer. | [Campus-Assistant ZIP](https://raw.githubusercontent.com/michaelbarkdoll/soc_documentation/master/API/downloads/SIU-Campus-Assistant.zip) | [Scenario 4 files](scenarios/SIU-Campus-Assistant/) |
| [5. Should the assistant upgrade go live?](https://www2.cs.siu.edu/~mbarkdoll/labs/projects/scenario-5/) | Check whether a higher test score hides a new failure. | [Assistant-Tests ZIP](https://raw.githubusercontent.com/michaelbarkdoll/soc_documentation/master/API/downloads/SIU-Assistant-Tests.zip) | [Scenario 5 files](scenarios/SIU-Assistant-Tests/) |
| [6. Keep the campus assistant running](https://www2.cs.siu.edu/~mbarkdoll/labs/projects/scenario-6/) | Shorten a queue and prevent duplicate replies after a timeout. | [Service-Desk ZIP](https://raw.githubusercontent.com/michaelbarkdoll/soc_documentation/master/API/downloads/SIU-Service-Desk.zip) | [Scenario 6 files](scenarios/SIU-Service-Desk/) |
| [7. Teach a classifier campus vocabulary](https://www2.cs.siu.edu/~mbarkdoll/labs/projects/scenario-7/) | Train a small local model and test it on new tickets. | [Ticket-Adapter ZIP](https://raw.githubusercontent.com/michaelbarkdoll/soc_documentation/master/API/downloads/SIU-Ticket-Adapter.zip) | [Scenario 7 files](scenarios/SIU-Ticket-Adapter/) |

For a live model request, follow the [gateway access guide](../README.md) and use the campus network or SIU VPN. Enter your key only in the local program when prompted. Saved replies and simulations are labeled in the lessons. Scenario 7 runs locally.

## Verify a checkout

The [website files](www2/) match the published lab directory. The [ZIPs](../downloads/) contain the [student projects](scenarios/) and their offline guides. The web and offline guides use different links so each works in its own location.

From the repository root, run `py -3 -B API/labs/verify.py` in Windows PowerShell or `python3 -B API/labs/verify.py` on macOS or Linux. The checks use Python 3.12 and Node.js 24. They compare the website files with the [published SHA-256 hashes](www2.sha256), compare each student project with its ZIP and run a local example from each scenario. They require no API key.
