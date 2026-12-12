# Series 2 · Lab 03. Summarize four CSV tickets

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide and node settings](README.md) · [Solution](solution.md) · [Starter](starter.json) · [Word](handout.docx) · [PDF](handout.pdf)

**60 minutes** · Lab 02 or experience reading item JSON. Start desk.py and n8n in separate terminals.

A supervisor wants a single handoff from four fictional tickets. A convincing sample sentence is already on the screen. Before using it, check whether the workflow actually passed the reported issues to the model.

A **CSV** file stores rows with values separated by commas. The first row names the fields. **Binary** here means file data that n8n has yet to read as rows. **Normalize** means make capitalization and spacing consistent. **Aggregate** means collect several items into one item holding a list.

**Predict first.** How many requests will Qwen4 receive if the HTTP node gets four separate items? Write down your prediction before you run anything. Keep one line of notes for each test with the input, the branch, the result and your explanation.

## 1. Start the local editor

Use the [pinned setup](../SETUP.md) with Node.js 24.15.0 and n8n 2.50.9. Extract the complete series ZIP. Open a terminal in the extracted `API/labs/series-02-n8n` folder, which contains `studio.py`. If this is your first project, complete the install step in the setup guide before these commands.

**Windows PowerShell**

```powershell
py -3 desk.py
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 desk.py
```

Leave this terminal open. In a **second** terminal in the same folder, run `py -3 studio.py` on Windows or `python3 studio.py` on WSL, Linux or macOS. Keep both processes in the same operating system. The Python desk serves `data/tickets.csv` at `http://127.0.0.1:8765/tickets.csv`. Restart the desk if you change the file because it reads the file on startup.

Keep the terminal open. Go to [the local editor](http://127.0.0.1:5678/) in a browser. For WSL use your Windows browser. In a desktop VM use the browser inside the guest. Sign in to the local profile or finish the first-run owner setup. Keep the owner password private and separate from the SIU credential.

**Open the starter.** From **Overview**, choose **Create workflow**. Beside the workflow name, select **More actions (…) → Import → From file**. Choose `03-csv/starter.json`. If prompted with **Importing this from an AI tool?**, choose **Skip**. If you already loaded the collection, open **S02 03 - Read four tickets - starter** in the workflows list instead. Keep the original file for a reset. Open [solved.json](solved.json) in a separate workflow only when you want a comparison.

Find **Settings**. Double-click the square above the name to open the node. Clicking the label selects the text instead. This is an **Edit Fields** node. Look under **Parameters → Fields to Set**. Keep `live` and `fault` as Booleans, both off. Return to the canvas. You can run this inactive workflow by hand. Leave **Publish** alone.

**Use the canvas controls.** Select **Execute** at the bottom of the canvas for a complete run. Some layouts read **Execute workflow**. The **Execute step** button inside a node runs only part of the workflow. A red warning triangle on a live HTTP node can mean its credential is missing. Keep `live` off and use the sample branch until you reach the live task.

Locate **Load tickets**, **Extract rows**, **Normalize** and **Collect tickets**. Jot down the number of items you expect after each. The local HTTP Request fetches a file in both modes. The other HTTP Request, **Ask Qwen4**, is the only one that may contact SIU.

**Figure 1. Four rows enter one summary**

![Extract rows supplies four items. Collect tickets combines them before the completeness check. The offline branch uses Sample reply.](images/canvas.jpg)

## 2. Offline exercise · Run and repair the starter

1. Select **Execute**. Open **Load tickets → OUTPUT → Binary**. Check the property name `data`. This is one CSV file from your own Python process. The file contains a header and four requests.
2. Open **Extract rows → OUTPUT → Table**. Find columns `ticket_id`, `room`, `category` and `request`. Record the row for `T101`. The table has four items because the header names the columns.
3. Open **Normalize → OUTPUT → Table**. Compare `T101` with the previous table. Both `room` and `request` now say Cedar. Open **Result** and find `first_request`. Explain how a plausible summary could coexist with the wrong input.
4. Open **Normalize → Parameters → Fields to Set → request**. Leave the type **String** and keep **Expression** selected. Replace `$json.room` with `$json.request` in this field only. Keep the condition about T103 and `trim()`. Run the workflow again.
5. Read **Collect tickets → OUTPUT → JSON**. Expand `tickets` and count four entries inside one item. Check the requests for T101 and T103. Open **Result** and verify the first request, the printing count and the summary separately.

**Check your result.** The first request is “Printer pauses midway”. Two records are labeled `printing`. The sample summary mentions the printer, an Oak VPN issue and one unclear Maple request. The fixed offline text stays the same after you repair the field. The changed `first_request` is your evidence.

**Figure 2. A batch of four tickets**

![The first request describes a printer pausing midway. The summary counts two printing requests, one VPN issue and one unclear request.](images/result.jpg)

## 3. Offline exercise · Change one input

1. Leave `live` off and turn `fault` on. Predict whether the item count changes if a single request becomes blank. Select **Execute**.
2. Compare T103 at **Extract rows** and **Normalize**. Its raw request is “Print queue stuck”. Its normalized request is now empty. The workflow simulates damage in memory. [The original file](../data/tickets.csv) stays intact.
3. In **Result**, verify `rows` is 4, `status` is `incomplete`, `missing_requests` contains T103 and `summary` is empty. Check that **Hold batch** ran. Turn `fault` off.

## 4. Explain the difference

The first expression trims whitespace and converts the ID to uppercase. A second trims rooms. Categories are trimmed and lowercased. The last expression chooses between an empty test string for T103 and the original request with outer whitespace removed. **Four complete?** checks for exactly four items and all four nonempty fields on each item. It does not check for duplicate IDs.

**Try a challenge.** Use a disposable workflow copy with `live` and `fault` off. In **Normalize → room**, change `String($json.room || "")` to `String("  " + $json.room + "  ")`. Keep `.trim()`, run once, then temporarily remove it and run again. Compare **OUTPUT → JSON**, where the quotation marks show extra spaces. Restore the original expression.

## 5. Live SIU model task

The **n8n process** needs campus or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/) access. A host browser opening the gateway does not prove a Linux guest can reach it. Without access, use the two offline cases above and mark the live task untested.

