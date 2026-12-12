# Series 2 · Lab 08. Review a cited reply

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide and rubric](README.md) · [Solution](solution.md)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Slides with notes](instructor.pptx)

**90 minutes** · Complete Lab 07 and start desk.py. Use a fresh Lab 08 ledger for each decision.

A student says the VPN will not connect. The FAQ says to connect to the VPN first. That is accurate and still leaves the student stuck. Your job is to inspect a cited draft, make the workflow pause and prove a rejected draft never appears in the local outbox.

## What you will practice

- Keep a source ID attached to a draft.
- Pause n8n for a human decision and branch on it.
- Show that a rejection leaves the local outbox empty.

**Terms you will see**

- A **citation** identifies a source a person can check. The label [F2] points to one supplied FAQ card.
- A **ledger** stores the first decision for each ticket in a lab. The **outbox** is a local view of approved rows. It has no send action.
- A **fixture** stands in for a real response or decision. Only the review form records a choice made during the run.

## Before you begin

[Extract the full series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S02-Illustrated.zip). Keep the files together. From the extracted folder containing `API`, open PowerShell or a terminal and run `cd API/labs/series-02-n8n`. Use `dir` on Windows or `ls` on Linux or macOS and look for `studio.py` and `08-review`. If you already see both, stay here.

Follow [pinned setup](../SETUP.md) for Node.js 24.15.0 with npm and Python 3.10 or newer. Install n8n 2.50.9 once using `py -3 studio.py --install` on Windows or `python3 studio.py --install` elsewhere. Installation needs internet access. The offline exercise runs locally once the software is installed.

If you already started the local editor from the series guide, use it. Otherwise start a separate practice profile with the following commands.

**Windows PowerShell**

```powershell
py -3 studio.py --check
py -3 studio.py --profile lab08
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 studio.py --check
python3 studio.py --profile lab08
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

Open `http://127.0.0.1:8765/state?lab=08`. If `drafts` is zero, the ledger is ready. If it already has reviews, save the counts you need before clearing **only your local practice rows for Lab 08**. To run a fresh trial, stop the desk with Ctrl+C in its terminal. Run the first command below, type `RESET` when asked, press Enter and start the desk again with the second command.

**Windows PowerShell**

```powershell
py -3 desk.py --reset 08
py -3 desk.py
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 desk.py --reset 08
python3 desk.py
```

Refresh the state page. Expect empty items and outbox_ids. The desk persists across n8n restarts in `~/siu-s02/reviews.sqlite3`.

## Import the starter

1. From **Overview**, choose **Create workflow**. Beside the workflow name, select **More actions (…) → Import → From file**. Pick `API/labs/series-02-n8n/08-review/starter.json` from the extracted package. If prompted with **Importing this from an AI tool?**, choose **Skip**. A Windows browser can browse WSL files under `\\wsl.localhost\Ubuntu` if that is your distribution name.
2. Confirm the imported canvas contains **Run once**, **Settings** and **Result**. Keep it unpublished. Use the canvas zoom or fit controls to follow long connections.
3. Double-click the **Settings** node. Under **Parameters → Fields to Set**, keep `live` and `fault` false. A Boolean uses an on/off value. Leave the credential fields empty for offline work. Close the panel to return to the canvas.

A red triangle on an unused SIU request node can mean it has no saved credential yet. This is expected offline. Check that `live` is off and inspect any warnings on the branch you actually ran. If the node shows a red execution error, check the input before you continue.

A **node** is one operation on the canvas. An **item** is one record passed between nodes. After a run, double-click the **square above the Result label**. Clicking the label edits the name. Look for input on the left and **OUTPUT → JSON** on the right. Use the same method to inspect another node. The supplied Code nodes handle the calculations. You only need to adjust the fields named in this exercise.

**Figure 1. Two routes for deciding on a draft**

![The exercise uses Practice decision and File approval. The alternate path pauses at Review form and can lead to File rejection.](images/canvas.jpg)

