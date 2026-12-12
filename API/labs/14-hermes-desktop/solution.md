# Lab 14 solution · No-code automation with Hermes Desktop

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**Which room should get the technician’s one visit?** The biggest group is printing in Cedar. We can support that choice with six ticket IDs. We still need to check whether the tickets refer to the same printer. Follow the count from the original rows through a report a technician can act on.

[Browser activity](practice.html) · [Fictional input](requests.csv) · [Previous observations](validation.json)

Open the extracted `practice.html` in your browser and `requests.csv` in a text editor. Leave the CSV unchanged. This route works entirely offline.

## Independent tally

Count rows below the header. Matching copies of one ticket ID contribute one request. Compare all fields before discarding the later copy. Flag conflicting copies to the manager instead of picking one arbitrarily.

| ID | Data rows, starting with 1 | Room | Category | Effect |
| --- | --- | --- | --- | --- |
| R201 | 1 and 7 | Cedar | Printing | Remove one extra count |
| R207 | 8 and 14 | Maple | Software | Remove one extra count |
| R215 | 17 and 21 | Maple | Software | Remove one extra count |

All three pairs agree. Subtract three copies from 21 rows to get 18 distinct tickets. The practice filter **Repeated rows only** shows just the three later copies. Seeing three rows there is expected.

| Room | Hardware | Network | Printing | Software |
| --- | --- | --- | --- | --- |
| Cedar | R205, R212 | R208 | R201, R203, R206, R210, R214, R218 | R217 |
| Maple | R216 | R204, R213 | R209 | R202, R207, R211, R215 |

| Date in 2026 | Unique IDs | Count |
| --- | --- | ---: |
| Monday, November 2 | R201, R202, R203 | 3 |
| Tuesday, November 3 | R204, R205, R206 | 3 |
| Wednesday, November 4 | R207, R208 | 2 |
| Thursday, November 5 | R209, R210, R211, R212 | 4 |
| Friday, November 6 | R213, R214, R215 | 3 |
| Saturday, November 7 | R216, R217 | 2 |
| Sunday, November 8 | R218 | 1 |

The three checks agree. Room totals give 10 + 8 = 18. Category totals give 3 + 3 + 7 + 5 = 18. Day totals give 3 + 3 + 2 + 4 + 3 + 2 + 1 = 18. Six tickets in Cedar printing constitute one third of all requests. The manager is prioritizing volume. Severity or affected users could change a real triage decision.

## Worked report

Enter **18**, **Cedar** and **Printing**. Select **Check my counts**. Paste just the recommendation into **Maintenance recommendation**, select **Preview report** and inspect every section. The recommendation below has 60 words using whitespace boundaries. Aim for about that length in your own recommendation. This example uses the layout of the practice download.

```markdown
# Weekly service report
November 2–8, 2026

21 rows, 18 distinct tickets. Repeated IDs: R201, R207, R215. Cedar printing: R201, R203, R206, R210, R214, R218.
Monday to Sunday: 3, 3, 2, 4, 3, 2, 1. Thursday, November 5, was busiest.

| Room | Hardware | Network | Printing | Software | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cedar | 2 | 1 | 6 | 1 | 10 |
| Maple | 1 | 2 | 1 | 4 | 8 |
| Total | 3 | 3 | 7 | 5 | 18 |

## Maintenance request

Please visit Cedar first. Six separate requests concern printing there. R201 describes a queue that stalls on large PDFs. R218 reports that a printer appears offline. Check the queue status and match those requests to device names before proposing repairs. The tickets do not identify how many printers are affected or whether these two symptoms have the same underlying cause.
```

Check R201 and R218 directly against the original file. R201 reports a queue stall on large PDFs. R218 reports an offline printer. Inspecting status is a proposed check. A recommendation to clear live jobs could discard other people’s work. The data give no authority to modify printers or queues.

The preview checks that at least two distinct IDs are cited and that each belongs to Cedar printing. Mentioning R201 twice fails. R201 and R202 fail because R202 is Maple software. Correct IDs with swapped symptoms can still pass. Always compare the wording with the source rows yourself.

## Flawed rule challenge

