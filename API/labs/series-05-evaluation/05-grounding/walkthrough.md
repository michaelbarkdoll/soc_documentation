# Lab 05 walkthrough · Audit citations, support and refusals

[Series 5](../README.md) · [Student guide](README.md) · [Worked solution](solution.md) · [Glossary](../GLOSSARY.md)

**Allow 65 minutes.** Separate citation validity, exact source support, question relevance and appropriate refusals.

A student sees a precise number followed by a real citation. They trust the answer and size their project around it. Your audit must detect a wrong number, a misplaced citation and a needlessly refused question as different problems.

**Prerequisites.** Python strings, dictionaries and the answerable and unknown labels from Lab 02. You will need a text editor, a browser and the complete Series 5 files. Record a prediction before revealing each result. Keep your notes separate from the program files.

## 1. Prepare your workspace

### Open the series folder

1. [Download the complete series ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip). Extract it to a folder you can write to. Open `START-HERE.html` and choose Lab 05. The ZIP opens directly at the series level. In a Git checkout, use `API/labs/series-05-evaluation` instead.
2. Find `runner.py`, `requirements.txt` and ten numbered folders. The commands in this guide start **here**. Keep the terminal at this level while editing files inside `05-grounding`.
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

**Can a real citation support an answer to the wrong question?**

- **Citation.** A passage ID such as [C2] placed after the answer.
- **Support.** Here a quote must match the first sentence of the cited passage exactly.
- **Relevance.** The cited passage must answer this question.
- **Correct refusal.** An explicit NONE when the collection has no answer.

Open 05-grounding/data/answers.json. G2 names C2 and gives 4,096 tokens. Does that number describe the context window or the suggested output budget?

Write down two distinct quantities from C2. The context window counts the prompt, history and answer together. The suggested output budget covers the answer. Next, decide whether a precise but misplaced number should pass a citation check, a quotation check or both.

## 3. Run the offline reference

Choose the block for your operating system. The first run uses the supplied local fixtures. It does not call the gateway. The terminal prints a JSON record, a structured set of names and values, and the location of a browser report.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 05 --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 05 --report
```

Open the `reports` folder. Double-click `05-original-solved.html`. Check for **OFFLINE EXERCISE** and **First run · solved.py**. If your browser shows only a file list, open `reports/05-original-solved.html` directly. The report is a static page. Use the terminal to run the next experiment.

![Two of six cases pass. Three of four citations and two of four quotations pass. One of two unknowns is refused.](images/original.jpg)

*Figure 1. A citation check alone misses the incorrect context size.*

**Checkpoint.** Only 2/6 are correct overall. Citations pass 3/4, quotes pass 2/4 and correct refusals pass 1/2.

### Read the evidence

1. Read Valid citations. Four cases attempt answers. G3 cites a passage outside its supplied list.
2. Check Supported quotes against 01-baseline/baseline/corpus.md. G2 changes the number. G5 quotes A2 accurately but answers a parking question.
3. Find Correct refusals. Compare G4 with G5, then explain why G6 is a needless refusal.

Start with G1, a successful example in [answers.json](data/answers.json). Its sentence matches A1, its ID is among the supplied candidates and A1 is the reference for the question. Follow the same sequence for G2 and G3. The first uses the wrong number. The second attaches C2 to text about listing models even though C2 is outside its shortlist.

For G4 and G5, the collection cannot answer the parking questions. G4 refuses correctly. G5 quotes A2 word for word, yet a key request does not renew a parking pass. G6 refuses despite having E1. Only G1 and G4 pass all requirements on this first run.

## 4. Change one condition

Replace the 4,096 in G2 with 131,072 and leave the citation and every other response intact. The runner applies the change for this invocation only. Leave the source data untouched.

Correct the number in G2 mentally before running the changed example. Keep the words, punctuation and source ID unchanged. Decide whether the number of attempted answers can change.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 05 --change --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 05 --change --report
```

Open `reports/05-change-solved.html` in a second tab. Confirm **Changed input · solved.py**. Write down one value that changed and one that stayed fixed.

![Correcting G2 raises both correct answers and supported quotes to three, leaving G3, G5 and G6 unresolved.](images/change.jpg)

*Figure 2. The number repair fixes G2, but three distinct errors remain.*

**Checkpoint.** Correct answers reach 3/6 and supported quotes reach 3/4. Citations stay at 3/4 and correct refusals stay at 1/2.

Read **Failed IDs**. G2 drops out, leaving G3, G5 and G6. Read **Valid citations** next. G2 counted as a valid citation both times. Its passage was available even when the answer quoted it incorrectly.

All six questions count toward overall correctness. Only four attempted an answer with a quotation. Only two have no evidence and therefore require a refusal. The number of unnecessary refusals is tracked separately.

## 5. Implement your own scoring rule