## Offline exercise · Predict

[Review fixture](data/review.json) contains T102, F2 and a proposed reply. The source comes from the [Lab 07 FAQ](../07-faq/data/faq.json). T102 is the only ticket this workflow files.

Open [review.json](data/review.json). Underline everything in the draft supported by the source. Write one sentence about what the source does not establish. Check that the Lab 08 state has zero drafts.

**Write your prediction.** The ticket says the VPN will not connect. F2 says the VPN is required. Is that fact sufficient to fix the problem?

## Run and inspect the starter

1. Open **Evidence**. Read T102 and passage F2. Next open **Practice reply** to inspect the example sentence. Close the node panel to return to the canvas. Do not run the starter before changing the fixture decision unless you want to test a rejection first.

2. Open **Settings**. Confirm `live`, `fault` and `askReviewer` are Boolean values set to false. The starter decision String is `reject`. This is the safer starting point.

3. For this first offline demonstration only, change **decision** to the lowercase word `approve`. This rehearses what an approval would do. Record your own recommendation separately.

4. Select **Execute** and inspect **Prepare draft**. The model or fixture supplied plain wording. This node attaches [F2] from the evidence. Follow **Practice decision → Check decision → Approved?** to **File approval**.

5. In **Result**, look for `created = true`, `reviewer = fixture`, `drafts = 1` and `outbox = 1`. Navigate to `http://127.0.0.1:8765/state?lab=08`. Confirm that outbox_ids contains T102 only. The outbox is local.

## Change one setting and verify the result

1. Keep a copy of your counts. Reset only Lab 08 using the instructions under **Start with a clean ledger** and restart the desk. Reload the state page and confirm zero drafts.

2. Set **askReviewer** to true. Keep live and fault off. Run the workflow. **Review form** should enter a waiting state. Before submitting, verify the desk still has zero drafts. Return to the waiting execution.

3. Look for the local form titled **Review T102 before local filing**. If the form did not open, use the link on the waiting node. Keep the temporary form URL private. Compare the ticket, source and draft. If a separate window was blocked, allow only this local form to open.

4. Select **reject** in the decision dropdown, then submit. Wait for **Result** in the editor. Check reviewer human, rejected 1, outbox 0 and an empty outbox_ids list. The rejected draft remains in the ledger for audit.

**Figure 2. An approval from the practice fixture**

![One T102 draft citing F2 was approved by the fixture. The local outbox contains T102 and there are no rejections.](images/result.jpg)

**Figure 3. A human checks the source before filing**

![The T102 form compares a VPN failure with source F2 and the proposed advice. The dropdown shows reject above the Submit button.](images/reject.jpg)

In a clean test the desk showed zero drafts while this form was open. After submission, the record showed `reviewer: human` in n8n and the local ledger held one rejection and no approved IDs. F2 explains a prerequisite. It cannot establish why the VPN failed.

## Test the error path

1. For an unattended rejection exercise, reset Lab 08 again, restart the desk, turn askReviewer off and turn fault on. Keep decision set to approve and live off.

2. Run once. **Practice decision** substitutes reject. Verify that **File rejection** ran and the outbox stayed empty. Switch fault off.

3. With the same ledger, run once more using the approval fixture. Expect created false and conflict true. The first stored decision remains reject. The new request did not override the rejected item.

## Check your node settings

| Node or path | What to check |
| --- | --- |
| Evidence → Live? | Edit Fields carries T102, its request, F2 and passage. True calls Ask Qwen4. False uses Practice reply. |
| Prepare draft | One supplied Code node checks for short plain wording and appends the source ID. It stops on empty text, markup, brackets or HTTP links. |
| Ask reviewer? → Review form | If askReviewer is true, Wait resumes On Form Submitted. Form Title Review T102 before local filing. Required dropdown decision has reject and approve. Respond When Form Is Submitted. |
| Practice decision | For offline rehearsal use the Settings decision. If live or fault is on, force reject. |
| Check decision → Approved? | Only the exact value approve with the expected citation enters the true output. All other decisions take the false output. |
| File approval or File rejection | HTTP Request. POST http://127.0.0.1:8765/review, Authentication None, Send Body JSON using the checked record. The stored decision is returned to Result. |

