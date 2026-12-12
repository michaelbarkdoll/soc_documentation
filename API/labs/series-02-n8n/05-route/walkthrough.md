# Series 2 · Lab 05. Route uncertain requests with D3-Nano

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide and node settings](README.md) · [Solution](solution.md) · [Starter](starter.json) · [Word](handout.docx) · [PDF](handout.pdf)

**60 minutes** · Lab 04 or equivalent experience with JSON fields, conditions and branches.

A request says “Need help with the lab.” A model can still guess network. Should the help desk act on that guess? You will compare the topic with a separate estimate of whether the request identifies a clear issue.

A **classifier** assigns a label from a list. A **predicate** is a yes or no question. D3-Nano returns a score between 0 and 1 for a yes answer. A **threshold** is the minimum score the policy accepts. A **Switch** chooses an output using rules. **Escalation** here means setting a local record aside for human review.

**Predict first.** A model suggests network with clarity 0.96. Will a threshold of 1 allow the route? Write down your prediction before you run anything. Keep one line of notes for each test with the input, the branch, the result and your explanation.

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

**Open the starter.** From **Overview**, choose **Create workflow**. Beside the workflow name, select **More actions (…) → Import → From file**. Choose `05-route/starter.json`. If prompted with **Importing this from an AI tool?**, choose **Skip**. If you already loaded the collection, open **S02 05 - Route a request - starter** in the workflows list instead. Keep the original file for a reset. Open [solved.json](solved.json) in a separate workflow only when you want a comparison.

Find **Settings**. Double-click the square above the name to open the node. Clicking the label selects the text instead. This is an **Edit Fields** node. Look under **Parameters → Fields to Set**. Keep `live` and `fault` as Booleans, both off. Return to the canvas. You can run this inactive workflow by hand. Leave **Publish** alone.

**Use the canvas controls.** Select **Execute** at the bottom of the canvas for a complete run. Some layouts read **Execute workflow**. The **Execute step** button inside a node runs only part of the workflow. A red warning triangle on a live HTTP node can mean its credential is missing. Keep `live` off and use the sample branch until you reach the live task.

Follow **Choose ticket** toward **Sample decision**. From **Read answers**, locate the three outgoing routes on **Route ticket**. Trace each to **Result**. The queue names are local labels. No ticket is sent, emailed or assigned to a person.

**Figure 1. Where the routing rules lead**

![The Switch node routes the sample to Network queue. The alternatives are Printing queue and Human review.](images/canvas.jpg)

## 2. Offline exercise · Run and repair the starter

1. Select **Execute**. Open **Choose ticket → OUTPUT → JSON**. Compare the T102 request with the printing and network labels. Predict a queue before reading the answer.
2. Open **Sample decision**. Expand `answers`, then inspect both entries. Locate the answer with `name` equal to `topic` and read `choice`. Locate `clear` and read `probability`. Compare those values with **Read answers**.
3. Open **Settings** and note the starter threshold of 1. Inspect **Route ticket**. Its extra output leads to **Human review**. Explain why the network guess and clarity 0.96 did not trigger a network route.
4. Open **Settings → Parameters → Fields to Set → threshold**. Keep **Number** selected. Replace `1` with `0.8`. Keep `live` and `fault` off. Return to the canvas and rerun.
5. Open **Route ticket → OUTPUT** and find the matching output. Then open **Result**. Check the ticket ID, topic, clarity, threshold and selected route together.

**Check your result.** T102 has topic `network` and clarity 0.96. The network rule passes because the topic matches and 0.96 is at least 0.8. One item reaches **Network queue**. The rule checks the score for clarity, a separate question from the topic.

**Figure 2. A score above the cutoff**

![T102 has topic network and clarity 0.96. The threshold is 0.8 and the selected route is network.](images/result.jpg)

## 3. Offline exercise · Change one input

