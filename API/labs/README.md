# SIU AI Gateway Labs

[Explore all four lab series](https://www2.cs.siu.edu/~mbarkdoll/ai-labs/). Choose a project that interests you. If this is your first time using the gateway, try Scenarios 0–3 in the introductory series.

| Series | What you’ll build | Download |
| --- | --- | --- |
| [Introduction to the AI Gateway](https://www2.cs.siu.edu/~mbarkdoll/labs/) | Ask Qwen4 to explain a Python loop, sort support tickets and investigate a broken game. | [8 individual projects](#choose-a-scenario) |
| [AI automation with n8n](https://www2.cs.siu.edu/~mbarkdoll/n8n/labs/) | Route an urgent ticket, check a draft against the handbook and wait for staff approval. | [10 n8n labs (ZIP)](https://raw.githubusercontent.com/michaelbarkdoll/soc_documentation/master/API/labs/www2/n8n/labs/SIU-n8n-Labs.zip) |
| [AI agents with LangChain, LangGraph & LangSmith](https://www2.cs.siu.edu/~mbarkdoll/lang-ai-agents/labs/) | Build a campus assistant that looks up answers and asks permission before taking action. | [10 AI agents labs (ZIP)](https://raw.githubusercontent.com/michaelbarkdoll/soc_documentation/master/API/labs/www2/lang-ai-agents/labs/SIU-Agents-Labs.zip) |
| [AI infrastructure & MLOps](https://www2.cs.siu.edu/~mbarkdoll/mlops/labs/) | Run a model service, find out why requests slow down and roll back a faulty update. | [10 MLOps labs (ZIP)](https://raw.githubusercontent.com/michaelbarkdoll/soc_documentation/master/API/labs/www2/mlops/labs/SIU-MLOps-Labs.zip) |

On the website, **All lab series** returns to the main directory. The **series home** link beside it takes you back to the list of scenarios in your current series. To use a downloaded collection, extract the ZIP and open the top-level `START-HERE.html`.

## Choose a scenario

These eight projects belong to the **introductory series**. Select a title for the guided lesson. To work on your computer, download that scenario’s ZIP, extract it into a fresh folder named after the ZIP and open `START-HERE.html` inside. Keep the other files together. The **Files** column lets you read the same code and examples on GitHub.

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

For a live model request, follow the [gateway access guide](../README.md) and use the campus network or SIU VPN. Check [model status and load](https://api.cs.siu.edu/soc/status) to see which models are available. Enter your key only in the local program when prompted. Saved replies and simulations are labeled in the lessons. Introductory Scenario 7 runs locally.

## Teaching with the labs

The [instructor guides](https://www2.cs.siu.edu/~mbarkdoll/instruct-ai-labs/) cover all 38 scenarios. Choose **Present scenario**, then **Open classroom window**. Share that second window to show the slides while keeping the speaker notes on your display.

## Website mirror

Each path under [www2](www2/) matches the same path under [`~mbarkdoll/`](https://www2.cs.siu.edu/~mbarkdoll/). The mirror contains the six public lab directories and preserves their filenames and file contents.

| Section | Repository folder |
| --- | --- |
| Student directory | [ai-labs/](www2/ai-labs/) |
| Introduction | [labs/](www2/labs/) |
| n8n | [n8n/labs/](www2/n8n/labs/) |
| AI agents | [lang-ai-agents/labs/](www2/lang-ai-agents/labs/) |
| MLOps | [mlops/labs/](www2/mlops/labs/) |
| Instructor guides and presentations | [instruct-ai-labs/](www2/instruct-ai-labs/) |

For older GitHub links to introductory files, insert `labs/` after `www2/`. For example, the first lesson is now at [www2/labs/scenario-0/](www2/labs/scenario-0/). The [introductory ZIPs](../downloads/) and their [project sources](scenarios/) keep their original paths.

## Verify a checkout

From the repository root, run `py -3 -B API/labs/verify.py` in Windows PowerShell or `python3 -B API/labs/verify.py` on macOS or Linux. The offline checks use Python 3.12 and Node.js 24. They verify the [release hashes](www2.sha256), student navigation, project ZIPs, instructor links, matching slide sequences and placement of speaker notes. For the introductory series they also compare each student project with its ZIP and run a local example from each scenario. No API key is required.
