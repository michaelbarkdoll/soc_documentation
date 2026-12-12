# Series 2 · Lab 04. Validate JSON before accepting a draft

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide and node settings](README.md) · [Solution](solution.md) · [Starter](starter.json) · [Word](handout.docx) · [PDF](handout.pdf)

**55 minutes** · Lab 02 or equivalent experience opening a chat response and following an If branch.

One reply is readable but has no summary. Another ends after a colon. A reviewer needs different clues for each failure. You will use two gates to keep both replies away from the accepted record.

A **JSON object** groups named fields inside braces. **Parsing** converts a string of text into values a workflow can inspect. **Validation** tests those values against rules. An **If** node chooses between true and false outputs. Here an **accepted** record has the expected structure and still needs a human accuracy check.

**Predict first.** Would a valid object with a missing summary reach the same branch as a broken object? Write down your prediction before you run anything. Keep one line of notes for each test with the input, the branch, the result and your explanation.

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

**Open the starter.** From **Overview**, choose **Create workflow**. Beside the workflow name, select **More actions (…) → Import → From file**. Choose `04-validate/starter.json`. If prompted with **Importing this from an AI tool?**, choose **Skip**. If you already loaded the collection, open **S02 04 - Check the format - starter** in the workflows list instead. Keep the original file for a reset. Open [solved.json](solved.json) in a separate workflow only when you want a comparison.

Find **Settings**. Double-click the square above the name to open the node. Clicking the label selects the text instead. This is an **Edit Fields** node. Look under **Parameters → Fields to Set**. Keep `live` and `fault` as Booleans, both off. Return to the canvas. You can run this inactive workflow by hand. Leave **Publish** alone.

**Use the canvas controls.** Select **Execute** at the bottom of the canvas for a complete run. Some layouts read **Execute workflow**. The **Execute step** button inside a node runs only part of the workflow. A red warning triangle on a live HTTP node can mean its credential is missing. Keep `live` off and use the sample branch until you reach the live task.

Start at **Sample reply**. Follow the line through **Parse JSON** to **Object present?**. Trace its true output to **Required fields?**. Locate **Check syntax**, **Check fields** and **Accept**. Predict the result of a missing field before testing a broken string.

**Figure 1. Separate checks for structure and fields**

![The example passes through Parse JSON, Object present? and Required fields? to Accept. The two error paths end at Check syntax or Check fields.](images/canvas.jpg)

## 2. Offline exercise · Run and repair the starter

1. Select **Execute**. In **Sample reply → OUTPUT → JSON**, expand `choices`, item `0`, then `message`. The `content` value contains the text of a second JSON object. Escaped quotation marks are how the outer response holds that text.
2. Open **Parse JSON → OUTPUT → JSON** and expand `record`. Find `ticket_id`, `summary` and `priority`. Compare their names with condition 2 in **Required fields? → Parameters → Conditions**. The starter asks for `subject` twice.
3. Open **Result**. Expect `invalid_fields`. The record was readable but the test used a field that the record does not contain. Write the name you would test instead.
4. In **Required fields?**, edit the left expression of condition 2. Change both occurrences of `record.subject` to `record.summary`. Keep the Boolean comparison **is true**, leave all four conditions joined by **AND** and return to the canvas.
5. Run again. Inspect the true branch from **Required fields?** to **Accept**. Compare `ticket_id` with **Settings**, check the summary against the request, then verify that priority belongs to the allowed pair.

**Check your result.** The output has `status` equal to `accepted`, ticket `T102`, summary “VPN connection fails.” and priority `normal`. The sample reports a connection problem and gives no evidence of an emergency.

**Figure 2. A complete ticket record**

![T102 is accepted with normal priority and the summary VPN connection fails.](images/result.jpg)

## 3. Offline exercise · Change one input

1. With `live` off, set `fault` to true. Open [the broken response](data/fault.json) in a text editor. The outer file is valid JSON. Its message stops halfway through a second object. Predict which gate will reject it.
2. Run again. Inspect **Parse JSON**. The sample produces a null record in this version. **Object present?** sends that result to **Check syntax**. The parser’s error output also leads there if the node raises an error.
3. Compare `invalid_json` in **Result** with `invalid_fields` from the starter. Neither branch emits a usable summary. Restore `fault` to false.

