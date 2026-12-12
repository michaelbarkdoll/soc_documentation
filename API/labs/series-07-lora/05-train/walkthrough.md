# Lab 05. Train a small LoRA adapter

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

**Time** 75 minutes. **Before you begin** Lab 04 and a verified CPU setup.

If the base stays frozen, why can predictions change after an optimizer step?

**LoRA** learns two small matrices for each selected projection. Their inner dimension is the **rank**. The original weights stay frozen. A separate copy of the three-class output head learns alongside the adapter. An **epoch** visits all training rows once.

## 1. Get the files and predict

1. [Download the illustrated ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip) and extract the whole folder. Windows users choose **Extract All**. In Ubuntu, choose **Extract Here**. Open `START-HERE.html` to find this guide offline.
2. Open `series-07-lora` beside the start page. Keep `05-train` next to the other labs. In a checkout, open `API/labs/series-07-lora`. The terminal must start in the folder containing `run.py`.
3. In Windows File Explorer, type `powershell` in that folder’s address bar and press Enter. On a Linux desktop, right-click inside the folder and select **Open in Terminal**. In WSL, open Ubuntu and use `cd` to enter your extracted copy. Confirm with `ls`.
4. Complete [the pinned setup](../SETUP.md) once. Use Python 3.12, CPU PyTorch 2.12.1, Transformers 4.57.6 and PEFT 0.18.1. Allow 4 GB free disk space. The shared setup verifies the model’s revision and three file hashes. For a quick replay with only standard Python 3.12, use `py -3.12` on Windows or `python3.12` in Ubuntu instead of the virtual environment interpreter in step 2.
5. Read `05-train/data.json`. At rank 4, calculate `4 projections × 2 matrices × 128 × 4`. Add `128 × 3 + 3` for the head. In `engine.py` find `loss.backward()`, which calculates gradients, and `optimizer.step()`, which applies them.

**Your prediction.** Which weights actually change when the classifier learns? Record one expected value or outcome before you run the command.

## 2. Run the offline fixture

Pick one block for your system. A fixture is a saved example you can inspect without a live request. This route uses stored local and SIU outputs. To run the model, follow the CPU step below.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 05 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 05 --fixture --web
```

1. Wait for the terminal to print an address starting with `http://127.0.0.1:`. Copy the entire address, including the port number. Paste it into your browser. The port changes between runs.
2. In WSL, use your Windows browser. In a Linux desktop VM, use the browser inside the same guest. Leave the terminal running. If the computer has no browser, omit `--web` to read the same results in the terminal.
3. Find **First run**. Read across one row, including the column names. Select **Inspect all evidence** or focus it with Tab and press Enter. Compare the displayed evidence with your prediction.
4. Return to the terminal and press **Ctrl+C**. Close the old browser tab before starting another run.

## 3. Examine the local result

Run the following command without `--fixture`. The terminal will show **CPU run / SIU fixture**. The CPU performs the local work. The gateway answers remain the recorded comparison. This step works without internet once the pinned assets are installed. It may take a moment to import PyTorch.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 05 --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 05 --web
```

![The rank 4 run trains 4,483 parameters. The table compares the base, adapter and Qwen4.](images/first.jpg)

*Figure 1. Rank 4 · 4,483 of 4,390,790 parameters trainable. Recorded LoRA update.* The screenshot shows the running Windows report. Its SIU comparison is labeled as a fixture.

**Read the evidence**

1. Locate the training call in experiment.py and the optimizer step in engine.py.
2. Count the six loss readings. Subtract the last from the first.
3. Read the same validation ID across the three systems. Identify one change or explain one agreement.

Expand the evidence to see the optimizer steps. There are 34 rows and batches of eight. Four full batches leave two rows for a fifth step. Six epochs therefore make 30 steps. The check compares actual low-rank tensors before and after training. Lower loss alone would not prove that LoRA changed.

**Checkpoint.** Check the low-rank change flag and 30 optimizer steps. Rank 4 has 4,483 trainable parameters. Rank 2 has 2,435. Stop the viewer with **Ctrl+C**.

## 4. Change one thing

Restart from the same base at rank 2 instead of rank 4. Hold the learning rate, seed, data and epoch count fixed. Write down what should stay the same.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 05 --change --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 05 --change --web
```

Open the newly printed address. Check the **Changed example** caption before recording numbers.

![Rank 2 trains 2,435 parameters and shows a new six-epoch loss trace.](images/change.jpg)

*Figure 2. Rank 2 trains 2,435 parameters and shows a new six-epoch loss trace.* The view uses stored SIU responses.

**Explain.** Lower loss on training tickets does not by itself establish better predictions on new incidents. Point to one row that supports your explanation. Stop the viewer with **Ctrl+C**.

## 5. Write and test a small function

In your editor open [05-train/starter.py](starter.py). Keep the function name and arguments `trainable(rank)`. Replace the TODO and `raise NotImplementedError` with indented Python. Count one 128 by rank matrix and one rank by 128 matrix for each of four projections, plus a three-class head with 128 inputs and three biases. Only ranks 2, 4 and 8 are supported. Raise ValueError otherwise.

The main program remains a reference demonstration. The exercise tests your function separately so a coding error cannot change the released data or model comparison.

Save the file. In the series folder, run the two commands below. Replace `python` with `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on Linux if you have not activated the environment.

```text
python 05-train/tests.py --student
python run.py 05 --test
```

The first command checks your edit. The second checks the reference solution, an error case and both fixture reports. If the first reports an unfinished TODO, save the file and check that you edited the correct numbered folder. If one input fails, trace it on paper before opening the [solution](solution.md).

## 6. Compare with live SIU inference

Ask Qwen4 for the nine validation routes. Compare its predictions with the untuned and adapted local outputs.

1. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Follow the [gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php). Keep your key out of files, source, screenshots and browser pages.
2. Run one command below. The program reads the private `SIU_AI_KEY` if already available or prompts in the terminal with input hidden. It checks `GET /v1/models`. A missing model stops the run. Keep the synthetic examples unchanged.
3. Check for **SIU live**. Use the same validation IDs for the SIU batch. Compare expected, base, adapter and Qwen4 labels. On V01 the reference improves from printing to access. No weights are sent to the gateway.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 05 --live
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 05 --live
```

Qwen4 uses [chat completions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) with low reasoning effort. D3-Nano uses [decisions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/d3-nano.md) in Labs 01 and 08. Model answers can change. If access fails, label the offline result explicitly. A replay does not satisfy a live assignment.

## Fix a problem

- If you see a replay label, remove --fixture after installing the toolkit. A saved result is not evidence that your CPU updated a weight.
- If the address refuses a connection, leave the new terminal running and copy its current port. When two runs disagree, first check the **CPU** and **SIU** labels.
- For HTTP 401 or 403, check your assigned key and access. For 429, pause and check capacity. Avoid loops that retry every ticket. For a missing package or model file, follow [the setup checks](../SETUP.md).

## Challenge

What fraction of trainable parameters belongs to the classifier at each rank? Why does that fraction change?

## Submit your work

- Counts for two ranks
- First and final loss values
- A validation disagreement or a matching prediction

Include your prediction, completed function, test result and challenge answer. State whether each comparison was live or recorded. Submit only the necessary synthetic examples. Never submit secrets, model files or local adapters.

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

**Cleanup.** Press **Ctrl+C** for any running viewer. Close the terminal to discard temporary credentials. Keep the environment for the next exercise. At the end, use the [cleanup steps](../SETUP.md) to remove only the local practice artifacts.

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

[Compare with the solution](solution.md) · [Next lab. Select a rank on validation](../06-select/walkthrough.md)
