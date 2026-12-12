# Series 7 test record

[Series directory](README.md) · [Setup and package pins](SETUP.md) · [Test runner](verify.py) · [Hosted checks](https://github.com/michaelbarkdoll/soc_documentation/actions/workflows/series-07-lora.yml)

## What ran on December 12, 2026

All eight projects completed their offline exercises, report checks and live SIU tasks on each of three platforms. Each platform extracted a fresh copy of the executable candidate, verified the model files and ran real CPU training. Labs 01–03 cover data and inference, Lab 04 loads the base, and Labs 05–08 update local weights. SIU supplied inference only. No adapter or base model was deployed to SIU.

| Test environment | Runtime and setup | First live run | Verified follow-up |
| --- | --- | --- | --- |
| Native Windows 11 x64, build 26300 | PowerShell 7.7.0, CPython 3.12.16, pip 26.2.2 | Model list and Lab 08 passed. Labs 01–07 returned errors. | Retried only 01–07, all passed. Windows PowerShell 5.1.26100.10248 also passed the eight local CPU runs. |
| WSL2 Ubuntu 22.04.3 x86-64, Linux 6.18.58.1 | Standalone CPython 3.12.16, pip 26.3.1, cached packages | Model list and Labs 01–05 passed. Labs 06–08 returned errors. | Retried only 06–08, all passed. Live HTTPS used the Windows host connection described below. |
| Separate VirtualBox 7.2.8 Linux VM, Ubuntu 24.04.5 x86-64, Linux 6.8.0-147 | CPython 3.12.3, pip 26.3.1, one virtual CPU, 2,048 MiB RAM | Model list and Labs 01–08 passed. | A second clean environment passed direct installation, model downloads, package and engine checks. |

**How to read these results.** The final columns include successful retries. The initial errors remain part of this record. The Windows and WSL failures occurred during overlapping runs. The runner recorded `RuntimeError` without raw response bodies, so the cause is unconfirmed. We separated the live runs and repeated only the failed tasks. All results below come from completed checks.

## Per-lab results

Each **Pass** covers the solved coding exercise, an independent invalid input or edge case, the initial and changed offline reports, HTTP checks, a platform run and the live task. A live pass means the response met the expected structure and coverage. A classifier can pass those checks and make a wrong prediction. **Retry** identifies an initial live failure followed by a pass.

| Lab | Windows | WSL | VM | Shared observations from completed runs |
| --- | --- | --- | --- | --- |
| 01. Baselines | Pass after retry | Pass | Pass | Qwen4 without and with retrieval and D3-Nano each matched 3 of 3 validation labels. An unexpected ticket ID was rejected. |
| 02. Split | Pass after retry | Pass | Pass | 30 original training rows, 9 validation and 9 sealed test rows. Qwen4 matched all three training pairs. An overlapping group was blocked. |
| 03. Augment | Pass after retry | Pass | Pass | Qwen4 proposed six examples per run. The reviewed file contributed four accepted rows, for 34 training rows. A validation copy was blocked. New live proposals stayed separate. |
| 04. Tokenize | Pass after retry | Pass | Pass | The base matched 4 of 9 validation labels and Qwen4 matched 9. Special markers and the token limit were checked. An unsupported label was rejected. |
| 05. Train | Pass after retry | Pass | Pass | Each fit took 30 optimizer steps. Low-rank weights changed. Rank 4 and Qwen4 each matched 9 of 9 validation labels. The audit rejected a validation group inserted into training. |
| 06. Select | Pass after retry | Pass after retry | Pass | Ranks 2 and 4 tied at validation macro F1 of 1.000. Rank 2 won under both trial orders. Rank 8 was exploratory. Qwen4 analyzed base errors because the chosen adapter had no validation errors. |
| 07. Reload | Pass after retry | Pass after retry | Pass | Predictions matched after reload and re-enabling. The adapter and Qwen4 each matched 9 of 9. Disabling restored the original 4 of 9. A changed data fingerprint was rejected. |
| 08. Capstone | Pass | Pass after retry | Pass | The frozen adapter matched 8 of 9 held-out labels. The base matched 3. Qwen4 and D3-Nano each matched 9. An invalid test checksum was rejected. |

### What changed during training

All three platforms used [Google's two-layer uncased BERT](https://huggingface.co/google/bert_uncased_L-2_H-128_A-2/tree/30b0a37ccaaa32f332884b96992754e246e48c5f), Apache 2.0, and the same randomly initialized three-label head. Each trial restarted from seed 73. We used PyTorch 2.12.1+cpu, Transformers 4.57.6, PEFT 0.18.1, Accelerate 1.13.0, Safetensors 0.7.0 and Tokenizers 0.22.2. The two tested release ranks used AdamW, learning rate 0.005, six epochs, batches of eight, a 64-token cap and one PyTorch computation thread.

| Rank | LoRA parameters | Head copy | All trainable / total | Mean training loss, epoch 1 → 6 | Validation macro F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 2,048 | 387 | 2,435 / 4,388,742 | 1.108114 → 0.444816 | 1.000 |
| 4 | 4,096 | 387 | 4,483 / 4,390,790 | 1.083197 → 0.287844 | 1.000 |

The adapted system learns both low-rank matrices and a classifier copy. These results cannot isolate the contribution of either component. The base has no task-specific training. The rank decision used validation scores only, with smaller rank breaking ties. The capstone saves that choice before loading held-out tickets for scoring. Repeated platform checks reproduce the same fixed evaluation. They do not add independent examples.

| System | Correct out of 9 | Access F1 | Network F1 | Printing F1 | Macro F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 3 | 0.000 | 0.333 | 0.444 | 0.259 |
| Rank 2 adapter | 8 | 0.857 | 0.800 | 1.000 | 0.886 |
| SIU Qwen4 | 9 | 1.000 | 1.000 | 1.000 | 1.000 |
| SIU D3-Nano | 9 | 1.000 | 1.000 | 1.000 | 1.000 |

Each class has three synthetic test tickets. Macro F1 averages the three class F1 scores before rounding. One different prediction changes accuracy by 11.1 percentage points. The two SIU systems scored higher than the adapter on these examples. This small exercise offers no estimate of production reliability.

## Reproduce the checks

Extract the ZIP. Open a terminal in `series-07-lora` beside `START-HERE.html`. In a checkout, start in `API/labs/series-07-lora`. Follow [SETUP.md](SETUP.md) to prepare the environment. Below, `python` means the Python 3.12 interpreter in that environment. Use `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` in Linux when the environment is inactive.

**Offline examples and errors.** The first command needs only the Python standard library. The others exercise the terminal and local HTTP server, using Lab 05 as an example. Repeat with 01 through 08. For the web command open the printed local address and press Ctrl+C in the terminal when finished.

```text
python -X utf8 -B verify.py
python -X utf8 -B run.py 05 --test
python -X utf8 -B run.py 05 --fixture --change
python -X utf8 -B run.py 05 --fixture --web
```

The numbered tests ran 33 solved cases, split 4, 3, 4, 4, 4, 4, 5 and 5 across the labs. The runner also exercised eight independent edge cases. Each report check fetched the local page, a missing path and an invalid host, expecting HTTP 200, 404 and 403. It checked the response bytes, title, source label, table semantics and cache control. Across all eight labs that is 16 fixture views and 48 HTTP requests. The platform phase adds 16 views and 48 more requests.

Windows also ran the default command, changed fixture and test mode for every lab. Combining `--fixture --test` correctly exited with status 2. Each untouched starter failed with its expected TODO message. An early Windows harness expected the source label on the first output line. Lab 07 prints the adapter folder first. We corrected the harness and rechecked Labs 07–08. Both Linux environments launched each `--fixture --web` report, retrieved the page and stopped the process. These HTTP checks do not establish desktop usability or screen-reader compatibility.

**Local CPU tests.** Install once. Verify the three model files and use the CPU runner without an SIU key.

```text
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
python setup_model.py --assets assets
python setup_model.py --verify
python -X utf8 -B test_engine.py
python -X utf8 -B verify.py --platform
```

The three [engine checks](test_engine.py) verify file fingerprints, token and training limits, real optimizer updates, frozen originals, exact parameter reload, restored predictions and rejection of a changed seed. During extraction checks we used cached wheels with the official CPU wheel hash verified and substituted its local `torch==2.12.1+cpu` pin for the matching download URL. The other version pins stayed unchanged. The equivalent install command was `python -m pip install --no-index --only-binary=:all: --find-links wheels -r offline-pins.txt`. The Linux checks pointed `SIU_LORA_ASSETS` to the verified files outside the extracted tree. Windows copied verified files to the test environment. Windows and the VM additionally exercised direct downloads. Base weights and generated adapters stay outside the distributed materials.

**Live inference.** Campus or VPN access and an individual SIU credential are required. Use the hidden prompt or a private process environment variable named `SIU_AI_KEY`. Run only the comparisons needed. Never put a credential in the command line, screenshots or logs.

```text
python -X utf8 -B verify.py --platform --live
```

The runner checked `GET https://api.cs.siu.edu/v1/models` for `Qwen4-35B-A3B-128K` and `D3-Nano`. A successful full set uses nine `POST /v1/chat/completions` calls at low reasoning effort and twelve `POST /v1/decisions` calls. The changed views reuse the original live outputs. Labs 05 and 06 retrain alternate ranks locally and use recorded SIU comparisons for those variants. The public examples contain synthetic data only.

The Windows retry was `python -X utf8 -B verify.py --platform --live --only 1 2 3 4 5 6 7`. WSL used `python -X utf8 -B verify.py --platform --live --only 06 07 08`. Each targeted retry rechecked model availability before running the previously unsuccessful labs.

## Environment constraints and remaining checks

- Direct HTTPS from WSL to SIU timed out. This WSL instance also could not reach the public package and model hosts. We used cached assets and a temporary local connection limited to the SIU gateway through the Windows host. Python still verified the SIU TLS certificate. Direct WSL network access remains unverified.
- The initial disposable VM boot timed out during disk initialization. Restarting the guest with two SATA ports and one CPU resolved it. Its live calls used direct HTTPS. The guest was headless. Allow more memory for a desktop.
- Check the [Series 7 workflow](https://github.com/michaelbarkdoll/soc_documentation/actions/workflows/series-07-lora.yml) for post-push results on Windows, Linux and macOS. Those jobs check fixtures in the repository and the extracted ZIP. Hosted jobs do not train, use credentials or test live SIU.
- Native macOS training, graphical Linux desktop testing and a human screen-reader review were outside this test matrix. Word, PowerPoint and PDF accessibility checks are separate from these program tests.

## Illustrated package and regression checks

On December 12, 2026, a second fresh extraction of the illustrated candidate passed on Windows, WSL and the separate Ubuntu guest. The illustrated version contained 163 entries and 31 HTML pages. Its 62 Python, data and configuration inputs matched the live-tested candidate except for a clarification of matrix orientation in two Lab 05 docstrings. No executable behavior, model settings or fixture data changed.

Each platform rechecked the three model files, all eight offline exercises, genuine local CPU training, rollback and report responses with `python -X utf8 -B verify.py --platform`. In each Linux environment, we also started and stopped the `--web` and `--fixture --web` commands for each lab, read the HTML over loopback, checked the expected heading and caption and verified the saved selection and adapter files in Labs 07 and 08. The guest was tested through its local HTTP interface. Screenshots in the guides are Windows browser captures of the actual reports, with recorded SIU responses labeled as fixtures.

Windows verified all 638 local HTML links and image references in this candidate. The 16 distinct screenshots have text alternatives. Visual checks covered 32 handout pages and 72 slides with notes. Structural checks covered the title and heading hierarchy, lists, image descriptions, links, native tables and slide reading order. See [PDF checks](PDF-CHECKS.md) for the independent file results.

The previous collection also passed its Windows regression run with Python 3.14.5. From `API/labs`, `python -B -X utf8 verify.py` passed 126 tests and 77 web inputs. From `API/labs/01a-build-a-tutor`, `python -B -X utf8 tutor.py --test` passed 16 tests.
