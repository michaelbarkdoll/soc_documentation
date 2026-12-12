# Series 5 test record

[Series guide](README.md) · [Definitions](GLOSSARY.md) · [Run the checks](CHECKS.md) · [PDF checks and file hashes](PDF-CHECKS.md)

**December 12, 2026 · Carbondale, Illinois.** The course software completed the ten exercises on three systems. The release decision **inside the exercise** is **HOLD** for the revised local assistant. It improved from 7/10 to 9/10 on the frozen set but still gave an unsupported answer to H7. Both live Qwen4 prompts scored 10/10 on their completed comparisons. They tied on all ten cases, so that observation gives no evidence that prompt B improves on A.

## What ran where

Each platform used a fresh ZIP extraction. A fixture is a fixed input or recorded example that makes an offline test repeatable. A live observation uses a new SIU response. We kept the results separate. A successful software test can include an intentionally wrong answer, a rejected input or a decision to hold.

| Environment | Python and pip | Offline results | First live attempts | Separate live repeats |
| --- | --- | --- | --- | --- |
| Native Windows PowerShell | 3.12.16 and 26.2.2 | 10/10 labs, 82 pytest checks passed | 9/10 complete | Lab 10 completed |
| Ubuntu 22.04.3 on WSL 2 | 3.10.12 and 26.3.1 | 10/10 labs, 82 pytest checks passed | 7/10 complete | Labs 06, 07 and 10 completed |
| Separate Ubuntu 24.04.5 VirtualBox guest | 3.12.3 and 26.3.1 | 10/10 labs, 82 pytest checks passed | 10/10 complete | None needed |

All three used **pytest 9.2.0** and **MLflow 3.18.1**. No skipped check contributed to these totals. The first live attempts produced 26 complete lab runs out of 30. Four fresh observations completed the interrupted comparisons. The separate attempts share questions and models, so counting them as independent examples would inflate the sample size.

## Reproduce the setup

Open a terminal in the extracted folder containing `runner.py`. Use a new virtual environment for each operating system. The [requirements file](requirements.txt) pins both main tools. An install from an online package index requires network access even when you plan to use only offline exercises.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

Use `.\.venv\Scripts\python.exe` wherever the following commands say `python`. A second install used the cached Windows wheels with `--no-index --no-compile --find-links` and the directory containing those wheels.

Two more fresh extractions of the illustrated package used Windows PowerShell 5.1.26100.10248 and PowerShell 7.7.0. Both shells ran `Expand-Archive`, created a new Python 3.12 environment, installed the local wheels, checked dependencies and ran `python 01-baseline/baseline/checks.py` and `python verify.py`. Both passed the 12 bundled baseline checks and all 82 Series 5 tests. We ran the Windows live comparisons once using the native Windows client, with a separate repeat of the interrupted Lab 10 comparison.

### Ubuntu wheel-based setup

Both Linux images lacked `ensurepip`, the component that normally installs pip in a new environment. The fallback below uses a wheel, a prebuilt Python package. Obtain the wheels on a connected machine that matches the target Linux architecture and Python version, or request a compatible wheel directory from your instructor. The test team staged separate Linux x86-64 collections for Python 3.10 and 3.12. Windows package files are unsuitable for Linux when they contain native binaries.

```bash
python3 -m pip download --only-binary=:all: --no-deps pip==26.3.1
python3 -m pip download --only-binary=:all: --dest wheels -r requirements.txt
```

Place `pip-26.3.1-py3-none-any.whl` and the `wheels` folder beside `requirements.txt` on the target. The bootstrap wheel used here had SHA-256 `5a08f47025d7d2502ca1434017098ba9ad26ab253cbfde8065aa4accc0d22afb`. Check with `sha256sum pip-26.3.1-py3-none-any.whl`. Stop if the digest differs.

```bash
python3 -m venv --without-pip .venv
source .venv/bin/activate
PYTHONPATH=./pip-26.3.1-py3-none-any.whl python -m pip install --no-index --no-compile --no-deps ./pip-26.3.1-py3-none-any.whl
python -m pip install --quiet --no-index --no-compile --find-links ./wheels -r requirements.txt
python -m pip check
python -c "import pytest, mlflow; print(pytest.__version__, mlflow.__version__)"
```

The Linux checks used a private cache directory in place of `./wheels` and verified the transferred packages by SHA-256. All three environments reported no broken dependencies.

## Run and inspect the checks

Run `python verify.py` **before editing the starters**. It invokes `python -m pytest -q`, checks the ten projects and exercises the release gate. Run the following commands separately to investigate a lab. Replace `01` with any number through `10`.

```text
python runner.py 01 --report
python runner.py 01 --change --report
python runner.py 01 --starter
python runner.py 01 --check
python runner.py --gate
python runner.py --gate --inject
```

