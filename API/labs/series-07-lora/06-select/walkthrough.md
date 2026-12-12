# Lab 06. Select a rank on validation

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

**Time** 75 minutes. **Before you begin** Lab 05 and the definition of F1.

If two ranks have equal validation F1, what should the experiment choose before seeing the test?

**Validation** means measuring candidates on data set aside for choosing settings. **Macro F1** gives each route equal weight. A **tie rule** specifies what to do when scores are exactly equal.

## 1. Get the files and predict

1. [Download the illustrated ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip) and extract the whole folder. Windows users choose **Extract All**. In Ubuntu, choose **Extract Here**. Open `START-HERE.html` to find this guide offline.
2. Open `series-07-lora` beside the start page. Keep `06-select` next to the other labs. In a checkout, open `API/labs/series-07-lora`. The terminal must start in the folder containing `run.py`.
3. In Windows File Explorer, type `powershell` in that folder’s address bar and press Enter. On a Linux desktop, right-click inside the folder and select **Open in Terminal**. In WSL, open Ubuntu and use `cd` to enter your extracted copy. Confirm with `ls`.
4. Complete [the pinned setup](../SETUP.md) once. Use Python 3.12, CPU PyTorch 2.12.1, Transformers 4.57.6 and PEFT 0.18.1. Allow 4 GB free disk space. The shared setup verifies the model’s revision and three file hashes. For a quick replay with only standard Python 3.12, use `py -3.12` on Windows or `python3.12` in Ubuntu instead of the virtual environment interpreter in step 2.
5. Check `06-select/data.json` before reading results. Write the rule in your notebook. Train the candidates independently with the same seed and learning rate. Only rank changes. Alpha is twice the rank throughout, so the ratio stays fixed.

**Your prediction.** Should a larger adapter win a tie? Record one expected value or outcome before you run the command.

## 2. Run the offline fixture

Pick one block for your system. A fixture is a saved example you can inspect without a live request. This route uses stored local and SIU outputs. To run the model, follow the CPU step below.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 06 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 06 --fixture --web
```

1. Wait for the terminal to print an address starting with `http://127.0.0.1:`. Copy the entire address, including the port number. Paste it into your browser. The port changes between runs.
2. In WSL, use your Windows browser. In a Linux desktop VM, use the browser inside the same guest. Leave the terminal running. If the computer has no browser, omit `--web` to read the same results in the terminal.
3. Find **First run**. Read across one row, including the column names. Select **Inspect all evidence** or focus it with Tab and press Enter. Compare the displayed evidence with your prediction.
4. Return to the terminal and press **Ctrl+C**. Close the old browser tab before starting another run.

## 3. Examine the local result

Run the following command without `--fixture`. The terminal will show **CPU run / SIU fixture**. The CPU performs the local work. The gateway answers remain the recorded comparison. This step works without internet once the pinned assets are installed. It may take a moment to import PyTorch.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 06 --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 06 --web
```

![The comparison shows rank 2 and rank 4 validation scores, trainable counts and the selected rank.](images/first.jpg)

*Figure 1. Rank 2 wins on validation. Ties go to the smaller rank.* The screenshot shows the running Windows report. Its SIU comparison is labeled as a fixture.

**Read the evidence**

1. Cover the winner line and compare the rows yourself.
2. Find the selected rank using validation macro F1. Apply the tie rule only if needed.
3. Read the proposed probe and decide which label you would expect. Justify your choice.

Inspect `winner` in `experiment.py`. The comparison key puts the unrounded score first and the negative rank second. Open the evidence. With perfect adapter validation, the gateway analyzes the base errors. Otherwise it examines the selected adapter’s mistakes.

**Checkpoint.** The main comparison has two ranks and the exploration has three. Neither comparison reports a test score. Stop the viewer with **Ctrl+C**.

## 4. Change one thing

Add rank 8 in a separate exploratory comparison. The frozen release rule still considers only ranks 2 and 4. Write down what should stay the same.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 06 --change --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 06 --change --web
```

Open the newly printed address. Check the **Changed example** caption before recording numbers.

![The exploration adds rank 8 and labels the expanded comparison as exploratory.](images/change.jpg)

*Figure 2. The exploration adds rank 8 and labels the expanded comparison as exploratory.* The view uses stored SIU responses.

**Explain.** Looking at the final test scores while choosing a rank turns the test into another validation set. Point to one row that supports your explanation. Stop the viewer with **Ctrl+C**.

## 5. Write and test a small function

In your editor open [06-select/starter.py](starter.py). Keep the function name and arguments `choose(scores)`. Replace the TODO and `raise NotImplementedError` with indented Python. Given a dict mapping integer ranks to validation macro F1, return the rank with the highest score. Prefer smaller ranks on ties. Raise ValueError for empty input.

The main program remains a reference demonstration. The exercise tests your function separately so a coding error cannot change the released data or model comparison.

Save the file. In the series folder, run the two commands below. Replace `python` with `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on Linux if you have not activated the environment.

```text
python 06-select/tests.py --student
python run.py 06 --test
```

The first command checks your edit. The second checks the reference solution, an error case and both fixture reports. If the first reports an unfinished TODO, save the file and check that you edited the correct numbered folder. If one input fails, trace it on paper before opening the [solution](solution.md).

## 6. Compare with live SIU inference

Ask Qwen4 to examine validation mistakes and propose a harder probe. When the adapter makes no mistakes, the program uses the base errors. Treat its explanation as a hypothesis.

1. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Follow the [gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php). Keep your key out of files, source, screenshots and browser pages.
2. Run one command below. The program reads the private `SIU_AI_KEY` if already available or prompts in the terminal with input hidden. It checks `GET /v1/models`. A missing model stops the run. Keep the synthetic examples unchanged.
3. Check for **SIU live**. Read the returned pattern as a hypothesis. If Qwen4 analyzed the base model, run `python run.py 05 --fixture` in the active environment and find the **Base** column. Otherwise use the selected rank’s predictions from Lab 06. Look for an exception to the proposed pattern. Keep the test set sealed.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 06 --live
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 06 --live
```

Qwen4 uses [chat completions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) with low reasoning effort. D3-Nano uses [decisions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/d3-nano.md) in Labs 01 and 08. Model answers can change. If access fails, label the offline result explicitly. A replay does not satisfy a live assignment.

## Fix a problem

- If the rounded scores look equal, compare the full values in fixture.json or the saved selection. Use the smaller rank only for an exact tie.
- If the address refuses a connection, leave the new terminal running and copy its current port. When two runs disagree, first check the **CPU** and **SIU** labels.
- For HTTP 401 or 403, check your assigned key and access. For 429, pause and check capacity. Avoid loops that retry every ticket. For a missing package or model file, follow [the setup checks](../SETUP.md).

## Challenge

If two ranks make different mistakes but have the same macro F1, what extra validation evidence would help decide between them?

## Submit your work

- A ranked validation table
- The tie rule and winning rank
- One new validation probe with a predicted label

Include your prediction, completed function, test result and challenge answer. State whether each comparison was live or recorded. Submit only the necessary synthetic examples. Never submit secrets, model files or local adapters.

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

**Cleanup.** Press **Ctrl+C** for any running viewer. Close the terminal to discard temporary credentials. Keep the environment for the next exercise. At the end, use the [cleanup steps](../SETUP.md) to remove only the local practice artifacts.

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

[Compare with the solution](solution.md) · [Next lab. Reload and roll back an adapter](../07-reload/walkthrough.md)
