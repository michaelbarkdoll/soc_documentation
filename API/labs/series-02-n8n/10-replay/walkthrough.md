# Series 2 · Lab 10. Replay intake without duplicates

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide and rubric](README.md) · [Solution](solution.md)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Slides with notes](instructor.pptx)

**100 minutes** · Complete Labs 06, 08 and 09. Keep one desk.py process and ledger for both replays.

The desk receives yesterday’s intake a second time. A reviewer already approved three drafts and rejected the fourth. You need evidence that importing the same records again cannot add a second draft or quietly deliver the rejected answer.

## What you will practice

- Import into a clean n8n profile with an empty local ledger.
- Match each ticket to a recorded human decision.
- Prove the same intake can run twice without changing the outbox.

**Terms you will see**

- A **key** identifies one stored record. The ledger uses the lab number together with the ticket ID.
- **Idempotence** means repeating the same operation leaves the stored result unchanged. The number of new rows can still differ between passes.
- A **replay** runs an intake again against the same ledger. A **leak** here means a rejected ID also occurs in the local outbox.

## Before you begin

[Extract the full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S02-Illustrated.zip). Keep the files together. From the extracted folder containing `API`, open PowerShell or a terminal and run `cd API/labs/series-02-n8n`. Use `dir` on Windows or `ls` on Linux or macOS and look for `studio.py` and `10-replay`. If you already see both, stay here.

Follow [pinned setup](../SETUP.md) for Node.js 24.15.0 with npm and Python 3.10 or newer. Install n8n 2.50.9 once using `py -3 studio.py --install` on Windows or `python3 studio.py --install` elsewhere. Installation needs internet access. The offline exercise runs locally once the software is installed.

Stop the previous editor with Ctrl+C before starting a new profile on port 5678. Choose a new, unused profile name such as `replay-first`. If the name already exists, use `replay-second` or another unused lowercase name. An empty n8n workspace and a cleared Lab 10 ledger are separate requirements.

**Windows PowerShell**

```powershell
py -3 studio.py --check
py -3 studio.py --profile replay-first
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 studio.py --check
python3 studio.py --profile replay-first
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

### Start with a clean ledger

Open `http://127.0.0.1:8765/state?lab=10`. If `drafts` is zero, the ledger is ready. If it already has reviews, save the counts you need before clearing **only your local practice rows for Lab 10**. To run a fresh trial, stop the desk with Ctrl+C in its terminal. Run the first command below, type `RESET` when asked, press Enter and start the desk again with the second command.

**Windows PowerShell**

```powershell
py -3 desk.py --reset 10
py -3 desk.py
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 desk.py --reset 10
python3 desk.py
```

Refresh the state page. Expect empty items and outbox_ids. The desk persists across n8n restarts in `~/siu-s02/reviews.sqlite3`. **Never reset between the two measured passes.**

## Import the starter

1. From **Overview**, choose **Create workflow**. Beside the workflow name, select **More actions (…) → Import → From file**. Pick `API/labs/series-02-n8n/10-replay/starter.json` from the extracted package. If prompted with **Importing this from an AI tool?**, choose **Skip**. A Windows browser can browse WSL files under `\\wsl.localhost\Ubuntu` if that is your distribution name.
2. Confirm the imported canvas contains **Run once**, **Settings** and **Result**. Keep it unpublished. Use the canvas zoom or fit controls to follow long connections.
3. Double-click the **Settings** node. Under **Parameters → Fields to Set**, keep `live` and `fault` false. A Boolean uses an on/off value. Leave the credential fields empty for offline work. Close the panel to return to the canvas.

A red triangle on an unused SIU request node can mean it has no saved credential yet. This is expected offline. Check that `live` is off and inspect any warnings on the branch you actually ran. If the node shows a red execution error, check the input before you continue.

A **node** is one operation on the canvas. An **item** is one record passed between nodes. After a run, double-click the **square above the Result label**. Clicking the label edits the name. Look for input on the left and **OUTPUT → JSON** on the right. Use the same method to inspect another node. The supplied Code nodes handle the calculations. You only need to adjust the fields named in this exercise.

**Figure 1. The checks before and after filing**

![Pair reviews checks all IDs before Save by ID. Count new drafts and Read local state feed Audit IDs. An incomplete intake goes to Stop intake.](images/canvas.jpg)

