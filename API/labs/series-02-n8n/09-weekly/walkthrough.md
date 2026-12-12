# Series 2 · Lab 09. Reconcile a weekly report

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide and rubric](README.md) · [Solution](solution.md)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Slides with notes](instructor.pptx)

**70 minutes** · Complete Lab 03. Start desk.py and understand the difference between a row and a ticket ID.

A staff member expects a weekly report covering four requests. The proposed report sounds reasonable yet one category is missing. You will calculate the numbers, compare them with the original file and inspect one model-written sentence.

## What you will practice

- Configure a weekly trigger in the correct time zone.
- Count every ticket in a CSV export.
- Reconcile the proposed totals before reviewing the wording.

**Terms you will see**

- A **schedule trigger** starts a published workflow at a chosen time. This teaching copy stays unpublished and uses a manual trigger for testing.
- A **time zone** gives meaning to a local hour. America/Chicago follows the local clock through daylight saving changes.
- **Reconciliation** checks whether two independent counts agree. Here you compare proposed category counts with the rows in the original CSV.

## Before you begin

[Extract the full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S02-Illustrated.zip). Keep the files together. From the extracted folder containing `API`, open PowerShell or a terminal and run `cd API/labs/series-02-n8n`. Use `dir` on Windows or `ls` on Linux or macOS and look for `studio.py` and `09-weekly`. If you already see both, stay here.

Follow [pinned setup](../SETUP.md) for Node.js 24.15.0 with npm and Python 3.10 or newer. Install n8n 2.50.9 once using `py -3 studio.py --install` on Windows or `python3 studio.py --install` elsewhere. Installation needs internet access. The offline exercise runs locally once the software is installed.

If you already started the local editor from the series guide, use it. Otherwise start a separate practice profile with the following commands.

**Windows PowerShell**

```powershell
py -3 studio.py --check
py -3 studio.py --profile lab09
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 studio.py --check
python3 studio.py --profile lab09
```

Leave this terminal open. Visit `http://127.0.0.1:5678/`. In WSL, run the tools inside Ubuntu and open the editor from Windows. In a Linux desktop guest, use the browser in that guest. On a new profile, complete the local owner setup. Use a unique practice password and keep it private.

### Start the local desk

In **a second terminal** in the same series folder, start the desk and keep it running. If it is already running, use that process.

**Windows PowerShell**

```powershell
py -3 desk.py
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 desk.py
```

Visit `http://127.0.0.1:8765/`. Expect ready and four tickets. This helper serves fictional data on your computer. Leave **Authentication → None** on every request to this address. Never attach a gateway credential to a local node.

The workflow reads the fixed file at `http://127.0.0.1:8765/tickets.csv`. It never sends a write request to the desk.

## Import the starter

1. From **Overview**, choose **Create workflow**. Beside the workflow name, select **More actions (…) → Import → From file**. Pick `API/labs/series-02-n8n/09-weekly/starter.json` from the extracted package. If prompted with **Importing this from an AI tool?**, choose **Skip**. A Windows browser can browse WSL files under `\\wsl.localhost\Ubuntu` if that is your distribution name.
2. Confirm the imported canvas contains **Run once**, **Settings** and **Result**. Keep it unpublished. Use the canvas zoom or fit controls to follow long connections.
3. Double-click the **Settings** node. Under **Parameters → Fields to Set**, keep `live` and `fault` false. A Boolean uses an on/off value. Leave the credential fields empty for offline work. Close the panel to return to the canvas.

A red triangle on an unused SIU request node can mean it has no saved credential yet. This is expected offline. Check that `live` is off and inspect any warnings on the branch you actually ran. If the node shows a red execution error, check the input before you continue.

A **node** is one operation on the canvas. An **item** is one record passed between nodes. After a run, double-click the **square above the Result label**. Clicking the label edits the name. Look for input on the left and **OUTPUT → JSON** on the right. Use the same method to inspect another node. The supplied Code nodes handle the calculations. You only need to adjust the fields named in this exercise.

**Figure 1. A manual run of the weekly workflow**

![Run once feeds Settings and Fetch CSV. Monday at nine stays idle. Four ticket rows enter Count categories and one item reaches Result.](images/canvas.jpg)

## Offline exercise · Predict

[Weekly CSV](data/tickets.csv) is a fixed four-ticket export for the sample week beginning December 7, 2026. The desk serves the [shared copy](../data/tickets.csv). [Report examples](data/report.json) show normal and damaged totals. Changing the week label does not filter this practice file.

Open [tickets.csv](data/tickets.csv) in a text editor. Ignore the header line. Put each ID in a column headed printing, network or other. Circle the two requests for the same room and decide whether to count both.

**Write your prediction.** Two tickets concern printing. Predict the other categories and the total if a report silently omits other.

## Run and inspect the starter

1. Open **Monday at nine → Parameters → Trigger Rules**. Set **Trigger Interval** to **Weeks**, **Weeks Between Triggers** to 1, **Trigger on Weekdays** to Monday, **Trigger at Hour** to 9am and **Trigger at Minute** to 0. These values are supplied. Keep the workflow unpublished.

2. Open the workflow menu in the editor header and choose **Settings**. Confirm **Timezone** is America/Chicago. These workflow settings are separate from the Edit Fields node named **Settings** on the canvas.

3. Return to the canvas and open the **Settings** node. Verify `week` is the String `2026-12-07`. Leave live, fault and countOther off. At the bottom of the canvas, open the chevron beside **Execute**. Its name is **Select trigger node**. The initial choice is **From Monday at nine**. Change it to **From Run once**, then select **Execute**. Look for a check mark on **Run once** and an unused **Monday at nine** node.

