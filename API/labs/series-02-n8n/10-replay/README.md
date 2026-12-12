# Series 2 · Lab 10. Replay intake without duplicates

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Lesson outline](lesson.json) · [Output tests](tests/check.py)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Slides with notes](instructor.pptx)

**100 minutes** · Complete Labs 06, 08 and 09. Keep one desk.py process and ledger for both replays.

**What proves a second intake created no duplicate drafts?**

The desk receives yesterday’s intake a second time. A reviewer already approved three drafts and rejected the fourth. You need evidence that importing the same records again cannot add a second draft or quietly deliver the rejected answer.

## What you will learn

- Import into a clean n8n profile with an empty local ledger.
- Match each ticket to a recorded human decision.
- Prove the same intake can run twice without changing the outbox.

## Start here

1. Use the [setup guide](../SETUP.md) to install Node.js 24.15.0 and n8n 2.50.9 with the supplied Python launcher.
2. Open the [walkthrough](walkthrough.md). Import `10-replay/starter.json`, leave the workflow unpublished and use the offline settings first. Start desk.py in another terminal.
3. Predict the result before changing a setting. Compare your output with the observed checks below. Use [Solution](solution.md) after your own attempt.

[The intake](data/tickets.csv) matches the CSV served by desk.py. [Review decisions](data/reviews.json) contains four fictional, already reviewed drafts. Pair reviews embeds these examples. The three source IDs are defined in [the FAQ](../07-faq/data/faq.json). These decisions are frozen so replay can be tested without relying on new model wording.

**Reading the canvas.** A red triangle on an unused SIU request can mean its private credential is unassigned. That is expected with `live` off. Check warnings on the branch that actually ran. After execution, double-click the square above **Result** to see **OUTPUT → JSON**. Clicking its label edits the name.

## Milestones

1. **Start clean**. Use a new n8n profile and a clean Lab 10 ledger. Import 10-replay/starter.json. Keep live and fault off. Run once with keyField set to room. Four tickets yield three room keys. Intake is blocked and no draft is written.

2. **Replay twice**. Change keyField to ticket_id. Select **Execute** twice without resetting the desk. Record created, drafts, outbox and rejected from each Result. The first pass adds four drafts. The next adds zero. T101, T102 and T103 stay in the local outbox. T104 stays rejected.

3. **Remove one decision**. Turn fault on. Execute again. Open Pair reviews and Stop intake. Inspect http://127.0.0.1:8765/state?lab=10 for changes. Missing T104 blocks the whole intake. The saved ledger from the two good runs stays unchanged.

4. **Audit with SIU**. On campus or VPN, assign SIU_AI_KEY to Ask Qwen4. Turn fault off and live on. Run against the same desk. Compare the ledger totals with the review check the model suggests. The ledger reports zero new drafts, three approved locally and one rejected. Only the suggestion comes from Qwen4.

## Key terms

- A **key** identifies one stored record. The ledger uses the lab number together with the ticket ID.
- **Idempotence** means repeating the same operation leaves the stored result unchanged. The number of new rows can still differ between passes.
- A **replay** runs an intake again against the same ledger. A **leak** here means a rejected ID also occurs in the local outbox.

## Challenge

Predict what happens if the rejected record reaches the outbox even though three IDs remain. Name the two checks that expose this.

## What to submit

- A before-and-after table for both passes
- The accepted and rejected IDs with the empty leaks list
- A blocked intake and one independently verified audit note

Submit a short record of your prediction, observations and explanation. Include cropped evidence from the output only. Exclude credentials, private addresses, account details, signed review links and full execution logs.

## Rubric

| Criterion | Points |
| --- | ---: |
| Prove a clean start and a valid key. | 2 |
| Compare new and stored drafts across both passes. | 3 |
| Reconcile the CSV with the exact decision sets. | 3 |
| Block a missing review and verify the audit. | 2 |

The rubric totals 10 points. Give the exact values used and explain how each check supports your conclusion.

## Check the reference implementation

In a terminal in the series folder run the command for your system. The [automated checks](tests/check.py) exercise the provided solution in a temporary profile. They leave your editor and local desk records alone.

**Windows PowerShell**

```powershell
py -3 verify.py --lab 10
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 verify.py --lab 10
```

Expect PASS for offline and fault, plus replay. Record the manual observations separately.

## Cleanup

Turn live and fault off. Leave the workflow unpublished. Record your evidence before closing the editor. Press Ctrl+C in the terminal running n8n. Stop desk.py with Ctrl+C in its own terminal. Local reviews remain available after restart. Use `desk.py --reset 10` only if you deliberately want to clear this lab’s practice rows. Keep the original starter and solution files unchanged. Use [the cleanup instructions](../SETUP.md) for an unneeded practice profile.

## Further reading

[HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [If](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.if/) · [Qwen4 guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php)
