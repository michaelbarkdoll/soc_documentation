# Series 2 · Lab 07. Build an FAQ sub-workflow

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Lesson outline](lesson.json) · [Output tests](tests/check.py)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Slides with notes](instructor.pptx)

**85 minutes** · Complete Labs 02 and 04. Be able to read JSON arrays and count from zero.

**How can the second result in a short list lead to the right source?**

A student asks how to reach the gateway from home. The most similar card in a practice search happens to discuss a printer. You will give the second search two choices and follow the winning position back to the original source.

## What you will learn

- Match returned vectors to their input positions.
- Pass a shortlist through an n8n sub-workflow.
- Recover an exact source after reranking and hold a bad index.

## Start here

1. Use the [setup guide](../SETUP.md) to install Node.js 24.15.0 and n8n 2.50.9 with the supplied Python launcher.
2. Open the [walkthrough](walkthrough.md). Import `07-faq/starter.json`, leave the workflow unpublished and use the offline settings first. The examples are embedded.
3. Predict the result before changing a setting. Compare your output with the observed checks below. Use [Solution](solution.md) after your own attempt.

[Practice FAQ and vectors](data/faq.json) contains three short passages and deliberately small, invented vectors. The two-coordinate numbers let you calculate scores by hand. [Shortlist source](shortlist.json) is also embedded in Find shortlist, so no second import is needed.

**Reading the canvas.** A red triangle on an unused SIU request can mean its private credential is unassigned. That is expected with `live` off. Check warnings on the branch that actually ran. After execution, double-click the square above **Result** to see **OUTPUT → JSON**. Clicking its label edits the name.

## Milestones

1. **Start with one card**. Open 07-faq/starter.json. Leave live and fault off. Open FAQ cards. Run once and inspect Find shortlist, then Result. With limit 1 only F1 survives. Its printer instructions cannot answer a remote access question.

2. **Widen the shortlist**. In Settings set limit to 2. Select **Execute**. Open the Find shortlist output, then the result of Practice ranking. Follow index 1. Shortlist F1, F2 leads to F2. Index 1 means the second shortlisted card. The source tells the student to connect to SIU VPN.

3. **Reject a bad index**. Set fault on and run again. Compare the index with the valid positions in the two-card list. Inspect citation and passage. Index 9 gives hold. Both fields are null, so no unsupported source is passed to a writer.

4. **Search with SIU**. On campus or VPN, bind SIU_AI_KEY to Embed question and FAQ and Rerank shortlist. Set fault off, live on and limit 2. Run once. Look for four vectors and two candidates. The final passage should be F2. Track the actual order, which can change.

## Key terms

- An **embedding** is a list of numbers representing text. **Cosine similarity** compares the directions of two lists of equal length.
- A **shortlist** keeps a few candidates. A **reranker** compares the original question with each shortlisted passage.
- A **sub-workflow** is a smaller workflow another workflow calls. An **index** is a position in a list. The first position is zero.

## Challenge

Write down the lookup for the reversed list F2, F1. Which index now points to F2? Explain the risk of assuming the index is fixed.

## What to submit

- A diagram mapping the query and three FAQ inputs
- The one-card and two-card results with citation IDs
- A trace of index 9 and an explanation of the hold

Submit a short record of your prediction, observations and explanation. Include cropped evidence from the output only. Exclude credentials, private addresses, account details, signed review links and full execution logs.

## Rubric

| Criterion | Points |
| --- | ---: |
| Map all four vector indices correctly. | 2 |
| Explain the two shortlist sizes. | 3 |
| Trace the ranking index to its passage. | 3 |
| Hold an invalid source and justify the decision. | 2 |

The rubric totals 10 points. Give the exact values used and explain how each check supports your conclusion.

## Check the reference implementation

In a terminal in the series folder run the command for your system. The [automated checks](tests/check.py) exercise the provided solution in a temporary profile. They leave your editor and local desk records alone.

**Windows PowerShell**

```powershell
py -3 verify.py --lab 07
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 verify.py --lab 07
```

Expect PASS for offline and fault. Record the manual observations separately.

## Cleanup

Turn live and fault off. Leave the workflow unpublished. Record your evidence before closing the editor. Press Ctrl+C in the terminal running n8n. Keep the original starter and solution files unchanged. Use [the cleanup instructions](../SETUP.md) for an unneeded practice profile.

## Further reading

[Execute Sub-workflow](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.executeworkflow/) · [Execute Sub-workflow Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.executeworkflowtrigger/) · [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [Embedding guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md) · [Reranker guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-reranker-4b.md) · [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php)