Open [starter.py](starter.py) at `05-grounding/starter.py` in a text editor. Before editing, run the starter on both examples and compare it with the reference.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 05 --starter
.\.venv\Scripts\python.exe runner.py 05 --starter --change
.\.venv\Scripts\python.exe runner.py 05 --check
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 05 --starter
python runner.py 05 --starter --change
python runner.py 05 --check
```

**Find the defect.** The starter accepts a quotation if it shares a word with the paragraph. It gives G2 credit too early, so the original already reports 3/6 correct and 3/4 supported. The changed exercise alone cannot expose the defect. The initial `--check` should print **Review** for at least one metric and exit with code 1. The command compares both scenarios on your machine.

Edit the body of `supported`. Preserve its name, arguments and the supplied `run` function.

1. The function receives the quotation without the citation and the complete paragraph for the cited ID.
2. Locate the first boundary consisting of a period followed by a space. Preserve the period in the expected sentence. If the boundary is absent, use the whole paragraph.
3. Compare the entire quotation exactly. The caller already validates the ID and checks relevance. Avoid replacing this exercise with a loose keyword match.

Save the file as plain text using its original `.py` extension. Leave [solved.py](solved.py) and the other reference files unchanged.

## 6. Verify and test an extra case

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py 05 --check
.\.venv\Scripts\python.exe -m pytest -q 05-grounding
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py 05 --check
python -m pytest -q 05-grounding
```

The completed rule should print **Original Match** and **Changed Match** and exit with code 0. The supplied pytest tests check the reference behavior and fixtures. Open [the test file](tests/test_05.py) and find `test_each_failure_has_a_reason` to see one condition covered. A passing reference suite alone cannot prove your implementation works.

**If the results differ.** If G5 earns full credit, check the question label after checking the quote. If no refusals are eligible, report that absence instead of a percentage. If a line is one character short, check the terminal period before the space and bracket. The comparison function receives the sentence alone.

For a direct check of your own function, create `05-grounding/tests/test_my_rule_05.py`. Paste the entire block below and save. Each `assert` describes a result that must be true. A failing assertion identifies the specific example to inspect.

```python
from runner import load_lab

student = load_lab("05", "starter")


def test_numbers_and_punctuation_matter():
    paragraph = "The limit is 20. Start with 5."
    assert student.supported("The limit is 20.", paragraph)
    assert not student.supported("The limit is 5.", paragraph)
    assert not student.supported("The limit is 20", paragraph)
    assert student.supported("Only one.", "Only one.")
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q 05-grounding/tests/test_my_rule_05.py
```

**WSL, Linux or macOS** with the environment active

```bash
python -m pytest -q 05-grounding/tests/test_my_rule_05.py
```

Expect **1 passed** from this single-file check. Try another input of your own and explain which defect your extra test would expose. If pytest reports that it found no tests, check that the filename and function both begin with `test_` and that the editor did not append `.txt`.

## 7. Run the SIU comparison separately

**Planned model work.** One Qwen4 chat request. Qwen4 receives G2 and two passages. Check whether it copies the full first sentence of C2 with [C2]. A paraphrase may be true but still violate this exact-copy task.

1. Connect on campus or through [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Check the [gateway access guide](https://soc.siu.edu/resources/ai-api-gateway.php). Use only the supplied public or synthetic data.
2. Run the first command below. Enter your individual key at the hidden terminal prompt if `SIU_AI_KEY` is not already supplied privately. A hidden prompt displays no characters. Do not put the key into a command, file, screenshot or submission. The two commands may prompt separately.
3. The first command checks `/v1/models` for the four models used across the series. For this lab, identify Qwen4-35B-A3B-128K. If discovery fails, stop and record the access issue. The [model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) explain the roles of the listed models.
4. Once discovery succeeds, run the second command once. Let it finish before starting another request. Use the default scenario. The offline `--change` switch and `--live` are mutually exclusive.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe runner.py --models
.\.venv\Scripts\python.exe runner.py 05 --live --report
```

**WSL, Linux or macOS** with the environment active

```bash
python runner.py --models
python runner.py 05 --live --report
```

After a successful run, open `reports/05-live-solved.html`. Check the **LIVE SIU** label and **Completed model calls**. Record the model IDs, response counts, elapsed times and token totals when supplied. Live values can differ from both screenshots.

The live case is G2 only. Overall success with a supported quote means the output passed this strict rule and used the reference C2. An explicit refusal instead contributes one unnecessary refusal. The report has no eligible unknowns, so no refusal percentage can be estimated from this call.

Keep separate rows for local and live evidence. A returned answer can be wrong. A failed request gives no answer to grade. If access is unavailable, record **not run** or **API failure** as appropriate. For HTTP 401 or 403, check access privately. For 429, let active requests finish and check your allowance before another attempt.

## 8. Explain and submit

**Explain.** After fixing G2, imagine replacing G5 with NONE. How can overall correctness improve while the number of verified quotations falls? Use the denominators from your worksheet.

**Challenge.** Repair G5 with NONE. Predict the new denominator for citation checks and explain why the number of supported quotes can fall.

**Turn in.** Classify G2, G3, G5 and G6. Record the four fractions before and after the edit and discuss one limitation of exact matching. Include the function you edited, your independent test and the outcome of both checks. Label replay, simulation and live observations by source. See the [10-point rubric](README.md) and compare your attempt with the [worked solution](solution.md).

**Clean up.** Close the two local report tabs. Preserve your evidence before rerunning because each report path is reused. If you activated the environment, enter `deactivate`. In PowerShell with the explicit interpreter path, close the terminal when finished. Keep `.venv` for the next lab on the same system.

Save G5 as an example of a relevant-looking citation that does not answer a question. In Lab 06 you will check whether a model judge can detect this kind of mistake.

[Previous · 04. Measure retrieval before and after reranking](../04-retrieval/README.md) · [Next · 06. Calibrate a Qwen4 judge](../06-judge/README.md)