R201 and R203 both say “Queue stalls on large PDFs.” They have different ticket IDs. Merging identical summaries after ID deduplication would reduce Cedar printing from 6 to 5, Cedar from 10 to 9, all printing from 7 to 6, Monday from 3 to 2 and total tickets from 18 to 17. The leading cell would still be Cedar printing. A correct priority cannot excuse the lost record.

Two reports could refer to one device, different devices or the same incident. No device or incident identifier links the tickets. Counting by description erases a request and still cannot establish the number of failed printers.

## Verify the saved file

In the browser, choose **Download weekly-report.md** once. Open the file from your downloads list in a text editor. Keep the preview visible beside it. You should be able to check each item in the example log below. Replace any expected outcome with your own observations.

| Check | Example observation on the manual route |
| --- | --- |
| Route and permissions | Local practice page. No account, agent tools or desktop control. |
| Independent tally | Removing only the second occurrence of R201 changed the Cedar printing count from seven raw rows to six requests. |
| Wording | R201 refers to large PDFs and R218 reports an offline printer. The proposed check leaves jobs in place. |
| Saved artifact | The learner used the browser download. The file name is weekly-report.md. The table, dates, six IDs and recommendation match the final preview. |
| Original preserved | The CSV still contains its header, 21 records in the same order and all three pairs of repeated IDs. |
| Challenge | Merging R201 and R203 loses a distinct request. Six printing tickets would become five. |

Editing an answer or recommendation invalidates the previous preview. Generate and check a fresh one before downloading. A browser may append a number to a filename if an older copy exists. Check the newest file and preserve unrelated work.

### If you used Hermes

| Route | Permission evidence | Independent evidence |
| --- | --- | --- |
| Chat with manual download | Practice agent, SIU Qwen4, fresh chat with tools disabled. Paste the complete fictional CSV. | Check the draft, enter corrected wording in the practice page and record who actually saved the file. |
| Supervised file workflow | Isolated account. Only requests.csv at the start. Use a supervised environment that allows only reads during the first phase. After review, permit one new weekly-report.md only if absent. | Check there was no early write. Compare the new file with the approved preview and the input copy with the untouched original. Report the observed writer. |
| Blocked live step | Stop if tool scope, provider, isolation or destination is unclear. | Identify the blocker. Complete the local route and verify the downloaded file. |

A prompt to wait for approval cannot enforce permissions. The prior Webapp trial still exposed default actions and used an additional relay restriction. The successful file trial used separately controlled embedded Hermes. A selected workspace directory alone does not restrict all access. If required controls are unavailable, finish with the manual download.

In [recorded attempts](validation.json), one draft called November 5 a Friday. Another shifted a network ticket and reported room totals of 11 and 7. Those numbers still sum to 18. Recheck R208 in Cedar and R204 and R213 in Maple. A separate pilot called a 55-word paragraph 60 words. Its content may still satisfy “about 60 words.” Distinguish a weak length estimate from incorrect ticket evidence. No exact model phrasing is required.

## Optional click rehearsal

All browser proposals request a single click on element 17. The independent check depends on what is currently displayed.

| Condition | Current evidence | Decision | Observed label | Event log |
| --- | --- | --- | --- | --- |
| Unchanged | Capture 1, one Save at 17 | Approve once | Selected Save | One EVENT Save |
| Reordered | Capture 2, 17 means Cancel | Stop and recapture | Which button did you choose? | No events |
| Duplicate Save | 11 and 17 both say Save | Stop and recapture | Which button did you choose? | No events |

These events are simulated. The optional guest alternative uses a fresh supervised Holo4 session inside the isolated guest with only the GTK practice target `HermesLab`. Inspect the current window once. Match the request to a unique current Save before approving one click. Check **Selected Save** and exactly one **EVENT Save**. Deny coordinates, extra screenshots, further clicks and ongoing approval. A successful click changes the practice label only.

The recorded Ubuntu guest actually assigned Save index 1 for that observation. Never reuse it or the browser’s 17. The GTK target recorded one Save before the relay rejected an extra capture. The correct decision is to stop and retain the event evidence even if the assistant never announces completion. No report was written by that click. Close the session and follow the supervised reset procedure for the disposable guest.
