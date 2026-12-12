# Set up your local help desk

[Series 2](README.md) · [Glossary](GLOSSARY.md) · [Test record](TESTING.md) · [Lab 01 walkthrough](01-models/walkthrough.md)

**First goal.** Run a fictional printer ticket through n8n and see a question about the interrupted print job. You can do this without a gateway key. Allow time for the initial software download before class.

You will use a browser to edit a diagram of connected steps. A local program called **n8n** runs those steps. The **runner** in these instructions is the operating system where you start n8n. That system needs internet access to install the tools and campus or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/) access for live requests. Once installed, the offline exercises use supplied examples called **fixtures**.

## 1. Pick one place to run the lab

| Environment | Start the programs here | Open the editor here |
| --- | --- | --- |
| Native Windows | Windows PowerShell | Windows browser |
| Windows Subsystem for Linux (WSL) | Ubuntu terminal, with the Linux tools installed in Ubuntu | Windows browser using localhost forwarding |
| Linux desktop or VirtualBox desktop guest | Terminal in that Linux desktop | Browser in the same desktop |
| macOS | Terminal | Mac browser |

Keep all programs for a run in one environment. A Windows browser can reach SIU even when a Linux guest cannot. The guest needs its own working route. See the [test record](TESTING.md) for the environments actually exercised and any installation or network limits. The macOS instructions use the same local launcher and have not been independently validated on a Mac.

Use a private user account. These workflows stay **unpublished**. They read fictional tickets, place approved IDs in a local view and have no email delivery step. Do not add external services or personal data. Keep the editor and the desk on the local computer, without tunneling or network port forwarding to other machines.

## 2. Download and open the course folder

1. Download the [illustrated Series 2 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S02-Illustrated.zip). Choose **Extract All** on Windows or use the desktop archive utility on Linux or macOS. Keep the directories together. Open `START-HERE.html` in the extracted folder to read the guides offline.
2. In the extracted folder, open **API → labs → series-02-n8n**. You should see `studio.py`, `desk.py`, `verify.py`, `data` and ten numbered folders. The `.py` files are programs you run with Python.
3. Open a terminal in **series-02-n8n**. Each new terminal you use for these labs should start here.

**Windows PowerShell.** Click the File Explorer address bar in that folder, type `powershell` and press Enter. Run `Get-Location`, then `Get-ChildItem studio.py`. Expect one file.

**WSL Ubuntu.** In PowerShell, run `wsl --list --verbose`. Open the Ubuntu distribution shown there, for example `wsl -d Ubuntu`. Place the extracted folder in your Linux home directory. You can open that directory in File Explorer by running `cd ~` and then `explorer.exe .` from Ubuntu. If you copied the directory named `API` directly into home, use `cd ~/API/labs/series-02-n8n` in Ubuntu. Run `pwd` and `ls studio.py`. The Windows file chooser can browse the same files through `\\wsl.localhost\Ubuntu\home`. Use your actual distribution name.

**Linux or macOS.** Use **Open in Terminal** where available. On a Mac, open Terminal, type `cd` followed by a space, drag the extracted `series-02-n8n` folder into Terminal and press Return. Run `pwd` and `ls studio.py`. If your terminal is already beside `START-HERE.html`, use `cd API/labs/series-02-n8n`.

## 3. Check Python and install Node.js

