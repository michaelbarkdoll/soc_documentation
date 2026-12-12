# Series 2 · Lab 01. Discover SIU models in n8n

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide and node settings](README.md) · [Solution](solution.md) · [Starter](starter.json) · [Word](handout.docx) · [PDF](handout.pdf)

**55 minutes** · A browser, a terminal and the pinned local setup. No coding experience required.

A printer in Cedar pauses halfway through a job. Before the help desk asks an AI model how to clarify the symptom, it needs to know whether that model is available. You will stop the workflow when its exact name is missing.

A **workflow** is a set of connected steps. Each box on the canvas is a **node**. A **Manual Trigger** starts one run when you press a button. An **item** is one record traveling along a line. A **model ID** is the full name the gateway expects. A **credential** is a private setting n8n can use to authenticate a request.

**Predict first.** The list contains Qwen4-35B-A3B-128K. Will the shorter name Qwen4 match it? Write down your prediction before you run anything. Keep one line of notes for each test with the input, the branch, the result and your explanation.

## 1. Start the local editor

Use the [pinned setup](../SETUP.md) with Node.js 24.15.0 and n8n 2.50.9. Extract the complete series ZIP. Open a terminal in the extracted `API/labs/series-02-n8n` folder, which contains `studio.py`. Install once on a connected computer. If already installed, skip the install line.

**Windows PowerShell**

```powershell
py -3 studio.py --install
py -3 studio.py
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 studio.py --install
python3 studio.py
```

Keep the terminal open. Go to [the local editor](http://127.0.0.1:5678/) in a browser. For WSL use your Windows browser. In a desktop VM use the browser inside the guest. Sign in to the local profile or finish the first-run owner setup. Keep the owner password private and separate from the SIU credential.

**Open the starter.** From **Overview**, choose **Create workflow**. Beside the workflow name, select **More actions (…) → Import → From file**. Choose `01-models/starter.json`. If you already loaded the collection, open **S02 01 - Find a model - starter** in the workflows list instead. Keep the original file for a reset. Open [solved.json](solved.json) in a separate workflow only when you want a comparison.

**Figure 1. Where to import the starter**

![The three dots beside My workflow open Import. Its submenu offers From URL and From file. Choose From file.](images/import.jpg)

If you see **Importing this from an AI tool?**, select **Skip**. The lab runs locally without the optional assistant connector.

Find **Settings**. Double-click the square above the name to open the node. Clicking the label selects the text instead. This is an **Edit Fields** node. Look under **Parameters → Fields to Set**. Keep `live` and `fault` as Booleans, both off. Return to the canvas. You can run this inactive workflow by hand. Leave **Publish** alone.

**Figure 2. The starter settings**

![The Settings node lists live and fault as false and wanted as Qwen4. The Output pane shows the same three field values after a run.](images/settings.jpg)

The **true** and **false** values are dropdowns. Choose the value directly under the Boolean type. The X in the upper right closes this node. The Output pane stays empty until the node runs.

**Use the canvas controls.** Select **Execute** at the bottom of the canvas for a complete run. Some layouts read **Execute workflow**. The **Execute step** button inside a node runs only part of the workflow. A red warning triangle on a live HTTP node can mean its credential is missing. Keep `live` off and use the sample branch until you reach the live task.

Follow the upper line from **Live run?** to **Discover models** and the lower line to **Sample list**. The two meet at **Read model IDs**. After **Exact match?**, a missing ID takes the shorter route through **Stop safely**. Point to that route before pressing anything.

**Figure 3. The model lookup**

![Sample list feeds Read model IDs. A match goes to Sample question. A missing ID leads to Stop safely.](images/canvas.jpg)

## 2. Offline exercise · Run and repair the starter

1. Select **Execute** at the bottom of the Editor. Wait for it to finish. Double-click **Sample list**. In **OUTPUT → JSON**, expand `data`, then item `0`. Copy only its `id` into your notes. There are three entries.
2. Close the node panel. Double-click **Read model IDs**. Its output is one item holding a list called `ids`. Count the strings. Compare the first one character by character with `wanted` in **Settings**.
3. Open **Result**. Look for `status` and `available`. The starter reports `unavailable` even though three model IDs arrived. Explain how a nonempty list can still fail the test.
4. Open **Settings → Parameters → Fields to Set → wanted**. Keep the type **String**. Replace `Qwen4` with `Qwen4-35B-A3B-128K`, with no quotation marks or extra spaces. Leave both switches off.
5. Return to the canvas and select **Execute**. Check the true output of **Exact match?** and the false output of **Call model?**. Open **Result → OUTPUT → JSON**. Locate `ready`, `T101` and one printer question.

**Check your result.** You should find `available` equal to 3 and `question` equal to “Does the printer pause during every job or only long documents?” The fixture supplies the question. No AI model runs in this exercise.

**Figure 4. The three-model fixture**

![The offline result for T101 is ready. Three models are listed. The question asks whether the printer pauses on every job or only on long documents.](images/result.jpg)

## 3. Offline exercise · Change one input

1. Predict the count after removing the model you selected. Keep `live` off, turn `fault` on in **Settings** and rerun. This substitutes [the smaller list](data/fault.json) for [the usual list](data/normal.json).
2. Open **Read model IDs**. Its two IDs represent a classifier and an embedding model. Neither has the full chat model ID. Check that **Exact match?** sends the item to **Stop safely**.
3. Open **Result**. Expect `unavailable`, `available` equal to 2 and an empty `question`. Explain why the workflow never reaches the sample or live question stage. Turn `fault` off.

## 4. Explain the difference

The conditional uses `ids.includes(wanted)`. That compares whole entries with the selected text. It succeeds on an exact name, including capitalization and punctuation. The live request uses the fixed Qwen4 ID, so restore that exact ID before going live. Choosing another catalog entry alone would leave a mismatched request body.

**Try a challenge.** Run the trailing-space experiment offline. Check the exact string in **Settings → OUTPUT → JSON** after the run. If the editor removes the space, change `128K` to `128k` instead. Restore the original ID. Which check catches the change?

## 5. Live SIU model task

The **n8n process** needs campus or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/) access. A host browser opening the gateway does not prove a Linux guest can reach it. Without access, use the two offline cases above and mark the live task untested.