## Offline exercise · Predict

[The intake](data/tickets.csv) matches the CSV served by desk.py. [Review decisions](data/reviews.json) contains four fictional, already reviewed drafts. Pair reviews embeds these examples. The three source IDs are defined in [the FAQ](../07-faq/data/faq.json). These decisions are frozen so replay can be tested without relying on new model wording.

Read [tickets.csv](data/tickets.csv) and [reviews.json](data/reviews.json). Write the four IDs in separate rows. Mark each approved or rejected. Leave space for an outbox check after each pass. Capture the empty ledger counters before you start.

**Write your prediction.** T101 and T103 share a room. How many records would survive if the room were used as the key?

## Run and inspect the starter

1. Ensure you opened a new profile and imported **10-replay/starter.json** using **More actions (…) → Import → From file**. Check that the **Settings** node contains `keyField`. Its starter value is `room`. Keep the separate desk running. The desk stores decisions independently of the n8n profile.

2. Set **Settings → keyField** to the String `room` if it is not already there. Leave live and fault off. Select **Execute** once. Inspect **Read tickets → Output → Table** and locate both Cedar entries.

3. Open **Pair reviews**. It shows four rows and three distinct keys. At **All matched?**, follow the false path to **Stop intake**. Confirm `status = blocked` and `created = 0` in **Result**.

4. Reload `http://127.0.0.1:8765/state?lab=10`. Confirm drafts is still zero. This blocked demonstration occurs before the two counted passes. Do not reset the ledger between the next two runs.

## Change one setting and verify the result

1. In **Settings**, change **keyField** to the exact lowercase text `ticket_id`. Run from **Run once**. Open **Pair reviews** and inspect all four proposed records. Check that T104 is marked reject and the other three are approve.

2. Open **Save by ID**. Each ticket gets one local receipt. Follow **Count new drafts → Read local state → Audit IDs**. Compare Result with the state endpoint. Record created 4, drafts 4, unique 4, outbox T101, T102, T103, and rejected T104. Expect empty leaks and mismatches 0.

3. Without importing again, clearing the desk or changing any field, execute the full workflow a second time. Check created false on each receipt. **Result** should show created 0 and drafts 4. Compare each list and each stored draft with pass one.

4. Verify `status = verified` on both passes. The two stored decision lists must be disjoint, meaning they share no ID. Three approved plus one rejected must equal four distinct CSV IDs. If a check fails, preserve the observed evidence before troubleshooting.

**Figure 2. The first intake on a clean desk**

![Four rows create four unique drafts. T101, T102 and T103 enter the outbox. T104 is rejected. The leak list is empty and there are zero mismatches.](images/result.jpg)

**Figure 3. The second pass through the same ledger**

![The replay has created equal to zero, four unique drafts, approved IDs T101 through T103, rejected T104, no leaks and zero mismatches.](images/replay.jpg)

On paper, draw two columns labeled **New this run** and **Stored after this run**. Enter `4, 4` on the first row and `0, 4` on the second. Now compare the actual ID lists. Replacing one stored draft with another could preserve the total and still be wrong.

## Test the error path

1. Leave the ledger intact. Keep keyField at ticket_id, set **fault** to true and execute again. The supplied node removes the T104 decision from its temporary copy of the review fixture.

2. Inspect **Pair reviews** for missing T104. **All matched?** should take the false output. Confirm **Save by ID** did not run on this execution. Expect blocked with created 0. Reload the state endpoint and verify the same four drafts remain.

3. Turn fault off. Describe why a missing decision must stop processing even when the previous ledger happens to contain that ID.

## Check your node settings

| Node or path | What to check |
| --- | --- |
| Fetch CSV → Read tickets | HTTP Request. GET http://127.0.0.1:8765/tickets.csv, Authentication None. Response Format File into data. Extract From CSV, Input Binary Field data, Header Row on. |
| Pair reviews → All matched? | Join the four CSV IDs to the fixed review records. Check ready is true. A missing decision, an invalid key or a repeated ID leads to Stop intake. |
| Save by ID | HTTP Request. POST http://127.0.0.1:8765/review, Authentication None. JSON fields lab, ticket_id, decision, citation and draft. Keep Execute Once off so every item gets a receipt. |
| Count new drafts → Read local state | Count receipts where created is true. Then GET http://127.0.0.1:8765/state?lab=10 once with Authentication None. |
| Audit IDs → Live? | Check the stored drafts and exact decision sets. The true branch asks Qwen4 for a review check. The false branch uses Practice audit. Neither writes to storage. |
| Result | Render audit from ledger counts and keep the suggestion separate. A failed intake check arrives directly from Stop intake and cannot enter Save by ID. |

