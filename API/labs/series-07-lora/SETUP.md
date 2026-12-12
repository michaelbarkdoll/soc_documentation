# Set up the local ticket classifier

[Series 7 directory](README.md) · [Pinned packages](requirements.txt) · [Model verification](setup_model.py) · [Training code](engine.py) · [Engine checks](test_engine.py)

**Allow 15–30 minutes for the first installation.** Use 64-bit CPython 3.12 with a browser and a terminal. The Windows and Linux wheels target x86-64. Budget 4 GB of free disk space for the virtual environment, package cache and practice outputs, and at least 4 GB of RAM for the operating system and lab. A CPU is sufficient. For a Linux virtual machine, allocate 2 virtual CPUs and 4 GB of RAM or more.

The exercises use invented help desk tickets. All tokenization, training, adapter storage and rollback happen on your computer. SIU supplies predictions through the gateway when you choose a live comparison. No weights, student files or training jobs go to SIU.

## 1. Find the working folder

1. Extract the entire series ZIP. The HTML guides work offline immediately. For local training you need one initial package and model download or an instructor-prepared environment.
2. In the extracted folder beside **START-HERE.html**, open **series-07-lora**. If you are using a Git checkout, open **API → labs → series-07-lora** from the repository root. Look for `setup_model.py`, `requirements.txt` and the eight numbered folders. Keep this folder together.
3. On Windows, click the address bar in that folder, type `powershell` and press Enter. In Ubuntu, right-click the folder and select **Open in Terminal**. If using WSL, copy the extracted folder into your Ubuntu home folder for faster installs. Run the Linux commands inside Ubuntu. In a Linux desktop VM, keep the terminal and browser in the guest.
4. Run `pwd` and `ls`. Check that you see `requirements.txt`. Stay in this directory for the rest of the setup. Run the lines for **one** platform in order.

## 2. Create a virtual environment

A virtual environment is a folder with a separate Python interpreter and packages for this project. The commands below call its interpreter directly, so activation is optional. If your lab guide uses `python`, replace it with `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` in Ubuntu unless you already activated this environment.