## Live SIU exercise

The computer running n8n needs campus access or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Verify access using [Lab 01](../01-models/README.md). Review the prefilled request in **Ask Qwen4**.

Open **Ask Qwen4 → Parameters**. Method **POST**. URL `https://api.cs.siu.edu/v1/chat/completions`. In the JSON body, `model` is `Qwen4-35B-A3B-128K`, `reasoning_effort` is `low` and `max_tokens` is `1024`. The input is one user message. Read the response at `choices[0].message.content`.

Reset Lab 08 and restart the desk. Set askReviewer true and keep fault off. Connect **Ask Qwen4** to your SIU credential. The model proposes one plain sentence using F2. Inspect the wording in the form. Reject any draft that offers an unsupported fix or fails to address the actual question. A live run with askReviewer off always uses a reject fixture to prevent automatic approval of generated text.

1. In each SIU HTTP Request node, confirm **Authentication → Generic Credential Type**, **Generic Auth Type → Header Auth**. Select the private credential `SIU_AI_KEY` created in Lab 01. If you need one, create a Header Auth credential with Name `Authorization`. In its private Value field only, enter `Bearer`, one space and your assigned key. Name the saved credential `SIU_AI_KEY`. Keep this panel out of screenshots.
2. Check **Send Body** is on, **Body Content Type** is JSON and **Specify Body** uses JSON. Keep redirects off and timeout at 120000 milliseconds. Leave the supplied body expression in place. Use only the provided fictional inputs.
3. Set **Settings → fault** to false and **live** to true. Execute the whole workflow once. Expect one Qwen4 request. Submit your decision in the waiting form. In **Result**, confirm `reviewer = human` and compare `requested` with the decision stored in the Lab 08 ledger. Return `live` to false after the run.

If the call times out, check connectivity on the machine running n8n. For 401 or 403, verify access and the selected credential privately. For a real 429, stop and wait for the active request to finish before trying again. If you lack access, record the live step as pending and keep the offline evidence separate.

## If the result looks different

- **The form is waiting and the outbox is empty.** That is the review pause. Open the local form from the waiting node and submit a decision.
- **The desk disagrees with my new choice.** Check conflict and created. The ledger preserves its first decision for this ID. Record evidence before resetting only Lab 08.
- **Replaying the same ID after approval preserves the original decision.** Check created and conflict. For an independent trial, reset Lab 08 only after keeping your evidence.

## Explain your result

What is the difference between an accurate quotation and a useful answer?

**Challenge.** Propose one clarifying question for T102 and list one claim F2 cannot support.

## Check the reference workflow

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

## What to submit

- The draft, citation and supporting sentence
- A reason for one decision at the review form
- Clean approval and rejection counts from the local desk

Submit a short record of your prediction, observations and explanation. Include cropped evidence from the output only. Exclude credentials, private addresses, account details, signed review links and full execution logs. Check the [10-point rubric](README.md#rubric) and compare your reasoning with the [worked solution](solution.md).

## Cleanup

Turn live and fault off. Leave the workflow unpublished. Record your evidence before closing the editor. Press Ctrl+C in the terminal running n8n. Stop desk.py with Ctrl+C in its own terminal. Local reviews remain available after restart. Use `desk.py --reset 08` only if you deliberately want to clear this lab’s practice rows. Keep the original starter and solution files unchanged. Use [the cleanup instructions](../SETUP.md) for an unneeded practice profile.

## Node and model references

[Wait](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) · [If](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.if/) · [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [Qwen4 guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php)
