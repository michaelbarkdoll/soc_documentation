# Series 2 · Lab 06. Retry a rate-limited batch

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide and rubric](README.md) · [Solution](solution.md)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Slides with notes](instructor.pptx)

**65 minutes** · Complete Labs 02 and 05. Be able to inspect an item and follow an If branch.

A printer ticket appears twice in the export. The next service is busy when the VPN ticket reaches it. Your partner counts four incoming rows and assumes the desk has four jobs. You will follow the IDs through a loop, retry one response and write a handoff with the number actually accepted.

## What you will practice

- Remove duplicate ticket IDs before a batch starts.
- Allow a single retry after a simulated HTTP 429.
- Check the handoff against the accepted and held IDs.

**Terms you will see**

- A **batch** is the group a node processes on one turn. This lab sends one ticket per turn.
- A **429** is an HTTP response meaning the service has received too many requests. Here a fixed field simulates that response. No service is flooded.
- A **receipt** keeps the ticket ID and the number of attempts together. T102/2 means two attempts for one ticket.

## Before you begin

[Extract the full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S02-Illustrated.zip). Keep the files together. From the extracted folder containing `API`, open PowerShell or a terminal and run `cd API/labs/series-02-n8n`. Use `dir` on Windows or `ls` on Linux or macOS and look for `studio.py` and `06-retry`. If you already see both, stay here.

Follow [pinned setup](../SETUP.md) for Node.js 24.15.0 with npm and Python 3.10 or newer. Install n8n 2.50.9 once using `py -3 studio.py --install` on Windows or `python3 studio.py --install` elsewhere. Installation needs internet access. The offline exercise runs locally once the software is installed.

If you already started the local editor from the series guide, use it. Otherwise start a separate practice profile with the following commands.

**Windows PowerShell**

```powershell
py -3 studio.py --check
py -3 studio.py --profile lab06
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 studio.py --check
python3 studio.py --profile lab06
```

Leave this terminal open. Visit `http://127.0.0.1:5678/`. In WSL, run the tools inside Ubuntu and open the editor from Windows. In a Linux desktop guest, use the browser in that guest. On a new profile, complete the local owner setup. Use a unique practice password and keep it private.

This workflow embeds the practice data. You can leave `desk.py` stopped.

## Import the starter

1. From **Overview**, choose **Create workflow**. Beside the workflow name, select **More actions (…) → Import → From file**. Pick `API/labs/series-02-n8n/06-retry/starter.json` from the extracted package. If prompted with **Importing this from an AI tool?**, choose **Skip**. A Windows browser can browse WSL files under `\\wsl.localhost\Ubuntu` if that is your distribution name.
2. Confirm the imported canvas contains **Run once**, **Settings** and **Result**. Keep it unpublished. Use the canvas zoom or fit controls to follow long connections.
3. Double-click the **Settings** node. Under **Parameters → Fields to Set**, keep `live` and `fault` false. A Boolean uses an on/off value. Leave the credential fields empty for offline work. Close the panel to return to the canvas.

A red triangle on an unused SIU request node can mean it has no saved credential yet. This is expected offline. Check that `live` is off and inspect any warnings on the branch you actually ran. If the node shows a red execution error, check the input before you continue.

A **node** is one operation on the canvas. An **item** is one record passed between nodes. After a run, double-click the **square above the Result label**. Clicking the label edits the name. Look for input on the left and **OUTPUT → JSON** on the right. Use the same method to inspect another node. The supplied Code nodes handle the calculations. You only need to adjust the fields named in this exercise.

**Figure 1. One retry inside the loop**

![Retry once? sends one item through Cool down and Second attempt. Return receipt goes back to One at a time. The done branch reaches Tally.](images/canvas.jpg)

## Offline exercise · Predict

[First attempts](data/first-attempt.json) supplies four fictional records. First attempt embeds the same records so this exercise works without a local server. The two T101 rows match. A repeated row alone cannot establish that the printer failed twice.

Look at [the four inputs](data/first-attempt.json). In your notes, copy the IDs in order. Circle the repeat and underline the only 429. Write two counts, one for rows and another for distinct requests.

**Write your prediction.** T101 arrives twice, T102 is rate limited and T103 succeeds. Predict the number of distinct tickets and the number of attempts with one retry.

## Run and inspect the starter

1. Double-click **Settings**. Under **Fields to Set**, verify that `retryLimit` is a **Number** and currently `0`. That value means no extra attempt. Return to the canvas.

2. Choose **Execute**. Double-click **First attempt**, then choose **Output → Table**. Search the ticket_id column for T101. The first and last rows describe the same request. Read the status for T102.

3. Return to the canvas and inspect **Keep first ID**. Its output has T101, T102 and T103. Keeping the first copy is safe for this fixture because the two copies match.

4. Open **One at a time**. Look at **Batch Size** and the **loop** connector. Trace the line through **Retry once?**. With the limit at zero even T102 takes the false branch. **Return receipt** sends one completed record back into the loop each time.

5. Open **Result → Output → JSON**. You should see `accepted` equal to T101 and T103, `held` containing T102, and `attempts` equal to 3. Predict which of those fields will change when you permit one more attempt.

## Change one setting and verify the result

1. Set **Settings → retryLimit** to `1`. Leave live and fault off. Run the whole canvas. Never set this field to a larger value. The lesson supports only zero or one retry.

