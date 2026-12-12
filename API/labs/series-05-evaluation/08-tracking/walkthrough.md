# Lab 08 walkthrough · Trace a decision in MLflow

[Series 5](../README.md) · [Student guide](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

**Allow 75 minutes.** Log two versioned runs in local MLflow and verify each trace using only seven approved fields.

A reviewer asks why a selection improved. A screenshot of a private conversation would reveal far more than the reviewer needs. Use a local experiment record with only the small set of approved evaluation fields.

**Prerequisites.** Lab 07, the pinned MLflow installation and permission to write to the extracted lab folder. You will need a text editor, a browser and the complete Series 5 files. Record a prediction before revealing each result. Keep your notes separate from the program files.

## 1. Prepare your workspace

### Open the series folder

1. [Download the complete series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip). Extract it to a folder you can write to. Open `START-HERE.html` and choose Lab 08. The ZIP opens directly at the series level. In a Git checkout, use `API/labs/series-05-evaluation` instead.
2. Find `runner.py`, `requirements.txt` and ten numbered folders. The commands in this guide start **here**. Keep the terminal at this level while editing files inside `08-tracking`.
3. Use a separate working copy for each operating system. A virtual environment contains platform-specific files. Never copy a Windows `.venv` into Linux or share it with WSL.

### Windows PowerShell

In File Explorer, choose **Extract All** and open the extracted folder. Click its address bar, type `powershell` and press Enter. Confirm the filenames with `Get-ChildItem`. Use Python 3.12 with the Windows launcher. If you already installed the pinned tools here, skip the environment creation and installation commands.

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

The full interpreter path avoids PowerShell activation scripts. Wherever a short example says `python` on Windows, use `.\.venv\Scripts\python.exe` instead. The command blocks below include the full Windows path.

### WSL Ubuntu, Linux, a Linux VM or macOS

- **WSL Ubuntu.** In a new extracted copy, open PowerShell and enter `wsl`. Run `pwd` and `ls`. Check that you can see `runner.py`. The copy may be under `/mnt/c/`. Open generated reports from that same folder in Windows Explorer.
- **Linux or a desktop VM.** Extract the ZIP inside Linux and choose **Open in Terminal** in the extracted folder. In a desktop VM, open reports in the guest’s browser. A text-only guest can copy the generated HTML files to a local browser for reading.
- **macOS.** Double-click the ZIP. In Terminal, type `cd ` with a trailing space, drag the folder containing `runner.py` into Terminal and press Return. Run `ls`.

Use Bash or zsh. Check that `python3` is at least 3.10, preferably 3.12. With an existing environment, repeat the `source` line each time you open a terminal and skip creation and installation.

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

### Verify the setup

The first installation needs package access and can take several minutes. The shared environment installs pytest 9.2.0 for automated tests and MLflow 3.18.1 for experiment tracking. Expect **No broken requirements found** from `pip check`. If `venv` is unavailable in Ubuntu, install the matching `python3-venv` package through your normal software manager or use the course environment. If a command cannot find `runner.py`, return to the directory containing that file.

## 2. Predict before running

**Can you reconstruct a selection without saving the question or a key?**

- **Run.** A record of one experiment with settings and measurements.
- **Trace.** An ordered account of operations. A span records one operation.
- **Projection.** A new record containing only explicitly chosen fields.
- **Hash.** A fingerprint of the exact selector settings.

Which fields would let you check whether T1 improved without storing the original message?

Make two lists for the fields in [example.json](data/example.json). Which facts would let another person check the score? Which fields could reveal private content? The classroom note is fictional. Do not add any real key, message or student record.

## 3. Run the offline reference

Choose the block for your operating system. The first run uses the supplied local fixtures. It does not call the gateway. The terminal prints a JSON record, a structured set of names and values, and the location of a browser report.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 08 --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 08 --report
```

Open the `reports` folder. Double-click `08-original-solved.html`. Check for **OFFLINE EXERCISE** and **First run · solved.py**. If your browser shows only a file list, open `reports/08-original-solved.html` directly. The report is a static page. Use the terminal to run the next experiment.

![MLflow reads back run replay-A and span score-selector. Seven fields record A2 and zero correct out of one.](images/original.jpg)

*Figure 1. The first run can be verified without storing the message.*

**Checkpoint.** Run replay-A records seven approved fields, selects A2 and scores 0/1 against A1.

The server is a second way to inspect the stored evidence. To open it after the first report, use the command for your system. It stays in the foreground. Wait for startup before opening `http://127.0.0.1:5055`. Run the server and browser on the same machine. For WSL you can use Windows localhost forwarding when available. A desktop guest should use the guest browser. Leave the local binding unchanged.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe 08-tracking/view.py
```

**WSL, Linux or macOS** with the environment active

```bash
python 08-tracking/view.py
```

### Read the evidence

1. Open 08-tracking/data/example.json. Locate case T1, reference A1 and the review note that must stay out of the log.
2. Check Selection, Exact match and Trace read back. The local database is 08-tracking/.tracking/runs.db.
3. In the viewer at `http://127.0.0.1:5055`, open **SIU S05**. Dismiss any guidance tip, choose **Model training** at top left and click **Runs**. Look for **replay-A**. In **Traces**, open the T1 input to see the **score-selector** span.
4. Compare the `version` parameter and the `exact_match` metric with the report. Leave the viewer open while you inspect the trace below.

The application starts a separate process for local tracking. The request payload and SIU key stay outside that process. A local SQLite database stores the run, the trace and MLflow’s own metadata. The report appears after the logger has read back the metric, version identifier, trace link and selected ID.

When the viewer is open, select **Experiments** if a workspace menu appears. Choose **SIU S05**. If the sidebar shows **Evaluation runs**, switch from **GenAI** to **Model training**. Under **Runs**, open **replay-A**. Locate the `exact_match` metric, the `version` parameter and the `trace_id` tag. Under **Traces**, open the input for T1 and the desired version, then select **score-selector**. Its inputs show the case ID and version. Its outputs show the selected ID and correctness flag. If you see several runs, use the latest timestamp and match the trace’s `evaluation_run` tag to the run ID.

## 4. Change one condition

Record version B for the same case and reopen the viewer to compare the runs. The runner applies the change for this invocation only. Leave the source data untouched.

T1 and the reference stay fixed. Predict which field should change if B selects the network passage instead of the key-request passage. Stop the viewer in its own terminal with Ctrl+C before running the next command.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 08 --change --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 08 --change --report
```

Open `reports/08-change-solved.html` in a second tab. Confirm **Changed input · solved.py**. Write down one value that changed and one that stayed fixed.

![Run replay-B retains seven fields, changes its hash, selects A1 and scores one out of one.](images/change.jpg)

*Figure 2. A second version improves this one case.*

**Checkpoint.** Run replay-B selects A1 and scores 1/1, with a new version hash and the same seven-field limit.

The first 12 characters of A’s configuration hash are `2a88f22b269d`. For B they are `ed206d988dbb`. Both traces use the name `score-selector`. Reopen the viewer and compare **replay-A** with **replay-B**. The version changed, the case stayed T1, and the selection moved from A2 to A1.

Seven fields are approved by this exercise. MLflow also stores system metadata such as timestamps and local identifiers. Leave the database private. A single improved case supports a narrow observation about this example. After comparing the records, press **Ctrl+C** in the server terminal to return to the prompt. Restart the viewer after the live task if you want to inspect its trace.

## 5. Implement your own scoring rule

Open [starter.py](starter.py) at `08-tracking/starter.py` in a text editor. Before editing, run the starter on both examples and compare it with the reference.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 08 --starter
.\.venv\Scripts\python.exe runner.py 08 --starter --change
.\.venv\Scripts\python.exe runner.py 08 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 08 --starter
python runner.py 08 --starter --change
python runner.py 08 --check
```

**Find the defect.** The starter returns two safe fields. The guard deliberately leaves the logger off and reports five missing fields. No incomplete trace should appear. The initial `--check` should print **Review** for at least one metric and exit with code 1. The command compares both scenarios on your machine.

Edit the body of `project`. Preserve its name, arguments and the supplied `run` function.

1. Create a new dictionary inside `project`. Take `case_id`, `version`, `dataset`, `source` and `selected` from the input row.
2. Add `correct` as an integer comparing the selected ID with the reference. Add `version_hash` from the row. You now have seven fields.
3. Leave out the question, reference, response history and review note. The guard checks both field names and allowed values before writing. The comparison command writes separate local runs for complete projections, so repeated names are normal.

Save the file as plain text using its original `.py` extension. Leave [solved.py](solved.py) and the other reference files unchanged.

## 6. Verify and test an extra case

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 08 --check
.\.venv\Scripts\python.exe -m pytest -q 08-tracking
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 08 --check
python -m pytest -q 08-tracking
```

The completed rule should print **Original Match** and **Changed Match** and exit with code 0. The supplied pytest tests check the reference behavior and fixtures. Open [the test file](tests/test_08.py) and find `test_projection_and_guard` to see one condition covered. A passing reference suite alone cannot prove your implementation works.

**If the results differ.** If Missing fields is 5, complete project in 08-tracking/starter.py. Keep the raw question, review note and credentials out of the seven fields. If the viewer says the database is missing, first run the completed exercise. If port 5055 is occupied by your earlier viewer, stop it with Ctrl+C in its original terminal. Keep the viewer local.

For a direct check of your own function, create `08-tracking/tests/test_my_rule_08.py`. Paste the entire block below and save. Each `assert` describes a result that must be true. A failing assertion identifies the specific example to inspect.

```python
from runner import load_lab

student = load_lab("08", "starter")


def test_unexpected_note_stays_private():
    row = dict(case_id="T1", version="B", dataset="remote-1",
               source="replay", selected="A1", reference="A1",
               version_hash="demo", private_note="FICTIONAL-CANARY")
    safe = student.project(row)
    assert len(safe) == 7
    assert safe["correct"] == 1
    assert "FICTIONAL-CANARY" not in str(safe)
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q 08-tracking/tests/test_my_rule_08.py
```

**WSL, Linux or macOS** with the environment active

```bash
python -m pytest -q 08-tracking/tests/test_my_rule_08.py
```

Expect **1 passed** from this single-file check. Try another input of your own and explain which defect your extra test would expose. If pytest reports that it found no tests, check that the filename and function both begin with `test_` and that the editor did not append `.txt`.

## 7. Run the SIU comparison separately

**Planned model work.** One Qwen4 chat request. One Qwen4 selection on T1 uses public passages. The child process receives only approved fields. Find the live run by its model name and compare the trace with the replay.

1. Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Check the [gateway access guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the supplied public or synthetic data.
2. Run the first command below. Enter your individual key at the hidden terminal prompt if `SIU_AI_KEY` is not already supplied privately. A hidden prompt displays no characters. Do not put the key into a command, file, screenshot or submission. The two commands may prompt separately.
3. The first command checks `/v1/models` for the four models used across the series. For this lab, identify Qwen4-35B-A3B-128K. If discovery fails, stop and record the access issue. The [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) explain the roles of the listed models.
4. Once discovery succeeds, run the second command once. Let it finish before starting another request. Use the default scenario. The offline `--change` switch and `--live` are mutually exclusive.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py --models
.\.venv\Scripts\python.exe runner.py 08 --live --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py --models
python runner.py 08 --live --report
```

After a successful run, open `reports/08-live-solved.html`. Check the **LIVE SIU** label and **Completed model calls**. Record the model IDs, response counts, elapsed times and token totals when supplied. Live values can differ from both screenshots.

Inspect the **Source** field before comparing runs. The live run name begins with the model ID. A missing reply should not create a scored run. Compare only your successful live result with the synthetic A record. In the viewer verify that neither the question nor the private note appears in the span.

Keep separate rows for local and live evidence. A returned answer can be wrong. A failed request gives no answer to grade. If access is unavailable, record **not run** or **API failure** as appropriate. For HTTP 401 or 403, check access privately. For 429, let active requests finish and check your allowance before another attempt.

## 8. Explain and submit

**Explain.** Could two runs have the same configuration hash and different answers? Identify what the version hash covers and name two other facts that might explain a change.

**Challenge.** Add a fictional private note to a copy of the input row. Write a test that proves it cannot reach the projected record.

**Turn in.** Submit the two version hashes, selection changes, seven allowed fields and redaction test. Leave the database on your computer. Include the function you edited, your independent test and the outcome of both checks. Label replay, simulation and live observations by source. See the [10-point rubric](README.md) and compare your attempt with the [worked solution](solution.md).

**Clean up.** Press **Ctrl+C** in the viewer terminal and close the local tabs. Keep the SQLite records private. After grading, you can remove only the generated `08-tracking/.tracking` folder in your own copy if you want to discard the practice runs. Preserve your evidence before rerunning because each report path is reused. If you activated the environment, enter `deactivate`. In PowerShell with the explicit interpreter path, close the terminal when finished. Keep `.venv` for the next lab on the same system.

Carry forward the version and source when making a release claim. Lab 09 turns several metrics into one explicit pass or hold decision.

[Previous · 07. Compare reasoning efforts](../07-trials/README.md) · [Next · 09. Catch a regression in CI](../09-gate/README.md)