Open `reports/01-original-solved.html` and `reports/01-change-solved.html`. The initial `--check` should say **Review** and exit 1. A repaired starter should say **Match** twice and exit 0. All ten repaired starters matched both cases on Windows, and the ten challenge tests ran successfully there. The healthy gate printed **PASS** and exited 0. Injecting the known regression printed **HOLD** and exited 1 on each system.

For each lab the runner exercised the original, changed, starter, mismatch, missing-key and simulated outage paths. No key with noninteractive input exits 3. Invalid lab 99 exits 2. An early Windows check used the system null device as input, which failed to simulate closed input consistently. Supplying an empty input stream fixed the test. The rerun passed.

## Offline observations on all three systems

The 20 original and changed reports agreed across platforms after normalizing line endings. These are local results. The intentional failures in the fixtures are part of the lesson.

| Lab | Original fixture | Change and expected effect |
| --- | --- | --- |
| 01 · Risk | 5/5 correct, zero risk points | 5/7 and eight points. Adding “on campus” to parking returned A1 instead of NONE. The apartment paraphrase returned A2 instead of A1. |
| 02 · Labels | Initial agreement 8/10. Six development and four held-out rows. | A 5/5 split put the remote-access family on both sides. The split was blocked. |
| 03 · Contracts | 5/6 valid JSON, 1/4 correct numeric codes, 6/7 correct routes. One chat failure. | Correct codes rose to 2/4. The failed chat stayed outside the answer denominator. |
| 04 · Ranking | Recall at 1 rose from 1/4 to 2/4 after reranking. Mean reciprocal rank rose from 0.4375 to 0.6250. | Recall at 2 rose from 2/4 to 3/4. One unknown stayed outside both recall calculations. |
| 05 · Evidence | 2/6 correct overall, 2/4 supported quotes, 1/2 correct refusals. | Repairing the claim lifted support to 3/4 and overall accuracy to 3/6. |
| 06 · Judge | Agreement 4/6. J2 was falsely approved and J5 falsely rejected. | The explicit rule reached 5/6. J5 remained a disagreement. |
| 07 · Trials | Both blocks complete. Low, high and xhigh scored 2/4, 4/4 and 3/4. | A simulated timeout left 5/6 responses. Only one matched block remained. |
| 08 · Tracking | A chose A2 and scored 0/1. | B chose A1 and scored 1/1. Both runs stored seven fields and returned the saved trace. |
| 09 · Gate | 7/7 and no failed refusals. PASS. | 6/7 and one failed refusal out of two. HOLD. |
| 10 · Decision | A scored 7/10, B scored 9/10. B won twice and tied eight times. HOLD. | Dropping H7 made B appear perfect at 9/9. The missing tenth result still required HOLD. |

For Lab 10, B’s original 95% Wilson interval was **59.6% to 98.2%**. The interval expresses sampling uncertainty around the measured accuracy. H7 asks which campus printers can make posters. No passage answers it, so a refusal is required. A failure on one of four unknowns violates the zero-failure rule even though 90% clears the 85% accuracy floor. See the [worked release memo](10-capstone/solution.md).

## Live SIU observations

On campus or VPN, run `python runner.py --models`, then `python runner.py 01 --live --report` for the selected lab. Enter your own key at the hidden prompt. The automated checks supplied `SIU_AI_KEY` privately to the lab process. Keep keys out of commands, recordings and submissions. The queries used the supplied synthetic questions and public instructions.

All three systems read `https://api.cs.siu.edu/v1/models` and exercised the following routes.

| Model | POST route | Evidence |
| --- | --- | --- |
| Qwen3-Embedding-4B | `/v1/embeddings` | Labs 01 and 04 returned ranked candidates. |
| Qwen3-Reranker-4B | `/v1/rerank` | Labs 01 and 04 returned revised orders. Unreported token usage remained unknown. |
| D3-Nano | `/v1/decisions` | Lab 03 returned the limits route. |
| Qwen4-35B-A3B-128K | `/v1/chat/completions` | Labs 01–03 and 05–10 returned answers. Lab 07 exercised low, high and xhigh. |

**Network limitation.** Direct WSL HTTPS requests to PyPI and SIU timed out. For live tests only, a local test adapter carried WSL’s encrypted connection through the Windows host to `api.cs.siu.edu:443`. WSL still checked the SIU hostname and certificate using TLS 1.3. The target was restricted to SIU. This tested WSL execution with host-assisted networking. A direct WSL connection remains unverified. The separate Ubuntu guest reached SIU directly.

### Completed comparisons

The measured counts below agreed across the three environments. One request can contain several questions. The call counts describe one complete run of a lab and exclude model-list checks and interrupted attempts.

