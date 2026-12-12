# Lab 03. Review generated training tickets

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

**Time** 60 minutes. **Before you begin** Lab 02 and basic dictionaries.

Why can a ticket have the right label and still be unsuitable training data?

**Augmentation** adds examples. A **paraphrase** restates an incident. **Deduplication** removes copies and near copies. A proposed label can pass a meaning check yet fail a duplicate check.

## 1. Get the files and predict

1. [Download the illustrated ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip) and extract the whole folder. Windows users choose **Extract All**. In Ubuntu, choose **Extract Here**. Open `START-HERE.html` to find this guide offline.
2. Open `series-07-lora` beside the start page. Keep `03-augment` next to the other labs. In a checkout, open `API/labs/series-07-lora`. The terminal must start in the folder containing `run.py`.
3. In Windows File Explorer, type `powershell` in that folder’s address bar and press Enter. On a Linux desktop, right-click inside the folder and select **Open in Terminal**. In WSL, open Ubuntu and use `cd` to enter your extracted copy. Confirm with `ls`.
4. Complete [the pinned setup](../SETUP.md) once. Use Python 3.12, CPU PyTorch 2.12.1, Transformers 4.57.6 and PEFT 0.18.1. Allow 4 GB free disk space. The shared setup verifies the model’s revision and three file hashes. For a quick replay with only standard Python 3.12, use `py -3.12` on Windows or `python3.12` in Ubuntu instead of the virtual environment interpreter in step 2.
5. Open `03-augment/data.json` and find A02. Follow its source T21 to `02-split/development.json`. Decide whether the new sentence keeps the original issue. Then compare how much wording changed. Write separate decisions for meaning and novelty.

**Your prediction.** How many proposed paraphrases should become training examples? Record one expected value or outcome before you run the command.

## 2. Run the offline fixture

Pick one block for your system. A fixture is a saved example you can inspect without a live request. A local data audit runs with the recorded SIU output.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 03 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 03 --fixture --web
```

1. Wait for the terminal to print an address starting with `http://127.0.0.1:`. Copy the entire address, including the port number. Paste it into your browser. The port changes between runs.
2. In WSL, use your Windows browser. In a Linux desktop VM, use the browser inside the same guest. Leave the terminal running. If the computer has no browser, omit `--web` to read the same results in the terminal.
3. Find **First run**. Read across one row, including the column names. Select **Inspect all evidence** or focus it with Tab and press Enter. Compare the displayed evidence with your prediction.
4. Return to the terminal and press **Ctrl+C**. Close the old browser tab before starting another run.

## 3. Examine the local result

The default command runs the local data operations and shows **Local audit / SIU fixture**. The recorded SIU predictions stay fixed. You can repeat the exercise without credentials.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 03 --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 03 --web
```

![Four proposals pass the audit. Three duplicates, a protected overlap and a label mismatch are excluded.](images/first.jpg)

*Figure 1. 4 examples pass. 34 training rows in this illustration. The frozen copy is unchanged.* The screenshot shows the running Windows report. Its SIU comparison is labeled as a fixture.

**Read the evidence**

1. Compare A01 with source T13 in the preceding lab. Does it preserve the same problem?
2. Read the decisions for A07, A08 and A09. Identify which one copies a validation probe.
3. Count the accepted IDs again after withholding A01. Confirm that training.json still contains 34 rows.

Open `tasks.py` at `review`. The program checks source and label, length, protected text, duplicates and review status. It keeps the original training group. Normalized text uses lowercase letters and digits. A character similarity of at least 0.88 counts as a near duplicate. A human still needs to consider meaning.

**Checkpoint.** The reference accepts four and holds none. The variation holds one. Only the reviewed copy is used by the later labs. Stop the viewer with **Ctrl+C**.

## 4. Change one thing

Withhold approval for A01. Recalculate the count without changing the frozen training copy. Write down what should stay the same.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 03 --change --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 03 --change --web
```

Open the newly printed address. Check the **Changed example** caption before recording numbers.

![Pausing A01 leaves three accepted proposals and 33 training rows in the illustration.](images/change.jpg)

*Figure 2. Pausing A01 leaves three accepted proposals and 33 training rows in the illustration.* The view uses stored SIU responses.

**Explain.** Sharing a label is insufficient. A proposal can repeat a validation example or describe another issue. Point to one row that supports your explanation. Stop the viewer with **Ctrl+C**.

## 5. Write and test a small function

In your editor open [03-augment/starter.py](starter.py). Keep the function name and arguments `normalize(text)`. Replace the TODO and `raise NotImplementedError` with indented Python. Return lowercase ASCII words and digits separated by single spaces. Treat punctuation as space.

The main program remains a reference demonstration. The exercise tests your function separately so a coding error cannot change the released data or model comparison.

Save the file. In the series folder, run the two commands below. Replace `python` with `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on Linux if you have not activated the environment.

```text
python 03-augment/tests.py --student
python run.py 03 --test
```

The first command checks your edit. The second checks the reference solution, an error case and both fixture reports. If the first reports an unfinished TODO, save the file and check that you edited the correct numbered folder. If one input fails, trace it on paper before opening the [solution](solution.md).

## 6. Compare with live SIU inference

Ask Qwen4 for six paraphrases of training examples. Inspect the separate list for meaning and proposed labels. No live suggestion enters the training file automatically.

1. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Follow the [gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php). Keep your key out of files, source, screenshots and browser pages.
2. Run one command below. The program reads the private `SIU_AI_KEY` if already available or prompts in the terminal with input hidden. It checks `GET /v1/models`. A missing model stops the run. Keep the synthetic examples unchanged.
3. Check for **SIU live**. In the terminal, find **Separate Qwen4 proposals for review only**. Compare two proposals with their training sources and record accept, revise or reject in your own notes. The reproducible run uses the reviewed four additions only.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 03 --live
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 03 --live
```

Qwen4 uses [chat completions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) with low reasoning effort. D3-Nano uses [decisions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/d3-nano.md) in Labs 01 and 08. Model answers can change. If access fails, label the offline result explicitly. A replay does not satisfy a live assignment.

## Fix a problem

- If the filter surprises you, compare lowercase alphanumeric words and punctuation first. Then check the source ID, group and similarity score.
- If the address refuses a connection, leave the new terminal running and copy its current port. When two runs disagree, first check the **CPU** and **SIU** labels.
- For HTTP 401 or 403, check your assigned key and access. For 429, pause and check capacity. Avoid loops that retry every ticket. For a missing package or model file, follow [the setup checks](../SETUP.md).

## Challenge

Would a similarity threshold of 0.95 catch more or fewer near duplicates than 0.88? Explain how to check without exposing the test set.

## Submit your work

- Decisions for all nine candidates
- One rejected example with a reason
- The clean training count before and after the change

Include your prediction, completed function, test result and challenge answer. State whether each comparison was live or recorded. Submit only the necessary synthetic examples. Never submit secrets, model files or local adapters.

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

**Cleanup.** Press **Ctrl+C** for any running viewer. Close the terminal to discard temporary credentials. Keep the environment for the next exercise. At the end, use the [cleanup steps](../SETUP.md) to remove only the local practice artifacts.

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

[Compare with the solution](solution.md) · [Next lab. Inspect tokens and a local baseline](../04-tokenize/walkthrough.md)
