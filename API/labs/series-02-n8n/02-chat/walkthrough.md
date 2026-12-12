# Series 2 · Lab 02. Map a Qwen4 reply to a ticket

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide and node settings](README.md) · [Solution](solution.md) · [Starter](starter.json) · [Word](handout.docx) · [PDF](handout.pdf)

**45 minutes** · Complete Lab 01 or start n8n locally and understand an item, a field and a branch.

A technician receives a summary containing one word, “assistant”. The gateway returned a useful sentence, but the workflow picked the wrong field. You will fix the mapping and show why a second, partly written sentence belongs on hold.

A **chat response** groups generated text and information about how it was produced. **JSON** represents values in named fields, lists and objects. A **mapping** chooses a source field and gives it a place in the output. A **token** is a unit of text counted by the model. An **expression** reads or calculates a value at run time.

**Predict first.** Will the role field contain the summary, or identify who wrote it? Write down your prediction before you run anything. Keep one line of notes for each test with the input, the branch, the result and your explanation.

## 1. Start the local editor

Use the [pinned setup](../SETUP.md) with Node.js 24.15.0 and n8n 2.50.9. Extract the complete series ZIP. Open a terminal in the extracted `API/labs/series-02-n8n` folder, which contains `studio.py`. If this is your first project, complete the install step in the setup guide before these commands.

**Windows PowerShell**

```powershell
py -3 studio.py --check
py -3 studio.py
```

**WSL Ubuntu, Linux or macOS**

```bash
python3 studio.py --check
python3 studio.py
```

Keep the terminal open. Go to [the local editor](http://127.0.0.1:5678/) in a browser. For WSL use your Windows browser. In a desktop VM use the browser inside the guest. Sign in to the local profile or finish the first-run owner setup. Keep the owner password private and separate from the SIU credential.

**Open the starter.** From **Overview**, choose **Create workflow**. Beside the workflow name, select **More actions (…) → Import → From file**. Choose `02-chat/starter.json`. If prompted with **Importing this from an AI tool?**, choose **Skip**. If you already loaded the collection, open **S02 02 - Map a reply - starter** in the workflows list instead. Keep the original file for a reset. Open [solved.json](solved.json) in a separate workflow only when you want a comparison.

Find **Settings**. Double-click the square above the name to open the node. Clicking the label selects the text instead. This is an **Edit Fields** node. Look under **Parameters → Fields to Set**. Keep `live` and `fault` as Booleans, both off. Return to the canvas. You can run this inactive workflow by hand. Leave **Publish** alone.

**Use the canvas controls.** Select **Execute** at the bottom of the canvas for a complete run. Some layouts read **Execute workflow**. The **Execute step** button inside a node runs only part of the workflow. A red warning triangle on a live HTTP node can mean its credential is missing. Keep `live` off and use the sample branch until you reach the live task.

Trace **Live run?** toward **Sample reply**. Both the sample and live branches feed **Map reply**. Locate **Check completion** between the mapping and **Result**. Predict which of these two nodes can tell that the wrong sentence was chosen.

**Figure 1. The path from a sample to a summary**

![Sample reply goes through Map reply and Check completion before the Result node. Ask Qwen4 is idle.](images/canvas.jpg)

## 2. Offline exercise · Run and repair the starter

1. Select **Execute**. Double-click **Sample reply**. Choose **OUTPUT → JSON** and expand `choices`. This is a list. Expand entry `0`, the first choice. Expand its `message` object.
2. Read `role` and `content` separately. Write each value beside its field name. Now open **Map reply → OUTPUT → JSON** and identify which one appears in `summary`. The starter shows `assistant`.
3. Open **Map reply → Parameters → Fields to Set → summary**. Use **Expression** mode. In the existing expression replace only `message.role` with `message.content`. The complete editor value is `{{ $json.choices[0].message.content.trim() }}`. Keep its type **String**.
4. Return to the canvas. Choose **Execute**. Open **Map reply** and compare its `ticket_id`, `model`, `summary`, `finish` and `tokens` with the input. The ticket ID comes from **Settings** because the model response has its own identifiers.
5. Open **Result → OUTPUT → JSON**. Read `status` and `finish` together. Compare the new summary with “Printer pauses midway”. Which words, if any, imply a cause?

**Check your result.** The sample says “The printer pauses partway through a job.” The ticket remains `T101`. Its metadata reports `stop`, `complete` and 71 total tokens. The total is a supplied count for practice. It includes more than the visible sentence.

**Figure 2. One mapped response**

![T101 has a printer summary, complete status and finish value stop. The fixture reports 71 tokens.](images/result.jpg)

## 3. Offline exercise · Change one input

1. Keep `live` off. Turn `fault` on and rerun. Inspect [the short response](data/fault.json) beside [the complete sample](data/normal.json). Record the last visible word and `finish_reason` in each.
2. Open **Check completion**. Its condition requires both `stop` and a nonempty summary. Why would checking the number of words alone be unreliable?
3. Open **Result**. Expect “The printer pauses”, 66 tokens, `length` and `hold`. The output keeps the fragment so a reviewer can inspect it. Turn `fault` off.

## 4. Explain the difference

The current input is `$json`. Brackets select the first list entry. The dot then moves into `message` and finally `content`. Calling `trim()` removes whitespace at the ends. The separate field `finish_reason` reports why generation ended. A stop signal alone cannot tell you whether the mapped text is accurate.

**Try a challenge.** In an offline copy, open **Map reply → Add Field**. Add a String called `speaker` in Expression mode with `{{ $json.choices[0].message.role }}`. Execute again. Compare `speaker` and `summary` in that node. Then explain why the new field disappears from **Result** when the next node maps only its own fields.

## 5. Live SIU model task

The **n8n process** needs campus or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/) access. A host browser opening the gateway does not prove a Linux guest can reach it. Without access, use the two offline cases above and mark the live task untested.

