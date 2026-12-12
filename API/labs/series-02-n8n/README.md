# SIU AI Gateway Series 2 · AI Workflow Automation

[Download all 10 labs as a ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S02-Illustrated.zip) · [Setup and cleanup](SETUP.md) · [Glossary](GLOSSARY.md) · [All SIU AI Gateway labs](https://soc.siu.edu/resources/ai-gateway-labs.php)

A student reports that a printer pauses midway through a job. Another says the VPN will not connect. Can an AI help desk ask a useful question, find a relevant source and keep a bad suggestion out of the outbox? What happens if the same tickets arrive tomorrow?

Follow [four fictional tickets](data/tickets.csv) from intake to a weekly report. You will use **n8n**, a visual editor where each square, or **node**, performs one step. The lab files supply the code. You connect ideas by tracing the path of a ticket, changing a setting and checking which records survive.

Each lab has its own workflow. Import a fresh starter for each exercise. The capstone brings the checks together using recorded review decisions. All workflows start **unpublished**. The outbox is a local list of approved drafts. Nothing sends email.

## First run without a key

1. Extract the whole ZIP and open `START-HERE.html` for offline reading. Keep the `API` folder together. Open a terminal in `API/labs/series-02-n8n`, beside `studio.py`.
2. Follow the [setup guide](SETUP.md) for Windows PowerShell, WSL Ubuntu, Linux or macOS. Use Python 3.10 or later, Node.js 24.15.0 and npm. The first installation of n8n 2.50.9 needs internet access.
3. Run the commands for your system one at a time. Check for `n8n 2.50.9` before starting the editor. Leave its terminal open.
4. Open [the local editor](http://127.0.0.1:5678/) and set up a local owner account. Follow the [Lab 01 illustrated walkthrough](01-models/walkthrough.md). Choose **Create workflow → More actions (…) → Import → From file** and select [01-models/starter.json](01-models/starter.json).
5. Keep `live` and `fault` off in **Settings**. Select **Execute**, then double-click the square above **Result** and choose **OUTPUT → JSON**. Expect `unavailable`. The starter looks for the short name `Qwen4`. Change `wanted` to `Qwen4-35B-A3B-128K` and execute again. Look for `ready` and a question about ticket T101. Explain why the same three available models gave two different outcomes.

| Action | Windows PowerShell | WSL, Linux or macOS |
| --- | --- | --- |
| Install once | `py -3 studio.py --install` | `python3 studio.py --install` |
| Check versions | `py -3 studio.py --check` | `python3 studio.py --check` |
| Start n8n | `py -3 studio.py` | `python3 studio.py` |
| Start the desk in a second terminal for Labs 03, 08, 09 and 10 | `py -3 desk.py` | `python3 desk.py` |

For those four labs, check that [desk status](http://127.0.0.1:8765/) reports four tickets. Run both programs in the same operating system. For a Linux virtual machine, open the browser inside that machine.

## Choose a lab

Start with the numbered walkthrough. Each student guide includes the rubric, workflow files, editable Word handout, PDF and instructor PowerPoint with speaker notes. Use the worked solution to compare your reasoning after an attempt. Allow about **11 hours and 25 minutes** for all ten labs, plus installation.

| Illustrated walkthrough | Minutes | What you will check | Materials |
| --- | ---: | --- | --- |
| [01 · Discover SIU models in n8n](01-models/walkthrough.md) | 55 | Start manually, match a model ID and ask Qwen4 one question. | [Guide 01](01-models/README.md) · [Solution 01](01-models/solution.md) |
| [02 · Map a Qwen4 reply to a ticket](02-chat/walkthrough.md) | 45 | Find the reply text, finish reason and token count. Hold a partial reply. | [Guide 02](02-chat/README.md) · [Solution 02](02-chat/solution.md) |
| [03 · Summarize four CSV tickets](03-csv/walkthrough.md) | 60 | Read four rows, clean up their fields and send one complete batch to Qwen4. | [Guide 03](03-csv/README.md) · [Solution 03](03-csv/solution.md) |
| [04 · Validate JSON before accepting a draft](04-validate/walkthrough.md) | 55 | Distinguish an unreadable response from a missing summary. | [Guide 04](04-validate/README.md) · [Solution 04](04-validate/solution.md) |
| [05 · Route uncertain requests with D3-Nano](05-route/walkthrough.md) | 60 | Apply a clarity cutoff in Switch. Escalate a vague request to a person. | [Guide 05](05-route/README.md) · [Solution 05](05-route/solution.md) |
| [06 · Retry a rate-limited batch](06-retry/walkthrough.md) | 65 | Simulate HTTP 429 locally and account for every attempt and unique ticket. | [Guide 06](06-retry/README.md) · [Solution 06](06-retry/solution.md) |
| [07 · Build an FAQ sub-workflow](07-faq/walkthrough.md) | 85 | Use embeddings to find candidate answers, then rerank them and trace the citation. | [Guide 07](07-faq/README.md) · [Solution 07](07-faq/solution.md) |
| [08 · Review a cited reply](08-review/walkthrough.md) | 90 | Pause for a reviewer. Show how a rejection keeps a draft out of the outbox. | [Guide 08](08-review/README.md) · [Solution 08](08-review/solution.md) |
| [09 · Reconcile a weekly report](09-weekly/walkthrough.md) | 70 | Configure Monday at 09:00 Chicago time. Run manually and compare each category with the CSV. | [Guide 09](09-weekly/README.md) · [Solution 09](09-weekly/solution.md) |
| [10 · Replay intake without duplicates](10-replay/walkthrough.md) | 100 | Import into a clean instance. Prove that replay preserves every decision and adds zero drafts. | [Guide 10](10-replay/README.md) · [Solution 10](10-replay/solution.md) |

## How to work through each lab

**Predict.** Open `starter.json` in n8n and read the first prompt in the walkthrough before executing. Many starters deliberately use an incomplete mapping or a restrictive setting. Lab 08 asks you to inspect a decision before you file anything.

**Run, change and verify offline.** A *fixture* is a fixed example that stands in for a model response. Use `live = false` and `fault = false` first. Trace the check marks, compare the input and output, then change the indicated field. Try the offline failure case with `fault = true`. Record the value that changed the outcome. A red triangle on an unused SIU node can indicate an unassigned credential. Investigate any warning on the path you ran.

**Compare with SIU.** The computer running n8n needs campus or VPN access. Follow the [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) and [private credential setup](SETUP.md). Check the model list in Lab 01. Bind the `SIU_AI_KEY` Header Auth credential only to the named HTTPS requests on `api.cs.siu.edu`. Leave local requests at **Authentication → None**. Use only the supplied fictional data. Turn `fault` off, enable `live` and execute once as directed. If SIU returns a rate limit, pause. Use Lab 06 for repeated retry practice.

**Explain.** Label each observation offline or live. If the gateway was unavailable, mark the live step untested. Compare the wording with the original request and record one thing the model could have gotten wrong. Submit only the requested evidence. Keep keys, credentials, private form links, profiles and raw logs out of your files and screenshots.

## Three checks before you finish

- **Lab 08.** A practice decision tests the route. To demonstrate a human decision, use `askReviewer = true` and submit the waiting form. Begin each independent trial with an empty Lab 08 ledger, the desk’s record of review decisions.
- **Lab 09.** Use the arrow beside **Execute** and choose **From Run once**. Leave the schedule unpublished. Recount the CSV by ticket ID. Two printing tickets, one network ticket and one other ticket should total four.
- **Lab 10.** Use a new n8n profile and an empty Lab 10 ledger. Keep the **same ledger between passes**. Four drafts should be created on the first corrected run and zero on the second. Check that the outbox still contains T101, T102 and T103 and that T104 remains rejected. A matching count alone cannot tell you which tickets were kept.

When finished, turn `live` and `fault` off, close any review form and leave the workflows unpublished. Follow [cleanup instructions](SETUP.md) for credentials and practice profiles. Stop both programs with Ctrl+C in their own terminals. The desk preserves decisions across restarts.

## Check the supplied files

Run these optional checks in the series folder. [The test runner](verify.py) uses a temporary profile and its own desk. It checks the supplied files independently of edits in your open browser. Compare your own output with the walkthrough as well.

| Offline check | Windows PowerShell | WSL, Linux or macOS |
| --- | --- | --- |
| Local review records | `py -3 -m unittest test_desk` | `python3 -m unittest test_desk` |
| Execute all starters | `py -3 verify.py --case starter` | `python3 verify.py --case starter` |
| Check one solution and its fault case | `py -3 verify.py --lab 01` | `python3 verify.py --lab 01` |
| Check all solutions, fault cases and capstone replay | `py -3 verify.py` | `python3 verify.py` |

For each lab, `solved.json` contains the reference workflow, `data` holds examples, `tests/check.py` describes the expected outputs and `lesson.json` gives the lesson outline. Lab 07 includes [the FAQ sub-workflow](07-faq/shortlist.json) inside both workflow files, so one import is enough.

See the [platform and gateway test record](TESTING.md) for tested environments and limitations, and the [PDF accessibility record](PDF-CHECKS.md) for individual handouts. An offline result covers the supplied examples. Check live access and human review separately.

**For instructors.** Use the speaker notes in `instructor.pptx` to pause for predictions and compare decisions. The student guides score Labs 01–05 out of 100 and Labs 06–10 out of 10. Convert each score to a percentage before averaging if the labs carry equal weight.