1. Restore the corrected settings. Keep `fault` and `live` off while checking the destination. Open **Discover models** first. Confirm **Method → GET** and `https://api.cs.siu.edu/v1/models`. This step requests the model catalog accessible with your key. Open **Ask Qwen4** separately and confirm **Method → POST** and `https://api.cs.siu.edu/v1/chat/completions`. Both nodes must select the same credential. Only the catalog request can run if the ID is absent.
2. In **Discover models** and **Ask Qwen4**, keep **Follow Redirects** off. Use **Authentication → Generic Credential Type → Generic Auth Type → Header Auth**.
3. Select **SIU_AI_KEY**. If you need a credential, choose **Create new credential**. Name the credential `SIU_AI_KEY`. In its **Name** field enter `Authorization`. In **Value**, type `Bearer`, one space and your private key. Save in your local n8n profile. Put the key only in the credential dialog. Close the dialog before recording evidence.
4. Double-click **Settings**, turn `live` on and return to the canvas. Run once with **Execute**. If the catalog contains the exact ID, check that **Ask Qwen4** received one input item. Keep the fictional sample. Avoid retry loops and real support data.
5. Open **Discover models → OUTPUT → JSON** and check whether the exact ID occurs in `data`. Keep your account-specific list private. If the ID is present, verify that **Result** shows `mode` equal to `live`. Read the question. Could the sender answer it without guessing why the printer paused? If the ID was missing, record the stop and mark the model step untested.
6. Turn `live` off immediately after the comparison. Label each recorded result **live**, **offline** or **untested**. Keep credentials, full transcripts and profile files out of every submission.

## 6. Troubleshoot one step at a time

| What you see | What to check |
| --- | --- |
| One model appears in the sample and is absent in the live list | The sample is fictional. Check your campus connection, key permissions and the exact catalog entry. Report the missing model and stop before chat. |
| The old output stays on screen. | Close the node panel and run the whole workflow. Check for pinned data in a practice copy. |
| The gateway is unreachable. | Verify campus or VPN access from the operating system running n8n. Return to offline mode while you investigate. |
| HTTP 401 or 403. | Confirm the SIU node uses your Header Auth credential and that your key has model access. Keep its value private. |
| HTTP 429. | Stop additional runs. Wait for the active request to finish and follow the gateway guidance before retrying. |

## 7. Verify, submit and clean up

From `API/labs/series-02-n8n` run `py -3 verify.py --lab 01` on Windows or `python3 verify.py --lab 01` on WSL, Linux or macOS. This checks the supplied answer in isolation. Compare your browser evidence against that reference.

- Your predicted branch and the exact ID you tested.
- Counts and outcomes with and without the requested model.
- One question about T101 and an explanation of whether it adds a diagnosis.

Answer **Why is an unavailable result safer than picking another model automatically?** Use the [100-point rubric](README.md#rubric). Save only sanitized evidence and compare your attempt with the [worked solution](solution.md).

Return `live` and `fault` to false. Leave the workflow unpublished. Close the editor and press Ctrl+C in the n8n terminal. See [cleanup](../SETUP.md) before leaving a shared computer.
