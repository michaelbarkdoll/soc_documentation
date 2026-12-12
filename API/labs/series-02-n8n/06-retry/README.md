# Series 2 · Lab 06. Retry a rate-limited batch

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Lesson outline](lesson.json) · [Output tests](tests/check.py)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Slides with notes](instructor.pptx)

**65 minutes** · Complete Labs 02 and 05. Be able to inspect an item and follow an If branch.

**When one ticket hits a rate limit, how many jobs should reach the next person?**

A printer ticket appears twice in the export. The next service is busy when the VPN ticket reaches it. Your partner counts four incoming rows and assumes the desk has four jobs. You will follow the IDs through a loop, retry one response and write a handoff with the number actually accepted.

## What you will learn

- Remove duplicate ticket IDs before a batch starts.
- Allow a single retry after a simulated HTTP 429.
- Check the handoff against the accepted and held IDs.

## Start here

1. Use the [setup guide](../SETUP.md) to install Node.js 24.15.0 and n8n 2.50.9 with the supplied Python launcher.
2. Open the [walkthrough](walkthrough.md). Import `06-retry/starter.json`, leave the workflow unpublished and use the offline settings first. The examples are embedded.
3. Predict the result before changing a setting. Compare your output with the observed checks below. Use [Solution](solution.md) after your own attempt.

[First attempts](data/first-attempt.json) supplies four fictional records. First attempt embeds the same records so this exercise works without a local server. The two T101 rows match. A repeated row alone cannot establish that the printer failed twice.

**Reading the canvas.** A red triangle on an unused SIU request can mean its private credential is unassigned. That is expected with `live` off. Check warnings on the branch that actually ran. After execution, double-click the square above **Result** to see **OUTPUT → JSON**. Clicking its label edits the name.

## Milestones

1. **Trace the batch**. Open 06-retry/starter.json in n8n. Leave live and fault off. Select **Execute**. Inspect First attempt, Keep first ID and One at a time. Four inputs become three tickets. T102 is held because retryLimit is 0.

2. **Allow one retry**. In Settings change retryLimit from 0 to 1. Run the entire workflow. Open Second attempt, then Result. Read the part after each slash in receipts. T102/2 records its second attempt. Three IDs were accepted in four attempts. No ID was accepted twice.

3. **Hold a repeated 429**. Turn fault on and run again. Inspect Cool down and Second attempt. Compare the held list with the accepted list. T102 stays held after its second 429. T101 and T103 are accepted. There is no third try.

4. **Check a live handoff**. On campus or VPN, set fault off. Assign SIU_AI_KEY to Ask Qwen4. Turn live on and run once. Compare every ID in handoff with Tally. The model receives one summary of the completed batch. It should name three accepted IDs and no held IDs.

## Key terms

- A **batch** is the group a node processes on one turn. This lab sends one ticket per turn.
- A **429** is an HTTP response meaning the service has received too many requests. Here a fixed field simulates that response. No service is flooded.
- A **receipt** keeps the ticket ID and the number of attempts together. T102/2 means two attempts for one ticket.

## Challenge

Move the duplicate T101 to the end of a paper trace and then to the front. What if two copies have different request text?

## What to submit

- A four-row trace with the repeated ID marked
- Receipts and held IDs for both offline runs
- One handoff sentence checked against Tally

Submit a short record of your prediction, observations and explanation. Include cropped evidence from the output only. Exclude credentials, private addresses, account details, signed review links and full execution logs.

## Rubric

| Criterion | Points |
| --- | ---: |
| Identify the duplicate before processing. | 2 |
| Trace both outcomes for T102. | 3 |
| Reconcile attempts and unique tickets. | 3 |
| Verify a handoff and justify the retry limit. | 2 |

The rubric totals 10 points. Give the exact values used and explain how each check supports your conclusion.

## Check the reference implementation

In a terminal in the series folder run the command for your system. The [automated checks](tests/check.py) exercise the provided solution in a temporary profile. They leave your editor and local desk records alone.

**Windows PowerShell**

```powershell
py -3 verify.py --lab 06
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 verify.py --lab 06
```

Expect PASS for offline and fault. Record the manual observations separately.

## Cleanup

Turn live and fault off. Leave the workflow unpublished. Record your evidence before closing the editor. Press Ctrl+C in the terminal running n8n. Keep the original starter and solution files unchanged. Use [the cleanup instructions](../SETUP.md) for an unneeded practice profile.

## Further reading

[Loop Over Items](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.splitinbatches/) · [Wait](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) · [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [Qwen4 guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php)
