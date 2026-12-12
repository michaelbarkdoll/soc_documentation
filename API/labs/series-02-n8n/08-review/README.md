# Series 2 · Lab 08. Review a cited reply

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Lesson outline](lesson.json) · [Output tests](tests/check.py)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Slides with notes](instructor.pptx)

**90 minutes** · Complete Lab 07 and start desk.py. Use a fresh Lab 08 ledger for each decision.

**How do you stop a draft until a person has checked its source?**

A student says the VPN will not connect. The FAQ says to connect to the VPN first. That is accurate and still leaves the student stuck. Your job is to inspect a cited draft, make the workflow pause and prove a rejected draft never appears in the local outbox.

## What you will learn

- Keep a source ID attached to a draft.
- Pause n8n for a human decision and branch on it.
- Show that a rejection leaves the local outbox empty.

## Start here

1. Use the [setup guide](../SETUP.md) to install Node.js 24.15.0 and n8n 2.50.9 with the supplied Python launcher.
2. Open the [walkthrough](walkthrough.md). Import `08-review/starter.json`, leave the workflow unpublished and use the offline settings first. Start desk.py in another terminal.
3. Predict the result before changing a setting. Compare your output with the observed checks below. Use [Solution](solution.md) after your own attempt.

[Review fixture](data/review.json) contains T102, F2 and a proposed reply. The source comes from the [Lab 07 FAQ](../07-faq/data/faq.json). T102 is the only ticket this workflow files.

**Reading the canvas.** A red triangle on an unused SIU request can mean its private credential is unassigned. That is expected with `live` off. Check warnings on the branch that actually ran. After execution, double-click the square above **Result** to see **OUTPUT → JSON**. Clicking its label edits the name.

## Milestones

1. **Read the draft**. Start desk.py with a fresh Lab 08 ledger. Import 08-review/starter.json. Inspect Evidence and Practice reply. Keep live, fault and askReviewer off. The proposed advice has a source. The starter’s practice decision is reject. Nothing has been filed yet.

2. **Trace an approval**. For the fixture only, set decision to approve and execute. Open File approval and Result. Check http://127.0.0.1:8765/state?lab=08 in your browser. The draft ends in [F2]. There is one stored draft and T102 is the only local outbox ID. No mail was sent.

3. **Stop for a reviewer**. Reset only Lab 08 using desk.py --reset 08 and restart the desk. Turn askReviewer on. Run, open the waiting form, compare F2 with T102 and select reject. The workflow pauses until submission. A rejection records the draft with rejected 1 and outbox 0.

4. **Review SIU wording**. On campus or VPN, start with a fresh ledger. Assign SIU_AI_KEY to Ask Qwen4. Turn live and askReviewer on. Run once and reject any unsubstantiated promise. The model supplies wording. Prepare draft adds [F2]. The reviewer decides whether the source addresses T102.

## Key terms

- A **citation** identifies a source a person can check. The label [F2] points to one supplied FAQ card.
- A **ledger** stores the first decision for each ticket in a lab. The **outbox** is a local view of approved rows. It has no send action.
- A **fixture** stands in for a real response or decision. Only the review form records a choice made during the run.

## Challenge

Propose one clarifying question for T102 and list one claim F2 cannot support.

## What to submit

- The draft, citation and supporting sentence
- A reason for one decision at the review form
- Clean approval and rejection counts from the local desk

Submit a short record of your prediction, observations and explanation. Include cropped evidence from the output only. Exclude credentials, private addresses, account details, signed review links and full execution logs.

## Rubric

| Criterion | Points |
| --- | ---: |
| Keep F2 linked to the proposed text. | 2 |
| Demonstrate the pause and human decision. | 3 |
| Check both local outbox states. | 3 |
| Explain a limitation of the source. | 2 |

The rubric totals 10 points. Give the exact values used and explain how each check supports your conclusion.

## Check the reference implementation

In a terminal in the series folder run the command for your system. The [automated checks](tests/check.py) exercise the provided solution in a temporary profile. They leave your editor and local desk records alone.

**Windows PowerShell**

```powershell
py -3 verify.py --lab 08
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 verify.py --lab 08
```

Expect PASS for offline and fault. Record the manual observations separately. The test uses a decision fixture. It cannot substitute for submitting the human review form.

## Cleanup

Turn live and fault off. Leave the workflow unpublished. Record your evidence before closing the editor. Press Ctrl+C in the terminal running n8n. Stop desk.py with Ctrl+C in its own terminal. Local reviews remain available after restart. Use `desk.py --reset 08` only if you deliberately want to clear this lab’s practice rows. Keep the original starter and solution files unchanged. Use [the cleanup instructions](../SETUP.md) for an unneeded practice profile.

## Further reading

[Wait](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) · [If](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.if/) · [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [Qwen4 guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php)