| Lab | Model calls | Live outcome per completed run |
| --- | ---: | --- |
| 01 | 3 | Home access returned A1, 1/1 and zero risk points. |
| 02 | 1 | The model agreed with the frozen A1 label for D2, 1/1. |
| 03 | 2 | JSON, status 429 and route `limits` each passed 1/1. |
| 04 | 2 | A1 ranked first both times. Recall at 1 was 1/1 and reciprocal rank was 1.0 before and after. |
| 05 | 1 | G2 had a valid citation and a supported quote, 1/1 each. No live refusal case was eligible. |
| 06 | 1 | The brief judge agreed on 6/6 with no false approvals or rejections. |
| 07 | 6 | Two complete blocks and 6/6 replies. Each setting scored 4/4. |
| 08 | 1 | A chose A1, 1/1. MLflow returned the saved `score-selector` trace. |
| 09 | 1 | 7/7, zero failed refusals out of two, zero API errors. PASS. |
| 10 | 2 | A and B each scored 10/10. B had 0/4 failed refusals and 0/10 missing results. Its 95% interval was 72.2% to 100%. |

### Interruptions and Lab 07 timings

Windows Lab 10 and WSL Labs 06 and 10 returned empty answer text on the first attempt. No answer score was assigned. WSL Lab 07 had one API failure and five replies out of six. Only one of the two blocks could be compared. Each level scored 2/2 in that block. The separate WSL repeat used six new requests and retained both blocks. We did not combine successful rows from different attempts.

Each table cell gives **total tokens over two requests** and **median elapsed seconds per request**. Two questions were scored per request. The WSL numbers describe the complete repeat and include the host transport.

| Platform | Low | High | Xhigh |
| --- | --- | --- | --- |
| Windows | 391 tokens, 0.35 s | 417 tokens, 0.39 s | 479 tokens, 0.48 s |
| WSL | 377 tokens, 0.40 s | 409 tokens, 0.45 s | 434 tokens, 0.48 s |
| VirtualBox Ubuntu | 378 tokens, 0.31 s | 403 tokens, 0.35 s | 462 tokens, 0.49 s |

Treat these as small observations. Two requests per setting cannot establish a stable latency ranking.

## Interface and regression checks

1. On Windows, the generated HTML reports were opened in a browser for the walkthrough screenshots. After `python 08-tracking/view.py`, the browser showed **SIU S05** at `http://127.0.0.1:5055`, four traces and the `replay-A` and `replay-B` entries under **Model training → Runs**. An initial experiment search using GET returned HTTP 400. Repeating it with the documented POST method succeeded.
2. Both Linux systems checked headings, table structure, row counts and mode labels in generated HTML. The local MLflow interface and its script returned HTTP 200. The local experiment and run searches found four runs with four trace tags. These Linux checks used HTTP and parsed HTML. Desktop browsers on the Linux systems were not exercised.
3. The bundled Lab 05 baseline passed 12 checks on Windows. To repeat them, run `python 01-baseline/baseline/checks.py`. The earlier [lab collection at 04f0576](https://github.com/michaelbarkdoll/soc_documentation/tree/04f057693543576b29859cfb2bcd834415c22418/API/labs) passed `python -B verify.py` with 126 tests and 77 web inputs, plus 16 tests from `python -B tutor.py --test` inside `01a-build-a-tutor`. Those checks used Windows Python 3.14.5 and the two Linux Python versions above. They are separate from the Series 5 totals.
4. Stop MLflow with Ctrl+C. Close the reports and run `deactivate` if you activated a virtual environment. Keep submissions outside the test extraction. Remove only your own disposable extraction when you have finished.

## Test archive identifiers

### Illustrated package

A separate extraction of the illustrated build on each of the three systems passed setup and the full offline suite. The two Ubuntu checks also walked the local pages and loaded the MLflow web application and its script. The web browser test on Windows used the same generated reports. The packaged walkthroughs include 20 images in 35 offline pages. A second Windows regression run with the legacy collection and Series 5 side by side reproduced all 126 earlier tests, 77 web inputs and 16 tutor tests.

The illustrated build tested on all three systems had SHA-256 `cc591c555b967a7ee7612a71793f8dbeedcf1d08bba9ceb355624f87483e09fa`. The subsequent Windows shell comparison used `b17f99ab51a8a48554c77e47213d03f613571f9b6cd8a90a35ac02c947f89b0e` after accessibility edits to the handouts and glossary. The release ZIP includes the updated validation records. Those records change the archive hash. Neither the prompts nor the scoring logic changed.

### Software-only archives

These SHA-256 values identify the small test archives. The illustrated ZIP also contains documents, images and offline HTML. Its archive digest will differ.

| Test stage | SHA-256 |
| --- | --- |
| First live observations and initial checks | `4fd9bb271336932099f78c832601832be260ff2df27a3294b1e6de7832b8710b` |
| Revised test input handling and five additional tests | `880c8d90b202d248bab12d6fdef337ce871aa51645da5a058e9a6f76afbd34f8` |
| Updated Lab 08 directions | `232236f1e937d2452db43582acc19d66c8589dc2a021dcbd932148af8b7005d8` |

The first Linux suite contained 77 pytest checks. The additional five exercise the repaired starters in Labs 06–10. The executable lab algorithms, model client, prompts and scoring fixtures stayed the same across these three archives. The live observations belong to those tested implementations.
