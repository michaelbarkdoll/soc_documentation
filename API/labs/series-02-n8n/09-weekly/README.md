# Series 2 · Lab 09. Reconcile a weekly report

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Lesson outline](lesson.json) · [Output tests](tests/check.py)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Slides with notes](instructor.pptx)

**70 minutes** · Complete Lab 03. Start desk.py and understand the difference between a row and a ticket ID.

**Can a convincing weekly summary hide a counting mistake?**

A staff member expects a weekly report covering four requests. The proposed report sounds reasonable yet one category is missing. You will calculate the numbers, compare them with the original file and inspect one model-written sentence.

## What you will learn

- Configure a weekly trigger in the correct time zone.
- Count every ticket in a CSV export.
- Reconcile the proposed totals before reviewing the wording.

## Start here

1. Use the [setup guide](../SETUP.md) to install Node.js 24.15.0 and n8n 2.50.9 with the supplied Python launcher.
2. Open the [walkthrough](walkthrough.md). Import `09-weekly/starter.json`, leave the workflow unpublished and use the offline settings first. Start desk.py in another terminal.
3. Predict the result before changing a setting. Compare your output with the observed checks below. Use [Solution](solution.md) after your own attempt.

[Weekly CSV](data/tickets.csv) is a fixed four-ticket export for the sample week beginning December 7, 2026. The desk serves the [shared copy](../data/tickets.csv). [Report examples](data/report.json) show normal and damaged totals. Changing the week label does not filter this practice file.

**Reading the canvas.** A red triangle on an unused SIU request can mean its private credential is unassigned. That is expected with `live` off. Check warnings on the branch that actually ran. After execution, double-click the square above **Result** to see **OUTPUT → JSON**. Clicking its label edits the name.

**Choose the manual trigger.** At the bottom of the canvas, open the chevron beside **Execute**. This is **Select trigger node**. Change **From Monday at nine** to **From Run once**. Then select **Execute**. Keep the workflow unpublished.

## Milestones

1. **Inspect the schedule**. With desk.py running, open 09-weekly/starter.json. Inspect Monday at nine and workflow settings. Use Run once and keep the workflow unpublished. The schedule is Monday at 09:00 in America/Chicago. Four CSV rows produce only three reported tickets.

2. **Reconcile the week**. Set countOther to true in Settings. Keep live and fault off. Run from Run once. Compare Read tickets with Count categories and Result. Printing 2, network 1 and other 1 total four. Four unique IDs match the four rows. The status is review.

3. **Catch a bad cell**. Set fault on and repeat the manual run. Check differences and compare the proposed printing count with T101 and T103. Printing increases to three, proposedTotal to five and status to hold. The CSV still has four rows.

4. **Read a live summary**. On campus or VPN, assign SIU_AI_KEY to Ask Qwen4. Turn fault off and live on. Run once. Check the sentence against all three category counts. One request sends the totals. Review the sentence separately for invented details even if the numeric checks pass.

## Key terms

- A **schedule trigger** starts a published workflow at a chosen time. This teaching copy stays unpublished and uses a manual trigger for testing.
- A **time zone** gives meaning to a local hour. America/Chicago follows the local clock through daylight saving changes.
- **Reconciliation** checks whether two independent counts agree. Here you compare proposed category counts with the rows in the original CSV.

## Challenge

Exchange one network count for one printing count on paper. The total stays four. Identify the two differences a total-only check would miss.

## What to submit

- The trigger settings and intended local time
- A per-ID tally of the three categories
- The held report and a checked summary sentence

Submit a short record of your prediction, observations and explanation. Include cropped evidence from the output only. Exclude credentials, private addresses, account details, signed review links and full execution logs.

## Rubric

| Criterion | Points |
| --- | ---: |
| Set a weekly schedule and name the zone. | 2 |
| Reconcile all rows and distinct IDs. | 3 |
| Locate the deliberate category error. | 3 |
| Check the summary against the source. | 2 |

The rubric totals 10 points. Give the exact values used and explain how each check supports your conclusion.

## Check the reference implementation

In a terminal in the series folder run the command for your system. The [automated checks](tests/check.py) exercise the provided solution in a temporary profile. They leave your editor and local desk records alone.

**Windows PowerShell**

```powershell
py -3 verify.py --lab 09
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 verify.py --lab 09
```

Expect PASS for offline and fault. Record the manual observations separately.

## Cleanup

Turn live and fault off. Leave the workflow unpublished. Record your evidence before closing the editor. Press Ctrl+C in the terminal running n8n. Stop desk.py with Ctrl+C in its own terminal. Keep the original starter and solution files unchanged. Use [the cleanup instructions](../SETUP.md) for an unneeded practice profile.

## Further reading

[Schedule Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/) · [Extract From File](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.extractfromfile/) · [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [Qwen4 guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php)