2. Open **Retry once?**. If the output shows T101, use the run selector above the output to move to the iteration with T102. Its status is 429 and attempts is 1. This is the one true result.

3. Check **Cool down → Parameters**. It waits one second. Then **Second attempt** returns 200 and changes attempts to 2. **Return receipt** keeps T102 and records `T102/2`.

4. Move from the **done** connector to **Tally**. Add the three attempt counts. Open **Result** and compare your sum with attempts. Check that there are three accepted IDs and no held IDs.

**Figure 2. Three receipts after four attempts**

![T101 and T103 succeed on attempt one. T102 succeeds on attempt two. All three IDs are accepted and the held list is empty.](images/result.jpg)

## Test the error path

1. Keep retryLimit at 1, turn **fault** on and execute again. Inspect **Second attempt**. It now returns another simulated 429. The workflow ends the retry path there.

2. Verify that T102 moves to held and stays out of accepted. The number of attempts is still four. Explain why a fifth attempt would violate the configured limit.

3. Return fault to off. A real 429 should respect the service’s instructions on when to retry. The one-second delay belongs only to this offline simulation.

## Check your node settings

| Node or path | What to check |
| --- | --- |
| First attempt → Keep first ID | Two supplied Code nodes run once for all items. The first creates four practice rows. The second keeps the first occurrence of each ticket_id. |
| One at a time | Loop Over Items. Batch Size 1 and Reset off. The done output goes to Tally. The loop output goes to Retry once?. |
| Retry once? | If. Test whether status equals 429, attempts equals 1 and Settings.retryLimit equals 1. True goes to Cool down, false to Return receipt. |
| Cool down → Second attempt | Wait → After Time Interval, Amount 1, Unit Seconds. Edit Fields keeps the ID, sets attempts to 2 and status to 200 or 429 under fault. |
| Return receipt → One at a time | Edit Fields includes other input fields and joins ticket_id with a slash and attempts. Feed this item back to the loop. |
| Tally → Live? | Count receipts on done. True calls Ask Qwen4 once. False builds Offline note. Result joins the note to Tally without changing the counts. |

## Live SIU exercise

The computer running n8n needs campus access or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Verify access using [Lab 01](../01-models/README.md). Review the prefilled request in **Ask Qwen4**.

Open **Ask Qwen4 → Parameters**. Method **POST**. URL `https://api.cs.siu.edu/v1/chat/completions`. In the JSON body, `model` is `Qwen4-35B-A3B-128K`, `reasoning_effort` is `low` and `max_tokens` is `1024`. The input is one user message. Read the response at `choices[0].message.content`.

The one real request goes to **Ask Qwen4** after the loop has finished. It asks for a short handoff from the Tally fields. The simulated 429 never goes to SIU. Keep retryLimit at 1. Highlight each ticket named in the response. Does each occur in the matching Tally list exactly once? Rewrite any sentence that claims a ticket was resolved.

1. In each SIU HTTP Request node, confirm **Authentication → Generic Credential Type**, **Generic Auth Type → Header Auth**. Select the private credential `SIU_AI_KEY` created in Lab 01. If you need one, create a Header Auth credential with Name `Authorization`. In its private Value field only, enter `Bearer`, one space and your assigned key. Name the saved credential `SIU_AI_KEY`. Keep this panel out of screenshots.
2. Check **Send Body** is on, **Body Content Type** is JSON and **Specify Body** uses JSON. Keep redirects off and timeout at 120000 milliseconds. Leave the supplied body expression in place. Use only the provided fictional inputs.
3. Set **Settings → fault** to false and **live** to true. Execute the whole workflow once. Expect one Qwen4 request. Compare **Result → handoff** with **Tally**. Each of T101, T102 and T103 should be accepted once. Check for any unsupported claim that a ticket was resolved. Return `live` to false after the run.

If the call times out, check connectivity on the machine running n8n. For 401 or 403, verify access and the selected credential privately. For a real 429, stop and wait for the active request to finish before trying again. If you lack access, record the live step as pending and keep the offline evidence separate.

## If the result looks different

- **Only one item appears in the loop.** That is one batch. Change the run selector, then inspect Tally after the entire workflow finishes.
- **T102 stays held in normal mode.** Check the type of retryLimit. A Number 1 satisfies the condition. A String containing the character 1 fails the strict check.
- **Sending the retry straight to Tally can finish a batch before the remaining tickets run.** Connect Second attempt to Return receipt and back to One at a time. Use only the done output for Tally.

## Explain your result

Why would a delayed response make a real retry unsafe if the first request already succeeded?

**Challenge.** Move the duplicate T101 to the end of a paper trace and then to the front. What if two copies have different request text?

## Check the reference workflow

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

## What to submit

- A four-row trace with the repeated ID marked
- Receipts and held IDs for both offline runs
- One handoff sentence checked against Tally

Submit a short record of your prediction, observations and explanation. Include cropped evidence from the output only. Exclude credentials, private addresses, account details, signed review links and full execution logs. Check the [10-point rubric](README.md#rubric) and compare your reasoning with the [worked solution](solution.md).

## Cleanup

Turn live and fault off. Leave the workflow unpublished. Record your evidence before closing the editor. Press Ctrl+C in the terminal running n8n. Keep the original starter and solution files unchanged. Use [the cleanup instructions](../SETUP.md) for an unneeded practice profile.

## Node and model references

[Loop Over Items](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.splitinbatches/) · [Wait](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) · [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [Qwen4 guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php)
