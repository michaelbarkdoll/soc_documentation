# Lab 02. Keep related tickets together

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

**Time** 45 minutes. **Before you begin** Lab 01 and Python sets.

If T13 and T14 describe the same failure in different words, is one a fair test of a model trained on the other?

A **group** collects variants of one incident. A **split** assigns groups to different jobs. Train to learn, validate to choose and test to estimate performance after selection. **Leakage** lets earlier decisions benefit from data reserved for later checks.

## 1. Get the files and predict

1. [Download the illustrated ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip) and extract the whole folder. Windows users choose **Extract All**. In Ubuntu, choose **Extract Here**. Open `START-HERE.html` to find this guide offline.
2. Open `series-07-lora` beside the start page. Keep `02-split` next to the other labs. In a checkout, open `API/labs/series-07-lora`. The terminal must start in the folder containing `run.py`.
3. In Windows File Explorer, type `powershell` in that folder’s address bar and press Enter. On a Linux desktop, right-click inside the folder and select **Open in Terminal**. In WSL, open Ubuntu and use `cd` to enter your extracted copy. Confirm with `ls`.
4. Complete [the pinned setup](../SETUP.md) once. Use Python 3.12, CPU PyTorch 2.12.1, Transformers 4.57.6 and PEFT 0.18.1. Allow 4 GB free disk space. The shared setup verifies the model’s revision and three file hashes. For a quick replay with only standard Python 3.12, use `py -3.12` on Windows or `python3.12` in Ubuntu instead of the virtual environment interpreter in step 2.
5. Open `02-split/development.json` and find `T13` and `T14`. Write down what both students are unable to do. Open `02-split/groups.json` and find the owner of the `mail` group. The first file holds messages. The second assigns their families.

**Your prediction.** Can changing a few words let the same incident leak into a test? Record one expected value or outcome before you run the command.

## 2. Run the offline fixture

Pick one block for your system. A fixture is a saved example you can inspect without a live request. A local data audit runs with the recorded SIU output.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 02 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 02 --fixture --web
```

1. Wait for the terminal to print an address starting with `http://127.0.0.1:`. Copy the entire address, including the port number. Paste it into your browser. The port changes between runs.
2. In WSL, use your Windows browser. In a Linux desktop VM, use the browser inside the same guest. Leave the terminal running. If the computer has no browser, omit `--web` to read the same results in the terminal.
3. Find **First run**. Read across one row, including the column names. Select **Inspect all evidence** or focus it with Tab and press Enter. Compare the displayed evidence with your prediction.
4. Return to the terminal and press **Ctrl+C**. Close the old browser tab before starting another run.

## 3. Examine the local result

The default command runs the local data operations and shows **Local audit / SIU fixture**. The recorded SIU predictions stay fixed. You can repeat the exercise without credentials.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 02 --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 02 --web
```

![Thirty training, nine validation and nine sealed test tickets belong to disjoint scenario groups.](images/first.jpg)

*Figure 1. No groups cross the split. All nine reviewed test tickets match the seal.* The screenshot shows the running Windows report. Its SIU comparison is labeled as a fixture.

**Read the evidence**

1. Find T13 and T14 in development.json and compare their group values.
2. Read groups.json and locate mail. Check whether it appears under validation.
3. Compare the printed test digest with seal.json. Explain why the human review still matters.

Open `02-split/seal.json`. The course owner checked each of the nine test labels before Qwen4 generated examples. The digest is over ordered, compact JSON with sorted object keys. The program compares it with the constant in `tasks.py`. It checks integrity without printing the protected text. Keep the test file closed until Lab 08.

**Checkpoint.** Expect 30, 9 and 9 tickets with 15, 9 and 9 groups. The reviewed digest starts with 6d356cd13701. The changed example must say Blocked. Stop the viewer with **Ctrl+C**.

## 4. Change one thing

Add mail to validation in memory while it still belongs to training. The audit must block the split. Write down what should stay the same.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 02 --change --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 02 --change --web
```

Open the newly printed address. Check the **Changed example** caption before recording numbers.

![The split stops because mail would appear twice. Three pairs are checked against Qwen4 suggestions.](images/change.jpg)

*Figure 2. The split stops because mail would appear twice. Three pairs are checked against Qwen4 suggestions.* The view uses stored SIU responses.

**Explain.** Randomly splitting individual rows can place paraphrases of the same incident on both sides. Point to one row that supports your explanation. Stop the viewer with **Ctrl+C**.

## 5. Write and test a small function

In your editor open [02-split/starter.py](starter.py). Keep the function name and arguments `shared_groups(train, validation)`. Replace the TODO and `raise NotImplementedError` with indented Python. Return a set of group names present in both lists, even if each appears several times.

The main program remains a reference demonstration. The exercise tests your function separately so a coding error cannot change the released data or model comparison.

Save the file. In the series folder, run the two commands below. Replace `python` with `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on Linux if you have not activated the environment.

```text
python 02-split/tests.py --student
python run.py 02 --test
```

The first command checks your edit. The second checks the reference solution, an error case and both fixture reports. If the first reports an unfinished TODO, save the file and check that you edited the correct numbered folder. If one input fails, trace it on paper before opening the [solution](solution.md).

## 6. Compare with live SIU inference

Have Qwen4 pair six training paraphrases. Compare each suggested pair with the group assignments. No test ticket goes to SIU in this lab.

1. Connect on campus or through the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Follow the [gateway user guide](https://soc.siu.edu/resources/ai-api-gateway.php). Keep your key out of files, source, screenshots and browser pages.
2. Run one command below. The program reads the private `SIU_AI_KEY` if already available or prompts in the terminal with input hidden. It checks `GET /v1/models`. A missing model stops the run. Keep the synthetic examples unchanged.
3. Check for **SIU live**. Qwen4 sees six training messages with IDs. Expected pairs are T13–T14, T01–T19 and T08–T22. The approved groups decide membership even when the model disagrees.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 02 --live
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 02 --live
```

Qwen4 uses [chat completions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) with low reasoning effort. D3-Nano uses [decisions](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/d3-nano.md) in Labs 01 and 08. Model answers can change. If access fails, label the offline result explicitly. A replay does not satisfy a live assignment.

## Fix a problem

- If the checksum differs, recover the approved heldout.json from a fresh ZIP. Never edit the expected digest to make the warning disappear.
- If the address refuses a connection, leave the new terminal running and copy its current port. When two runs disagree, first check the **CPU** and **SIU** labels.
- For HTTP 401 or 403, check your assigned key and access. For 429, pause and check capacity. Avoid loops that retry every ticket. For a missing package or model file, follow [the setup checks](../SETUP.md).

## Challenge

Construct a second version of a training ticket. Where can it go if the wording changes completely but the incident stays the same?

## Submit your work

- Counts for all three splits
- The checksum prefix and group check
- A blocked overlap and its correction

Include your prediction, completed function, test result and challenge answer. State whether each comparison was live or recorded. Submit only the necessary synthetic examples. Never submit secrets, model files or local adapters.

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

**Cleanup.** Press **Ctrl+C** for any running viewer. Close the terminal to discard temporary credentials. Keep the environment for the next exercise. At the end, use the [cleanup steps](../SETUP.md) to remove only the local practice artifacts.

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

[Compare with the solution](solution.md) · [Next lab. Review generated training tickets](../03-augment/walkthrough.md)
