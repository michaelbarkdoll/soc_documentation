# Lab 10 walkthrough · Decide whether to release

[Series 5](../README.md) · [Student guide](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

**Allow 100 minutes.** Compare two frozen selectors on unseen cases and write a decision supported by errors, uncertainty and examples.

The team has a candidate change and one opportunity to evaluate it on unseen question families. You are responsible for the release memo. Even an encouraging improvement needs denominators, failure examples and an explanation of uncertainty.

**Prerequisites.** Labs 01–09, paired counts and fractions. Preserve the held-out cases until the policy is frozen. You will need a text editor, a browser and the complete Series 5 files. Record a prediction before revealing each result. Keep your notes separate from the program files.

## 1. Prepare your workspace

### Open the series folder

1. [Download the complete series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip). Extract it to a folder you can write to. Open `START-HERE.html` and choose Lab 10. The ZIP opens directly at the series level. In a Git checkout, use `API/labs/series-05-evaluation` instead.
2. Find `runner.py`, `requirements.txt` and ten numbered folders. The commands in this guide start **here**. Keep the terminal at this level while editing files inside `10-capstone`.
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

**Can a revision improve accuracy and still deserve a hold?**

- **Freeze.** A record of exact files and settings made before looking at test results.
- **Held-out case.** A question reserved for final evaluation and never used for tuning.
- **Wilson interval.** A range showing sampling uncertainty for a proportion under a binomial model.
- **Tie.** A paired case where both versions are right or both are wrong.

Before opening the held-out file, write down Lab 09’s release conditions. Could one unsupported answer outweigh two improvements?

Write a dated decision rule first. Keep the thresholds from [Lab 09](../09-gate/data/policy.json). Record A as the original lexical selector, which searches for matching terms, and B as the two-term selector with a remote-access rewrite. Save the [freeze manifest](data/freeze.json) identification in your notes. A checksum compares the expected contents of each file with the current copy. A match cannot prove that a human avoided reading the questions.

**Reserve the data until the first run.** Do not open the worked solution, the held-out file or its tests yet. If you have already seen the answers, report the exercise as a replay. A new independent evaluation needs fresh cases.

## 3. Run the offline reference

Choose the block for your operating system. The first run uses the bundled local selector and inputs. It does not call the gateway. The terminal prints a JSON record, a structured set of names and values, and the location of a browser report.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 10 --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 10 --report
```

Open the `reports` folder. Double-click `10-original-solved.html`. Check for **OFFLINE EXERCISE** and **First run · solved.py**. If your browser shows only a file list, open `reports/10-original-solved.html` directly. The report is a static page. Use the terminal to run the next experiment.

![The local comparison improves from seven to nine correct out of ten. One bad refusal leads to HOLD. The 95% interval spans 59.6% to 98.2%.](images/original.jpg)

*Figure 1. Two gains leave one critical error unresolved.*

**Checkpoint.** A scores 7/10 and B scores 9/10, but B fails 1/4 refusals, so the gate holds.

### Read the evidence

1. Read 09-gate/data/versions.json and 09-gate/data/policy.json. The runner checks 10-capstone/data/freeze.json before evaluating either selector.
2. After the first run, open 10-capstone/data/held-out.json. Compare H7, H8 and H9 with the original passages. Mark which errors B fixes and which it shares with A.
3. Count only paired outcomes in Wins / losses / ties. Report B’s Wilson interval with the number of questions and explain why a classroom set may differ from real traffic.

After freezing your decision, open [held-out.json](data/held-out.json). The H IDs belong to this file. Their numbers are local to the capstone. Read both versions’ mistake lists before counting improvements. A shared mistake is a tie even when neither answer is acceptable.

H7 asks about printing posters. Two words, “campus network,” overlap the network passage, but it contains no printer guidance. H8 uses “budget” in an enrollment question. H9 mentions a department in a transcript question. Compare these topics with the passages the original search could favor. B corrects H8 and H9 but leaves H7 unresolved. This is why a larger hit count can coexist with a failed release condition.

## 4. Change one condition

Simulate a missing result for H7 in B and recompute the decision without scoring the missing answer. The runner applies the change for this invocation only. Leave the source data untouched.

Suppose the missing response is exactly the item that caused the hold. Predict the new observed accuracy and the number of planned questions still lacking a result. Keep the original evidence visible.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 10 --change --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 10 --change --report
```

Open `reports/10-change-solved.html` in a second tab. Confirm **Changed input · solved.py**. Write down one value that changed and one that stayed fixed.

![Nine of nine observed answers are correct but one result is missing. The decision remains HOLD.](images/change.jpg)

*Figure 2. Losing the hardest case creates an apparent perfect score.*

**Checkpoint.** B now scores 9/9 with 0/3 failed refusals, but 1/10 results is missing and the gate still holds.

The complete A result is unchanged at 7/10. Version B now has 9/9 observed hits, one missing response out of ten planned and 0/3 failed refusals. To compare only the nine shared observations, remove H7 from A’s denominator too. A then has 7/9, while B has 9/9. The missing item was a shared mistake, so the tie count falls from eight to seven.

A missing result is an availability problem even when all observed answers are correct. Do not let the missing row erase the original H7 incident from the decision memo.

## 5. Implement your own scoring rule

Open [starter.py](starter.py) at `10-capstone/starter.py` in a text editor. Before editing, run the starter on both examples and compare it with the reference.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 10 --starter
.\.venv\Scripts\python.exe runner.py 10 --starter --change
.\.venv\Scripts\python.exe runner.py 10 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 10 --starter
python runner.py 10 --starter --change
python runner.py 10 --check
```

**Find the defect.** The starter shows identical interval endpoints, initially 90.0% to 90.0%. A fraction from ten observations is not precise enough to justify that interval. Compare your repaired bounds with the displayed result. The initial `--check` should print **Review** for at least one metric and exit with code 1. The command compares both scenarios on your machine.

Edit the body of `interval`. Preserve its name, arguments and the supplied `run` function.

1. Use `from math import sqrt`. Let `n = total`, `p = hits / n` and `z = 1.96` for the approximate 95% Wilson interval. Return `None` before dividing if n is zero.
2. Compute `scale = 1 + z**2 / n` and `center = (p + z**2 / (2*n)) / scale`. Then compute `half = z * sqrt((p*(1-p) + z**2/(4*n)) / n) / scale`.
3. Return a tuple containing the center minus the half-width and the center plus the half-width, clipped to the range 0 through 1. Keep the internal values unrounded. The report formats them as percentages.

For the complete [Wilson formula and Python implementation](solution.md), see section 3 of the solution after your first attempt. The lower and upper endpoints describe the proportion of correct selections for B.

Save the file as plain text using its original `.py` extension. Leave [solved.py](solved.py) and the other reference files unchanged.

## 6. Verify and test an extra case

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 10 --check
.\.venv\Scripts\python.exe -m pytest -q 10-capstone
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 10 --check
python -m pytest -q 10-capstone
```

The completed rule should print **Original Match** and **Changed Match** and exit with code 0. The supplied pytest tests check the reference behavior and fixtures. Open [the test file](tests/test_10.py) and find `test_interval_and_missing_row` to see one condition covered. A passing reference suite alone cannot prove your implementation works.

**If the results differ.** If a freeze check fails, restore the distributed files from a fresh ZIP. Edit only interval in 10-capstone/starter.py and leave the reference files unchanged. If the freeze check stops the evaluation, restore the distributed files from a clean extraction. Keep your new code in starter.py and your tests in a separate test file. Do not replace the expected hashes.

For a direct check of your own function, create `10-capstone/tests/test_my_rule_10.py`. Paste the entire block below and save. Each `assert` describes a result that must be true. A failing assertion identifies the specific example to inspect.

```python
from runner import load_lab

student = load_lab("10", "starter")


def test_perfect_small_sample_still_has_uncertainty():
    lower, upper = student.interval(9, 9)
    assert 0.70 < lower < 0.71
    assert abs(upper - 1) < 1e-9
    assert student.interval(0, 0) is None
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q 10-capstone/tests/test_my_rule_10.py
```

**WSL, Linux or macOS** with the environment active

```bash
python -m pytest -q 10-capstone/tests/test_my_rule_10.py
```

Expect **1 passed** from this single-file check. Try another input of your own and explain which defect your extra test would expose. If pytest reports that it found no tests, check that the filename and function both begin with `test_` and that the editor did not append `.txt`.

## 7. Run the SIU comparison separately

**Planned model work.** Two chat requests, one per version. Two Qwen4 calls run frozen prompts A and B on the same questions. Compare the live pair separately from local search. Preserve errors and resist tuning on these cases.

1. Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Check the [gateway access guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the supplied public or synthetic data.
2. Run the first command below. Enter your individual key at the hidden terminal prompt if `SIU_AI_KEY` is not already supplied privately. A hidden prompt displays no characters. Do not put the key into a command, file, screenshot or submission. The two commands may prompt separately.
3. The first command checks `/v1/models` for the four models used across the series. For this lab, identify Qwen4-35B-A3B-128K. If discovery fails, stop and record the access issue. The [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) explain the roles of the listed models.
4. Once discovery succeeds, run the second command once. Let it finish before starting another request. Use the default scenario. The offline `--change` switch and `--live` are mutually exclusive.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py --models
.\.venv\Scripts\python.exe runner.py 10 --live --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py --models
python runner.py 10 --live --report
```

After a successful run, open `reports/10-live-solved.html`. Check the **LIVE SIU** label and **Completed model calls**. Record the model IDs, response counts, elapsed times and token totals when supplied. Live values can differ from both screenshots.

The prompts use a full evidence list and the same ten question IDs. They are a separate comparison from the local selectors. One batch per version means two successful requests are necessary for a complete live pair. A gateway error, including an empty reply, can stop this exercise without a paired report. Preserve that attempt as incomplete. If you retry later, label the new pair independently.

A completed but malformed selection is a model error. For a complete live pair, report the two denominators, failures and paired outcomes exactly as observed. Never substitute one of the local selectors to fill a missing live arm.

Keep separate rows for local and live evidence. A returned answer can be wrong. A failed request gives no answer to grade. If access is unavailable, record **not run** or **API failure** as appropriate. For HTTP 401 or 403, check access privately. For 429, let active requests finish and check your allowance before another attempt.

**If a reply is empty or a call times out**, keep a row for the original attempt. Include the date, setting or version when known, planned calls, observed completions and safe error message. Some failures stop before a report is written. A previous report can still be on disk. Verify the current terminal output and file time before using it. If access is restored and a retry is appropriate, save it under a new attempt number. Never overwrite the failure with a later success.

## 8. Explain and submit

**Explain.** Write the first sentence of your memo using the decision and the failed criterion. Then explain why B’s 59.6% to 98.2% interval describes one observed proportion rather than the difference between versions. Mention that the classroom examples are selected, related questions.

**Challenge.** Draft a new question family for a future independent test. Explain why tuning on H7 would use up the current holdout.

**Turn in.** Write a release or hold memo with counts, paired changes, two examples, missing results, uncertainty, limitations and a next test. Include the function you edited, your independent test and the outcome of both checks. Label replay, simulation and live observations by source. See the [10-point rubric](README.md) and compare your attempt with the [worked solution](solution.md).

**Clean up.** Close the two local report tabs. Preserve your evidence before rerunning because each report path is reused. If you activated the environment, enter `deactivate`. In PowerShell with the explicit interpreter path, close the terminal when finished. Keep `.venv` for the next lab on the same system.

Archive the decision rule with your memo. Once a failure guides the next revision, it becomes development evidence. Propose a fresh family of questions for the next independent test.

[Previous · 09. Catch a regression in CI](../09-gate/README.md)
