# Series 2 · Lab 07. Build an FAQ sub-workflow

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide and rubric](README.md) · [Solution](solution.md)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Slides with notes](instructor.pptx)

**85 minutes** · Complete Labs 02 and 04. Be able to read JSON arrays and count from zero.

A student asks how to reach the gateway from home. The most similar card in a practice search happens to discuss a printer. You will give the second search two choices and follow the winning position back to the original source.

## What you will practice

- Match returned vectors to their input positions.
- Pass a shortlist through an n8n sub-workflow.
- Recover an exact source after reranking and hold a bad index.

**Terms you will see**

- An **embedding** is a list of numbers representing text. **Cosine similarity** compares the directions of two lists of equal length.
- A **shortlist** keeps a few candidates. A **reranker** compares the original question with each shortlisted passage.
- A **sub-workflow** is a smaller workflow another workflow calls. An **index** is a position in a list. The first position is zero.

## Before you begin

[Extract the full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S02-Illustrated.zip). Keep the files together. From the extracted folder containing `API`, open PowerShell or a terminal and run `cd API/labs/series-02-n8n`. Use `dir` on Windows or `ls` on Linux or macOS and look for `studio.py` and `07-faq`. If you already see both, stay here.

Follow [pinned setup](../SETUP.md) for Node.js 24.15.0 with npm and Python 3.10 or newer. Install n8n 2.50.9 once using `py -3 studio.py --install` on Windows or `python3 studio.py --install` elsewhere. Installation needs internet access. The offline exercise runs locally once the software is installed.

If you already started the local editor from the series guide, use it. Otherwise start a separate practice profile with the following commands.

**Windows PowerShell**

```powershell
py -3 studio.py --check
py -3 studio.py --profile lab07
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 studio.py --check
python3 studio.py --profile lab07
```

Leave this terminal open. Visit `http://127.0.0.1:5678/`. In WSL, run the tools inside Ubuntu and open the editor from Windows. In a Linux desktop guest, use the browser in that guest. On a new profile, complete the local owner setup. Use a unique practice password and keep it private.

This workflow embeds the practice data. You can leave `desk.py` stopped.

## Import the starter

1. From **Overview**, choose **Create workflow**. Beside the workflow name, select **More actions (…) → Import → From file**. Pick `API/labs/series-02-n8n/07-faq/starter.json` from the extracted package. If prompted with **Importing this from an AI tool?**, choose **Skip**. A Windows browser can browse WSL files under `\\wsl.localhost\Ubuntu` if that is your distribution name.
2. Confirm the imported canvas contains **Run once**, **Settings** and **Result**. Keep it unpublished. Use the canvas zoom or fit controls to follow long connections.
3. Double-click the **Settings** node. Under **Parameters → Fields to Set**, keep `live` and `fault` false. A Boolean uses an on/off value. Leave the credential fields empty for offline work. Close the panel to return to the canvas.

A red triangle on an unused SIU request node can mean it has no saved credential yet. This is expected offline. Check that `live` is off and inspect any warnings on the branch you actually ran. If the node shows a red execution error, check the input before you continue.

A **node** is one operation on the canvas. An **item** is one record passed between nodes. After a run, double-click the **square above the Result label**. Clicking the label edits the name. Look for input on the left and **OUTPUT → JSON** on the right. Use the same method to inspect another node. The supplied Code nodes handle the calculations. You only need to adjust the fields named in this exercise.

**Figure 1. Shortlist first, then rank**

![Practice vectors enter the FAQ sub-workflow. Practice ranking selects from its shortlist. The live embedding and reranking nodes stay idle.](images/canvas.jpg)

## Offline exercise · Predict

[Practice FAQ and vectors](data/faq.json) contains three short passages and deliberately small, invented vectors. The two-coordinate numbers let you calculate scores by hand. [Shortlist source](shortlist.json) is also embedded in Find shortlist, so no second import is needed.

Read the question and cards in [faq.json](data/faq.json). Pick the card that answers the question before you look at any scores. Record one phrase that supports your choice.

**Write your prediction.** F1 is about printing. F2 covers remote access. If the first search keeps only F1, can a second search recover F2?

## Run and inspect the starter

1. Open **Settings**. Read question and confirm that `limit` is the number `1`. Leave the practice question unchanged. The invented vectors describe only this question and these cards.

2. Execute the workflow. Open **Practice vectors → Output → JSON**. Its first row has index 2. Find the row whose index is 0. This is the query vector, even though it arrived second.

3. Open **Attach FAQ**. Check that the output includes data, faq and limit. In **Find shortlist**, examine **Source → Define Below** and **Workflow JSON**. The embedded child starts with **FAQ inputs**, sorts by the returned indices and computes the shortlist in **Rank by cosine**.

4. Inspect **Find shortlist → Output**. With limit 1 the only retained card is F1. Next open **Practice ranking**. Index 0 refers to F1 because it is the only candidate.

5. Read **Result → passage** aloud. It discusses a stalled print job. Record why a valid position and the label inspect are insufficient to answer the student.

## Change one setting and verify the result

1. Set **Settings → limit** to `2` and run the entire workflow. At **Find shortlist**, write down each ID and score in output order. Expect F1 with 1 and F2 with 0.8.

2. At **Practice ranking**, find `results[0].index`. This is the first match returned by the second search. It has index 1 within the two input cards. Count from zero to find the second card.

