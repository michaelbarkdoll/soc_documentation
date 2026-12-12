# Lab 01. Choose a customization strategy

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

**Time** 45 minutes. **Before you begin** Basic Python lists and terminal commands.

The ticket says the student forgot a password for a grading system. Would a password example from an online class be useful even though the sites differ?

A **prompt** gives the model instructions. **Retrieval** adds an example chosen from existing data. **Tuning** changes learned numbers. Only the third choice needs training. D3-Nano answers a structured choice question. Qwen4 returns a mapping from ticket ID to label.

## 1. Get the files and predict

1. [Download the illustrated ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip) and extract the whole folder. Windows users choose **Extract All**. In Ubuntu, choose **Extract Here**. Open `START-HERE.html` to find this guide offline.
2. Open `series-07-lora` beside the start page. Keep `01-baselines` next to the other labs. In a checkout, open `API/labs/series-07-lora`. The terminal must start in the folder containing `run.py`.
3. In Windows File Explorer, type `powershell` in that folder’s address bar and press Enter. On a Linux desktop, right-click inside the folder and select **Open in Terminal**. In WSL, open Ubuntu and use `cd` to enter your extracted copy. Confirm with `ls`.
4. Complete [the pinned setup](../SETUP.md) once. Use Python 3.12, CPU PyTorch 2.12.1, Transformers 4.57.6 and PEFT 0.18.1. Allow 4 GB free disk space. The shared setup verifies the model’s revision and three file hashes. For a quick replay with only standard Python 3.12, use `py -3.12` on Windows or `python3.12` in Ubuntu instead of the virtual environment interpreter in step 2.
5. Open `01-baselines/data.json`. Cover the labels and read the messages. V01 mentions a forgotten password. V03 says a phone cannot find the wireless network. V04 describes a booklet waiting in a print queue. Assign one destination per message.

**Your prediction.** Does a help desk need to train a model to route three tickets? Record one expected value or outcome before you run the command.

## 2. Run the offline fixture

Pick one block for your system. A fixture is a saved example you can inspect without a live request. A local data audit runs with the recorded SIU output.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 01 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 01 --fixture --web
```

1. Wait for the terminal to print an address starting with `http://127.0.0.1:`. Copy the entire address, including the port number. Paste it into your browser. The port changes between runs.
2. In WSL, use your Windows browser. In a Linux desktop VM, use the browser inside the same guest. Leave the terminal running. If the computer has no browser, omit `--web` to read the same results in the terminal.
3. Find **First run**. Read across one row, including the column names. Select **Inspect all evidence** or focus it with Tab and press Enter. Compare the displayed evidence with your prediction.
4. Return to the terminal and press **Ctrl+C**. Close the old browser tab before starting another run.

## 3. Examine the local result

The default command runs the local data operations and shows **Local audit / SIU fixture**. The recorded SIU predictions stay fixed. You can repeat the exercise without credentials.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 01 --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 01 --web
```

![All three routing methods agree with the expected labels for the three validation probes.](images/first.jpg)

*Figure 1. Compare three predictions for each ticket. A tie on three examples leaves room for uncertainty.* The screenshot shows the running Windows report. Its SIU comparison is labeled as a fixture.

**Read the evidence**

1. Read the three tickets in data.json. Write down access, network or printing for each.
2. Count matches in each column before looking at the retrieval table.
3. Underline the words that V01 and T15 share. Explain why the example is relevant.

Open `tasks.py` and find `closest`. It compares the set of words in a query with the set in each training example. Common words such as “the” count too. Find the retrieved examples in `02-split/development.json`. Check that the retrieval function looks only at training rows.

**Checkpoint.** V01 maps to access, V03 to network and V04 to printing. Both Qwen4 columns and D3-Nano agree in the reference run. Stop the viewer with **Ctrl+C**.

## 4. Change one thing

Show the three retrieved training tickets alongside the validation IDs. Write down what should stay the same.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 01 --change --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 01 --change --web
```

Open the newly printed address. Check the **Changed example** caption before recording numbers.

![V01 retrieves T15, V03 retrieves T11 and V04 retrieves T03.](images/change.jpg)

*Figure 2. V01 retrieves T15, V03 retrieves T11 and V04 retrieves T03.* The view uses stored SIU responses.

**Explain.** A three-ticket tie cannot establish how either system handles ambiguous requests. Point to one row that supports your explanation. Stop the viewer with **Ctrl+C**.

## 5. Write and test a small function

In your editor open [01-baselines/starter.py](starter.py). Keep the function name and arguments `overlap(left, right)`. Replace the TODO and `raise NotImplementedError` with indented Python. Return the fraction of distinct words shared by two lowercase, space-separated strings. Return 0 for an empty union.

The main program remains a reference demonstration. The exercise tests your function separately so a coding error cannot change the released data or model comparison.

Save the file. In the series folder, run the two commands below. Replace `python` with `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on Linux if you have not activated the environment.

```text
python 01-baselines/tests.py --student
python run.py 01 --test
```

The first command checks your edit. The second checks the reference solution, an error case and both fixture reports. If the first reports an unfinished TODO, save the file and check that you edited the correct numbered folder. If one input fails, trace it on paper before opening the [solution](solution.md).

## 6. Compare with live SIU inference

Ask Qwen4 to classify the probes twice, with and without retrieved training examples. Ask D3-Nano for one choice per probe.

1. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Follow the [gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php). Keep your key out of files, source, screenshots and browser pages.
2. Run one command below. The program reads the private `SIU_AI_KEY` if already available or prompts in the terminal with input hidden. It checks `GET /v1/models`. A missing model stops the run. Keep the synthetic examples unchanged.
3. Check for **SIU live**. Label three tickets before SIU replies. One plain Qwen4 batch, one batch with three retrieved examples and three D3-Nano decisions use the same three validation texts.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 01 --live
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 01 --live
```

Qwen4 uses [chat completions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) with low reasoning effort. D3-Nano uses [decisions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/d3-nano.md) in Labs 01 and 08. Model answers can change. If access fails, label the offline result explicitly. A replay does not satisfy a live assignment.

## Fix a problem

- If D3 returns an error, check that its model ID is listed and that the request goes to /v1/decisions. A chat endpoint cannot substitute for this comparison.
- If the address refuses a connection, leave the new terminal running and copy its current port. When two runs disagree, first check the **CPU** and **SIU** labels.
- For HTTP 401 or 403, check your assigned key and access. For 429, pause and check capacity. Avoid loops that retry every ticket. For a missing package or model file, follow [the setup checks](../SETUP.md).

## Challenge

The email service works over cellular data but fails on campus Wi-Fi. Which route would you try first, and what evidence would change it?

## Submit your work

- A three-row prediction table
- The matching example for V01
- A reason to keep or change the simplest approach

Include your prediction, completed function, test result and challenge answer. State whether each comparison was live or recorded. Submit only the necessary synthetic examples. Never submit secrets, model files or local adapters.

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

**Cleanup.** Press **Ctrl+C** for any running viewer. Close the terminal to discard temporary credentials. Keep the environment for the next exercise. At the end, use the [cleanup steps](../SETUP.md) to remove only the local practice artifacts.

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

[Compare with the solution](solution.md) · [Next lab. Keep related tickets together](../02-split/walkthrough.md)