## 4. Explain the difference

The parser applies `JSON.parse` to the content string. **Object present?** excludes a null value, an array or a non-object. **Required fields?** tests the precise ticket ID, a nonblank string, an allowed priority and a completed reply. The four checks must all succeed. The stamp `accepted` describes this limited contract only.

**Try a challenge.** In an offline copy, open **Sample reply**. Switch **JSON Output** to **Fixed** and paste the entire object from [data/normal.json](data/normal.json). Replace only the quoted `content` value with `"{\"ticket_id\":\"T102\",\"priority\":\"normal\"}"`. This is the object from [data/missing.json](data/missing.json) encoded as a string. Run and explain which gate fails. Discard the practice copy to restore the original fixture switch.

## 5. Live SIU model task

The **n8n process** needs campus or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/) access. A host browser opening the gateway does not prove a Linux guest can reach it. Without access, use the two offline cases above and mark the live task untested.

1. Restore the corrected settings. Keep `fault` and `live` off while checking the destination. Open **Ask Qwen4**. Inspect the instruction asking for one object with `ticket_id`, `summary` and `priority`. Verify that the only submitted request is T102, “VPN will not connect”. Keep the **Parse JSON** error route connected.
2. In **Ask Qwen4**, confirm **Method → POST** and the exact URL `https://api.cs.siu.edu/v1/chat/completions`. Keep **Follow Redirects** off. Use **Authentication → Generic Credential Type → Generic Auth Type → Header Auth**.
3. Select **SIU_AI_KEY**. If you need a credential, choose **Create new credential**. Name the credential `SIU_AI_KEY`. In its **Name** field enter `Authorization`. In **Value**, type `Bearer`, one space and your private key. Save in your local n8n profile. Put the key only in the credential dialog. Close the dialog before recording evidence.
4. Double-click **Settings**, turn `live` on and return to the canvas. Run once with **Execute**. Check that **Ask Qwen4** received one input item. Keep the fictional sample. Avoid retry loops and real support data.
5. Read the exact message before inspecting the parsed result. Did the model add prose, extra punctuation or a code fence? If it fails, keep the rejection as evidence and identify the first failed gate. If it passes, check the summary and priority against the original. A valid format gives no guarantee of factual accuracy.
6. Turn `live` off immediately after the comparison. Label each recorded result **live**, **offline** or **untested**. Keep credentials, full transcripts and profile files out of every submission.

## 6. Troubleshoot one step at a time

| What you see | What to check |
| --- | --- |
| The corrected normal case keeps going to Check fields | Check both occurrences of summary in condition 2 and compare the other three conditions with the parsed fields. Verify fault is off. |
| The old output stays on screen. | Close the node panel and run the whole workflow. Check for pinned data in a practice copy. |
| The gateway is unreachable. | Verify campus or VPN access from the operating system running n8n. Return to offline mode while you investigate. |
| HTTP 401 or 403. | Confirm the SIU node uses your Header Auth credential and that your key has model access. Keep its value private. |
| HTTP 429. | Stop additional runs. Wait for the active request to finish and follow the gateway guidance before retrying. |

## 7. Verify, submit and clean up

From `API/labs/series-02-n8n` run `py -3 verify.py --lab 04` on Windows or `python3 verify.py --lab 04` on WSL, Linux or macOS. This checks the supplied answer in isolation. Compare your browser evidence against that reference.

- The original condition and your corrected test.
- A trace of accepted, invalid_fields and invalid_json.
- A check of the final summary against the source request.

Answer **Can an accepted summary still be inaccurate? Give a concrete example.** Use the [100-point rubric](README.md#rubric). Save only sanitized evidence and compare your attempt with the [worked solution](solution.md).

Return `live` and `fault` to false. Leave the workflow unpublished. Close the editor and press Ctrl+C in the n8n terminal. See [cleanup](../SETUP.md) before leaving a shared computer.
