# Lab 07. Reload and roll back an adapter

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

**Time** 60 minutes. **Before you begin** Lab 06 and enough space for a small local adapter.

If a saved adapter loads without an error, how do you know it still does the same work?

An **adapter** stores learned changes. A **round trip** saves them and reads them into a fresh base. **Rollback** disables those changes so the previous behavior can be checked.

## 1. Get the files and predict

1. [Download the illustrated ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip) and extract the whole folder. Windows users choose **Extract All**. In Ubuntu, choose **Extract Here**. Open `START-HERE.html` to find this guide offline.
2. Open `series-07-lora` beside the start page. Keep `07-reload` next to the other labs. In a checkout, open `API/labs/series-07-lora`. The terminal must start in the folder containing `run.py`.
3. In Windows File Explorer, type `powershell` in that folder’s address bar and press Enter. On a Linux desktop, right-click inside the folder and select **Open in Terminal**. In WSL, open Ubuntu and use `cd` to enter your extracted copy. Confirm with `ls`.
4. Complete [the pinned setup](../SETUP.md) once. Use Python 3.12, CPU PyTorch 2.12.1, Transformers 4.57.6 and PEFT 0.18.1. Allow 4 GB free disk space. The shared setup verifies the model’s revision and three file hashes. For a quick replay with only standard Python 3.12, use `py -3.12` on Windows or `python3.12` in Ubuntu instead of the virtual environment interpreter in step 2.
5. Read `07-reload/data.json`. Write down V01’s expected local output with the adapter enabled and with it disabled. Use the rank selected by the release rule. This lab rebuilds it so that you can start from a clean extraction.

**Your prediction.** Can you recover the same predictions in a fresh model? Record one expected value or outcome before you run the command.

## 2. Run the offline fixture

Pick one block for your system. A fixture is a saved example you can inspect without a live request. This route uses stored local and SIU outputs. To run the model, follow the CPU step below.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 07 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 07 --fixture --web
```

1. Wait for the terminal to print an address starting with `http://127.0.0.1:`. Copy the entire address, including the port number. Paste it into your browser. The port changes between runs.
2. In WSL, use your Windows browser. In a Linux desktop VM, use the browser inside the same guest. Leave the terminal running. If the computer has no browser, omit `--web` to read the same results in the terminal.
3. Find **First run**. Read across one row, including the column names. Select **Inspect all evidence** or focus it with Tab and press Enter. Compare the displayed evidence with your prediction.
4. Return to the terminal and press **Ctrl+C**. Close the old browser tab before starting another run.

## 3. Examine the local result

Run the following command without `--fixture`. The terminal will show **CPU run / SIU fixture**. The CPU performs the local work. The gateway answers remain the recorded comparison. This step works without internet once the pinned assets are installed. It may take a moment to import PyTorch.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 07 --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 07 --web
```

![The reloaded adapter matches its saved predictions. The validation table includes Qwen4.](images/first.jpg)

*Figure 1. Reloaded predictions match. Re-enabling also matches.* The screenshot shows the running Windows report. Its SIU comparison is labeled as a fixture.

**Read the evidence**

1. Open the printed runs folder. Locate selection.json and the adapter directory.
2. Compare V01 in the reloaded and disabled reports.
3. Find the equality checks in roundtrip in experiment.py. Name the condition that would stop export.

Look in the terminal for the new `runs/lab07-…` folder. Inside, open `selection.json` and `adapter/ticket.json` as text. Verify the revision, label order and seed. The weights are in `adapter/adapter_model.safetensors`. Leave this binary in the local run directory.

**Checkpoint.** All nine predictions match after reload and after re-enabling. Disabling restores the nine baseline labels. Stop the viewer with **Ctrl+C**.

## 4. Change one thing

Display disabled predictions instead of the reloaded adapter. Compare them with the original baseline. Write down what should stay the same.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 07 --change --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 07 --change --web
```

Open the newly printed address. Check the **Changed example** caption before recording numbers.

![With the adapter disabled, the program verifies that all original base predictions return.](images/change.jpg)

*Figure 2. With the adapter disabled, the program verifies that all original base predictions return.* The view uses stored SIU responses.

**Explain.** Seeing a saved file proves only that something was written. Verify every output after loading. Point to one row that supports your explanation. Stop the viewer with **Ctrl+C**.

## 5. Write and test a small function

In your editor open [07-reload/starter.py](starter.py). Keep the function name and arguments `matches(base, trained, reloaded, disabled)`. Replace the TODO and `raise NotImplementedError` with indented Python. Return True only for four equally long, nonempty lists when reloaded equals trained and disabled equals base in order.

The main program remains a reference demonstration. The exercise tests your function separately so a coding error cannot change the released data or model comparison.

Save the file. In the series folder, run the two commands below. Replace `python` with `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on Linux if you have not activated the environment.

```text
python 07-reload/tests.py --student
python run.py 07 --test
```

The first command checks your edit. The second checks the reference solution, an error case and both fixture reports. If the first reports an unfinished TODO, save the file and check that you edited the correct numbered folder. If one input fails, trace it on paper before opening the [solution](solution.md).

## 6. Compare with live SIU inference

Compare Qwen4 on validation with the reloaded model, then check what the local rollback changes. The adapter stays on your computer.

1. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Follow the [gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php). Keep your key out of files, source, screenshots and browser pages.
2. Run one command below. The program reads the private `SIU_AI_KEY` if already available or prompts in the terminal with input hidden. It checks `GET /v1/models`. A missing model stops the run. Keep the synthetic examples unchanged.
3. Check for **SIU live**. Record V01 from the reloaded and disabled outputs and compare both with the SIU route. A correct Qwen4 prediction does not prove the adapter was restored. The equality assertions do.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 07 --live
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 07 --live
```

Qwen4 uses [chat completions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) with low reasoning effort. D3-Nano uses [decisions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/d3-nano.md) in Labs 01 and 08. Model answers can change. If access fails, label the offline result explicitly. A replay does not satisfy a live assignment.

## Fix a problem

- If the identity check fails, restore the pinned model revision, original label order and seed. Recreate the adapter in a new run folder.
- If the address refuses a connection, leave the new terminal running and copy its current port. When two runs disagree, first check the **CPU** and **SIU** labels.
- For HTTP 401 or 403, check your assigned key and access. For 429, pause and check capacity. Avoid loops that retry every ticket. For a missing package or model file, follow [the setup checks](../SETUP.md).

## Challenge

Would identical class labels prove identical probabilities? Propose a stronger comparison and a tolerance.

## Submit your work

- The selection and adapter paths
- Nine reload and rollback comparisons
- A Qwen4 disagreement or agreement

Include your prediction, completed function, test result and challenge answer. State whether each comparison was live or recorded. Submit only the necessary synthetic examples. Never submit secrets, model files or local adapters.

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

**Cleanup.** Press **Ctrl+C** for any running viewer. Close the terminal to discard temporary credentials. Keep the environment for the next exercise. At the end, use the [cleanup steps](../SETUP.md) to remove only the local practice artifacts.

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

[Compare with the solution](solution.md) · [Next lab. Publish a ticket classifier model card](../08-capstone/walkthrough.md)
