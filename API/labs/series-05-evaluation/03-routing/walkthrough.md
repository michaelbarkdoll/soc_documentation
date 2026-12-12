# Lab 03 walkthrough · Score structured replies and routing

[Series 5](../README.md) · [Student guide](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

**Allow 60 minutes.** Score the response format, numeric evidence and routing decision with separate denominators.

A campus support dashboard shows that most replies are readable. A student still receives the wrong troubleshooting code. You need separate evidence for formatting, factual accuracy and the queue that received the request.

**Prerequisites.** Python dictionaries, conditional statements and Lab 01’s passage IDs. You will need a text editor, a browser and the complete Series 5 files. Record a prediction before revealing each result. Keep your notes separate from the program files.

## 1. Prepare your workspace

### Open the series folder

1. [Download the complete series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip). Extract it to a folder you can write to. Open `START-HERE.html` and choose Lab 03. The ZIP opens directly at the series level. In a Git checkout, use `API/labs/series-05-evaluation` instead.
2. Find `runner.py`, `requirements.txt` and ten numbered folders. The commands in this guide start **here**. Keep the terminal at this level while editing files inside `03-routing`.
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

**What can go wrong after a JSON reply parses successfully?**

- **JSON.** A text format for data. The number 429 differs from the string “429”.
- **Contract.** The required fields and types. Here the only key is status, with an HTTP integer or null.
- **Routing.** Choosing which service queue should handle a question.
- **Denominator.** The number of eligible examples in a fraction.

Open 03-routing/data/cases.json. Q4 returns 429 as an integer. Read C1 in the bundled corpus. Which check should fail?

Draw a grid with one row for each Q ID. Use five columns called chat returned, valid JSON, contract, correct claim and correct route. For Q7, decide which cells should remain unavailable. Do this before you add up any column.

## 3. Run the offline reference

Choose the block for your operating system. The first run uses the supplied local fixtures. It does not call the gateway. The terminal prints a JSON record, a structured set of names and values, and the location of a browser report.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 03 --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 03 --report
```

Open the `reports` folder. Double-click `03-original-solved.html`. Check for **OFFLINE EXERCISE** and **First run · solved.py**. If your browser shows only a file list, open `reports/03-original-solved.html` directly. The report is a static page. Use the terminal to run the next experiment.

![The offline report shows 5/6 valid JSON, 1/4 correct codes, 6/7 correct routes and one failed chat request.](images/original.jpg)

*Figure 1. A readable number can still contradict its source.*

**Checkpoint.** The replay gives 5/6 valid JSON, 4/6 contracts, 1/4 correct codes and 6/7 correct routes, with one chat failure.

### Read the evidence

1. Read Valid JSON and Status contract. Q5 quotes its number and Q6 has a trailing comma.
2. Find Chat API failures. Q7 has no chat reply, but it does have a route. Count its route only.
3. For Correct codes, use Q1, Q4, Q5 and Q6. Q2 and Q3 require null, so they belong only in the broader claim score.

In [cases.json](data/cases.json), `reply` is text containing the model’s output. The backslashes before quotes are how JSON stores a string inside a file. Look at the value inside that string. Q1 carries an integer. Q5 carries a quoted string. Q6 has a trailing comma. These fail different checks.

Q2 and Q3 require `null` because no numeric code is supported. Python represents it as `None`. A correct absence earns credit in **All claims incl. null**. The four questions that require a number and received a chat reply form the denominator of **Correct codes**. Q7’s chat call failed, yet its route decision still exists. Count all seven routes.

## 4. Change one condition

Correct only the Q4 claim from 429 to 400, the response for unsupported medium reasoning effort in C1. The runner applies the change for this invocation only. Leave the source data untouched.

Circle Q4. Its proposed queue is models. Its answer says 429, but C1 says unsupported medium effort gives HTTP 400. Write down the two metrics you expect to change when only that number is repaired.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 03 --change --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 03 --change --report
```

Open `reports/03-change-solved.html` in a second tab. Confirm **Changed input · solved.py**. Write down one value that changed and one that stayed fixed.

![After fixing Q4, two of four codes and four of six total claims pass. Six of seven routes remain correct.](images/change.jpg)

*Figure 2. Correcting one claim leaves routing and syntax unchanged.*

**Checkpoint.** Correct codes rise to 2/4 and all claims to 4/6. Syntax stays at 5/6 and routing at 6/7.

Changing 429 to 400 fixes one numeric answer and therefore one overall claim. It does not improve syntax or the contract because the original answer already contained one valid integer. Correct routes stay at 6/7 because the route for Q4 was already right.

Look at Q3 to find the routing miss. The router chose the network queue even though the question concerns parking. Its empty numeric claim is valid. One case can pass extraction and fail routing.

## 5. Implement your own scoring rule

Open [starter.py](starter.py) at `03-routing/starter.py` in a text editor. Before editing, run the starter on both examples and compare it with the reference.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 03 --starter
.\.venv\Scripts\python.exe runner.py 03 --starter --change
.\.venv\Scripts\python.exe runner.py 03 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 03 --starter
python runner.py 03 --starter --change
python runner.py 03 --check
```

**Find the defect.** The original starter counts 2/4 codes as correct because it accepts any integer. It can match the changed example by accident. Compare the original and changed results before deciding whether your repair worked. The initial `--check` should print **Review** for at least one metric and exit with code 1. The command compares both scenarios on your machine.

Edit the body of `status_ok`. Preserve its name, arguments and the supplied `run` function.

1. Edit only `status_ok(value, expected)`. The supplied parser already handles trailing commas, duplicate fields and the allowed integer range.
2. When the evidence supports no number, require Python `None`. An empty string and zero have different meanings.
3. For a numeric reference, require the integer type and equality to the reference. Avoid converting strings to integers because a quoted number violates the task.

Save the file as plain text using its original `.py` extension. Leave [solved.py](solved.py) and the other reference files unchanged.

## 6. Verify and test an extra case

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 03 --check
.\.venv\Scripts\python.exe -m pytest -q 03-routing
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 03 --check
python -m pytest -q 03-routing
```

The completed rule should print **Original Match** and **Changed Match** and exit with code 0. The supplied pytest tests check the reference behavior and fixtures. Open [the test file](tests/test_03.py) and find `test_counts_do_not_conflate_missing_and_wrong` to see one condition covered. A passing reference suite alone cannot prove your implementation works.

**If the results differ.** If Q5 passes, check the value type before any conversion. If you get seven chat replies, remove the failed request from that denominator. If a reply looks valid in the outer JSON file, inspect the text under reply. The file can be valid even when its stored model response is malformed.

For a direct check of your own function, create `03-routing/tests/test_my_rule_03.py`. Paste the entire block below and save. Each `assert` describes a result that must be true. A failing assertion identifies the specific example to inspect.

```python
from runner import load_lab

student = load_lab("03", "starter")


def test_wrong_integer_and_missing_code():
    assert student.status_ok(400, 400)
    assert not student.status_ok(429, 400)
    assert not student.status_ok("400", 400)
    assert student.status_ok(None, None)
    assert not student.status_ok(400, None)
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q 03-routing/tests/test_my_rule_03.py
```

**WSL, Linux or macOS** with the environment active

```bash
python -m pytest -q 03-routing/tests/test_my_rule_03.py
```

Expect **1 passed** from this single-file check. Try another input of your own and explain which defect your extra test would expose. If pytest reports that it found no tests, check that the filename and function both begin with `test_` and that the editor did not append `.txt`.

## 7. Run the SIU comparison separately

**Planned model work.** One routing request and one chat request. D3-Nano routes Q1. Qwen4 extracts a status from E1. Look for limits and the integer 429. Score the two outputs separately from replay.

1. Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Check the [gateway access guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the supplied public or synthetic data.
2. Run the first command below. Enter your individual key at the hidden terminal prompt if `SIU_AI_KEY` is not already supplied privately. A hidden prompt displays no characters. Do not put the key into a command, file, screenshot or submission. The two commands may prompt separately.
3. The first command checks `/v1/models` for the four models used across the series. For this lab, identify D3-Nano and Qwen4-35B-A3B-128K. If discovery fails, stop and record the access issue. The [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) explain the roles of the listed models.
4. Once discovery succeeds, run the second command once. Let it finish before starting another request. Use the default scenario. The offline `--change` switch and `--live` are mutually exclusive.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py --models
.\.venv\Scripts\python.exe runner.py 03 --live --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py --models
python runner.py 03 --live --report
```

After a successful run, open `reports/03-live-solved.html`. Check the **LIVE SIU** label and **Completed model calls**. Record the model IDs, response counts, elapsed times and token totals when supplied. Live values can differ from both screenshots.

Use **Focus** to check Q1’s expected code and queue. Read **Observed route** for the D3-Nano result. Qwen4 supplies the separate JSON reply. If the command stops because one service is unavailable, report the incomplete trial and keep the two successful-response fractions from the offline exercise separate.

Keep separate rows for local and live evidence. A returned answer can be wrong. A failed request gives no answer to grade. If access is unavailable, record **not run** or **API failure** as appropriate. For HTTP 401 or 403, check access privately. For 429, let active requests finish and check your allowance before another attempt.

## 8. Explain and submit

**Explain.** If the router were repaired for Q3 while every reply stayed fixed, which fraction would improve? Explain why Q7 cannot be turned into a correct code by treating a missing response as null.

**Challenge.** Replace Q4 with a duplicate status key. Can a syntactically readable object violate the contract even when the last number is correct?

**Turn in.** Provide four fractions, a short explanation of Q4 and Q7, and a new test for a misleading number. Include the function you edited, your independent test and the outcome of both checks. Label replay, simulation and live observations by source. See the [10-point rubric](README.md) and compare your attempt with the [worked solution](solution.md).

**Clean up.** Close the two local report tabs. Preserve your evidence before rerunning because each report path is reused. If you activated the environment, enter `deactivate`. In PowerShell with the explicit interpreter path, close the terminal when finished. Keep `.venv` for the next lab on the same system.

Keep your list of eligible rows for each metric. Lab 04 will require a different exclusion rule for questions with no relevant passage.

[Previous · 02. Label questions and protect the split](../02-labels/README.md) · [Next · 04. Measure retrieval before and after reranking](../04-retrieval/README.md)