1. Restore the corrected settings. Keep `fault` and `live` off while checking the destination. Open **Ask Qwen4**. In the JSON expression, find the instruction to restate one fictional request and the reference to `$json.request`. Confirm the request in **Settings** reads “Printer pauses midway”. The HTTP node receives one input item.
2. In **Ask Qwen4**, confirm **Method → POST** and the exact URL `https://api.cs.siu.edu/v1/chat/completions`. Keep **Follow Redirects** off. Use **Authentication → Generic Credential Type → Generic Auth Type → Header Auth**.
3. Select **SIU_AI_KEY**. If you need a credential, choose **Create new credential**. Name the credential `SIU_AI_KEY`. In its **Name** field enter `Authorization`. In **Value**, type `Bearer`, one space and your private key. Save in your local n8n profile. Put the key only in the credential dialog. Close the dialog before recording evidence.
4. Double-click **Settings**, turn `live` on and return to the canvas. Run once with **Execute**. Check that **Ask Qwen4** received one input item. Keep the fictional sample. Avoid retry loops and real support data.
5. Open **Ask Qwen4 → OUTPUT → JSON**. Compare `choices[0].message.content` with `Result.summary` after trimming outer spaces. Match `usage.total_tokens` with `Result.tokens`. Check the ticket ID against Settings, then distinguish what the sender reported from anything the model inferred.
6. Turn `live` off immediately after the comparison. Label each recorded result **live**, **offline** or **untested**. Keep credentials, full transcripts and profile files out of every submission.

## 6. Troubleshoot one step at a time

| What you see | What to check |
| --- | --- |
| Result says complete but the summary still reads assistant | Check the summary field in Map reply. It must end in message.content.trim(). Run the whole workflow to replace the previous output. |
| The old output stays on screen. | Close the node panel and run the whole workflow. Check for pinned data in a practice copy. |
| The gateway is unreachable. | Verify campus or VPN access from the operating system running n8n. Return to offline mode while you investigate. |
| HTTP 401 or 403. | Confirm the SIU node uses your Header Auth credential and that your key has model access. Keep its value private. |
| HTTP 429. | Stop additional runs. Wait for the active request to finish and follow the gateway guidance before retrying. |

## 7. Verify, submit and clean up

From `API/labs/series-02-n8n` run `py -3 verify.py --lab 02` on Windows or `python3 verify.py --lab 02` on WSL, Linux or macOS. This checks the supplied answer in isolation. Compare your browser evidence against that reference.

- A map from each nested source to the result field.
- The normal and shortened replies with their finish values.
- One comparison between the summary and the original issue.

Answer **How could a complete message still mislead a technician?** Use the [100-point rubric](README.md#rubric). Save only sanitized evidence and compare your attempt with the [worked solution](solution.md).

Return `live` and `fault` to false. Leave the workflow unpublished. Close the editor and press Ctrl+C in the n8n terminal. See [cleanup](../SETUP.md) before leaving a shared computer.
