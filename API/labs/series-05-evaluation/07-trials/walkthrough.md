# Lab 07 walkthrough · Compare reasoning efforts

[Series 5](../README.md) · [Student guide](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

**Allow 75 minutes.** Pair repeated questions across low, high and xhigh and report accuracy, token use and latency.

A teammate recommends the most intensive reasoning effort after one successful call. To compare fairly, give every setting the same two questions in the same trial blocks and account for missing responses.

**Prerequisites.** Lab 06, Python loops, fractions and the ability to group records by an ID. You will need a text editor, a browser and the complete Series 5 files. Record a prediction before revealing each result. Keep your notes separate from the program files.

## 1. Prepare your workspace

### Open the series folder

1. [Download the complete series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip). Extract it to a folder you can write to. Open `START-HERE.html` and choose Lab 07. The ZIP opens directly at the series level. In a Git checkout, use `API/labs/series-05-evaluation` instead.
2. Find `runner.py`, `requirements.txt` and ten numbered folders. The commands in this guide start **here**. Keep the terminal at this level while editing files inside `07-trials`.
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

**Does a slower reasoning setting improve the same answers every time?**

- **Block.** One repetition using all three settings on the same two questions.
- **Token.** A text unit counted by the model. The report totals tokens across paired calls.
- **Latency.** Elapsed seconds per request, summarized here by the median.
- **Pairing.** Comparing settings on identical completed blocks.

If one xhigh call times out, should the other settings keep their extra observations?

Make a six-row table with columns for block, effort, T1, T2, returned, tokens and seconds. The two questions travel together in one request. Write down both the number of requests per setting and the number of answer decisions per setting.

## 3. Run the offline reference

Choose the block for your operating system. The first run uses the supplied local fixtures. It does not call the gateway. The terminal prints a JSON record, a structured set of names and values, and the location of a browser report.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 07 --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 07 --report
```

Open the `reports` folder. Double-click `07-original-solved.html`. Check for **OFFLINE EXERCISE** and **First run · solved.py**. If your browser shows only a file list, open `reports/07-original-solved.html` directly. The report is a static page. Use the terminal to run the next experiment.

![Two complete blocks give low two hits, high four and xhigh three, each out of four answers.](images/original.jpg)

*Figure 1. All three efforts see the same questions twice.*

**Checkpoint.** Across 2 blocks, low scores 2/4, high 4/4 and xhigh 3/4, using 240, 650 and 1,020 tokens.

### Read the evidence

1. Open 07-trials/data/questions.json. T1 needs A1. T2 needs NONE. In data/trials.json under the same folder, underline the settings in each block.
2. Read low, high and xhigh in order. Each row lists correct answers, total tokens and median seconds for matched calls.
3. For low, add 115 and 125 tokens. Average the two middle times, 1.0 and 1.4 seconds, to check the median.

In the [first block](data/trials.json), low chooses A2 for T1 and NONE for T2. That gives it one of two answers. In block two it selects A1 twice. Again, only one answer is correct. Add the hits over both blocks to obtain 2/4. Two calls produced four graded selections.

The median is the middle value after sorting. With two observations, average the middle pair. For high the times are 2.4 and 2.8 seconds, so the median request time is 2.6 seconds. Tokens are totals across paired calls. Avoid dividing time by the answer count or interpreting tokens as a price.

## 4. Change one condition

Replace the second xhigh reply with a simulated timeout and recalculate the paired sample. The runner applies the change for this invocation only. Leave the source data untouched.

Strike out the second xhigh request on the worksheet. Mark which low and high observations no longer have an xhigh partner. Keep those successful calls in your availability record.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 07 --change --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 07 --change --report
```

Open `reports/07-change-solved.html` in a second tab. Confirm **Changed input · solved.py**. Write down one value that changed and one that stayed fixed.

![One API failure leaves five responses but only one block. Low scores one of two and both other settings two of two.](images/change.jpg)

*Figure 2. One missing call removes three settings from the second comparison.*

**Checkpoint.** Five calls return, but only 1/2 blocks is complete. Each effort now has two scored answers, with 1, 2 and 2 hits.

There are five returned calls, one simulated failure and just one complete block. Block one contributes all the evidence in the three effort rows. The missing call affects both of its questions. It is still **one** API failure.

A wrong ID inside a completed call stays in the accuracy denominator. Dropping a poor answer because it hurts a score would bias the comparison. Missing token usage appears as `n/a` rather than zero.

## 5. Implement your own scoring rule

Open [starter.py](starter.py) at `07-trials/starter.py` in a text editor. Before editing, run the starter on both examples and compare it with the reference.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 07 --starter
.\.venv\Scripts\python.exe runner.py 07 --starter --change
.\.venv\Scripts\python.exe runner.py 07 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 07 --starter
python runner.py 07 --starter --change
python runner.py 07 --check
```

**Find the defect.** The changed starter reports four scored answers for low and high but only two for xhigh. The first run passes because no block is missing a call. The changed run is the diagnostic one. The initial `--check` should print **Review** for at least one metric and exit with code 1. The command compares both scenarios on your machine.

Edit the body of `paired`. Preserve its name, arguments and the supplied `run` function.

1. Build one group for each `block` number. Within a group, use `effort` as the key. Reject unrecognized or duplicate levels.
2. Require low, high and xhigh in the group. A row with a truthy `error` field invalidates its entire block for the matched table.
3. Return the retained rows in block order and the same low, high, xhigh order within each group. Never inspect the answer key to decide whether a row stays.

Save the file as plain text using its original `.py` extension. Leave [solved.py](solved.py) and the other reference files unchanged.

## 6. Verify and test an extra case

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 07 --check
.\.venv\Scripts\python.exe -m pytest -q 07-trials
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 07 --check
python -m pytest -q 07-trials
```

The completed rule should print **Original Match** and **Changed Match** and exit with code 0. The supplied pytest tests check the reference behavior and fixtures. Open [the test file](tests/test_07.py) and find `test_failure_changes_every_denominator` to see one condition covered. A passing reference suite alone cannot prove your implementation works.

**If the results differ.** If low still shows four answers after the timeout, change paired in 07-trials/starter.py to exclude the whole incomplete block. If you see fewer than three rows in a block, check for duplicate effort names and missing calls. Replacing xhigh with medium is outside the supported settings.

For a direct check of your own function, create `07-trials/tests/test_my_rule_07.py`. Paste the entire block below and save. Each `assert` describes a result that must be true. A failing assertion identifies the specific example to inspect.

```python
from runner import load_lab

student = load_lab("07", "starter")


def test_timeout_removes_the_whole_block():
    levels = ("low", "high", "xhigh")
    rows = [{"block": b, "effort": e} for b in (1, 2) for e in levels]
    rows[-1]["error"] = "simulated timeout"
    kept = student.paired(rows)
    assert [row["effort"] for row in kept] == list(levels)
    assert all(row["block"] == 1 for row in kept)
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q 07-trials/tests/test_my_rule_07.py
```

**WSL, Linux or macOS** with the environment active

```bash
python -m pytest -q 07-trials/tests/test_my_rule_07.py
```

Expect **1 passed** from this single-file check. Try another input of your own and explain which defect your extra test would expose. If pytest reports that it found no tests, check that the filename and function both begin with `test_` and that the editor did not append `.txt`.

## 7. Run the SIU comparison separately

**Planned model work.** Six chat requests, in sequence. Six serial Qwen4 calls repeat both questions twice at low, high and xhigh. Reverse the setting order in block two. Report actual paired scores, tokens, times and failures separately.

1. Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Check the [gateway access guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the supplied public or synthetic data.
2. Run the first command below. Enter your individual key at the hidden terminal prompt if `SIU_AI_KEY` is not already supplied privately. A hidden prompt displays no characters. Do not put the key into a command, file, screenshot or submission. The two commands may prompt separately.
3. The first command checks `/v1/models` for the four models used across the series. For this lab, identify Qwen4-35B-A3B-128K. If discovery fails, stop and record the access issue. The [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) explain the roles of the listed models.
4. Once discovery succeeds, run the second command once. Let it finish before starting another request. Use the default scenario. The offline `--change` switch and `--live` are mutually exclusive.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py --models
.\.venv\Scripts\python.exe runner.py 07 --live --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py --models
python runner.py 07 --live --report
```

After a successful run, open `reports/07-live-solved.html`. Check the **LIVE SIU** label and **Completed model calls**. Record the model IDs, response counts, elapsed times and token totals when supplied. Live values can differ from both screenshots.

The first three requests use low, high, xhigh. The next three reverse that order. Six requests constitute a complete planned attempt. Inspect **API errors**, **Responses** and **Paired blocks** before reading scores. A process that exits normally may still report an empty reply and an incomplete block through its API error count.

**Why can the counts differ?** The gateway can return HTTP 200 with timing and token information but no answer. That request can appear in **Completed model calls**. Count usable replies from **Responses**. In the first WSL trial, 5/6 replies arrived and only 1/2 blocks was complete. Each setting therefore had two scored answers. The retry had four scored answers per setting. Keep those attempts on separate lines.

If no block is complete, write “no paired observations.” Keep all six attempted calls in the availability count. A new run is a separate six-call experiment. Never merge a successful retry with a different attempt to fill gaps.

Keep separate rows for local and live evidence. A returned answer can be wrong. A failed request gives no answer to grade. If access is unavailable, record **not run** or **API failure** as appropriate. For HTTP 401 or 403, check access privately. For 429, let active requests finish and check your allowance before another attempt.

**If a reply is empty or a call times out**, keep a row for the original attempt. Include the date, setting or version when known, planned calls, observed completions and safe error message. Some failures stop before a report is written. A previous report can still be on disk. Verify the current terminal output and file time before using it. If access is restored and a retry is appropriate, save it under a new attempt number. Never overwrite the failure with a later success.

## 8. Explain and submit

**Explain.** With one matched block remaining, could a single corrected selection reverse your ranking? Distinguish two repeated questions from four independent questions.

**Challenge.** Compute the high versus low gain per 100 additional tokens and explain why two repeated prompts cannot establish a general winner.

**Turn in.** Submit both paired tables, availability, one hand calculation and a cautious recommendation for the next trial. Include the function you edited, your independent test and the outcome of both checks. Label replay, simulation and live observations by source. See the [10-point rubric](README.md) and compare your attempt with the [worked solution](solution.md).

**Clean up.** Close the two local report tabs. Preserve your evidence before rerunning because each report path is reused. If you activated the environment, enter `deactivate`. In PowerShell with the explicit interpreter path, close the terminal when finished. Keep `.venv` for the next lab on the same system.

Keep the matched counts, model ID and setting order. In Lab 08 you will choose which parts of an evaluation can be recorded without retaining prompts.

[Previous · 06. Calibrate a Qwen4 judge](../06-judge/README.md) · [Next · 08. Trace a decision in MLflow](../08-tracking/README.md)
