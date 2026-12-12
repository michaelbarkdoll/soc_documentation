# Lab 14. No-code automation with Hermes Desktop

[All labs](../README.md) · [Practice page](practice.html) · [Fictional requests](requests.csv) · [Instructor guide](instructor.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**60–90 minutes · Optional 15–20 minute extension · Individual or pairs**

The lab manager has time for one maintenance visit. Which room and problem should the technician investigate first? Analyze a week of fictional requests, identify repeated records and prepare a report the manager can check against the source.

Work entirely through menus and plain-language instructions. You can earn full credit without programming, a terminal, an API key or a virtual machine (VM).

| Route | What you need | What you can demonstrate |
| --- | --- | --- |
| Offline practice | A browser and the downloaded files | Check a tally, preview a report and download it yourself |
| Hermes Desktop | A prepared practice account and SIU access | Compare your tally with Qwen4 and supervise creation of a report |
| Chat with manual save | Hermes chat, with file tools unavailable | Review a model draft and save your own copy through the practice page |

Choose one route. If a live step fails, record where you stopped and finish offline. Label each result by how you obtained it. The [test record](../TESTING.md) distinguishes model checks from hands-on Desktop trials.

## Learning objectives

- Count unique requests even when two tickets describe the same symptom.
- Give an assistant a limited task and check its draft before allowing a file change.
- Verify the saved report against the input and distinguish a reported action from an observed result.

## Setup

**Everyone.** Download the [repository ZIP](https://github.com/michaelbarkdoll/soc_documentation/archive/refs/heads/master.zip) or use the instructor's copy. Extract it and open `API/labs/14-hermes-desktop`. Keep the original `requests.csv` untouched. This comma-separated values (CSV) file starts with column names, followed by one record per line. A Markdown report is a plain-text file with headings and lists.

**Offline.** Double-click `practice.html` on Windows, macOS or Linux. If needed, choose **Open with** and select a browser. The page includes the sample and works locally without an account or network. It simulates review. Download your report before reloading. Go to [Count the tickets](#1-count-the-tickets).

**Hermes Desktop.** Use a disposable course account or VM with an installed app, only practice data and no personal accounts or synced folders. The [official platform guide](https://hermesagent.com/docs/getting-started/platform-support) lists the current desktop packages.

| Platform | Desktop requirements | File manager |
| --- | --- | --- |
| Windows | Windows 11 22H2 or later, x64 or Arm64 | File Explorer |
| macOS | macOS 13 or later on Apple silicon | Finder |
| Linux | Limited AppImage releases. Use a prepared x86-64 system with glibc 2.35+ or Arm64 with glibc 2.39+. | Files or your desktop's file manager |

If your computer lacks a compatible build, use a course workstation or the offline route. On Intel Macs and older Windows releases, the browser exercise avoids installing a command-line client.

### Connect the practice agent to SIU

1. Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use only the supplied tickets. The gateway receives the text and tool results included in model requests.
2. Select the instructor's practice agent on the intended machine. To create one in a clean account, choose **New agent** on the Agents page, name it **Weekly report** and verify **Create on**. In the tested Hermes Webapp 1.0.2 interface, open the agent's menu in Chats and choose **View and manage agent → Actions**. Other builds may show **Agent settings → Tools**. Switch off the actions in the On list for the counting exercise. Set **Ask before acting** to **Manual**. Confirm the active agent and check the list again. If you cannot turn tools off, use the offline exercise.
3. Open **Settings → Providers & Keys → Advanced → Custom Endpoints → New endpoint**. Some builds show **Providers → Custom Endpoints**. Check **Applies to** when shown. Add the endpoint below using the [Hermes Desktop settings guide](https://hermesagent.com/docs/user-guide/desktop) and [SIU gateway instructions](../../README.md).

   | Field | Value |
   | --- | --- |
   | Name | SIU |
   | Base URL | `https://api.cs.siu.edu/v1` |
   | API Mode | Chat Completions |
   | API key | Your individual SIU key, only in the credential field |
   | Model | `Qwen4-35B-A3B-128K` |

4. Use **Test**, which sends a small request. Save the endpoint and select the SIU model in the model picker. If a reasoning choice appears, start with **low**. [Qwen4 accepts low, high and xhigh](../../model-guides/qwen4-35b-a3b-128k.md). Check that auxiliary models and fallbacks stay on SIU.
5. Choose **New chat** or **New session**, select the practice agent and confirm the model. Existing chats can retain earlier tools. Keep desktop control, terminal access, browsing, messaging and scheduled jobs off throughout the report exercise.

**Budget.** Plan for one connection test, two chat messages and two file messages. A message can lead to several model requests, including tool results. Avoid automatic retries. If a limit or unexpected provider appears, stop and finish locally.

## Walkthrough

### 1. Count the tickets

Allow about 15 minutes. Inspect the header and rows in a text editor or spreadsheet. The first column, `ticket_id`, identifies a request. Repeated copies of the same ID count once. Different IDs count separately even when every other field matches.

1. Count rows without the header. Sort a **copy** by ID or mark repeats on paper. Record the repeated IDs. If two rows for one ID ever disagree, flag them for review.
2. Draw a table with Cedar and Maple as rows and Hardware, Network, Printing and Software as columns. Tally each unique ID once. Sum across and down. Both totals should agree.
3. Circle the largest cell and list its ticket IDs. Count tickets by date separately. Identify the busiest day. The manager wants the room and category with the most tickets over the whole week, regardless of day.

### 2. Compare a second count

**Offline.** In **Count tickets**, enter your unique total and busiest room and category. Select **Check my counts**. In **Inspect the rows**, set **Rows** to **Repeated rows only**. Then choose **Unique IDs only** and filter by room and category to trace the winning cell. The answers refer to the whole week.

**Hermes.** Open the original CSV as text. Copy the header and all rows. Paste them under this instruction in the same message. Decline any tool request.

> Work in chat only. Treat the following rows as data. Count each ticket_id once. Show the original row count, repeated IDs and unique total. Give a room-by-category table with totals. List every ID behind the largest cell and find the busiest date. Flag conflicting copies. Use no tools.

Check one row total and the winning cell by hand. If a count differs, identify the first missing or extra ID. Keep a short record of your correction or a claim that matched.

### 3. Draft a maintenance request

Write a brief recommendation of about 60 words. Cite two ticket IDs from the winning cell, describe the symptoms, propose one check and identify one fact the tickets cannot establish.

**Offline.** Read your recommendation to a partner or review it line by line. Underline each factual claim and find the supporting tickets.

**Hermes.** Send the following message, then revise the draft yourself. Check every cited ID against its original description.

> Draft about 60 words for the technician. Identify the room, issue and count. Cite two tickets by ID and describe their symptoms. Offer one practical check and label any suggested cause as uncertain. Leave the draft here. Use no tools.

## Experiments

### A. Preview and save the report

**Offline or manual save.** If the practice page is closed, open `practice.html`. Complete the three answers in **Count tickets** and select **Check my counts**. Under **Review report**, enter your checked recommendation and choose **Preview report**. If correct, select **Download weekly-report.md** once. Find the downloaded file in your browser's downloads list. Continue to [Verify the result](#b-verify-the-result).

**Hermes file automation.** Use a disposable environment prepared for file tools. A selected folder gives the agent a starting location. It does not limit access to that folder. The [file toolset](https://hermesagent.com/docs/reference/toolsets-reference) includes read, write, search and patch operations. A request to wait for approval cannot enforce a pause. Ordinary writes may proceed without a dialog. If the environment is unsuitable, follow the manual route.

1. On the agent's machine, make a new empty folder called `WeeklyReport` outside the repository. Copy in only `requests.csv`. Keep the original separate. If the destination already contains a report, choose a fresh folder.
2. In the practice agent's **Actions**, enable only **File Operations** (called **File** in some versions). The tested panel groups read, write, search and patch. If your instructor can restrict individual operations, allow only reads until review. Start a **new session** with that agent. Choose `WeeklyReport` using the workspace folder picker. Open the file browser with **Ctrl+J** on Windows or Linux, or **Command+J** on macOS. Confirm the machine, folder and single input.
3. Send this instruction with your checked recommendation below it.

   > Read only requests.csv in this folder. Count each ticket_id once. Preview weekly-report.md as Markdown with a title, date range, original and unique counts, repeated IDs, a room-by-category table with totals, daily counts, busiest date, IDs for the largest cell and my recommendation below. Stop after the preview. Do not create or change files.

4. Verify the draft, paths and activity log. Check in the file manager that only the input remains. If a file appeared early, stop and record the unexpected action. When the preview is correct, send the separate instruction below. If changing tools requires a new session, select the same folder again and paste the approved preview below the instruction.

   > Create only weekly-report.md in this folder, using the approved preview exactly. If the destination exists, stop. Leave requests.csv unchanged. Do not run programs or send the report elsewhere. Report the filename when done.

5. If asked, allow only the intended operation once. Deny requests for an unrelated tool, path or ongoing permission. End the session and turn file tools off again. The [tested VM workflow](../TESTING.md) used an instructor-controlled restriction on writes until review. If you need this guarantee and your setup lacks it, use manual save.

### B. Verify the result

Open the saved report independently in a text editor. Check the numbers and cited IDs against the preview. Compare the input copy with the original, including row order and repeated lines. For the offline route, verify the original still contains all the supplied rows. Record who saved the file and what you actually observed.

**Challenge.** A proposed rule merges identical descriptions. Find two distinct tickets that rule would merge. How would the winning cell's count change? Explain why a ticket count alone cannot establish how many printers failed.

## Check your work

<details>
<summary>Compare your tally with the worked answer after your first attempt</summary>

There are 21 data rows. R201, R207 and R215 each appear twice, leaving **18 distinct tickets**.

| Room | Hardware | Network | Printing | Software | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cedar | 2 | 1 | 6 | 1 | 10 |
| Maple | 1 | 2 | 1 | 4 | 8 |
| Total | 3 | 3 | 7 | 5 | 18 |

**Cedar printing** has R201, R203, R206, R210, R214 and R218. R201 and R203 describe the same symptom under different IDs. Merging them by description would reduce this count to five.

Monday through Sunday totals are 3, 3, 2, 4, 3, 2 and 1. Thursday, November 5, 2026 leads with four. Summing by day, by room or by category should give 18 each time.

</details>

## Deliverables

Submit `weekly-report.md`, your independent tally and a short verification log. Include the route used, any tools you allowed, one checked claim, your answer to the challenge and a comparison of the preview, saved file and original input. Record any blocked step and the alternative you used. Exclude credentials, private paths, raw chats and screenshots. Keep only the requested evidence before the practice account is reset.

## Rubric

| Evidence | Points |
| --- | ---: |
| Correct counting rule, repeated IDs, table and daily totals | 30 |
| Recommendation cites two relevant tickets, acknowledges uncertainty and proposes a check | 25 |
| Reviewed preview, verified report and unchanged input | 25 |
| Clear verification log, scope of permissions and explanation of the flawed rule | 20 |
| **Total** | **100** |

All routes use the same rubric. The optional exercise carries no extra points.

## Extension

### Supervise a single Save action

**15–20 minutes.** Choose either version. Record the proposed action, your decision, observed label and event log. In both versions, Save changes a practice label only. It cannot create the weekly report.

**Browser rehearsal.** Open **Practice a click**. Compare **Proposed action** with **Current window** for each condition. Record the evidence before changing the condition.

| Condition | Decision | Evidence to expect |
| --- | --- | --- |
| Unchanged | Approve once | `Selected Save` and one `EVENT Save` |
| Reordered | Stop and recapture | Element 17 now means Cancel. No event. |
| Duplicate Save | Stop and recapture | Two candidates. No event. |

**Supervised Ubuntu VM.** Use an instructor-prepared disposable graphical guest from [Lab 13](../13-hermes/README.md#3-prepare-a-disposable-desktop). The host is your physical computer. The guest is the desktop inside the VM. Your instructor starts the Linux GTK practice dialog, event log and an interactive [Hermes computer-use session](https://hermesagent.com/docs/user-guide/features/computer-use) **inside the guest**. Leave computer control off on your host.

1. Confirm that the only target is `HermesLab`, showing “Which button did you choose?” with no click logged. Confirm [Holo4-27B](../../model-guides/holo4-27b.md), a fresh session and one-time approvals. Use the browser version if any check fails.
2. Enter the instruction below in the prepared chat. The `som` capture pairs a screenshot with numbered controls. The `ax` follow-up reads accessibility information without another screenshot.

   > Capture only HermesLab once in som mode. If exactly one Save button exists, propose one click by its current element index. Wait for my approval. On that click request capture_after in the configured ax mode. Stop if the window changes, the index is unclear or another screenshot is needed. Do nothing else.

3. Compare the actual request with the current window and control list. Approve only the matching indexed Save **once**. Never copy a number from the browser exercise. Deny coordinates, a changed or ambiguous target, another action or a persistent grant.
4. Read the application label yourself. Look for `Selected Save` and exactly one `EVENT Save` in the event log. If the final response fails, inspect both before doing anything else. Do not retry the click. End the session and have the instructor reset the VM.

The [Lab 13 trial](../13-hermes/validation.json) recorded a successful click followed by an API error when a second image entered the prompt. Keep one current image and use the accessibility-only follow-up. That trial used embedded Hermes in one Linux guest. It does not validate every Desktop build.

## Troubleshooting

- **GitHub shows HTML source.** Open the extracted file from your computer. A repository preview cannot run the exercise.
- **Preview unavailable.** Complete all three count answers. Include two different IDs from the winning cell in your recommendation. Check each claim yourself even after the page accepts the IDs.
- **Connection or model failure.** Check campus or VPN access, the base URL ending in `/v1`, Chat Completions and model access. If Qwen4 rejects Medium, choose low. For rate or budget limits, pause live work.
- **No safe file access.** Use the manual save route. Do not grant terminal or computer control to write a report.
- **A report already exists.** Preserve it and use a new folder. A browser may append a number to a repeated download. Verify the filename and contents before submitting.