## Live SIU exercise

The computer running n8n needs campus access or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Verify access using [Lab 01](../01-models/README.md). Review the prefilled request in **Ask Qwen4**.

Open **Ask Qwen4 → Parameters**. Method **POST**. URL `https://api.cs.siu.edu/v1/chat/completions`. In the JSON body, `model` is `Qwen4-35B-A3B-128K`, `reasoning_effort` is `low` and `max_tokens` is `1024`. The input is one user message. Read the response at `choices[0].message.content`.

Assign SIU_AI_KEY to **Ask Qwen4**. Leave the desk untouched after both good passes. Qwen4 receives only counts and suggests a manual review check. After executing the live steps below, compare audit with Audit IDs. The ledger supplies all counts. Only suggestion comes from Qwen4. A pilot response confused three approvals with three new drafts. Explain why four new drafts on the first pass and zero on this replay are both correct even though three stay approved.

1. In each SIU HTTP Request node, confirm **Authentication → Generic Credential Type**, **Generic Auth Type → Header Auth**. Select the private credential `SIU_AI_KEY` created in Lab 01. If you need one, create a Header Auth credential with Name `Authorization`. In its private Value field only, enter `Bearer`, one space and your assigned key. Name the saved credential `SIU_AI_KEY`. Keep this panel out of screenshots.
2. Check **Send Body** is on, **Body Content Type** is JSON and **Specify Body** uses JSON. Keep redirects off and timeout at 120000 milliseconds. Leave the supplied body expression in place. Use only the provided fictional inputs.
3. Set **Settings → fault** to false and **live** to true. Execute the whole workflow once. Expect one Qwen4 request. In **Result**, compare `audit` with **Audit IDs**. Expect zero new drafts on this replay. Decide whether `suggestion` would catch a rejected ticket in the outbox. Return `live` to false after the run.

If the call times out, check connectivity on the machine running n8n. For 401 or 403, verify access and the selected credential privately. For a real 429, stop and wait for the active request to finish before trying again. If you lack access, record the live step as pending and keep the offline evidence separate.

## If the result looks different

- **The first pass says created 0.** The n8n profile is separate from the desk. Capture the existing ledger state, reset only Lab 10 and repeat the two passes from zero.
- **The total is four but the audit says hold.** Compare the actual stored decision, citation and draft for each ID with reviews.json. Counts alone cannot prove draft content stayed unchanged.
- **A fresh n8n profile can still use a desk ledger from a previous trial.** Before pass one, check the Lab 10 state and reset only that lab if needed. Leave the desk intact between passes.

## Explain your result

Why does checking both the exact IDs and the counts give a stronger proof than counting drafts alone?

**Challenge.** Predict what happens if the rejected record reaches the outbox even though three IDs remain. Name the two checks that expose this.

## Check the reference workflow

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

## What to submit

- A before-and-after table for both passes
- The accepted and rejected IDs with the empty leaks list
- A blocked intake and one independently verified audit note

Submit a short record of your prediction, observations and explanation. Include cropped evidence from the output only. Exclude credentials, private addresses, account details, signed review links and full execution logs. Check the [10-point rubric](README.md#rubric) and compare your reasoning with the [worked solution](solution.md).

## Cleanup

Turn live and fault off. Leave the workflow unpublished. Record your evidence before closing the editor. Press Ctrl+C in the terminal running n8n. Stop desk.py with Ctrl+C in its own terminal. Local reviews remain available after restart. Use `desk.py --reset 10` only if you deliberately want to clear this lab’s practice rows. Keep the original starter and solution files unchanged. Use [the cleanup instructions](../SETUP.md) for an unneeded practice profile.

## Node and model references

[HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [If](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.if/) · [Qwen4 guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php)