1. Restore the corrected settings. Keep `fault` and `live` off while checking the destination. Open **Load tickets** first and check **Authentication → None**. Never attach SIU authentication to the local CSV request. Open **Ask Qwen4**. Verify the JSON body expression includes `JSON.stringify($json.tickets)`. Confirm the four rows contain only the supplied fictional data.
2. In **Ask Qwen4**, confirm **Method → POST** and the exact URL `https://api.cs.siu.edu/v1/chat/completions`. Keep **Follow Redirects** off. Use **Authentication → Generic Credential Type → Generic Auth Type → Header Auth**.
3. Select **SIU_AI_KEY**. If you need a credential, choose **Create new credential**. Name the credential `SIU_AI_KEY`. In its **Name** field enter `Authorization`. In **Value**, type `Bearer`, one space and your private key. Save in your local n8n profile. Put the key only in the credential dialog. Close the dialog before recording evidence.
4. Double-click **Settings**, turn `live` on and return to the canvas. Run once with **Execute**. Check that **Ask Qwen4** received one input item. Keep the fictional sample. Avoid retry loops and real support data.
5. Inspect the **INPUT** of **Ask Qwen4**. Expect one item containing a list of four records. Compare the returned handoff with all four rows. Underline any suggested cause, room or count the file does not support. The computed `printing` value is an independent count, so it can expose a disagreement with the prose.
6. Turn `live` off immediately after the comparison. Label each recorded result **live**, **offline** or **untested**. Keep credentials, full transcripts and profile files out of every submission.

## 6. Troubleshoot one step at a time

| What you see | What to check |
| --- | --- |
| Load tickets shows connection refused or the row count is zero | Start desk.py on the same operating system as n8n. Check 127.0.0.1:8765 and the file property data. Verify Header Row is on. |
| The old output stays on screen. | Close the node panel and run the whole workflow. Check for pinned data in a practice copy. |
| The gateway is unreachable. | Verify campus or VPN access from the operating system running n8n. Return to offline mode while you investigate. |
| HTTP 401 or 403. | Confirm the SIU node uses your Header Auth credential and that your key has model access. Keep its value private. |
| HTTP 429. | Stop additional runs. Wait for the active request to finish and follow the gateway guidance before retrying. |

## 7. Verify, submit and clean up

From `API/labs/series-02-n8n` run `py -3 verify.py --lab 03` on Windows or `python3 verify.py --lab 03` on WSL, Linux or macOS. This checks the supplied answer in isolation. Compare your browser evidence against that reference.

- A count at Extract rows, Collect tickets and Ask Qwen4 or Sample reply.
- T101 before and after the mapping repair.
- The T103 hold result and a checked handoff.

Answer **Why does counting rows alone miss the damaged T103?** Use the [100-point rubric](README.md#rubric). Save only sanitized evidence and compare your attempt with the [worked solution](solution.md).

Return `live` and `fault` to false. Leave the workflow unpublished. Close the editor and press Ctrl+C in both terminals. See [cleanup](../SETUP.md) before leaving a shared computer.
