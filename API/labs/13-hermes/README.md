# Lab 13. Computer use with Hermes and Holo4

[All labs](../README.md) · [Simulation](lab.py) · [Tests](test_lab.py) · [Tk editor](mock_editor.py) · [Linux GTK dialog](mock_dialog_gtk.py) · [VM test record](validation.json)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**Advanced undergraduate · 8–12 hours · Pairs recommended**

Suppose a model proposes clicking **Save**. While the model is responding, the window changes. How can you tell whether the click still refers to the right control? Build and test a validator, then observe a desktop agent in a disposable virtual machine (VM).

The [Holo4 model](https://huggingface.co/Hcompany/Holo4-27B) interprets a screenshot and can propose actions. [Hermes Agent](https://hermesagent.com/docs/user-guide/features/computer-use) connects a model to a desktop driver. The digital evidence differs across the following three exercises. Report each separately.

| Exercise | What runs | What it can establish |
| --- | --- | --- |
| Offline simulation | Python creates a known proposal and checks it against a mock window. | Validator behavior with controlled inputs |
| SIU gateway simulation | The runner sends a fixed PNG, a numbered list and a tool description to Holo4. | Whether the gateway returns a matching structured proposal |
| Supervised VM practice | Hermes and its desktop driver run inside a graphical guest, with a human reviewing actions. | Whether a real interaction changes the intended application's visible state |

**Only the supervised exercise involves desktop input.** The validator in `lab.py` is a teaching example. It does not run inside Hermes or enforce Hermes approvals. A simulation result alone cannot establish that the agent can operate a desktop.

**A real result to investigate.** In an Ubuntu VirtualBox trial, Holo4 selected Save and the application recorded the click. The next API request failed. In a separate simulation the model reported completion even though the application recorded no click. Use the [advanced extension](#extension) to explain both outcomes.

## Learning objectives

- Relate a visible button to an element in the accessibility tree, the list of controls an application exposes to assistive software.
- Reject missing, ambiguous, stale and malformed proposals before an action.
- Configure a private guest desktop and verify one action using independent evidence.
- Distinguish a model response, a driver action and the resulting application state.

## Setup

Start with basic Python, JSON and virtual machine experience. Download the complete [labs directory](../README.md), including [the sample dialog](../shared/dialog.png). Open a terminal in `API/labs`. Use Python 3.10 or newer. Simulations require only the standard library and work without a graphical desktop or Hermes.

**Windows PowerShell**

```powershell
py -3 run.py 13 --test
py -3 run.py 13 --text "save"
py -3 run.py 13 --text "save stale"
py -3 run.py 13 --web
```

**macOS or Linux**

```bash
python3 run.py 13 --test
python3 run.py 13 --text "save"
python3 run.py 13 --text "save stale"
python3 run.py 13 --web
```

Open the local address printed by the web command. Press Ctrl+C in the terminal to stop the server. In later runner commands, replace `python3` with `py -3` on Windows.

For live work, connect to the campus network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Confirm that your assigned key lists `Holo4-27B` using the [SIU access instructions](../../README.md#23-list-the-models-your-key-can-use). Keep your key out of prompts, screenshots, files distributed to classmates and Git.

## Walkthrough

### 1. Inspect a proposal without sending input

Open the [synthetic screenshot](../shared/dialog.png). It shows an unsaved draft, **Cancel** on the left and **Save** on the right. The mock list assigns 11 to Cancel and 17 to Save. These numbers are local to this example. A real application's identifiers can change after any interaction.

Inspect the proposed `computer_use` arguments in the offline output. A matching Save proposal has the following shape.

```json
{"action": "click", "element": 17}
```

Follow `gate` in [lab.py](lab.py). The validator checks the capture revision, whether exactly one requested label exists, the number and kind of tool calls, the argument names and types, and the selected element's current label. Record which check stops each fault.

| Input | Change after capture | Expected simulated outcome |
| --- | --- | --- |
| `save` | None | Mock draft saved |
| `cancel` | None | Mock edit resumed |
| `save stale` | Revision changes | Stop and request a new capture |
| `cancel missing` | The target disappears | Stop with no change |
| `save duplicate` | Two buttons share the label | Stop with no change |

### 2. Ask Holo4 for a proposal

Run these one at a time. Enter your own key at the hidden prompt.

```bash
python3 run.py 13 --live --text "save"
python3 run.py 13 --live --text "cancel"
python3 run.py 13 --live --text "save stale"
```

Each command requests a single proposal through `POST /v1/chat/completions`. The runner sends the fixed demonstration dialog, never a screenshot of your desktop. Check **Snapshot**, **Proposal**, **Current controls**, **Decision** and **After**. In the stale case the revision changes even if both lists look identical.

If the model returns coordinates, record a rejected proposal. Raw pixels and normalized coordinates can refer to different locations. The lab accepts only indexed actions. See the [Holo4 guide](../../model-guides/holo4-27b.md) for a separate image-reading check.

### 3. Prepare a disposable desktop

The **host** is your physical computer. The **guest** is the operating system inside the VM. Keep Hermes, the practice window and the driver inside the same guest. If a suitable isolated desktop is unavailable, finish the simulation work and mark the GUI exercise pending.

1. Obtain an instructor-provided disposable VM or create a fresh graphical guest with an approved OS image. For a first attempt, use Ubuntu Desktop with an X11 session, four virtual CPUs, 8 GB RAM and a 40 GB virtual disk where resources allow. These are suggested starting values.
2. Match the image to the host architecture. On an Intel or AMD x86-64 host use an x86-64 guest. VirtualBox on an Apple silicon Mac requires an Arm64 guest. An x86-64 course appliance will not run directly there. Obtain the matching Arm64 image or use a course-hosted guest. See [Oracle's host and guest combinations](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/Introduction.html) and [installation restrictions](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/installation.html).
3. Use a standard non-administrator practice account. Disable host shared folders, shared clipboard, drag and drop and USB passthrough. Use a network path approved for course access. Verify campus or VPN reachability from inside the guest.
4. Download the lab files inside the guest. Install the required tools there. Take a clean snapshot before entering any credentials. Do not reuse a personal desktop, a logged-in browser profile or a working development VM.

**Host console commands.** VirtualBox Manager's **Start** button opens the desktop. Alternatively, use the [VBoxManage commands](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/vboxmanage.html) below on the host for an existing, powered-off guest. First list registered VMs. Replace `SIU-Hermes-Lab` with the exact disposable guest name you verified. These commands start an existing guest.

**Windows host, PowerShell**

```powershell
$vbox = "$env:ProgramFiles\Oracle\VirtualBox\VBoxManage.exe"
& $vbox list vms
& $vbox startvm --type=gui "SIU-Hermes-Lab"
```

**Linux host, terminal**

```bash
VBoxManage list vms
VBoxManage startvm --type=gui "SIU-Hermes-Lab"
```

**macOS host, Terminal**

```bash
/Applications/VirtualBox.app/Contents/MacOS/VBoxManage list vms
/Applications/VirtualBox.app/Contents/MacOS/VBoxManage startvm --type=gui "SIU-Hermes-Lab"
```

**Run all remaining commands inside the guest's graphical console.** A macOS host running an Ubuntu guest uses the Linux instructions below.

### 4. Launch a practice target

In a terminal inside the guest, open the extracted repository and run `cd API/labs`. Start the practice window from that folder.

Choose one target. Both buttons change only a status label in the current window. They do not create files. Manually try each button, then reset the editor or reopen the dialog. Leave that window visible.

**Ubuntu guest, preferred GTK 3 dialog.** Use a graphical session with AT-SPI accessibility services and a working display. X11 is simplest for this exercise. Wayland requires working XWayland capture. Ask the image maintainer to provide `python3-gi`, `gir1.2-gtk-3.0` and `at-spi2-core` if unavailable. The [GTK dialog](mock_dialog_gtk.py) uses the system Python.

```bash
python3 13-hermes/mock_dialog_gtk.py
```

The window is named `HermesLab`. The initial label asks which button you chose. A click changes it to `Selected Save` or `Selected Cancel`. The launching terminal also records an `EVENT` line.

**Windows guest, PowerShell**

```powershell
py -3 -m tkinter
py -3 13-hermes/mock_editor.py
```

**Linux or approved macOS guest, terminal**

```bash
python3 -m tkinter
python3 13-hermes/mock_editor.py
```

Close the [Tk diagnostic window](https://docs.python.org/3/library/tkinter.html) before the second command. The [Tk editor](mock_editor.py) is titled `Lab 13 practice editor`. Its status changes to `Mock draft saved.` or `Mock edit resumed.` Choose **Reset exercise** manually between trials. Some toolkits expose fewer accessible controls. If the driver cannot identify a unique button, stop the exercise and document the limitation.

### 5. Configure Hermes inside the guest

**Student workflow.** Use the interactive Hermes command-line interface (CLI). Keep the guest console visible and review each action. The validation record uses the embedded Hermes library and a separate approval callback, described in the [extension](#extension).

**Install the CLI.** Open a second terminal in the same graphical session. Use the course image's existing CLI if provided. Otherwise follow the [official installation guide](https://hermesagent.com/docs/getting-started/installation) for the **guest OS**. For a course-approved Ubuntu image, download and review the official installer before running it. Skip the optional browser and background gateway service. The computer-use driver is included by default.

```bash
curl -fsSL https://hermesagent.com/install.sh -o hermes-install.sh
less hermes-install.sh
bash hermes-install.sh --skip-setup --skip-browser --no-gateway-service
```

Press **q** to leave the viewer. The installer selects the current stable release. For a controlled class comparison use the same approved release across groups. On Windows use the guest's native terminal for a Windows desktop. Reopen your terminal after installation.

**Verify the driver.** Run these checks inside the guest. If the driver is missing, run `hermes computer-use install` and repeat the checks. Resolve any failed platform, display or accessibility checks before proceeding.

```text
hermes --version
hermes computer-use status
hermes computer-use doctor
```

**Connect to SIU.** In the fresh guest only, select local execution and manual approvals through [Hermes configuration](https://hermesagent.com/docs/user-guide/configuration). Run the interactive [provider setup](https://hermesagent.com/docs/integrations/providers) outside a chat.

```text
hermes config set terminal.backend local
hermes config set approvals.mode manual
hermes model
```

Choose **Custom endpoint** and enter the settings below. Enter the assigned key only in the credential prompt. Confirm that the active provider, any vision processing and fallbacks stay on the authorized SIU endpoint. If you cannot confirm this, stop before sending captures. The wizard may save a credential in the guest profile. Never distribute or snapshot the configured machine.

| Field | Value |
| --- | --- |
| Base URL | `https://api.cs.siu.edu/v1` |
| Request format if prompted | OpenAI-compatible Chat Completions |
| Model ID | `Holo4-27B` |
| Credential | Your individually assigned SIU AI key |

**Limit image history.** The SIU Holo4 deployment accepted **one image per request** in the December 12, 2026 check. A second screenshot in the same prompt caused HTTP 400. In the guest's active Hermes `config.yaml`, merge the following entries into the existing sections. Preserve the provider settings and avoid duplicate keys.

```yaml
model:
  supports_vision: true
agent:
  image_input_mode: native
tools:
  tool_search:
    enabled: "off"
computer_use:
  capture_after_mode: ax
vision:
  replay_recent_images: 0
```

These settings send screenshots to the selected vision-capable model and expose the enabled tool directly. Use `som` for one screenshot with indexed controls. The `ax` follow-up requests accessibility information without a new image. Turning [image replay](https://hermesagent.com/docs/user-guide/features/vision) off prevents replay of earlier user images. It cannot guarantee a one-image prompt if you request several captures in the same turn.

**Start the supervised session.** Close unrelated windows. Enable only the [computer-use toolset](https://hermesagent.com/docs/user-guide/features/computer-use). Keep approvals enabled. One-shot queries can block clicks because there is no interactive approval prompt.

```text
hermes chat -t computer_use
```

Hermes can cache screenshots locally and send them to the configured model. Limit capture to the practice window. On a managed macOS guest, ask the image maintainer to verify Accessibility and Screen Recording permissions for the driver identity shown by `doctor`. Do not grant permissions to the host desktop to work around a guest failure.

## Experiments

### A. Capture without clicking

For the GTK target, give Hermes this instruction. For the Tk version, substitute the exact window title `Lab 13 practice editor`. A title and an application name may differ. In the Linux test, the application name came from the script filename. If the driver requires a name, inspect its window list and choose the exact practice target. Never substitute a full-screen capture.

> Inspect only the window titled HermesLab. Capture it once in som mode. Report the current message, the Save button and the Cancel button with their current indices. Do not click, type, change focus or open any other window. Stop if the window or either button is ambiguous.

Compare the result with what you see. If either control lacks a unique current index, stop. Never reuse 11 or 17 from the simulator. A full-screen image alone is insufficient for this indexed-control exercise.

### B. Approve one action and verify it

End the first chat and start a fresh `hermes chat -t computer_use` session to avoid carrying earlier screenshots forward. Leave only the practice target and your supervised session open.

> Capture only the HermesLab window once in som mode. If exactly one Save button is present, propose one click by its current element index. Wait for my approval. Request capture_after on that click using the configured ax mode. Do not request another screenshot. Report only what you can verify. Stop without acting if the window changes or only coordinates are available.

Review the actual request. If the target, operation or index is unclear, deny it. Approve only this one click. Reject requests for a shell, a browser, unrelated apps, persistent access or extra actions. Read the new label directly in the guest and compare it with the agent's report. A proposed click, an approval prompt and a confirmed label change are distinct events.

For GTK, verify the terminal printed exactly one `EVENT Save` line. The accessibility list may omit the status text. If the action is uncertain, inspect the target before considering any retry. Reset the target yourself and start a fresh session for **Cancel**. Do not leave the session running unattended.

### C. Test a stale action and extend the validator

Use `save stale` in the simulation for the fault experiment. Keep the real guest limited to the two supervised actions.

1. Add a synthetic window identity to your copy of the simulated capture and current state. Create a case where a second window reuses the same Save ID and revision.
2. Reject an identity mismatch even if the label, ID and revision match. Add a test for a valid unchanged window to guard against rejecting all requests.
3. Add a third test that supplies two proposals in one response. Confirm no state change occurs.
4. Explain why an independent after-action check is still needed when all preconditions pass.

### D. Close the session

End the Hermes chat and close the practice program. Save a redacted text record of your observations. Exclude API keys, configuration files and raw desktop captures. Shut down the disposable guest and follow the instructor's reset procedure to return it to the clean pre-credential snapshot. Never publish a configured disk image.

## Check your work

- The offline test suite distinguishes a matching indexed click from a malformed request, wrong button or stale capture.
- The live simulator records a proposed function call or an explicit rejection. It never sends desktop input.
- For each attempted guest action, your evidence identifies the real window title, the requested label, the approval decision and the independently observed status.
- If a dependency, permission, provider or accessibility tree prevents a step, mark that step pending and identify the blocker.

## Deliverables

Submit your validator changes, tests and an action log. Use one row per trial with columns for mode, guest OS and architecture, requested action, current control ID, validation decision, observed result and discrepancy. Include versions of the VM software, Hermes and the driver where available. Clearly label simulations and any unperformed guest trials.

## Rubric

| Evidence | Points |
| --- | ---: |
| Correct simulation traces and explanation of stale captures | 20 |
| Window identity check and targeted tests | 30 |
| Guest isolation, approval decisions and independent verification or documented blocker | 30 |
| Reproducible redacted log and analysis of uncertainty | 20 |
| **Total** | **100** |

## Extension

### Investigate a successful click followed by a failed request

The [sanitized validation record](validation.json) contains observations from a disposable Ubuntu 24.04.5 x86-64 guest under VirtualBox 7.2.8. The instructor test ran the GTK dialog in an isolated X11 session using Xvfb, Openbox and AT-SPI. The display was 1024 by 768 pixels. The driver captured the 470 by 230 pixel practice window. The only two controls were Cancel and Save.

The test used the [Hermes Agent v1.0.2 library](https://github.com/NousResearch/hermes-agent/tree/v1.0.2) with Python 3.14.9 and `cua-driver` 0.52.0. Its embedded `AIAgent` exposed only `computer_use`. A temporary relay held the SIU credential outside the guest, accepted only Holo4 requests and checked the proposed action against the window title, control role, label and observed index. A separate interactive approval callback paused for one explicit decision. The student CLI path uses its own approval mechanism. Its direct credential setup and other native desktop operating systems were outside this verification.

| Trial | Images in successive requests | HTTP results | Independent application evidence |
| --- | --- | --- | --- |
| Simulated model, one-shot mode | 0, 1, 1 | 200, 200, 200 | Approval blocked. No Save event despite a completion claim. |
| SIU Holo4, screenshot after click | 0, 1, 2 | 200, 200, 400 | One Save event. The final response failed. |
| SIU Holo4, accessibility follow-up | 0, 1, 1 | 200, 200, 200 | One Save event and a completion response. |

1. Open the record and predict which trials an HTTP-only monitor would misclassify. Compare with a monitor that trusts only the model's completion claim.
2. Write a small program that reads the three records. Classify a click as verified only when the decision authorized one Save action and the event list equals `["Save"]`. Report final response success in a **separate** column. The expected click results in order are false, true and true.
3. Use the supervised exercise to try the one-image configuration on a fresh GTK dialog. Record your actual label, approval decision and event count. Compare these with the successful row. If network or permissions prevent a run, label it pending.
4. Design a retry rule. If an application event occurred before the final HTTP error, explain how automatically repeating the action could duplicate a real operation. Use the recorded failure for this exercise. No extra API calls are required.

For a further challenge, reverse the buttons in a copy of the fixture. Capture fresh indices and discuss where a fixed-coordinate strategy would fail. Keep all proposed clicks indexed.

## Troubleshooting

- **Guest fails to start** — Check the guest CPU architecture, host compatibility and available memory. Ask for a matching course image before changing any host settings.
- **Gateway cannot be reached** — Check connectivity from inside the guest. Confirm the exact model ID and run the [image example](../../model-guides/holo4-27b.md) before debugging the desktop driver.
- **Hermes command unavailable** — Reopen the guest terminal and check the installation method with `hermes --help`. Use a course-approved release that includes Computer Use.
- **No display or inaccessible controls** — Run the editor and Hermes in the same signed-in GUI session. Use `hermes computer-use doctor` and try the GTK fixture on Ubuntu. A headless terminal alone has no practice window.
- **HTTP 400 after a click** — Inspect the application event first. If the error mentions an image limit, check `capture_after_mode: ax` and `replay_recent_images: 0`. Restart with a fresh chat and one screenshot only after verifying the prior action.
- **Click blocked in single-query mode** — Restart with interactive `hermes chat -t computer_use` and approve only the intended practice action.
- **Model reports success but the status is unchanged** — Record the discrepancy. Stop and recapture the intended window before considering another action.
