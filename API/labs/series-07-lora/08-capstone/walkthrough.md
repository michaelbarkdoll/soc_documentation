# Lab 08. Publish a ticket classifier model card

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

**Time** 90 minutes. **Before you begin** Labs 01–07 and a frozen validation rule.

What would you tell a help desk if the local model improved on its base but lost to both hosted models?

A **model card** records intended use, data, process, measurements, risks and rollback. **Support** counts examples with each true label. A **false negative** is an example that should have gone to a class and did not.

## 1. Get the files and predict

1. [Download the illustrated ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip) and extract the whole folder. Windows users choose **Extract All**. In Ubuntu, choose **Extract Here**. Open `START-HERE.html` to find this guide offline.
2. Open `series-07-lora` beside the start page. Keep `08-capstone` next to the other labs. In a checkout, open `API/labs/series-07-lora`. The terminal must start in the folder containing `run.py`.
3. In Windows File Explorer, type `powershell` in that folder’s address bar and press Enter. On a Linux desktop, right-click inside the folder and select **Open in Terminal**. In WSL, open Ubuntu and use `cd` to enter your extracted copy. Confirm with `ls`.
4. Complete [the pinned setup](../SETUP.md) once. Use Python 3.12, CPU PyTorch 2.12.1, Transformers 4.57.6 and PEFT 0.18.1. Allow 4 GB free disk space. The shared setup verifies the model’s revision and three file hashes. For a quick replay with only standard Python 3.12, use `py -3.12` on Windows or `python3.12` in Ubuntu instead of the virtual environment interpreter in step 2.
5. First record the rules in `08-capstone/data.json`. Open `experiment.py` and trace `freeze`, `roundtrip` and `heldout` in that order. The program writes its selection before scoring. Record the rank and digests before examining predictions.

**Your prediction.** Would you recommend this classifier after nine held-out examples? Record one expected value or outcome before you run the command.

## 2. Run the offline fixture

Pick one block for your system. A fixture is a saved example you can inspect without a live request. This route uses stored local and SIU outputs. To run the model, follow the CPU step below.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 08 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 08 --fixture --web
```

1. Wait for the terminal to print an address starting with `http://127.0.0.1:`. Copy the entire address, including the port number. Paste it into your browser. The port changes between runs.
2. In WSL, use your Windows browser. In a Linux desktop VM, use the browser inside the same guest. Leave the terminal running. If the computer has no browser, omit `--web` to read the same results in the terminal.
3. Find **First run**. Read across one row, including the column names. Select **Inspect all evidence** or focus it with Tab and press Enter. Compare the displayed evidence with your prediction.
4. Return to the terminal and press **Ctrl+C**. Close the old browser tab before starting another run.

## 3. Examine the local result

Run the following command without `--fixture`. The terminal will show **CPU run / SIU fixture**. The CPU performs the local work. The gateway answers remain the recorded comparison. This step works without internet once the pinned assets are installed. It may take a moment to import PyTorch.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 08 --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 08 --web
```

For a single live assessment, you may instead run the live command in step 6 once and reuse its printed predictions. The class view below uses the published fixture. Compute F1 on your own ledger if your outputs differ.

![The capstone compares the same nine held-out tickets across the base, adapter, Qwen4 and D3-Nano.](images/first.jpg)

*Figure 1. Frozen rank 2 · Same nine tickets for all four systems.* The screenshot shows the running Windows report. Its SIU comparison is labeled as a fixture.

**Read the evidence**

1. Read the selection rule and model revision before running the capstone.
2. Check H01 through H09 against the four sets of predictions.
3. Use the class view to find the largest gap. Write a recommendation and include a rollback procedure.

Open the evidence and copy the four prediction columns without changing the row order. Match the H IDs to the approved rows in `02-split/heldout.json` only at this stage. Use the same nine examples for every method. Keep misses in your table.

**Checkpoint.** Expect four systems with nine predictions each and three examples per class. The class view changes the summary only. Stop the viewer with **Ctrl+C**.

## 4. Change one thing

Show F1 for each route instead of the aggregate score. Use the same saved predictions and keep the selection fixed. Write down what should stay the same.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 08 --fixture --change --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 08 --fixture --change --web
```

Open the newly printed address. Check the **Changed example** caption before recording numbers.

![The class view shows separate access, network and printing F1 for all four systems.](images/change.jpg)

*Figure 2. The class view shows separate access, network and printing F1 for all four systems.* The screenshot shows a CPU reproduction of the frozen reference. The fixture command displays the same scores without fitting again.

**Explain.** The small synthetic test does not establish reliability on real support tickets. Once inspected, it cannot guide another tuning round. Point to one row that supports your explanation. Stop the viewer with **Ctrl+C**.

## 5. Write and test a small function

In your editor open [08-capstone/starter.py](starter.py). Keep the function name and arguments `f1(tp, fp, fn)`. Replace the TODO and `raise NotImplementedError` with indented Python. Return the class F1 from counts of true positives, false positives and false negatives. Use zero when the denominator is zero. Reject negative counts with ValueError.

The main program remains a reference demonstration. The exercise tests your function separately so a coding error cannot change the released data or model comparison.

Save the file. In the series folder, run the two commands below. Replace `python` with `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on Linux if you have not activated the environment.

```text
python 08-capstone/tests.py --student
python run.py 08 --test
```

The first command checks your edit. The second checks the reference solution, an error case and both fixture reports. If the first reports an unfinished TODO, save the file and check that you edited the correct numbered folder. If one input fails, trace it on paper before opening the [solution](solution.md).

## 6. Compare with live SIU inference

After selection is frozen, request one Qwen4 batch and nine D3-Nano choices. Check identical IDs and record all predictions. Do not use those observations to choose a new rank.

1. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Follow the [gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php). Keep your key out of files, source, screenshots and browser pages.
2. Run one command below. The program reads the private `SIU_AI_KEY` if already available or prompts in the terminal with input hidden. It checks `GET /v1/models`. A missing model stops the run. Keep the synthetic examples unchanged.
3. Check for **SIU live**. Run the live command once after freezing the plan. One Qwen4 batch and nine D3-Nano choices address the same H IDs. Comparing stored and live results is a reproducibility check. Never tune from these scores.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 08 --live
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 08 --live
```

Qwen4 uses [chat completions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) with low reasoning effort. D3-Nano uses [decisions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/d3-nano.md) in Labs 01 and 08. Model answers can change. If access fails, label the offline result explicitly. A replay does not satisfy a live assignment.

## Fix a problem

- If a model omits an ID, discard that comparison. Restore access and rerun the same frozen plan. Never drop the missing ticket to improve the score.
- If the address refuses a connection, leave the new terminal running and copy its current port. When two runs disagree, first check the **CPU** and **SIU** labels.
- For HTTP 401 or 403, check your assigned key and access. For 429, pause and check capacity. Avoid loops that retry every ticket. For a missing package or model file, follow [the setup checks](../SETUP.md).

## Challenge

One class has three examples. If one becomes a false negative, how far does its recall fall from a perfect result? Explain the operational cost.

## Submit your work

- A selection record and matched prediction table
- Per-class F1 and overall results
- A model card with limits and rollback

Include your prediction, completed function, test result and challenge answer. State whether each comparison was live or recorded. Submit only the necessary synthetic examples. Never submit secrets, model files or local adapters.

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

**Cleanup.** Press **Ctrl+C** for any running viewer. Close the terminal to discard temporary credentials. Keep the environment for the next exercise. At the end, use the [cleanup steps](../SETUP.md) to remove only the local practice artifacts.

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

[Compare with the solution](solution.md) · [Return to the series](../README.md)
