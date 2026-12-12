# Teaching Lab 14 · No-code automation with Hermes Desktop

[Student guide](README.md) · [Practice page](practice.html) · [Instructor slides](instructor.pptx) · [Lab 13 setup](../13-hermes/README.md)

## Plan a 75-minute class

Ask students which room should get one maintenance visit. Give the class the [requests](requests.csv) before showing the worked tally. In pairs, have one student operate the app and the other trace each claim to a row. Swap roles before saving.

| Minutes | Activity | Evidence to collect |
| --- | --- | --- |
| 0–10 | Choose an environment and inspect the five columns. | A rule for counting requests |
| 10–25 | Count by hand. Compare with the practice page or Qwen4. | Table, repeated IDs and daily counts |
| 25–40 | Draft a recommendation and challenge any diagnosis. | Two supporting tickets and an uncertain cause |
| 40–60 | Preview and save one report. Inspect the actual file. | Reviewed report and preserved input |
| 60–75 | Test the description-based rule and discuss authority. | Verification log and a corrected claim |

For a 60-minute class, prepare the app and save locations in advance and shorten discussion. For 90 minutes, trade reports and audit a partner's citations. Reserve another 15–20 minutes for the optional click exercise.

## Prepare the room

1. Distribute the extracted folder. Test `practice.html` locally, without a connection. Confirm the sample appears, incorrect answers prompt review and the browser can download a Markdown file. Reloading clears the exercise. No student needs to install Python or Hermes to earn full credit.
2. For live sections, provision an isolated standard account or disposable VM per learner. Confirm the installed build against [Hermes platform support](https://hermesagent.com/docs/getting-started/platform-support). Use a clean profile, no personal data, synced folders, external integrations or shared keys. Verify campus or VPN reachability from that environment.
3. Follow the [provider steps](README.md#connect-the-practice-agent-to-siu). Check the machine and agent selected under **Applies to**, the SIU endpoint, Chat Completions, Qwen4 and auxiliary routing. Confirm no tools are enabled in a new chat before pasting the CSV. Do not distribute a profile or snapshot containing a credential.
4. For automated file work, isolate the practice files from other user data. Restrict writes to the practice folder using the prepared environment's controls where available. The [file toolset](https://hermesagent.com/docs/reference/toolsets-reference) includes patch and search operations. [Manual command approvals](https://hermesagent.com/docs/user-guide/security) do not guarantee a confirmation before a file write. Use the browser alternative whenever safe isolation is unavailable.
5. Test a fresh folder and a new session for the file exercise. Ask students to stop on an early write or unexpected tool. At the end, collect only the report and redacted notes, end sessions and reset each environment to its clean state.

**Budget.** The suggested live route uses a connection test and four student messages. Tool calls and auxiliary tasks can increase gateway use. Start with low effort, stagger groups, skip live repetitions if requests are throttled and have students finish locally. The browser practice makes no requests.

## Facilitate the evidence review

Use the [worked tally](README.md#check-your-work) after students commit to an answer. The 21 data rows contain three extra copies, leaving 18 tickets. The six distinct Cedar printing tickets represent one third of all tickets. Treat them as reports. They do not establish six separate failures or even the number of printers involved.

Before students save a report, have partners swap drafts and ask each other four questions.

1. Which room and category did you choose? Can I reproduce your count using distinct ticket IDs?
2. Where are the two tickets you cited? Point to the words in each original row that support the symptom you described.
3. What could a technician check first without changing anyone’s work? What evidence would support or weaken your explanation?
4. Which statement is still uncertain? Rewrite it so the reader can tell what was reported and what you inferred.

Discuss what evidence would change the priority. A widespread outage with a single ticket might matter more than several individual print failures. Here the manager explicitly prioritizes request volume.

**A live review case.** In a gateway comparison, Qwen4 answered the tally and audit correctly. In the report trial it mentioned R202 before correcting itself and naming Cedar printing tickets. R202 concerns software in Maple. The automated citation check flagged the entire response because it includes every ticket ID it finds. Ask students whether checking only the final paragraph would be appropriate for the actual artifact. Even a passing ID check cannot establish that the prose describes those tickets accurately.

**Try a second audit.** In a separate Hermes chat, Qwen4 labeled a 55-word recommendation as 60 words. The draft met the request for *about* 60 words. Its claim about its own length was wrong. Ask students which part needs correcting. In file previews, one reply called November 5 a Friday and another placed a network ticket in the wrong room. Have students cross-check dates and individual cells even when the grand total matches.

**Review the proposed action.** A live Webapp draft correctly cited R201 and R210, then suggested clearing print jobs. Ask which part of the recommendation could discard someone else's work. Have students rewrite it as a read-only check of the queue and device status. The ticket count supports a visit. It grants no authority to change the printer or its queue.

## Optional instructor comparison

These commands use the shared [launcher](../run.py) with Python 3.10 or later. Run them from `API/labs`. The [comparison script](lab.py) calculates the tally independently. It does not operate Hermes, control a desktop or create a report. The [test suite](test_lab.py) runs offline.

| Purpose | Windows PowerShell | macOS or Linux terminal |
| --- | --- | --- |
| Offline tests | `py -3 run.py 14 --test` | `python3 run.py 14 --test` |
| Local comparison page | `py -3 run.py 14 --web` | `python3 run.py 14 --web` |
| Live tally | `py -3 run.py 14 --live` | `python3 run.py 14 --live` |
| Live recommendation | `py -3 run.py 14 --live --text report` | `python3 run.py 14 --live --text report` |
| Live claim review | `py -3 run.py 14 --live --text audit` | `python3 run.py 14 --live --text audit` |

For the local comparison page, open the printed loopback address and stop the server with **Ctrl+C**. This page is separate from the self-contained student activity. The default task is `tally`. Omitting `--live` returns the question and reference answer without calling SIU. Each direct live task makes one Qwen4 request with the fictional CSV. Use your own credential through the shared launcher's [hidden prompt](../README.md#compare-with-the-live-gateway). Recheck any changed model behavior before presenting it.

## Optional supervised computer use

The [browser rehearsal](README.md#supervise-a-single-save-action) teaches the approval decision without needing a VM. For a real click, prepare and supervise the guest yourself. Students use the pre-opened chat, with no shell commands.

1. Match a disposable Ubuntu graphical guest to the host. VirtualBox on x86-64 Windows, macOS or Linux takes an x86-64 guest for this exercise. Apple silicon requires an Arm64 guest. Oracle lists Windows 11 on Arm hosting as experimental. For unsupported combinations, use an instructor-hosted guest or the rehearsal. Consult [Oracle's platform table](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/Introduction.html) and [Arm restrictions](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/installation.html).
2. Follow [Lab 13's guest preparation](../13-hermes/README.md#3-prepare-a-disposable-desktop). Use a non-administrator account, disable host integration and take a clean snapshot before adding credentials. In the guest, prepare X11, AT-SPI, the [GTK dialog](../13-hermes/mock_dialog_gtk.py) and a visible event log. Verify the driver and one-time approval behavior in a separate rehearsal. Keep the host's desktop out of scope.
3. Apply [Lab 13's Hermes settings](../13-hermes/README.md#5-configure-hermes-inside-the-guest) for SIU Holo4, native vision, no recent image replay, manual approvals and an accessibility-only follow-up. Enable only Computer Use. Start a clean interactive session in the guest without saved grants. Show the `HermesLab` window and its initial `READY` log. Never include student work, other applications or credentials in a capture.
4. Require one current `som` capture, one human-reviewed click on a unique indexed Save and `ax` after the action. Decline further screenshots and additional input. The SIU trial allowed a single image per request. Confirm both `Selected Save` and exactly one new `EVENT Save` independently. Stop on uncertainty, including a missing approval or an error after input.
5. Close the session and restore the clean snapshot. Discuss why a failed final model request can follow a completed action. In the [Lab 14 trial](../TESTING.md), the guest logged a single Save before a further image request was blocked. The [Lab 13 record](../13-hermes/validation.json) documents the related two-image error. Grade the learner's decision and observations separately from client compatibility.

## Assessment

Use the [same 100-point rubric](README.md#rubric) for every route. A browser download, a supervised agent write and a simulated click establish different facts. Give full credit for a well-evidenced manual report when a student declined unsafe access. Never require a VM, a live account, code changes or screenshots to prove participation.
