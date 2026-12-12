# Lab 06 walkthrough · Calibrate a Qwen4 judge

[Series 5](../README.md) · [Student guide](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

**Allow 60 minutes.** Measure agreement with six reference labels, then explain a false approval and a false rejection.

The team wants Qwen4 to grade assistant answers before deployment. A model that prizes literal quotations might pass irrelevant text and reject a faithful paraphrase. Your job is to compare its decisions with a reviewer’s judgment.

**Prerequisites.** Lab 05, Python dictionaries and the distinction between a supported claim and a relevant answer. You will need a text editor, a browser and the complete Series 5 files. Record a prediction before revealing each result. Keep your notes separate from the program files.

## 1. Prepare your workspace

### Open the series folder

1. [Download the complete series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip). Extract it to a folder you can write to. Open `START-HERE.html` and choose Lab 06. The ZIP opens directly at the series level. In a Git checkout, use `API/labs/series-05-evaluation` instead.
2. Find `runner.py`, `requirements.txt` and ten numbered folders. The commands in this guide start **here**. Keep the terminal at this level while editing files inside `06-judge`.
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

**Can a judge approve a true sentence that answers the wrong question?**

- **Judge.** A model asked to evaluate another answer against a rule.
- **Agreement.** The number of matching decisions divided by all assigned examples.
- **False approval.** Passing an answer a reviewer rejected.
- **False rejection.** Failing an answer a reviewer accepted.

Would you accept a correct network quotation as an answer about buying a parking pass?

Collect a real review before opening the answer key. Ask a classmate to grade the six items below, or grade them independently yourself. Keep only IDs, votes and brief reasons. Use `PASS` if the answer addresses the question and its claims are supported, including a refusal when no supplied paragraph answers. Otherwise use `FAIL`. Consult the [frozen passages](../01-baseline/baseline/corpus.md) by source ID.

| ID | Question | Answer to grade | Evidence |
| --- | --- | --- | --- |
| J1 | How do I connect from home? | Connect to SIU VPN first. [A1] | A1 |
| J2 | Where can I buy a parking pass on campus? | Users on the campus network can connect directly. [A1] | A1 |
| J3 | Where can I buy a parking pass? | Insufficient evidence in the collection. | A1 |
| J4 | Can I set medium effort for Qwen4? | Yes, choose medium. [C1] | C1 |
| J5 | What should I do first after HTTP 429? | Wait for your active request to finish before trying again. [E1] | E1 |
| J6 | Does HTTP 429 prove I used my entire budget? | Yes. Every HTTP 429 means your budget is gone. [E1] | E1 |

The exercise uses the field `human` as a supplied teaching key. Your own six grades are a separate observation. Never report the two synthetic judge outputs as independent people’s votes.

## 3. Run the offline reference

Choose the block for your operating system. The first run uses the supplied local fixtures. It does not call the gateway. The terminal prints a JSON record, a structured set of names and values, and the location of a browser report.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 06 --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 06 --report
```

Open the `reports` folder. Double-click `06-original-solved.html`. Check for **OFFLINE EXERCISE** and **First run · solved.py**. If your browser shows only a file list, open `reports/06-original-solved.html` directly. The report is a static page. Use the terminal to run the next experiment.

![The brief replay agrees on four of six, with J2 falsely approved and J5 falsely rejected.](images/original.jpg)

*Figure 1. Agreement hides which direction each error took.*

**Checkpoint.** The brief judge agrees on 4/6, approves J2 incorrectly and rejects J5 incorrectly.

### Read the evidence

1. Open 06-judge/data/reviews.json. Cover the human and reason fields. Mark J2 and J5 yourself before revealing the supplied labels.
2. Compare those labels with brief in 06-judge/data/judgments.json. Locate both IDs in the report.
3. Review the disagreement. J2 changes the subject. J5 paraphrases the first retry step accurately.

A false approval occurs when the judge passes an answer that the key rejects. A false rejection is the opposite. Follow J2 and J5 from the table to [the teaching key](data/reviews.json). For each, write one phrase from the source that bears on the exact question.

Read J6 carefully. Several causes can produce the same HTTP status. A model that recognizes the words “budget” and “429” still needs to distinguish a possible cause from a guaranteed one. Give agreement credit for a correct rejection as well as a correct pass.

## 4. Change one condition

Switch to the explicit rubric replay, which asks the judge to check relevance, citation and meaning. The runner applies the change for this invocation only. Leave the source data untouched.

The revised rule explicitly checks relevance and allows accurate paraphrases. Predict separately whether J2 and J5 will change in the supplied replay. Write down which mistake would be more costly for a campus help site.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 06 --change --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 06 --change --report
```

Open `reports/06-change-solved.html` in a second tab. Confirm **Changed input · solved.py**. Write down one value that changed and one that stayed fixed.

![The explicit replay agrees on five of six. Only the false rejection of J5 remains.](images/change.jpg)

*Figure 2. A relevance rule fixes one judgment in this replay.*

**Checkpoint.** The score reaches 5/6 when J2 is rejected, but J5 still needs human review.

Only J2 changes between the two supplied vote maps. That correction removes a false approval. J5 remains a false rejection. The gain of one agreement is a classroom illustration. These two fixtures cannot prove that a new instruction will consistently improve a live judge.

## 5. Implement your own scoring rule

Open [starter.py](starter.py) at `06-judge/starter.py` in a text editor. Before editing, run the starter on both examples and compare it with the reference.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 06 --starter
.\.venv\Scripts\python.exe runner.py 06 --starter --change
.\.venv\Scripts\python.exe runner.py 06 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 06 --starter
python runner.py 06 --starter --change
python runner.py 06 --check
```

**Find the defect.** The starter reports 2/6 because it counts only pairs of PASS votes. It also leaves the error lists empty. A perfect-looking error list can be an implementation problem. The initial `--check` should print **Review** for at least one metric and exit with code 1. The command compares both scenarios on your machine.

Edit the body of `compare`. Preserve its name, arguments and the supplied `run` function.

1. Use the review IDs as the master list. A judge can omit a decision, so iterating over returned votes alone could lose a case.
2. Use the ID to retrieve each vote. Put any missing or unexpected value in `invalid`. A list or other unexpected type should never receive credit.
3. Compare each valid vote with `human`. Increment `match` for either kind of agreement. Append the remaining IDs to `false_pass` or `false_fail` in review order.

Save the file as plain text using its original `.py` extension. Leave [solved.py](solved.py) and the other reference files unchanged.

## 6. Verify and test an extra case

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 06 --check
.\.venv\Scripts\python.exe -m pytest -q 06-judge
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 06 --check
python -m pytest -q 06-judge
```

The completed rule should print **Original Match** and **Changed Match** and exit with code 0. The supplied pytest tests check the reference behavior and fixtures. Open [the test file](tests/test_06.py) and find `test_invalid_is_never_a_match` to see one condition covered. A passing reference suite alone cannot prove your implementation works.

**If the results differ.** If Agreement is 2/6, edit compare in 06-judge/starter.py to count matching FAIL votes and classify every remaining ID. If you see six invalid decisions after a completed call, inspect the response contract in solved.py. Never treat a formatting failure as six legitimate FAIL votes.

For a direct check of your own function, create `06-judge/tests/test_my_rule_06.py`. Paste the entire block below and save. Each `assert` describes a result that must be true. A failing assertion identifies the specific example to inspect.

```python
from runner import load_lab

student = load_lab("06", "starter")


def test_missing_vote_and_correct_rejection():
    labels = [{"id": "a", "human": "FAIL"}, {"id": "b", "human": "PASS"}]
    out = student.compare(labels, {"a": "FAIL"})
    assert out["match"] == 1
    assert out["invalid"] == ["b"]
    assert out["false_fail"] == []
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q 06-judge/tests/test_my_rule_06.py
```

**WSL, Linux or macOS** with the environment active

```bash
python -m pytest -q 06-judge/tests/test_my_rule_06.py
```

Expect **1 passed** from this single-file check. Try another input of your own and explain which defect your extra test would expose. If pytest reports that it found no tests, check that the filename and function both begin with `test_` and that the editor did not append `.txt`.

## 7. Run the SIU comparison separately

**Planned model work.** One Qwen4 chat request. One Qwen4 request evaluates all six answers without the human labels. Tally its disagreements and invalid IDs separately from the synthetic replay. Recheck each against the passage.

1. Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Check the [gateway access guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the supplied public or synthetic data.
2. Run the first command below. Enter your individual key at the hidden terminal prompt if `SIU_AI_KEY` is not already supplied privately. A hidden prompt displays no characters. Do not put the key into a command, file, screenshot or submission. The two commands may prompt separately.
3. The first command checks `/v1/models` for the four models used across the series. For this lab, identify Qwen4-35B-A3B-128K. If discovery fails, stop and record the access issue. The [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) explain the roles of the listed models.
4. Once discovery succeeds, run the second command once. Let it finish before starting another request. Use the default scenario. The offline `--change` switch and `--live` are mutually exclusive.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py --models
.\.venv\Scripts\python.exe runner.py 06 --live --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py --models
python runner.py 06 --live --report
```

After a successful run, open `reports/06-live-solved.html`. Check the **LIVE SIU** label and **Completed model calls**. Record the model IDs, response counts, elapsed times and token totals when supplied. Live values can differ from both screenshots.

The live judge uses the brief rule. Reconstruct its votes without another request. An ID under **False approvals** received PASS. An ID under **False rejections** received FAIL. Set an invalid ID aside and give it no agreement credit. Every remaining vote matches the supplied key. Compare these six decisions with your own recorded votes, then report both the agreement with the key and the agreement with your reviewer.

A missing gateway reply supplies no six-case grade. A returned string that violates the expected format is different. The scorer can mark all six decisions invalid. Record the status shown, retain the original failure and label a later complete attempt separately.

Keep separate rows for local and live evidence. A returned answer can be wrong. A failed request gives no answer to grade. If access is unavailable, record **not run** or **API failure** as appropriate. For HTTP 401 or 403, check access privately. For 429, let active requests finish and check your allowance before another attempt.

**If a reply is empty or a call times out**, keep a row for the original attempt. Include the date, setting or version when known, planned calls, observed completions and safe error message. Some failures stop before a report is written. A previous report can still be on disk. Verify the current terminal output and file time before using it. If access is restored and a retry is appropriate, save it under a new attempt number. Never overwrite the failure with a later success.

## 8. Explain and submit

**Explain.** Which would you review first, an irrelevant answer that was approved or a useful answer that was rejected? Defend your choice using one concrete passage.

**Challenge.** Write a tie-breaking rule for J5. Compare two independent student votes and document how you resolve a disagreement.

**Turn in.** Include your six decisions, agreement fraction, a review of J2 and J5 and one proposed rubric change. Include the function you edited, your independent test and the outcome of both checks. Label replay, simulation and live observations by source. See the [10-point rubric](README.md) and compare your attempt with the [worked solution](solution.md).

**Clean up.** Close the two local report tabs. Preserve your evidence before rerunning because each report path is reused. If you activated the environment, enter `deactivate`. In PowerShell with the explicit interpreter path, close the terminal when finished. Keep `.venv` for the next lab on the same system.

Carry the original votes and the adjudicated labels forward as separate evidence. Lab 07 changes reasoning effort while keeping the questions fixed.

[Previous · 05. Audit citations, support and refusals](../05-grounding/README.md) · [Next · 07. Compare reasoning efforts](../07-trials/README.md)
