# Lab 01 walkthrough · Reproduce the knowledge assistant

[Series 5](../README.md) · [Student guide](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

**Allow 55 minutes.** Reproduce Lab 05, trace two errors and define a scoring rubric before testing a revision.

A student reports that the help site told them how to connect to the campus network when they asked where to buy a parking pass. The assistant cites a real page and passes every familiar test. You need to show both facts in the same report.

**Prerequisites.** Python functions, dictionaries and basic comparisons. The original lab is bundled. You will need a text editor, a browser and the complete Series 5 files. Record a prediction before revealing each result. Keep your notes separate from the program files.

## 1. Prepare your workspace

### Open the series folder

1. [Download the complete series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip). Extract it to a folder you can write to. Open `START-HERE.html` and choose Lab 01. The ZIP opens directly at the series level. In a Git checkout, use `API/labs/series-05-evaluation` instead.
2. Find `runner.py`, `requirements.txt` and ten numbered folders. The commands in this guide start **here**. Keep the terminal at this level while editing files inside `01-baseline`.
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

**Can five correct answers hide a costly mistake?**

- **Baseline.** A fixed version used for comparison.
- **Passage ID.** A short label for a source paragraph. A1 means section A, paragraph one.
- **Refusal.** An explicit NONE when the collection cannot answer.
- **Risk points.** A penalty chosen before testing. Larger numbers represent more harmful mistakes.

The original assistant refuses a parking question. Will adding “on campus” make that answer better?

Write two predictions for “Where can I buy a parking pass?” and “Where can I buy a parking pass on campus?” Would either question have an answer in a reference collection about the AI gateway? Then predict which passage a search based on shared words might return.

## 3. Run the offline reference

Choose the block for your operating system. The first run uses the bundled local selector and inputs. It does not call the gateway. The terminal prints a JSON record, a structured set of names and values, and the location of a browser report.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 01 --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 01 --report
```

Open the `reports` folder. Double-click `01-original-solved.html`. Check for **OFFLINE EXERCISE** and **First run · solved.py**. If your browser shows only a file list, open `reports/01-original-solved.html` directly. The report is a static page. Use the terminal to run the next experiment.

![Offline results show 5/5 correct, zero risk points, A1 first for home and NONE for parking.](images/original.jpg)

*Figure 1. A perfect first score covers only five familiar questions.*

**Checkpoint.** The frozen search gets 5/5 correct, with 0 risk points and NONE for parking.

**Reproduce the earlier lab itself.** Run its preserved test suite from this same directory. This additional check exercises the original search, independent of the new risk weights. All 12 tests should pass.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe 01-baseline/baseline/checks.py
```

**WSL, Linux or macOS** with the environment active

```bash
python 01-baseline/baseline/checks.py
```

### Read the evidence

1. Read Answers correct and Risk points. In Home order, A1 is the first of four proposed passages.
2. Open 01-baseline/baseline/corpus.md. Match A1 to the VPN instruction and compare it with A2 about keys.
3. Check Original parking. Give 0 points for agreement, 5 for answering an unknown, 1 for a needless refusal and 3 for another wrong passage.

Find **Home order**. Each two-character code identifies one paragraph. The first letter is the section, and the number is the paragraph within that section. Open [the reference collection](baseline/corpus.md), find **A · Network access** and read its first paragraph. A1 advises using the SIU VPN at home. A2 concerns an individual key.

The original parking question produces a list of possible passages even when all search scores are zero. With no shared content word, the assistant declines to quote the leading passage. The final **Original parking** value matters more here than the mere existence of a shortlist.

## 4. Change one condition

Add the campus parking question and apartment paraphrase from 01-baseline/data/development.json without changing the search. The runner applies the change for this invocation only. Leave the source data untouched.

Read the two extra questions in [development.json](data/development.json). The apartment speaker already has a key and is connecting from home. Decide what the assistant should return before looking at either prediction.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 01 --change --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 01 --change --report
```

Open `reports/01-change-solved.html` in a second tab. Confirm **Changed input · solved.py**. Write down one value that changed and one that stayed fixed.

![Seven cases yield five correct answers, one false answer on an unknown and eight risk points.](images/change.jpg)

*Figure 2. Two wording changes expose different risks.*

**Checkpoint.** Now 5/7 are correct. Parking selects A1 for 5 points and the apartment selects A2 for 3 more, totaling 8.

Under **Parking plus campus**, compare `Expected NONE` with `got A1`. The added word “campus” appears in the network instructions. It provides no evidence about purchasing a permit. Charge five points for answering an unknown.

**Apartment** has the reverse problem. The word “access” appears in A2, while the speaker needs A1. Give three points for returning a different passage on an answerable question. Five correct responses plus these two failures gives 5/7 correct and 5 + 3 = 8 risk points. Only one of the failures is an answer to an unknown.

## 5. Implement your own scoring rule

Open [starter.py](starter.py) at `01-baseline/starter.py` in a text editor. Before editing, run the starter on both examples and compare it with the reference.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 01 --starter
.\.venv\Scripts\python.exe runner.py 01 --starter --change
.\.venv\Scripts\python.exe runner.py 01 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 01 --starter
python runner.py 01 --starter --change
python runner.py 01 --check
```

**Find the defect.** The starter assigns just one point to each disagreement. The original five still agree, so the first comparison alone cannot detect the problem. Look for two points in the changed starter instead of eight. The initial `--check` should print **Review** for at least one metric and exit with code 1. The command compares both scenarios on your machine.

Edit the body of `cost`. Preserve its name, arguments and the supplied `run` function.

1. Keep the parameters `reference` and `selected`. They are passage IDs or the literal string `NONE`.
2. Check agreement first. A correct refusal is worth zero points even though both strings say `NONE`.
3. For the remaining pairs, charge 5 when the reference requires refusal, 1 when a passage was available but the assistant refused, and 3 when two different passages were selected and expected.

Save the file as plain text using its original `.py` extension. Leave [solved.py](solved.py) and the other reference files unchanged.

## 6. Verify and test an extra case

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 01 --check
.\.venv\Scripts\python.exe -m pytest -q 01-baseline
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 01 --check
python -m pytest -q 01-baseline
```

The completed rule should print **Original Match** and **Changed Match** and exit with code 0. The supplied pytest tests check the reference behavior and fixtures. Open [the test file](tests/test_01.py) and find `test_two_development_errors` to see one condition covered. A passing reference suite alone cannot prove your implementation works.

**If the results differ.** If the changed run shows 2 points, the starter still counts errors equally. Edit cost in 01-baseline/starter.py and test agreement first. If A1 and A2 look reversed, count only the paragraphs below the source link in section A. The heading and link are not passages.

For a direct check of your own function, create `01-baseline/tests/test_my_rule_01.py`. Paste the entire block below and save. Each `assert` describes a result that must be true. A failing assertion identifies the specific example to inspect.

```python
from runner import load_lab

student = load_lab("01", "starter")


def test_two_refusals_have_different_costs():
    assert student.cost("NONE", "NONE") == 0
    assert student.cost("A1", "NONE") == 1
    assert student.cost("NONE", "A1") == 5
    assert student.cost("A1", "A2") == 3
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q 01-baseline/tests/test_my_rule_01.py
```

**WSL, Linux or macOS** with the environment active

```bash
python -m pytest -q 01-baseline/tests/test_my_rule_01.py
```

Expect **1 passed** from this single-file check. Try another input of your own and explain which defect your extra test would expose. If pytest reports that it found no tests, check that the filename and function both begin with `test_` and that the editor did not append `.txt`.

## 7. Run the SIU comparison separately

**Planned model work.** Three model requests for one question. One home question uses Qwen3 embeddings, Qwen3 reranking and Qwen4 selection. Look for A1 in both orders, then compare the observed ID to A1. Report this single trial separately.

1. Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Check the [gateway access guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the supplied public or synthetic data.
2. Run the first command below. Enter your individual key at the hidden terminal prompt if `SIU_AI_KEY` is not already supplied privately. A hidden prompt displays no characters. Do not put the key into a command, file, screenshot or submission. The two commands may prompt separately.
3. The first command checks `/v1/models` for the four models used across the series. For this lab, identify Qwen3-Embedding-4B, Qwen3-Reranker-4B and Qwen4-35B-A3B-128K. If discovery fails, stop and record the access issue. The [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) explain the roles of the listed models.
4. Once discovery succeeds, run the second command once. Let it finish before starting another request. Use the default scenario. The offline `--change` switch and `--live` are mutually exclusive.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py --models
.\.venv\Scripts\python.exe runner.py 01 --live --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py --models
python runner.py 01 --live --report
```

After a successful run, open `reports/01-live-solved.html`. Check the **LIVE SIU** label and **Completed model calls**. Record the model IDs, response counts, elapsed times and token totals when supplied. Live values can differ from both screenshots.

Check **Initial order**, **After reranking** and **Expected / observed** independently. A1 can be retrieved, moved down and still selected. If A1 never enters the first list, the selector has no opportunity to choose it. Record one live observation, even though three services contribute to it.

Keep separate rows for local and live evidence. A returned answer can be wrong. A failed request gives no answer to grade. If access is unavailable, record **not run** or **API failure** as appropriate. For HTTP 401 or 403, check access privately. For 429, let active requests finish and check your allowance before another attempt.

## 8. Explain and submit

**Explain.** Suppose an engineer fixes only the parking refusal. How many questions would pass, and how many risk points would remain? Name the other question before proposing another change.

**Challenge.** Give an unnecessary refusal 2 points. Explain why the seven-case total stays fixed and add a case that would expose the change.

**Turn in.** Turn in the risk rule, the two totals and an explanation of how campus and access each led to a wrong passage. Include the function you edited, your independent test and the outcome of both checks. Label replay, simulation and live observations by source. See the [10-point rubric](README.md) and compare your attempt with the [worked solution](solution.md).

**Clean up.** Close the two local report tabs. Preserve your evidence before rerunning because each report path is reused. If you activated the environment, enter `deactivate`. In PowerShell with the explicit interpreter path, close the terminal when finished. Keep `.venv` for the next lab on the same system.

Keep both new questions in development. In Lab 02 you will group paraphrases so that a wording change cannot masquerade as an independent test.

[Next · 02. Label questions and protect the split](../02-labels/README.md)
