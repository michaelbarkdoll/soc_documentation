# Lab 02 walkthrough · Label questions and protect the split

[Series 5](../README.md) · [Student guide](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

**Allow 60 minutes.** Label a small collection, resolve two disputed cases and detect related questions across a split.

A classmate has split ten questions into two groups of five. Two ask about the same remote connection using different wording. If the team studies one to fix a bug and later tests on the other, the final score can exaggerate how well the fix generalizes.

**Prerequisites.** Lab 01 and Python sets. Keep the frozen collection nearby. You will need a text editor, a browser and the complete Series 5 files. Record a prediction before revealing each result. Keep your notes separate from the program files.

## 1. Prepare your workspace

### Open the series folder

1. [Download the complete series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip). Extract it to a folder you can write to. Open `START-HERE.html` and choose Lab 02. The ZIP opens directly at the series level. In a Git checkout, use `API/labs/series-05-evaluation` instead.
2. Find `runner.py`, `requirements.txt` and ten numbered folders. The commands in this guide start **here**. Keep the terminal at this level while editing files inside `02-labels`.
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

**Can two differently worded questions give away the same test answer?**

- **Reference label.** The expected passage ID or NONE, chosen before running a model.
- **Development set.** Questions you can inspect while making changes.
- **Held-out set.** Questions kept aside until the design is fixed.
- **Leakage.** A test result becomes easier because related examples helped tune the design.

In 02-labels/data/questions.json, label D1 to D6 before opening labels.json. The apartment user already has a key and lives off campus. Should D2 use A1 or A2?

Work down the development rows D1 through D6 first. Use columns for question ID, family, chosen passage and a sentence explaining the choice. Use `NONE` when a paragraph merely mentions the topic. Freeze that rule in your notes before opening the four practice questions. Record one reason per practice label before looking at the supplied decisions.

## 3. Run the offline reference

Choose the block for your operating system. The first run uses the supplied local fixtures. It does not call the gateway. The terminal prints a JSON record, a structured set of names and values, and the location of a browser report.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 02 --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 02 --report
```

Open the `reports` folder. Double-click `02-original-solved.html`. Check for **OFFLINE EXERCISE** and **First run · solved.py**. If your browser shows only a file list, open `reports/02-original-solved.html` directly. The report is a static page. Use the terminal to run the next experiment.

![The six development and four practice items share no families. Two simulated labels disagree at D2 and D4.](images/original.jpg)

*Figure 1. A review disagreement and a split error measure different things.*

**Checkpoint.** The simulated reviews agree on 8/10, with four final unknowns and zero shared families.

### Read the evidence

1. Read Development / held. Six development questions and four practice questions should share no family.
2. Freeze your labeling rules, then label H1 to H4 separately. Compare all ten with 02-labels/data/labels.json, two simulated reviews with final decisions and reasons.
3. Find Review IDs. Explain why D2 needs the home passage and D4 needs NONE. Retire all four inspected practice items from future testing.

Read D1 and D2 together. The first explicitly mentions home. The second is a paraphrase about an apartment. In this exercise both users already have a key. The missing step is remote network access, covered by A1. For D4, the words “on campus” describe a location. A1 cannot tell anyone where to purchase a permit.

The two simulated reviewers agree on eight initial decisions. They differ on D2 and D4. Use each `why` entry to audit the final choice. Keep your own labels separately so a disagreement with the supplied key remains visible. The four H rows are practice questions. Seeing their labels consumes their value as unseen tests.

## 4. Change one condition

Move the apartment paraphrase D2 into the practice group while leaving D1 in development. The runner applies the change for this invocation only. Leave the source data untouched.

Draw a line between the development and practice columns of your worksheet. Move only D2 to the right. D1 remains on the left. Predict which family name should now appear in both columns.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 02 --change --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 02 --change --report
```

Open `reports/02-change-solved.html` in a second tab. Confirm **Changed input · solved.py**. Write down one value that changed and one that stayed fixed.

![The five and five split is blocked because remote appears in both groups. Agreement stays at eight of ten.](images/change.jpg)

*Figure 2. Equal group sizes can conceal a leaked paraphrase.*

**Checkpoint.** The 5 / 5 split is blocked because remote appears on both sides, even though agreement remains 8/10.

The count becomes 5 / 5. The change improves the balance of the row counts but creates overlap in the `remote` family. The two questions do not have identical text. Read **Shared families** to see which family triggers **Block**.

The reviewer votes have not changed, so agreement stays at 8/10. The program changes a copy in memory. Run the original command again to return to 6 / 4. You should recover **Ready for practice** without editing the JSON.

## 5. Implement your own scoring rule

Open [starter.py](starter.py) at `02-labels/starter.py` in a text editor. Before editing, run the starter on both examples and compare it with the reference.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 02 --starter
.\.venv\Scripts\python.exe runner.py 02 --starter --change
.\.venv\Scripts\python.exe runner.py 02 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 02 --starter
python runner.py 02 --starter --change
python runner.py 02 --check
```

**Find the defect.** The shortcut checks whether full question strings are equal. D1 and D2 use different words, so the changed starter shows no shared family and incorrectly reports that the split is ready. The initial `--check` should print **Review** for at least one metric and exit with code 1. The command compares both scenarios on your machine.

Edit the body of `shared_families`. Preserve its name, arguments and the supplied `run` function.

1. Read one row of [questions.json](data/questions.json). Identify the separate `question` and `family` fields.
2. Build a set of family names for each argument. A set stores each distinct name once, so two remote questions on one side contribute one name.
3. Return the names present in both sets. Keep the result a Python set, including when it is empty. The supplied display code sorts and formats it.

Save the file as plain text using its original `.py` extension. Leave [solved.py](solved.py) and the other reference files unchanged.

## 6. Verify and test an extra case

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 02 --check
.\.venv\Scripts\python.exe -m pytest -q 02-labels
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 02 --check
python -m pytest -q 02-labels
```

The completed rule should print **Original Match** and **Changed Match** and exit with code 0. The supplied pytest tests check the reference behavior and fixtures. Open [the test file](tests/test_02.py) and find `test_new_questions_same_family` to see one condition covered. A passing reference suite alone cannot prove your implementation works.

**If the results differ.** If the changed split looks ready, compare family names in shared_families. Exact question matching misses paraphrases. A label such as H1 refers to a question in this exercise. A label such as B2 inside the final field refers to a paragraph in the corpus. Compare like fields.

For a direct check of your own function, create `02-labels/tests/test_my_rule_02.py`. Paste the entire block below and save. Each `assert` describes a result that must be true. A failing assertion identifies the specific example to inspect.

```python
from runner import load_lab

student = load_lab("02", "starter")


def test_short_and_long_phrasings_share_a_family():
    left = [{"question": "Connect from home?", "family": "remote"}]
    right = [{"question": "Access from my flat?", "family": "remote"}]
    assert student.shared_families(left, right) == {"remote"}
    assert student.shared_families(left, []) == set()
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q 02-labels/tests/test_my_rule_02.py
```

**WSL, Linux or macOS** with the environment active

```bash
python -m pytest -q 02-labels/tests/test_my_rule_02.py
```

Expect **1 passed** from this single-file check. Try another input of your own and explain which defect your extra test would expose. If pytest reports that it found no tests, check that the filename and function both begin with `test_` and that the editor did not append `.txt`.

## 7. Run the SIU comparison separately

**Planned model work.** One Qwen4 chat request. Qwen4 sees D2 and three candidate passages without the answer key. Compare its one suggestion with A1 and document any disagreement. Keep the final label frozen.

1. Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Check the [gateway access guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the supplied public or synthetic data.
2. Run the first command below. Enter your individual key at the hidden terminal prompt if `SIU_AI_KEY` is not already supplied privately. A hidden prompt displays no characters. Do not put the key into a command, file, screenshot or submission. The two commands may prompt separately.
3. The first command checks `/v1/models` for the four models used across the series. For this lab, identify Qwen4-35B-A3B-128K. If discovery fails, stop and record the access issue. The [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) explain the roles of the listed models.
4. Once discovery succeeds, run the second command once. Let it finish before starting another request. Use the default scenario. The offline `--change` switch and `--live` are mutually exclusive.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py --models
.\.venv\Scripts\python.exe runner.py 02 --live --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py --models
python runner.py 02 --live --report
```

After a successful run, open `reports/02-live-solved.html`. Check the **LIVE SIU** label and **Completed model calls**. Record the model IDs, response counts, elapsed times and token totals when supplied. Live values can differ from both screenshots.

Read **Frozen label** and **Model suggestion** as separate judgments. The model sees the question, context and three candidate passages. A response outside the allowed IDs is malformed. If Qwen4 disagrees, quote the passage that supports your preferred label and leave the stored label unchanged.

Keep separate rows for local and live evidence. A returned answer can be wrong. A failed request gives no answer to grade. If access is unavailable, record **not run** or **API failure** as appropriate. For HTTP 401 or 403, check access privately. For 429, let active requests finish and check your allowance before another attempt.

## 8. Explain and submit

**Explain.** Can every family stay intact in a split of five and five when every family contains exactly two questions? Explain with the family sizes, then propose a feasible alternative.

**Challenge.** Repair the leak by moving D2 back. Then design a different split that keeps each family intact and includes an unknown on both sides.

**Turn in.** Give your labels, a written decision for D2 and D4, the two group sizes and the family check before and after repair. Include the function you edited, your independent test and the outcome of both checks. Label replay, simulation and live observations by source. See the [10-point rubric](README.md) and compare your attempt with the [worked solution](solution.md).

**Clean up.** Close the two local report tabs. Preserve your evidence before rerunning because each report path is reused. If you activated the environment, enter `deactivate`. In PowerShell with the explicit interpreter path, close the terminal when finished. Keep `.venv` for the next lab on the same system.

Save the family rule and retire the inspected practice items. Lab 10 uses its own held-out questions. A repeated short ID in a different lab does not mean the two files share a question.

[Previous · 01. Reproduce the knowledge assistant](../01-baseline/README.md) · [Next · 03. Score structured replies and routing](../03-routing/README.md)
