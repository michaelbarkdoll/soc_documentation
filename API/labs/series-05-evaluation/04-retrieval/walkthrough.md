# Lab 04 walkthrough · Measure retrieval before and after reranking

[Series 5](../README.md) · [Student guide](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

**Allow 65 minutes.** Calculate recall at two cutoffs and mean reciprocal rank on the same answerable questions.

The search team proposes a second model that sorts the initial shortlist. You must decide whether it moves a useful passage closer to the top and whether it can repair a miss from the first search.

**Prerequisites.** Python lists, indexing, fractions and the passage IDs from Lab 01. You will need a text editor, a browser and the complete Series 5 files. Record a prediction before revealing each result. Keep your notes separate from the program files.

## 1. Prepare your workspace

### Open the series folder

1. [Download the complete series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip). Extract it to a folder you can write to. Open `START-HERE.html` and choose Lab 04. The ZIP opens directly at the series level. In a Git checkout, use `API/labs/series-05-evaluation` instead.
2. Find `runner.py`, `requirements.txt` and ten numbered folders. The commands in this guide start **here**. Keep the terminal at this level while editing files inside `04-retrieval`.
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

**Can a second ranking stage recover evidence that never reached it?**

- **Shortlist.** The four passages retained after initial retrieval.
- **Reranking.** Sorting those same candidates again for relevance.
- **Recall at k.** With one target per question, the share of answerable questions whose target appears in the first k positions.
- **Mean reciprocal rank (MRR).** Average of 1 divided by the correct position, using zero for a miss.

Find R1 in 04-retrieval/data/rankings.json. If A1 moves from second to first, what happens to recall at one and at two?

Draw four boxes for R1. Copy A2, A1, B1, B2 into the boxes and number them 0, 1, 2, 3. Write the target A1 above the boxes. Predict how many positions a reader must inspect to find it.

## 3. Run the offline reference

Choose the block for your operating system. The first run uses the supplied local fixtures. It does not call the gateway. The terminal prints a JSON record, a structured set of names and values, and the location of a browser report.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 04 --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 04 --report
```

Open the `reports` folder. Double-click `04-original-solved.html`. Check for **OFFLINE EXERCISE** and **First run · solved.py**. If your browser shows only a file list, open `reports/04-original-solved.html` directly. The report is a static page. Use the terminal to run the next experiment.

![At cutoff one the hit count rises from one to two of four. R1 moves A1 from second to first.](images/original.jpg)

*Figure 1. One apartment question illustrates how rank changes credit.*

**Checkpoint.** Synthetic recall at one rises from 1/4 to 2/4, and MRR over four positions rises from 0.4375 to 0.6250.

### Read the evidence

1. Read R1 before. The target A1 starts second. Its reciprocal rank is 1/2.
2. Use indices 1, 0, 3, 2 on that list, starting at zero. Check R1 after. The first result now earns 1.
3. Track R2 to R4. Count the missing R4 target as zero. Exclude R5 because a parking question has no relevant passage.

Follow `indices` in [rankings.json](data/rankings.json) from left to right. The first number, 1, refers to the second original box. That box contains A1. The next number, 0, places A2 second. Apply the remaining two numbers to the **original** boxes. You should obtain A1, A2, B2, B1.

R1 earns 1/2 before and 1 after. R2 moves its target in the opposite direction. R3 moves E1 from fourth to first. R4 has no C1 anywhere on the shortlist. Count a zero for R4 because the collection does have an answer. R5 is different. There is no correct passage for a parking pass, so exclude it from these retrieval metrics.

## 4. Change one condition

Raise the recall cutoff from one to two while keeping both candidate orders fixed. The runner applies the change for this invocation only. Leave the source data untouched.

Keep the original and reordered lists on your worksheet. Draw a line after position two on both lists. Mark a hit whenever the true target is in the first two boxes.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 04 --change --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 04 --change --report
```

Open `reports/04-change-solved.html` in a second tab. Confirm **Changed input · solved.py**. Write down one value that changed and one that stayed fixed.

![At cutoff two recall rises from two to three of four. The mean reciprocal ranks remain 0.4375 and 0.6250.](images/change.jpg)

*Figure 2. A larger cutoff changes recall without changing the lists.*

**Checkpoint.** Recall at two rises from 2/4 to 3/4. MRR stays at 0.4375 before and 0.6250 after because it still uses all four positions.

At cutoff two, R1 and R2 count before reordering. R3 joins them afterward. R4 remains a miss. Compare **R1 before** and **R1 after** across the two reports. Their contents stay fixed.

MRR at four uses 1/2, 1, 1/4 and 0 before, then 1, 1/2, 1 and 0 after. Divide each sum by four, including the missing target. Moving the recall cutoff changes neither sum.

## 5. Implement your own scoring rule

Open [starter.py](starter.py) at `04-retrieval/starter.py` in a text editor. Before editing, run the starter on both examples and compare it with the reference.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 04 --starter
.\.venv\Scripts\python.exe runner.py 04 --starter --change
.\.venv\Scripts\python.exe runner.py 04 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 04 --starter
python runner.py 04 --starter --change
python runner.py 04 --check
```

**Find the defect.** The starter grants credit only for first position. Its MRR values of 0.2500 and 0.5000 are just the first-position hit rates. R1’s original second place should still contribute half a point. The initial `--check` should print **Review** for at least one metric and exit with code 1. The command compares both scenarios on your machine.

Edit the body of `reciprocal_rank`. Preserve its name, arguments and the supplied `run` function.

1. Handle a target that does not occur in the order. Return zero for this question.
2. Find the first occurrence of a present target. Python list indices start at zero. Add one to obtain its rank.
3. Return the reciprocal of that rank. The scoring function receives the whole list, even during the changed recall calculation.

Save the file as plain text using its original `.py` extension. Leave [solved.py](solved.py) and the other reference files unchanged.

## 6. Verify and test an extra case

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 04 --check
.\.venv\Scripts\python.exe -m pytest -q 04-retrieval
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 04 --check
python -m pytest -q 04-retrieval
```

The completed rule should print **Original Match** and **Changed Match** and exit with code 0. The supplied pytest tests check the reference behavior and fixtures. Open [the test file](tests/test_04.py) and find `test_same_questions_at_all_cutoffs` to see one condition covered. A passing reference suite alone cannot prove your implementation works.

**If the results differ.** If MRR becomes 1.0 after ranking, include misses as zero and keep R2 at position two. Returned indices start at zero, but rank starts at one. If the reordered IDs repeat or disappear, use every supplied index exactly once and always look it up in the unchanged original shortlist.

For a direct check of your own function, create `04-retrieval/tests/test_my_rule_04.py`. Paste the entire block below and save. Each `assert` describes a result that must be true. A failing assertion identifies the specific example to inspect.

```python
from runner import load_lab

student = load_lab("04", "starter")


def test_credit_decreases_with_distance():
    order = ["D2", "C2", "B1", "A1"]
    assert student.reciprocal_rank(order, "D2") == 1
    assert student.reciprocal_rank(order, "A1") == 0.25
    assert student.reciprocal_rank(order, "C1") == 0
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q 04-retrieval/tests/test_my_rule_04.py
```

**WSL, Linux or macOS** with the environment active

```bash
python -m pytest -q 04-retrieval/tests/test_my_rule_04.py
```

Expect **1 passed** from this single-file check. Try another input of your own and explain which defect your extra test would expose. If pytest reports that it found no tests, check that the filename and function both begin with `test_` and that the editor did not append `.txt`.

## 7. Run the SIU comparison separately

**Planned model work.** One embedding request and one reranking request. Qwen3 embeds the apartment question and 12 passages, then the SIU reranker reorders the top four. Locate A1 in each list and compute both reciprocal ranks for this one question.

1. Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Check the [gateway access guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the supplied public or synthetic data.
2. Run the first command below. Enter your individual key at the hidden terminal prompt if `SIU_AI_KEY` is not already supplied privately. A hidden prompt displays no characters. Do not put the key into a command, file, screenshot or submission. The two commands may prompt separately.
3. The first command checks `/v1/models` for the four models used across the series. For this lab, identify Qwen3-Embedding-4B and Qwen3-Reranker-4B. If discovery fails, stop and record the access issue. The [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) explain the roles of the listed models.
4. Once discovery succeeds, run the second command once. Let it finish before starting another request. Use the default scenario. The offline `--change` switch and `--live` are mutually exclusive.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py --models
.\.venv\Scripts\python.exe runner.py 04 --live --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py --models
python runner.py 04 --live --report
```

After a successful run, open `reports/04-live-solved.html`. Check the **LIVE SIU** label and **Completed model calls**. Record the model IDs, response counts, elapsed times and token totals when supplied. Live values can differ from both screenshots.

This live run covers only R1. Copy both observed lists before looking for A1. A position of three earns 1/3. An absent target gets zero. A bad index or an incomplete ranking prevents scoring. Do not average the one live question with the four replay questions.

Keep separate rows for local and live evidence. A returned answer can be wrong. A failed request gives no answer to grade. If access is unavailable, record **not run** or **API failure** as appropriate. For HTTP 401 or 403, check access privately. For 429, let active requests finish and check your allowance before another attempt.

## 8. Explain and submit

**Explain.** R2 originally has B1 first. At what cutoff does the loss in its rank stop affecting recall? Explain why the reciprocal rank still changes.

**Challenge.** Compute recall at four on both orders. Explain which stage would need to change to recover R4.

**Turn in.** Report both recall comparisons, the four reciprocal ranks at each stage and one example where reranking hurt. Include the function you edited, your independent test and the outcome of both checks. Label replay, simulation and live observations by source. See the [10-point rubric](README.md) and compare your attempt with the [worked solution](solution.md).

**Clean up.** Close the two local report tabs. Preserve your evidence before rerunning because each report path is reused. If you activated the environment, enter `deactivate`. In PowerShell with the explicit interpreter path, close the terminal when finished. Keep `.venv` for the next lab on the same system.

Choose one case with a useful passage near the top. In Lab 05, check whether an answer actually quotes and uses that evidence correctly.

[Previous · 03. Score structured replies and routing](../03-routing/README.md) · [Next · 05. Audit citations, support and refusals](../05-grounding/README.md)
