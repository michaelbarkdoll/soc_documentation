# Series 5. AI Testing and Evaluation

**Should SIU release a revised knowledge assistant?** You are reviewing a help tool that finds an answer in a small collection of SIU gateway instructions. One student asks how to connect from an apartment. Another asks where to buy a parking pass on campus. An answer can cite a real source and still send a student to the wrong place.

[Download the illustrated Series 5 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S05-Illustrated.zip) · [Glossary](GLOSSARY.md) · [Test results](TESTING.md) · [PDF accessibility checks](PDF-CHECKS.md)

Extract the ZIP, open `START-HERE.html` and choose **Lab 01**. Each lab has a student guide, illustrated walkthrough, starter, reference implementation, fixed data, tests, worked solution, Word and PDF handouts and an instructor deck with speaker notes. Keep every numbered folder together. The ZIP contains the original [Lab 05 search code](01-baseline/baseline/lab.py), [12 passages](01-baseline/baseline/corpus.md) and [regression tests](01-baseline/baseline/checks.py) from [this revision](https://github.com/michaelbarkdoll/soc_documentation/tree/04f057693543576b29859cfb2bcd834415c22418/API/labs/05-knowledge).

## Plan your investigation

Learn to read simple functions, lists and dictionaries first. Use a computer with a terminal, a text editor, a web browser and Python 3.12. The offline exercises need no gateway key. Download dependencies once before disconnecting. Use a fresh copy for the supplied tests and a second for your own changes.

| Project and student guide | Allow | Practice | Compare |
| --- | --- | --- | --- |
| [01. Reproduce the knowledge assistant](01-baseline/README.md) | 55 min | [Walkthrough](01-baseline/walkthrough.md) | [Solution](01-baseline/solution.md) |
| [02. Label questions and protect the split](02-labels/README.md) | 60 min | [Walkthrough](02-labels/walkthrough.md) | [Solution](02-labels/solution.md) |
| [03. Score structured replies and routing](03-routing/README.md) | 60 min | [Walkthrough](03-routing/walkthrough.md) | [Solution](03-routing/solution.md) |
| [04. Measure retrieval before and after reranking](04-retrieval/README.md) | 65 min | [Walkthrough](04-retrieval/walkthrough.md) | [Solution](04-retrieval/solution.md) |
| [05. Audit citations, support and refusals](05-grounding/README.md) | 65 min | [Walkthrough](05-grounding/walkthrough.md) | [Solution](05-grounding/solution.md) |
| [06. Calibrate a Qwen4 judge](06-judge/README.md) | 60 min | [Walkthrough](06-judge/walkthrough.md) | [Solution](06-judge/solution.md) |
| [07. Compare reasoning efforts](07-trials/README.md) | 75 min | [Walkthrough](07-trials/walkthrough.md) | [Solution](07-trials/solution.md) |
| [08. Trace a decision in MLflow](08-tracking/README.md) | 75 min | [Walkthrough](08-tracking/walkthrough.md) | [Solution](08-tracking/solution.md) |
| [09. Catch a regression in CI](09-gate/README.md) | 65 min | [Walkthrough](09-gate/walkthrough.md) | [Solution](09-gate/solution.md) |
| [10. Decide whether to release](10-capstone/README.md) | 100 min | [Walkthrough](10-capstone/walkthrough.md) | [Solution](10-capstone/solution.md) |

**Keep the final questions unseen.** Use the parking and apartment examples for development. Label related questions together. Write a scoring rule and freeze your choices before opening Lab 10 results, its solution or the final rows in the test record. A second run of a published exercise is practice. For an independent study, ask another group to prepare a new held-out set and keep it sealed.

## Start from the folder containing runner.py

If you cloned the whole repository, first change to `API/labs/series-05-evaluation`. The dedicated ZIP opens at that level. Avoid very long Windows paths. If your folder contains only another folder, go one level deeper. Run the lines for your own system individually.

### Windows PowerShell

Use **Extract All**. In the extracted folder, click the address bar, type `powershell` and press Enter. Check for `runner.py` in the listing. The full interpreter path works without running an activation script.

```powershell
Get-ChildItem
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe runner.py 01 --report
.\.venv\Scripts\python.exe runner.py 01 --change --report
```

Use `.\.venv\Scripts\python.exe` wherever a short example begins with `python` below. If `py` is unavailable, use the path to an installed Python 3.12 executable to create the environment.

### Ubuntu, WSL, Linux VM or macOS

In WSL, extract a separate copy in Linux or open PowerShell in an extracted copy and run `wsl`. Use `pwd` and `ls` to confirm your location. In a Linux VM extract the files inside the guest. In macOS Terminal type `cd `, drag the extracted folder onto the window and press Return. Use a system with the venv module installed. Check that `python3 --version` reports Python 3.12. Ubuntu 22.04 with Python 3.10 also passed the lab suite.

```bash
ls
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python runner.py 01 --report
python runner.py 01 --change --report
```

`pip check` should report no broken requirements. [requirements.txt](requirements.txt) pins pytest 9.2.0 and MLflow 3.18.1. If Ubuntu reports missing ensurepip, install the matching Python venv package through your system administrator, or use the [wheel-based setup used in testing](TESTING.md). Never move an installed virtual environment across platforms.

## What to do with the output

1. **Predict.** Write down whether adding “on campus” should make a parking question answerable from gateway instructions.
2. **Run.** Open `reports/01-original-solved.html`. Find 5/5 and the refusal `NONE`. This first result covers five familiar questions.
3. **Change.** Open `reports/01-change-solved.html`. Find the new denominator, 7. Check [the source text](01-baseline/baseline/corpus.md) for the passages the program selected. Explain why the errors deserve different penalties.
4. **Verify.** Run `python runner.py 01 --starter`. Edit the TODO in [starter.py](01-baseline/starter.py) and save. Run `python runner.py 01 --check`. Before the repair, Review marks the difference. Afterward look for Match twice. Run `python -m pytest -q 01-baseline`. Add an independent example following the walkthrough.
5. **Explain.** Write a claim, two counts, the example that changed your mind and one remaining limitation. Then open the solution. Replace `01` with the next number for its exercise.

The original and changed result pages show **offline** data. Some exercises recompute local search and others score deliberately constructed responses. The optional `--report` file is a static snapshot. Rerun the command and refresh the file after a change. The MLflow viewer in Lab 08 is a separate local application.

## Live SIU comparisons

Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use your own [gateway access](https://soc.siu.edu/resources/ai-api-gateway.php). Run `python runner.py --models`, then `python runner.py 01 --live --report`. Enter the key only at a hidden terminal prompt or supply it through a private process environment variable named `SIU_AI_KEY`. Never save it to the project, type it in a command, include it in a screenshot or send it to MLflow.

| [Model guides](https://github.com/michaelbarkdoll/soc_documentation/tree/master/API/model-guides) | SIU route under `https://api.cs.siu.edu/v1` | Task |
| --- | --- | --- |
| [Qwen3-Embedding-4B](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md) | POST /embeddings | Retrieve candidates in 01 and 04 |
| [Qwen3-Reranker-4B](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-reranker-4b.md) | POST /rerank | Reorder those candidates |
| [D3-Nano](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/d3-nano.md) | POST /decisions | Choose a route in 03 |
| [Qwen4-35B-A3B-128K](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) | POST /chat/completions | Select evidence, extract a claim or judge a response. Lab 07 pairs low, high and xhigh. |

Run one lab at a time. Each live pass uses one to three requests, except Lab 07 which uses six. A complete pass plans 20 model requests plus model discovery. Keep examples synthetic or limited to the bundled public passages. Each command runs only the selected mode. Live results can vary. Preserve the first attempt before any retry, including HTTP errors, empty replies or missing observations. Report a wrong answer in the score. Record a transport failure separately with the planned and completed counts.

## Finish

Run `python verify.py` in an unedited copy for [the complete offline checks](CHECKS.md). A deliberate bad release exits 1. That is the expected detection. Stop the local viewer with Ctrl+C. Save your work before discarding generated `reports`, `08-tracking/.tracking` and your practice environment. Use `deactivate` if you activated the virtual environment. Close the terminal to end its private session.

[Python environments](https://docs.python.org/3/library/venv.html) · [Running pytest](https://docs.pytest.org/en/stable/how-to/usage.html) · [MLflow tracking](https://mlflow.org/docs/latest/ml/tracking/) · [MLflow tracing](https://mlflow.org/docs/latest/genai/tracing/quickstart/) · [All gateway labs](https://soc.siu.edu/resources/ai-gateway-labs.php)