1. Turn `fault` on while `live` remains off. Rerun and read T104 in **Choose ticket**. Before inspecting the decision, name a detail you would ask the sender to supply.
2. Open [the ambiguous sample](data/fault.json) beside [the clear sample](data/normal.json). The answers appear in reverse order. Verify that **Read answers** still finds the topic and clarity by name.
3. Inspect **Result**. T104 has the same topic guess as T102 and clarity 0.18. The Switch falls back to `review`. Explain why preserving that branch matters even if a label looks familiar. Turn `fault` off.

## 4. Explain the difference

A topic answer has a choice. A clarity answer has a probability. **Read answers** looks them up by name and type, then keeps the choice and score. Each Switch rule tests the label and an inclusive threshold with a valid score range. An unknown label, unsupported topic or a low score reaches the extra output. A missing probability becomes −1, outside the allowed range.

**Try a challenge.** With `fault` and `live` off, run the same T102 sample at `0.96` and `0.97`. Record where equality is accepted. Restore `0.8`. As a second test, change the normal sample topic to `printing` without changing its score. Predict which path will run and decide whether that label is supported by the VPN request.

## 5. Live SIU model task

The **n8n process** needs campus or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/) access. A host browser opening the gateway does not prove a Linux guest can reach it. Without access, use the two offline cases above and mark the live task untested.

1. Restore the corrected settings. Keep `fault` and `live` off while checking the destination. Open **Ask D3-Nano** and inspect its two questions. The topic choice offers `network`, `printing` and `other`. The predicate asks whether the ticket identifies one specific network, VPN or printer issue. Confirm T102 is selected for the live run in step 4.
2. In **Ask D3-Nano**, confirm **Method → POST** and the exact URL `https://api.cs.siu.edu/v1/decisions`. Keep **Follow Redirects** off. Use **Authentication → Generic Credential Type → Generic Auth Type → Header Auth**.
3. Select **SIU_AI_KEY**. If you need a credential, choose **Create new credential**. Name the credential `SIU_AI_KEY`. In its **Name** field enter `Authorization`. In **Value**, type `Bearer`, one space and your private key. Save in your local n8n profile. Put the key only in the credential dialog. Close the dialog before recording evidence.
4. Double-click **Settings**, turn `live` on and return to the canvas. Run once with **Execute**. Check that **Ask D3-Nano** received one input item. Keep the fictional sample. Avoid retry loops and real support data.
5. Find the two named answers. Compare `clear.probability` with 0.8 and the suggested topic with the two automatic routes. Predict the output before opening **Result**. If the model returns a different topic or score, record it and evaluate the routing rule separately from the quality of the prediction.
6. Turn `live` off immediately after the comparison. Label each recorded result **live**, **offline** or **untested**. Keep credentials, full transcripts and profile files out of every submission.

## 6. Troubleshoot one step at a time

| What you see | What to check |
| --- | --- |
| T104 is automatically routed or disappears | Use Number 0.8, inspect the clear answer and set Switch → Options → Fallback Output to Extra Output. Connect it to Human review. |
| The old output stays on screen. | Close the node panel and run the whole workflow. Check for pinned data in a practice copy. |
| The gateway is unreachable. | Verify campus or VPN access from the operating system running n8n. Return to offline mode while you investigate. |
| HTTP 401 or 403. | Confirm the SIU node uses your Header Auth credential and that your key has model access. Keep its value private. |
| HTTP 429. | Stop additional runs. Wait for the active request to finish and follow the gateway guidance before retrying. |

## 7. Verify, submit and clean up

From `API/labs/series-02-n8n` run `py -3 verify.py --lab 05` on Windows or `python3 verify.py --lab 05` on WSL, Linux or macOS. This checks the supplied answer in isolation. Compare your browser evidence against that reference.

- A comparison of the named answers for T102 and T104.
- Both routes with their observed clarity and threshold.
- Your two boundary tests and one risk of an automatic choice.

Answer **What evidence would you need before using 0.8 with a real support team?** Use the [100-point rubric](README.md#rubric). Save only sanitized evidence and compare your attempt with the [worked solution](solution.md).

Return `live` and `fault` to false. Leave the workflow unpublished. Close the editor and press Ctrl+C in the n8n terminal. See [cleanup](../SETUP.md) before leaving a shared computer.
