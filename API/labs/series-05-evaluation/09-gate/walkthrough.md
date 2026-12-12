# Lab 09 walkthrough · Catch a regression in CI

[Series 5](../README.md) · [Student guide](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

**Allow 65 minutes.** Set a measurable release policy and prove that offline automated checks block a known false answer.

A change restores the old campus parking mistake. Its overall score still clears the numerical target. Decide whether an automated check catches the regression before the team promotes the candidate.

**Prerequisites.** Labs 01 and 05, Python comparisons and an understanding of unknown questions. You will need a text editor, a browser and the complete Series 5 files. Record a prediction before revealing each result. Keep your notes separate from the program files.

## 1. Prepare your workspace

### Open the series folder

1. [Download the complete series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip). Extract it to a folder you can write to. Open `START-HERE.html` and choose Lab 09. The ZIP opens directly at the series level. In a Git checkout, use `API/labs/series-05-evaluation` instead.
2. Find `runner.py`, `requirements.txt` and ten numbered folders. The commands in this guide start **here**. Keep the terminal at this level while editing files inside `09-gate`.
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

**Should six correct answers out of seven let a dangerous bug through?**

- **Release gate.** A set of checks that must all pass before a change advances.
- **Regression.** A new failure in behavior that previously worked.
- **CI.** Continuous integration. A service runs the checks whenever code changes.
- **Exit code.** The number a process returns to its caller. Zero means success here.

If the accuracy floor is 85%, does a 6/7 score guarantee permission to release?

Read [policy.json](data/policy.json) before calculating any score. Write each condition in ordinary language. Pair it with a test that would fail only that condition. A passing average is one requirement among five.

## 3. Run the offline reference

Choose the block for your operating system. The first run uses the bundled local selector and inputs. It does not call the gateway. The terminal prints a JSON record, a structured set of names and values, and the location of a browser report.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 09 --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 09 --report
```

Open the `reports` folder. Double-click `09-original-solved.html`. Check for **OFFLINE EXERCISE** and **First run · solved.py**. If your browser shows only a file list, open `reports/09-original-solved.html` directly. The report is a static page. Use the terminal to run the next experiment.

![The healthy gate passes seven of seven, refuses both unknowns and selects A1 for the apartment.](images/original.jpg)

*Figure 1. The clean run gives CI a positive control.*

**Checkpoint.** The revision passes with 7/7 exact selections, 0/2 failed refusals and no API errors.

Use this separate command for the clean automated gate. Read the exit code immediately afterward, before starting another program.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py --gate
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py --gate
```

### Read the evidence

1. Open 09-gate/data/policy.json. Find the minimum of seven completed rows, the 0.85 accuracy floor and the requirement for at least two unknowns.
2. Check G6 and G7 in 09-gate/data/development.json. Compare their reference IDs with the report. No wrong refusal decisions on unknowns or API failures are allowed.
3. Read **PASS**, then enter `$LASTEXITCODE` in PowerShell or `echo $?` in Bash. Expect 0.

G6 asks about buying a parking pass on campus. The original A selector sees the shared word “campus.” The B selector requires two distinct matching content words, so it declines. G7 asks about an apartment. B translates that cue into “connect from home” before searching. Both changes were selected on examples already available for development.

Read **Failed refusals** as the count of unknown questions that received an improper response divided by all unknowns. Read **API errors** separately. A clean seven-case result confirms the behavior on these known inputs. It does not establish performance on the final holdout.

## 4. Change one condition

Force the original first search result back into G6 to reproduce the campus parking mistake. The runner applies the change for this invocation only. Leave the source data untouched.

Predict the effect of replacing only G6’s refusal with the original leading result A1. Divide six by seven before rounding, then compare the value with the policy’s 0.85 floor.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 09 --change --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 09 --change --report
```

Open `reports/09-change-solved.html` in a second tab. Confirm **Changed input · solved.py**. Write down one value that changed and one that stayed fixed.

![The gate holds at six of seven because G6 selects A1. One of two unknowns receives a false answer.](images/change.jpg)

*Figure 2. The injected bug fails a safety condition even above the accuracy floor.*

**Checkpoint.** A1 replaces NONE. The 6/7 accuracy exceeds 85%, but 1/2 failed refusals makes the decision HOLD.

The reported decision becomes **HOLD**. G6 is now A1, G7 remains A1 and accuracy is still approximately 85.7%. One of the two unknowns received an unsupported answer. This violates the zero-tolerance condition.

From the series directory, run `python runner.py --gate --inject`. Immediately enter `$LASTEXITCODE` in PowerShell or `echo $?` in Bash. Expect **1**. Run `python runner.py --gate` again and check for **0**. The injection changes only an in-memory result. An exit code of 2 from incorrect command syntax is a different problem and does not prove the gate works.

**PowerShell example for both exit codes**

```powershell
.\.venv\Scripts\python.exe runner.py --gate --inject
$LASTEXITCODE
.\.venv\Scripts\python.exe runner.py --gate
$LASTEXITCODE
```

**Bash example for both exit codes**

```bash
python runner.py --gate --inject
echo $?
python runner.py --gate
echo $?
```

## 5. Implement your own scoring rule

Open [starter.py](starter.py) at `09-gate/starter.py` in a text editor. Before editing, run the starter on both examples and compare it with the reference.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 09 --starter
.\.venv\Scripts\python.exe runner.py 09 --starter --change
.\.venv\Scripts\python.exe runner.py 09 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 09 --starter
python runner.py 09 --starter --change
python runner.py 09 --check
```

**Find the defect.** The changed starter reports PASS with 6/7 and zero failed refusals. It checks average accuracy alone and fills the remaining counts with zero. The clean example cannot expose this bug. The initial `--check` should print **Review** for at least one metric and exit with code 1. The command compares both scenarios on your machine.

Edit the body of `decide`. Preserve its name, arguments and the supplied `run` function.

1. Separate completed rows from rows carrying an error. Count hits only on completed rows and report failures separately.
2. On completed rows, identify every reference of `NONE`. Count each selection other than `NONE` in that group as a failed refusal.
3. Apply `minimum_rows`, `accuracy_floor`, `minimum_unknowns`, `max_bad_refusals` and `max_api_errors` together. Return the decision, hits, bad refusals and errors in that order. Do not edit policy.json.

Save the file as plain text using its original `.py` extension. Leave [solved.py](solved.py) and the other reference files unchanged.

## 6. Verify and test an extra case

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 09 --check
.\.venv\Scripts\python.exe -m pytest -q 09-gate
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 09 --check
python -m pytest -q 09-gate
```

The completed rule should print **Original Match** and **Changed Match** and exit with code 0. The supplied pytest tests check the reference behavior and fixtures. Open [the test file](tests/test_09.py) and find `test_gate_detects_regression_even_above_accuracy_floor` to see one condition covered. A passing reference suite alone cannot prove your implementation works.

**If the results differ.** If the starter still passes 6/7, edit decide in 09-gate/starter.py to enforce every policy limit. Run python runner.py --gate --inject and expect exit 1. Use --check to test your starter and --gate to test the shipped selector. The gate runs the supplied reference even if your own starter is incomplete.

For a direct check of your own function, create `09-gate/tests/test_my_rule_09.py`. Paste the entire block below and save. Each `assert` describes a result that must be true. A failing assertion identifies the specific example to inspect.

```python
from runner import load_lab

student = load_lab("09", "starter")


def test_perfect_answers_cannot_hide_an_outage():
    rows = [dict(reference="NONE", selected="NONE") for _ in range(2)]
    rows.extend(dict(reference="A1", selected="A1") for _ in range(5))
    rows.append({"error": "simulated timeout"})
    policy = load_lab("09").read("policy.json")
    assert student.decide(rows, policy) == (False, 7, 0, 1)
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q 09-gate/tests/test_my_rule_09.py
```

**WSL, Linux or macOS** with the environment active

```bash
python -m pytest -q 09-gate/tests/test_my_rule_09.py
```

Expect **1 passed** from this single-file check. Try another input of your own and explain which defect your extra test would expose. If pytest reports that it found no tests, check that the filename and function both begin with `test_` and that the editor did not append `.txt`.

## 7. Run the SIU comparison separately

**Planned model work.** One Qwen4 chat request. One Qwen4 call selects passage IDs for all seven development questions using the revised prompt. Score the response separately. An API outage supplies no accuracy evidence.

1. Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Check the [gateway access guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the supplied public or synthetic data.
2. Run the first command below. Enter your individual key at the hidden terminal prompt if `SIU_AI_KEY` is not already supplied privately. A hidden prompt displays no characters. Do not put the key into a command, file, screenshot or submission. The two commands may prompt separately.
3. The first command checks `/v1/models` for the four models used across the series. For this lab, identify Qwen4-35B-A3B-128K. If discovery fails, stop and record the access issue. The [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) explain the roles of the listed models.
4. Once discovery succeeds, run the second command once. Let it finish before starting another request. Use the default scenario. The offline `--change` switch and `--live` are mutually exclusive.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py --models
.\.venv\Scripts\python.exe runner.py 09 --live --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py --models
python runner.py 09 --live --report
```

After a successful run, open `reports/09-live-solved.html`. Check the **LIVE SIU** label and **Completed model calls**. Record the model IDs, response counts, elapsed times and token totals when supplied. Live values can differ from both screenshots.

The live prompt sees all supplied passages and seven development questions without their reference labels. It tests the companion prompt, whereas the automated gate uses the fixed local selector. A live HOLD with completed requests is a model result. An API failure gives you no live selection score.

Keep separate rows for local and live evidence. A returned answer can be wrong. A failed request gives no answer to grade. If access is unavailable, record **not run** or **API failure** as appropriate. For HTTP 401 or 403, check access privately. For 429, let active requests finish and check your allowance before another attempt.

## 8. Explain and submit

**Explain.** If the false answer were removed by deleting the offending question, which coverage conditions would now fail? Explain why removing data is a poor repair.

**Challenge.** Simulate a missing unknown and a gateway error in separate pytest cases. Explain why neither reduced sample should pass.

**Turn in.** Provide the policy, clean and injected scores, both exit codes and a short note explaining the failed criterion. Include the function you edited, your independent test and the outcome of both checks. Label replay, simulation and live observations by source. See the [10-point rubric](README.md) and compare your attempt with the [worked solution](solution.md).

**Clean up.** Close the two local report tabs. Preserve your evidence before rerunning because each report path is reused. If you activated the environment, enter `deactivate`. In PowerShell with the explicit interpreter path, close the terminal when finished. Keep `.venv` for the next lab on the same system.

Freeze the files you have just inspected. The capstone checks the exact versions and policy before reading its unseen data. Leave every distributed solved.py and data file unchanged.

[Previous · 08. Trace a decision in MLflow](../08-tracking/README.md) · [Next · 10. Decide whether to release](../10-capstone/README.md)