### Windows PowerShell

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe setup_model.py --assets assets
.\.venv\Scripts\python.exe setup_model.py --verify
.\.venv\Scripts\python.exe test_engine.py
```

If `py` cannot find Python 3.12, install a [64-bit Python 3.12 runtime](https://www.python.org/downloads/windows/) and reopen PowerShell. Short paths such as `C:\Labs` help avoid Windows path-length errors during setup.

### WSL Ubuntu or a Linux VM

```bash
python3.12 --version
python3.12 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python setup_model.py --assets assets
.venv/bin/python setup_model.py --verify
.venv/bin/python test_engine.py
```

If Ubuntu 24.04 reports that `ensurepip` is unavailable, install the matching `python3.12-venv` package using your approved package manager. On older Ubuntu versions with [uv](https://docs.astral.sh/uv/guides/install-python/) installed, use `uv venv --python 3.12 --seed .venv` in place of the first two commands, then continue with the pip installation. Leave the system Python in place.

### Apple Silicon

The requirements also specify a macOS arm64 PyTorch wheel. On an Apple Silicon Mac with a compatible Python 3.12 installation, use the Linux terminal commands above. See [test coverage](TESTING.md) before choosing a platform. Intel Mac and Linux ARM wheels are outside this setup.

## 3. Check your results

- **Python** should report `3.12.x`. The package check should print `No broken requirements found.`
- **Model setup** should print `Verified 3 files by SHA-256.` followed by the model ID, revision and license. SHA-256 is a file fingerprint. The script checks the exact size and fingerprint of each file before use. Run `setup_model.py --verify` at any time to repeat the checks without downloading.
- **Engine checks** should finish with `Ran 3 tests` and `OK`. They check the input bounds, train on three invented examples, compare every frozen parameter, save a temporary adapter, reload it, switch it off and on, and reject a changed seed. These checks use no SIU key.
- **Offline practice** uses the examples bundled with each lab. A fixture is a previously recorded input or result. Replaying one shows what to inspect. To measure a fresh run, follow the CPU instructions in the walkthrough and check its output label.
- **Live SIU comparisons** require campus access or the SIU VPN. Follow the [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php). The lab uses a private `SIU_AI_KEY` environment variable if already set or asks at a hidden terminal prompt. Never type the key into a command, source file, browser form or screenshot. Keep private tickets and credentials out of prompts.

If your instructor provides a verified local copy of the three files, place them directly inside `assets`, then run the verification command. You can also set `SIU_LORA_ASSETS` to the absolute path of that directory instead. The files live outside the ZIP. No Hugging Face account or access token is required.

### Optional setup rehearsal

Run one of these commands to confirm your local environment can make real weight updates using the reviewed data. This rehearsal needs no campus connection after installation.

| Platform | CPU rehearsal in the series folder |
| --- | --- |
| Windows PowerShell | `.\.venv\Scripts\python.exe run.py 05` |
| WSL Ubuntu or a Linux VM | `.venv/bin/python run.py 05` |

Look for **CPU run / SIU fixture**. Your computer has just trained 4,483 parameters and compared predictions with a stored SIU response. Repeat the command with `--fixture` at the end and look for **CPU fixture / SIU fixture**. Which run proves the training code works on your computer? Explain what each half of the label tells you.

## 4. Know what is fixed

The local encoder is [Google’s small uncased BERT at revision 30b0a37ccaaa32f332884b96992754e246e48c5f](https://huggingface.co/google/bert_uncased_L-2_H-128_A-2/tree/30b0a37ccaaa32f332884b96992754e246e48c5f), licensed under [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). The three downloaded files are `config.json`, `vocab.txt` and `model.safetensors`. The checkpoint supplies two encoder layers and a pooled representation. The lab adds a seeded, initially untrained classifier for **access**, **network** and **printing**, in that order. The base result measures this starting point. A comparison with SIU is a comparison of complete systems on identical tickets.

| Setting | Lab value |
| --- | --- |
| Toolkit | CPU PyTorch 2.12.1, Transformers 4.57.6 and PEFT 0.18.1 |
| Seed | 73 for model initialization and training order |
| Local limits | One PyTorch computation thread, 64 training rows maximum, batches of 8 |
| Tokenization | Uncased WordPiece, at most 64 tokens including `[CLS]` and `[SEP]` |
| Optimizer | AdamW with learning rate 0.005 and weight decay 0.01 |
| Schedule | Six passes over 34 training rows, 30 optimizer steps in total |
| Guardrails | Epochs 1–12, learning rate 0.0001–0.02, ranks 2, 4 or 8 |
| Adapter | Query and value projections in both layers, scaling parameter alpha twice the rank, LoRA dropout 0 |
| Selection | Compare ranks 2 and 4 on validation macro F1. Break ties in favor of the smaller rank. Rank 8 is a separate challenge. |

A **rank** sets the width of the two smaller matrices that learn each change. At rank 4, four projections each use `128 × 4 + 4 × 128` parameters. That gives 4,096 low-rank parameters. A trainable copy of the three-class head adds `128 × 3 + 3 = 387`. The original 4,386,307 parameters stay frozen. Disabling the adapter also bypasses the trained head copy. Keep the same revision, seed and label order when loading an adapter. Small numeric differences can occur across systems. Record your actual results, including any losses to a baseline.

**Further reading.** See [BERT for classification](https://huggingface.co/docs/transformers/v4.57.0/en/model_doc/bert), [LoRA configuration](https://huggingface.co/docs/peft/main/package_reference/lora), [saving and disabling adapters](https://huggingface.co/docs/peft/v0.18.0/en/package_reference/peft_model) and [PyTorch reproducibility](https://docs.pytorch.org/docs/stable/notes/randomness.html).

## 5. Fix a setup problem

| Symptom | Check or repair |
| --- | --- |
| Python cannot open a script | Run `pwd` and `ls`. Return to the folder containing `setup_model.py`. |
| Unsupported wheel or missing module | Check that you used 64-bit Python 3.12 on a listed platform. Run `-m pip check` with the same interpreter used for training. |
| Download interrupted | Retry `setup_model.py` with network access. The setup skips files that already match. |
| Unexpected file or checksum mismatch | Move the named file aside. Check `SIU_LORA_ASSETS` and download again. Never bypass fingerprint verification. |
| Browser cannot open a local address | Keep the terminal running. Use the host browser for WSL or the guest browser in a desktop VM. |
| No live model response | Check campus or VPN access. Record the error and use the labeled fixture until a live run is available. |

## 6. Clean up

1. Press **Ctrl+C** in the terminal running the local server. Close the practice browser tab.
2. Save your observations and approved text results separately. Keep adapters in `runs` for the reload exercise. Never submit the virtual environment, downloads, local weights or credentials.
3. Close the terminal to clear temporary environment variables. When your project is finished, use your file manager to remove only this project's `.venv`, `assets` and unwanted `runs` folders. Keep your source files and any shared instructor copies. Restoring the environment requires the installation steps above.
