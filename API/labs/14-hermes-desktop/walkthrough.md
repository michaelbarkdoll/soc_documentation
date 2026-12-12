# Lab 14. No-code automation with Hermes Desktop

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**60–90 minutes**  A browser and the extracted practice files.

A technician has time for one visit. Which room needs attention first? Turn a week of fictional requests into a short maintenance report. You can complete the entire assignment in a browser without coding.

## Before you begin

[Download the illustrated labs ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-Labs-Illustrated.zip) and extract the entire folder. If you opened `START-HERE.html` from the extracted ZIP, you already have the files. Keep the `API` folder together. Start a notes file for your predictions, observations and changes.

**Pick one environment.** The screenshots show examples from different systems so you can compare what you see. Follow the offline steps on one computer. The first run uses no API key.

- **Windows.** In File Explorer, right-click the ZIP, choose **Extract All** and open the extracted folder.
- **macOS or Linux desktop.** Extract the ZIP in Finder or your file manager. Use the browser on the same computer.
- **WSL or a virtual machine.** Use the Windows browser for a folder shared with WSL. In a desktop VM, open the extracted files in the guest browser. If your VM has only a terminal, do the browser exercise on the host. The optional comparison below can run in the guest.

## Open the practice files

1. Extract the course ZIP. Open API/labs/14-hermes-desktop. Double-click practice.html to open it in your browser. Keep this tab open until you save your report.

### What opens on Windows

Open practice.html. Find Count tickets, expand Inspect the rows and locate the ID column. Two requests can have the same description. Which field tells them apart?

![Practice page with the ticket-counting instructions and a question about which room needs a technician.](images/windows.jpg)

## Predict the result

2. Open requests.csv in a text editor. Leave it unchanged. Count the rows below the header. Mark each ticket_id that appears twice.
3. Draw a tally with Cedar and Maple as rows. Add columns for Hardware, Network, Printing and Software. Count each ID once.

4. In Count tickets, open **Inspect the rows**. Choose **Repeated rows only** under Rows. Match those IDs with the repeats you marked.

**Figure 1. The starting screen**

![Repeated rows only shows three of 21 rows. The repeated IDs are R201, R207 and R215.](images/start.jpg)

## Which tickets count toward the total?

5. Choose **Unique IDs only**. Filter by room and category to verify the largest cell. Return both filters to All rooms and All categories.
6. Enter the full weekly total under Unique tickets. Pick Busiest room and Category in that room. Select **Check my counts**.
7. Record the ticket IDs in the winning cell and calculate daily totals separately.

**Figure 2. The first result**

![The count check confirms 18 unique tickets and six printing requests in Cedar.](images/result.jpg)

## Check your result

The 21 data rows include three extra copies. That leaves 18 tickets, six about printing in Cedar. Six requests alone cannot establish how many printers failed.

**In your notes**  Keep the first occurrence of each ticket ID. Compare the total by date with the total by room. If they disagree, find the first ticket you counted differently.

## Optional Hermes setup

On campus or SIU VPN, use the instructor’s practice agent. Set approval to Manual and turn all actions off. If you cannot, stay in the practice page.

In Settings, open **Providers & Keys → Advanced → Custom Endpoints → New endpoint**. Use Chat Completions with `https://api.cs.siu.edu/v1` and `Qwen4-35B-A3B-128K`. Enter your key only in the key field. Test, save and start a new chat. Choose low effort if offered.

## Write and inspect the weekly report

8. In **Review report**, type about 60 words in **Maintenance recommendation**. Cite two different IDs from the winning group and describe their symptoms.
9. Suggest one check the technician could make. State what you cannot determine from the tickets. Verify every claim against requests.csv.
10. Select **Preview report**. In Draft for review, compare the table, daily counts and recommendation with your notes. Try editing a sentence, then preview again.
11. Choose **Download weekly-report.md** once. Find it in your browser’s downloads. Open the file in a text editor before closing the page.

## Compare a Hermes draft if available

12. With tools off, paste the original CSV into Hermes. Ask “Count unique IDs by room, category and date. Draft a recommendation citing two tickets.” Verify the response.
13. For supervised file work, follow the guide’s isolated setup. Ask “Preview only. Do not write.” After checking the full preview, ask “Create only weekly-report.md if absent.” Use manual download if writes cannot be restricted.

## Optional browser click practice

14. In **Practice a click**, compare Proposed action with Current window for all three conditions. Approve once only for a unique, unchanged Save. Otherwise choose **Stop and recapture**.

**Figure 3. Reordered controls**

![Element 17 was Save in capture 1 and is Cancel in capture 2. Stop and recapture halted the action. No event was sent.](images/compare.jpg)

## Optional check of the weekly report

You can answer both questions from the browser practice page and the CSV. The screenshots below show the optional local Python comparison. You can skip the terminal commands.

### Read the evidence · Ubuntu on WSL

1. Without a terminal, use Review report in practice.html. Draft about 60 words for the technician. Cite two different tickets from the largest group and propose one check.
2. For an optional comparison from API/labs, run py -3 run.py 14 --web on Windows or python3 run.py 14 --web on macOS or Linux. Open the address it prints.
3. In Instructor comparison, enter `report` and select Run experiment. Find Question below the form. Compare its instructions with your draft. Which sentence distinguishes an observation from a possible cause?

![Question asks for a brief maintenance recommendation with two ticket IDs, observations, a hypothesis and one check.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. On the practice page, select Repeated rows only under Rows. Note which IDs recur. Return to All rows and compare R201 with R203.
2. To check the same claim in the optional comparison, return to Instructor comparison. Replace report with `audit` and select Run experiment.
3. Read Question, then scroll below Leading groups to Review. Compare the different IDs with the identical descriptions. Only extra copies of the same ID drop out.
4. Use Independent tally or your own notes to subtract three extra copies from 21 rows. Explain why the 18 remaining tickets cannot establish the number of distinct printer failures.

![Review distinguishes R201 from R203. Their IDs differ, so both tickets count despite matching descriptions.](images/vm.jpg)

**Explain the difference.** Imagine that someone merged records by description instead of ticket ID. Which two tickets would be combined, and how would that change Cedar’s printing total?

## Your independent work

15. Compare the report with the approved draft and verify that the input stayed unchanged. Record who saved the report and one claim you checked.
16. Find two different IDs with the same description. Recount the largest group as if those tickets were merged. Explain what the new count would hide.
17. Optional supervised alternative. In the instructor’s disposable guest, follow the guide to approve one current indexed Save in HermesLab. Verify Selected Save and one EVENT Save. Never repeat the click.

## Audit one sentence in the report

Choose a sentence about the busiest room. Find its two IDs in requests.csv. Check that both identify the claimed room and category. Mark each part of your sentence as a direct observation, a possible cause or a suggested next step.

**Example format**  A useful verification note records what you asked, what you allowed, what happened and how you checked. If you worked offline, say you downloaded the report yourself.

## What to submit

- Your weekly-report.md with a recommendation supported by two tickets.
- Your independent tally, repeated IDs and daily counts.
- A short verification log covering your route, allowed actions, one checked claim and the effect of merging descriptions.
- Label any optional trial. Omit credentials and screenshots.

## If you get stuck

If the preview stays hidden, verify the three weekly answers and cite two different printing tickets from Cedar. Download the report before reloading the page.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