3. Open **Result**. Compare citation F2 with the text in the source file. Copy the exact sentence alongside its ID. Explain how the second stage could select F2 only after the first stage kept it.

**Figure 2. The source behind the answer**

![The shortlist contains F1 and F2. Index 1 selects F2, which says to connect to the SIU VPN for gateway access from home.](images/result.jpg)

## Test the error path

1. Set **fault** on. Run again with limit 2 and live off. The practice ranking now invents index 9. Valid positions are 0 and 1.

2. Check **Result** for `status = hold`, a null citation and a null passage. Null means the field has no usable value. A writer should receive no answer from this record.

3. Set fault off. Before the live phase, check the question is still “How can I reach the gateway from home?” and both cards are allowed through.

## Check your node settings

| Node or path | What to check |
| --- | --- |
| FAQ cards → Live vectors? | Keep the three source IDs beside their exact text. True selects Embed question and FAQ. False selects Practice vectors. |
| Attach FAQ | Edit Fields. Set data and faq as Arrays and limit as Number. The values come from the vector result, FAQ cards and Settings. |
| Find shortlist | Execute Sub-workflow. Source Define Below, Workflow JSON from shortlist.json, Mode Run once with all items, Wait for Sub-Workflow Completion on. |
| FAQ inputs → Rank by cosine | Child trigger Input data mode Accept all data. One Code node checks indices and ranks candidates. Its final output returns to the parent. |
| Live ranking? | True calls Rerank shortlist with text strings and top_n 1. False runs Practice ranking. |
| Result | Read the leading match. Require an integer index at least zero and smaller than the shortlist length. Return the trusted card or hold. |

## Live SIU exercise

The computer running n8n needs campus access or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Verify access using [Lab 01](../01-models/README.md). Review the prefilled request in the two gateway nodes below.

| Node | POST address | Request and return fields |
| --- | --- | --- |
| Embed question and FAQ | `https://api.cs.siu.edu/v1/embeddings` | `Qwen3-Embedding-4B`, input array with instructed query first, encoding_format float. Read `data[].index` and `data[].embedding`. |
| Rerank shortlist | `https://api.cs.siu.edu/v1/rerank` | `Qwen3-Reranker-4B`, plain query, shortlisted documents in order, top_n 1. Read `results[0].index`. |

Bind two nodes. **Embed question and FAQ** sends an instructed query followed by the three texts. Check for four indexed vectors without copying thousands of numbers into your notes. **Rerank shortlist** sends the plain question and the shortlisted texts, preserving their order. Read the real index and map it to a card. F2 is the expected answer, even if the real order differs from practice. If F2 did not make the shortlist, stop at retrieval and explain the miss.

1. In each SIU HTTP Request node, confirm **Authentication → Generic Credential Type**, **Generic Auth Type → Header Auth**. Select the private credential `SIU_AI_KEY` created in Lab 01. If you need one, create a Header Auth credential with Name `Authorization`. In its private Value field only, enter `Bearer`, one space and your assigned key. Name the saved credential `SIU_AI_KEY`. Keep this panel out of screenshots.
2. Check **Send Body** is on, **Body Content Type** is JSON and **Specify Body** uses JSON. Keep redirects off and timeout at 120000 milliseconds. Leave the supplied body expression in place. Use only the provided fictional inputs.
3. Set **Settings → fault** to false and **live** to true. Execute the whole workflow once. Expect two requests, one for vectors and one for ranking. In **Result**, match the returned index to the actual shortlist and compare the citation and passage with the FAQ card. Record the observed order even if it differs from the fixture. Return `live` to false after the run.

If the call times out, check connectivity on the machine running n8n. For 401 or 403, verify access and the selected credential privately. For a real 429, stop and wait for the active request to finish before trying again. If you lack access, record the live step as pending and keep the offline evidence separate.

## If the result looks different

- **An index selects a printer article.** Check the shortlist length and order. The ranking output refers to the list that reached reranking.
- **A sub-workflow asks for a workflow ID.** Choose Define Below as Source. The supplied child JSON travels with the parent. Reopen solved.json if this field was cleared.
- **Looking up a reranked index in the original list can attach the wrong source.** Use the shortlist in the exact order sent to Rerank shortlist. Reject indices outside that list.

## Explain your result

What evidence would distinguish a retrieval mistake from a ranking mistake?

**Challenge.** Write down the lookup for the reversed list F2, F1. Which index now points to F2? Explain the risk of assuming the index is fixed.

## Check the reference workflow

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

## What to submit

- A diagram mapping the query and three FAQ inputs
- The one-card and two-card results with citation IDs
- A trace of index 9 and an explanation of the hold

Submit a short record of your prediction, observations and explanation. Include cropped evidence from the output only. Exclude credentials, private addresses, account details, signed review links and full execution logs. Check the [10-point rubric](README.md#rubric) and compare your reasoning with the [worked solution](solution.md).

## Cleanup

Turn live and fault off. Leave the workflow unpublished. Record your evidence before closing the editor. Press Ctrl+C in the terminal running n8n. Keep the original starter and solution files unchanged. Use [the cleanup instructions](../SETUP.md) for an unneeded practice profile.

## Node and model references

[Execute Sub-workflow](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.executeworkflow/) · [Execute Sub-workflow Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.executeworkflowtrigger/) · [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [Embedding guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md) · [Reranker guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-reranker-4b.md) · [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php)