The course targets **Node.js 24.15.0**, its bundled **npm** package manager and **n8n 2.50.9**. The launcher accepts Node 24.x and checks the exact n8n version. Use **Python 3.10 or newer** with its standard SQLite module. No separate Python packages are required. Use the [Python downloads](https://www.python.org/downloads/) or your institution’s managed installation.

### Windows PowerShell

If needed, install the [Node.js 24.15.0 Windows installer](https://nodejs.org/dist/v24.15.0/) matching your computer, normally `node-v24.15.0-x64.msi` on x64. Include npm. Reopen PowerShell in the course folder after installing. Run these checks one line at a time.

```powershell
py -3 --version
py -3 -c "import sqlite3"
node --version
npm.cmd --version
npm.cmd ping
```

Expect Python 3.10 or later, no output from the SQLite import, `v24.15.0`, an npm version and a registry response containing `PONG`. If `py` is missing but `python --version` shows Python 3.10 or later, use `python` in place of `py -3` throughout.

### Linux and WSL Ubuntu

Use the Linux edition of Node. Run `command -v node` and `node --version`. If the path is in `/mnt/c`, switch to a Linux installation. Skip the download if you already have the target version. Use `uname -m` to check your processor.

For `x86_64` you can install the [official Node.js archive](https://nodejs.org/dist/v24.15.0/) in your home directory. For `aarch64` replace `linux-x64` with `linux-arm64` on every line. Run this in a separate terminal so your course terminal stays in the right folder.

```bash
mkdir -p "$HOME/siu-s02"
cd "$HOME/siu-s02"
curl -fLO https://nodejs.org/dist/v24.15.0/node-v24.15.0-linux-x64.tar.gz
curl -fLO https://nodejs.org/dist/v24.15.0/SHASUMS256.txt
grep ' node-v24.15.0-linux-x64.tar.gz$' SHASUMS256.txt | sha256sum -c -
```

Continue only if the filename ends in `OK` in the check result. In the same download terminal, run `tar -xzf node-v24.15.0-linux-x64.tar.gz`. Return to the **course terminal**. If you used the archive, run the following line there and in each new terminal that launches n8n or the test runner.

```bash
export PATH="$HOME/siu-s02/node-v24.15.0-linux-x64/bin:$PATH"
```

### macOS

Install `node-v24.15.0.pkg` from the [official Node.js 24.15.0 files](https://nodejs.org/dist/v24.15.0/) if needed. Reopen Terminal in the course folder. Use `python3` for the launcher.

### Check Linux, WSL or macOS

```bash
python3 --version
python3 -c "import sqlite3"
node --version
npm --version
npm ping
```

Expect Python 3.10 or later, no SQLite error, Node `v24.15.0`, an npm version and `PONG`. If a campus proxy or certificate prevents installation, ask local support for an approved configuration. Keep certificate verification enabled.

## 4. Install n8n once and start the editor

Run the block for your environment in **Terminal A**. The initial install downloads many packages into `siu-s02/tools` in your home directory. Give it time and free disk space. You can skip the first line after a successful installation.

**Windows PowerShell**

```powershell
py -3 studio.py --install
py -3 studio.py --check
py -3 studio.py
```

**Linux, WSL or macOS**

```bash
python3 studio.py --install
python3 studio.py --check
python3 studio.py
```

Look for a version line beginning `Node v24.15.0, n8n 2.50.9` followed by the Python version. If a check fails, resolve it before continuing. Leave the final command running. The editor uses port 5678 and n8n uses 5679 internally. The default profile is `practice`. It is separate from the course files.

1. Once the terminal says the editor is ready, open [the local n8n editor](http://127.0.0.1:5678/). In WSL you can also enter `http://localhost:5678/` in the browser address bar.
2. On first use, complete **Set up owner account** with your local account details and a unique password. Select **Next**. Keep this password separate from your SIU password and your gateway key.
3. If offered the optional Assistant, choose **Set up later in Settings**. Return to **Overview**. On later visits sign in with the same local account.

## 5. Start the local desk when needed

**Labs 03, 08, 09 and 10** need this step even offline. For Lab 01, go directly to the next section.

Open **Terminal B** in the same course folder on the same operating system. Run `py -3 desk.py` on Windows or `python3 desk.py` on Linux, WSL or macOS. Leave it open. Visit [desk status](http://127.0.0.1:8765/) and check for `ready` and `tickets` equal to 4.

| Local resource | What to inspect |
| --- | --- |
| [Fictional tickets](data/tickets.csv) | The desk serves these four rows at `http://127.0.0.1:8765/tickets.csv`. |
| [Lab 08 review ledger](http://127.0.0.1:8765/state?lab=08) | Check whether T102 was approved or rejected. |
| [Lab 10 review ledger](http://127.0.0.1:8765/state?lab=10) | Compare stored drafts and approved IDs before and after replay. |

Leave **Authentication → None** on local desk requests. The desk refuses authorization headers. A browser on the host cannot inspect a guest’s local desk through its own loopback address. Use the guest browser for a desktop VM.

## 6. Run your first offline ticket

1. From **Overview**, choose **Create workflow**. Beside the workflow name select **More actions (…) → Import → From file**. Select `01-models/starter.json`. If you see **Importing this from an AI tool?**, select **Skip**.
2. Find **Settings** on the diagram. Double-click the square above the name. Clicking the name edits its label. Open **Parameters → Fields to Set**.

**Figure 1. Import the starter from the extracted folder**

![The menu beside My workflow has Import expanded. From file is below From URL.](01-models/images/import.jpg)

3. Check that `live` and `fault` are both Boolean `false`. Leave `wanted` set to the string `Qwen4`. Close the node panel. A red triangle on an unused live request can mean its credential is unassigned. You can run the offline branch with that warning. Investigate warnings on nodes that actually ran.

**Figure 2. Find the two switches and the model name**

![The Settings node shows live and fault as false, with wanted set to Qwen4. Output shows the same three values after a run.](01-models/images/settings.jpg)

4. Predict whether the short name matches a full catalog ID. Select **Execute** at the bottom of the canvas. Some layouts say **Execute workflow**. **Execute step** inside a node runs only part of the diagram. Double-click the square above **Result** and choose **OUTPUT → JSON**. You should see `unavailable` and three available models. The starter intentionally asks for an incomplete ID.
5. Change only `wanted` to `Qwen4-35B-A3B-128K`. Execute again. Check for `ready`, `T101` and a question asking whether the printer pauses on every job or only long documents. An embedded sample supplied this wording.
6. Keep `live` false. Change `fault` to true and run again. The smaller sample has two models and the question is empty. Explain why the workflow stopped, then return `fault` to false. Continue with the [Lab 01 walkthrough](01-models/walkthrough.md).

Keep **Publish** untouched in every lab. For Lab 09 select the **Select trigger node** chevron beside **Execute** and change **From Monday at nine** to **From Run once**. This tests a weekly report immediately without activating its schedule.

## 7. Connect to SIU for a live task

Use the [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) for access. Use only the supplied fictional data and a private account on a trusted machine. If the runner lacks campus or VPN access, finish the offline work and label the live task **untested**.

1. Leave `live` and `fault` false. In Lab 01 double-click **Discover models**. Verify **GET** and the exact URL `https://api.cs.siu.edu/v1/models`. Confirm **Ask Qwen4** uses **POST** to `https://api.cs.siu.edu/v1/chat/completions`. Stop if the hostname or scheme differs.
2. In **Discover models**, choose **Authentication → Generic Credential Type** and **Generic Auth Type → Header Auth**. In the credential selector choose **Create new credential**. Give the saved credential the display name `SIU_AI_KEY`.
3. In the credential’s **Name** field enter `Authorization`. In **Value** enter the word `Bearer`, one space and your assigned key. Save and close the credential window. Never paste the key into an ordinary node field, workflow JSON, terminal command, report, image or chat.
4. Open **Ask Qwen4**. Choose the same authentication type and select the saved **SIU_AI_KEY** credential. Repeat only on the SIU nodes named in each lab. Each new import starts without credential bindings.
5. Restore the full model ID. Set `live` to true, keep `fault` false and execute once. In **Discover models → OUTPUT → JSON**, check `data` for the requested `id`. If it is missing, record that the model call did not run. If present, check **Result** for live mode and evaluate the wording. The live model may phrase the question differently.
6. Return `live` to false. Save only a sanitized observation. Keep account-specific model lists, raw responses, request headers and the profile directory private.

All SIU nodes use the host `https://api.cs.siu.edu`. Check your own catalog before later labs. Stop if the required model is missing.

| Route | Purpose | Model or result |
| --- | --- | --- |
| `GET /v1/models` | Discover available IDs | List for your account |
| `POST /v1/chat/completions` | Ask a question, summarize or draft | `Qwen4-35B-A3B-128K` |
| `POST /v1/decisions` | Assess topic and clarity | `D3-Nano` |
| `POST /v1/embeddings` | Represent FAQ text as numbers | `Qwen3-Embedding-4B` |
| `POST /v1/rerank` | Reorder the candidate FAQ entries | `Qwen3-Reranker-4B` |

## 8. Check your work and start a clean profile

From the course folder, run these optional checks in a free terminal. The test runner imports **the supplied files** into a temporary profile. It does not read your open editor. Compare your own **Result** with the walkthrough separately.

| Task | PowerShell | Linux, WSL or macOS |
| --- | --- | --- |
| Check the desk without n8n | `py -3 -m unittest test_desk` | `python3 -m unittest test_desk` |
| Check Lab 01 offline and fault paths | `py -3 verify.py --lab 01` | `python3 verify.py --lab 01` |
| Check all solved offline paths and replay | `py -3 verify.py` | `python3 verify.py` |

The desk tests should end with `OK`. The workflow checks print a separate `PASS` or `FAIL` for each execution. An offline pass says nothing about campus connectivity. If you see a failure, record the lab, case and failing node without copying raw logs.

**Optional collection import.** For a new profile with all twenty workflows already loaded, stop Terminal A with Ctrl+C. Run `py -3 studio.py --profile course --load` and then `py -3 studio.py --profile course`. Use `python3` in place of `py -3` outside Windows. The load command refuses a profile that already has a database. Open **S02 01 - Find a model - starter** in the workflows list. You can still import a starter by hand into a different blank profile.

**Lab 10 requires a fresh import.** Stop Terminal A and choose a previously unused profile name. Run `py -3 studio.py --profile replay-first` or `python3 studio.py --profile replay-first`. Complete the owner setup and import only the [Lab 10 starter](10-replay/starter.json). Follow the [replay walkthrough](10-replay/walkthrough.md) to prepare the ledger. Changing profiles does not clear desk records.

## 9. Troubleshoot one symptom at a time

| Symptom | Next check |
| --- | --- |
| Python cannot open `studio.py` | Return to the extracted folder containing that file. Check the spelling and working directory in step 2. |
| Install times out or stops unexpectedly | Run the registry ping in the same operating system. Check memory, available disk and campus proxy settings. A small VM may need more memory to install. |
| The editor does not open | Wait for startup. Check Terminal A. If ports 5678 or 5679 are busy, use `studio.py --port 5688` with your usual Python command and open [the alternate editor](http://127.0.0.1:5688/). Port 5689 must also be free. |
| The desk request fails | Start Terminal B in the runner environment. Verify port 8765, `127.0.0.1` and **Authentication → None**. |
| A previously accepted draft remains | The ledger keeps the first decision. Inspect the lab’s state and reset only that lab if a fresh trial is required. |
| HTTP 401 or 403 from SIU | Recheck campus access, key permissions and the saved Header Auth selection. Do not share its value. |
| HTTP 429 from SIU | Pause and follow gateway retry guidance. Use the offline simulation for repeated practice. |
| A guest cannot reach SIU | Check connectivity from inside the guest. Use the offline path until network access is restored. |

## 10. Clean up

1. Set `live` and `fault` back to false. Leave all workflows unpublished. Finish or stop any waiting review. Close private review links and keep them out of your submission.
2. If you are finished with a disposable profile, remove your own saved **SIU_AI_KEY** from **Overview → Credentials**. Select the credential and its delete control. Confirm the correct record before deleting. Sign out. Removing a saved credential does not revoke the gateway key. If it was exposed, contact the issuer for replacement.
3. Stop the editor and desk with Ctrl+C in their respective terminals. Wait for the prompts to return. The desk keeps fictional reviews in `~/siu-s02/reviews.sqlite3` across restarts and n8n profiles.
4. For a new **Lab 08** trial only, stop the desk, run `py -3 desk.py --reset 08` or `python3 desk.py --reset 08` and type `RESET` only after confirming the lab number. Restart the desk. Use `10` instead only for a fresh Lab 10 trial. **Never reset between the two capstone runs.**
5. Keep the profile private. The folder `%USERPROFILE%\siu-s02\profiles\practice` on Windows or `~/siu-s02/profiles/practice` elsewhere contains the local database and encryption settings. Replace `practice` with your chosen name. Once allowed work is saved and n8n has stopped, remove only your own disposable profile folder if needed. Use the instructor’s cleanup procedure on shared systems. Never upload the home directory, profile or credential export.

## Official references

- [n8n installation with npm](https://docs.n8n.io/hosting/installation/npm/) and [n8n command-line tools](https://docs.n8n.io/hosting/cli-commands/) explain local installation and workflow imports.
- [Importing and exporting n8n workflows](https://docs.n8n.io/workflows/export-import/) describes what a workflow file can contain.
- [HTTP Request credentials](https://docs.n8n.io/integrations/builtin/credentials/httprequest/) and [creating credentials](https://docs.n8n.io/credentials/add-edit-credentials/) explain the authentication controls.
- [Microsoft’s WSL networking guide](https://learn.microsoft.com/en-us/windows/wsl/networking) covers accessing Linux applications from Windows.

Continue to the [Lab 01 walkthrough](01-models/walkthrough.md) or return to the [series guide](README.md).