4. Open **Fetch CSV → Output → Binary**. Its data field carries the file. Next open **Read tickets → Output → Table**. Check the four rows and compare each ID with your hand tally.

5. Open **Count categories** and then **Result**. The proposed total is three while csvRows is four. Find the value in differences. Which ID belongs to that missing category?

## Change one setting and verify the result

1. Set **Settings → countOther** to true. Keep live and fault off. Confirm **Select trigger node → From Run once**, then select **Execute** again. Check the numbers in Count categories before reading the summary.

2. Inspect **Result → Output → JSON**. Expect proposed printing 2, network 1, other 1, proposedTotal 4, csvRows 4 and unique 4. The differences array should be empty and status should be review.

3. Compare the sentence with the source. Underline the two printing IDs that justify “two printing requests.” Identify which file column supports each room name. The numeric check alone cannot prove every sentence in a paragraph.

**Figure 2. The weekly totals agree**

![The week of December 7 has two printing, one network and one other request. Total, CSV rows and unique IDs all equal four.](images/result.jpg)

## Test the error path

1. Set **fault** to true and run again with countOther still on. At **Count categories**, confirm the original printing total is still two. The fault exercise changes the proposed report afterward.

2. Open **Result**. Expect `proposed.printing = 3`, `proposedTotal = 5`, `differences = ["printing"]` and `status = hold`. Find the two real printing records in the file. There is no third one.

3. Return fault to false and explain which input you would check first if the report showed four tickets but the categories were wrong.

## Check your node settings

| Node or path | What to check |
| --- | --- |
| Run once and Monday at nine | Manual Trigger and Schedule Trigger both connect to Settings. Weekly interval 1, Monday, hour 9, minute 0. Workflow time zone America/Chicago. Keep it unpublished. |
| Settings | Edit Fields. week String 2026-12-07. Set countOther to Boolean true in the working version. Leave live and fault off to start. |
| Fetch CSV | HTTP Request. GET http://127.0.0.1:8765/tickets.csv, Authentication None. Under Options → Response, select Response Format File and Put Output in Field data. |
| Read tickets | Extract from File → Extract From CSV. Input Binary Field data. Header Row on. Check the ticket_id, room, category and request fields. |
| Count categories → Live? | A supplied Code node counts the categories. True sends the counts to Ask Qwen4. False uses Practice summary. |
| Result | Compare proposed counts with each CSV category and compare row count with distinct IDs. Set review only if every check agrees. Otherwise hold. |

## Live SIU exercise

The computer running n8n needs campus access or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Verify access using [Lab 01](../01-models/README.md). Review the prefilled request in **Ask Qwen4**.

Open **Ask Qwen4 → Parameters**. Method **POST**. URL `https://api.cs.siu.edu/v1/chat/completions`. In the JSON body, `model` is `Qwen4-35B-A3B-128K`, `reasoning_effort` is `low` and `max_tokens` is `1024`. The input is one user message. Read the response at `choices[0].message.content`.

Assign the private credential to **Ask Qwen4**. The live request sends just the three category counts. Read each clause in the reply. For each number or causal claim, point to evidence in the counts sent to the model. A room name in an offline example can be checked against the CSV. The live model receives no room names. Treat any extra detail as unsupported.

1. In each SIU HTTP Request node, confirm **Authentication → Generic Credential Type**, **Generic Auth Type → Header Auth**. Select the private credential `SIU_AI_KEY` created in Lab 01. If you need one, create a Header Auth credential with Name `Authorization`. In its private Value field only, enter `Bearer`, one space and your assigned key. Name the saved credential `SIU_AI_KEY`. Keep this panel out of screenshots.
2. Check **Send Body** is on, **Body Content Type** is JSON and **Specify Body** uses JSON. Keep redirects off and timeout at 120000 milliseconds. Leave the supplied body expression in place. Use only the provided fictional inputs.
3. Set **Settings → fault** to false and **live** to true. Choose **Select trigger node → From Run once**, then **Execute**. Expect one Qwen4 request. Compare **Result → summary** with the three counts in **Count categories** and check `status = review`. Flag any unsupported detail. Return `live` to false after the run.

If the call times out, check connectivity on the machine running n8n. For 401 or 403, verify access and the selected credential privately. For a real 429, stop and wait for the active request to finish before trying again. If you lack access, record the live step as pending and keep the offline evidence separate.

## If the result looks different

- **The trigger did not run on Monday.** Correct for this exercise. A schedule requires publication. Test manually and leave the workflow unpublished.
- **The first row shows the column names as values.** Check Header Row under Read tickets. Make sure Fetch CSV returns a file in data, not a text field.
- **A schedule can appear correct but run in the server’s time zone.** Check America/Chicago under workflow settings. Use the manual path for this exercise and keep the schedule unpublished.

## Explain your result

Why does matching the grand total fail to prove the category counts are right?

**Challenge.** Exchange one network count for one printing count on paper. The total stays four. Identify the two differences a total-only check would miss.

## Check the reference workflow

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

## What to submit

- The trigger settings and intended local time
- A per-ID tally of the three categories
- The held report and a checked summary sentence

Submit a short record of your prediction, observations and explanation. Include cropped evidence from the output only. Exclude credentials, private addresses, account details, signed review links and full execution logs. Check the [10-point rubric](README.md#rubric) and compare your reasoning with the [worked solution](solution.md).

## Cleanup

Turn live and fault off. Leave the workflow unpublished. Record your evidence before closing the editor. Press Ctrl+C in the terminal running n8n. Stop desk.py with Ctrl+C in its own terminal. Keep the original starter and solution files unchanged. Use [the cleanup instructions](../SETUP.md) for an unneeded practice profile.

## Node and model references

[Schedule Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/) · [Extract From File](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.extractfromfile/) · [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [Qwen4 guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php)
