# Lab 06. Computer vision and accessibility

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**6–10 hours**  Python dictionaries, JSON, precision and recall.

You are reviewing a description of a Save dialog for someone who cannot see it. You will check which controls are present, measure whether their order is correct and draft a usable text alternative.

## Before you begin

[Download the illustrated labs ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-Labs-Illustrated.zip) and extract the entire folder. If you opened `START-HERE.html` from the extracted ZIP, you already have the files. Keep the `API` folder together. Start a notes file for your predictions, observations and changes.

**Pick one environment.** The screenshots show examples from different systems so you can compare what you see. Follow the offline steps on one computer. The first run uses no API key.

Use [Python 3.10 or newer](https://www.python.org/downloads/). The offline examples use the standard library. The commands below start in the folder that contains `API`. Running a command from inside a ZIP will not work.

- **Windows.** Choose **Extract All**. In the extracted folder, click the File Explorer address bar, type `powershell` and press Enter. Run `py -3 --version`. If only `python` works and reports a supported version, use it in place of `py -3`.
- **WSL on Windows.** Open the extracted folder in PowerShell and run `wsl`. In Ubuntu, run `pwd` and `ls`. Look for `API`. If your shell opened elsewhere, use `cd` with the extracted folder’s Linux path under `/mnt/c/`. Run `python3 --version`. Use the Linux commands below and open the printed address in your Windows browser.
- **Linux desktop or VirtualBox.** Extract the ZIP inside Linux. Open a terminal in the extracted folder, run `ls` and `python3 --version`. In a desktop guest, keep both terminal and browser inside the guest. The address points back to the computer running the app. Leave the lab bound to its local address.
- **macOS.** Double-click the ZIP. In Terminal, type `cd ` with a trailing space, drag the folder containing `API` into the window and press Return. Run `ls` and `python3 --version`. Use the Linux commands below.

If you already see `run.py` in your `labs` folder, skip the directory change in step 1. If a command reports that it cannot open a file, run `dir` on Windows or `ls` on Linux or macOS. Check that `run.py` is in the current directory.

## Open the lab offline

1. Open a terminal as described above. From the folder that contains `API`, run `cd API/labs` once. Run the command for your platform below.

**Windows PowerShell**

```powershell
py -3 run.py 06 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 06 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

Open Inspect the sample screenshot or read its text alternative. Record the warning and the order of the two buttons. Leave audit in the editor for the first comparison.

![The Computer vision and accessibility practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Open **Inspect the sample screenshot** or read the text alternative. Write down the title, warning and controls in left-to-right order.
4. Check your transcription against 06-vision/reference.json. Under Choose audit, alt, or compare followed by comma-separated button labels, leave audit in place.

**Figure 1. The starting screen**

![The input is audit. Run experiment compares the practice dialog with the reference transcription.](images/start.jpg)

## Check the dialog against the reference

5. Choose **Run experiment**. Read Method. Offline practice uses a fixed transcription of the supplied image. It never operates your desktop.
6. Compare Observed title, Observed message and Observed buttons with your notes before reading Draft for review. Put a mark beside anything missing or added.
7. Under Scores, find Button precision, Button recall, F1 and **Exact order**. Copy all four. Which of them would catch a swap of the two labels?

**Figure 2. The first result**

![The reported controls appear in the same order as the reference, with Cancel before Save.](images/result.jpg)

## Check your result

The sample lists Cancel on the left and Save on the right. Both labels match the reference, so precision and recall are 1. Their sequence also matches.

**In your notes**  Precision measures how many reported controls are real. Recall measures how many real controls were found. F1 combines these scores without checking position.

## Reverse two labels and check the scores

8. Scroll back to the editor. Replace audit with compare Save, Cancel. Choose **Run experiment**. Read Observed buttons and Reference buttons side by side.
9. Record F1 and **Exact order**. Both names are present, so F1 stays at 1 even though the order check fails.
10. Repeat with compare Save and then compare Cancel, Save, Help. Find Missing and Extra under Scores. Which mistake lowers recall? Which lowers precision?
11. Finally enter compare Save, Save. Count how many times one expected Save can match. Predict the three scores before checking the report.

**Figure 3. Reversed buttons with compare Save, Cancel**

![With the labels reversed, button precision, recall and F1 are all 1.0. Exact order is False.](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Choose Run experiment. Under Experiment results, scroll past Method and Image to Observed title. It should read `Save changes?`
2. Compare Observed message with the original warning, `Your draft has unsaved changes.` Check the punctuation as well as the words.
3. Read Observed buttons and Reference buttons in order. Both lists start with Cancel and end with Save. This is the result to compare with your next prediction.

![The title is “Save changes?” The message warns of unsaved changes. Both button lists show Cancel followed by Save.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Replace audit with `compare Save` in the editor. This predicts a single button. Choose Run experiment.
2. Scroll down to Scores below Reference buttons. Button precision is 1.0 because the one label you supplied is present. Button recall is 0.5 because you found one of the two buttons.
3. Find Missing and Extra. Missing lists cancel in lowercase. Extra shows None. Which choice would someone reading this description miss?
4. Check F1 and Exact order. Twice the one match divided by three total labels gives 0.667 after rounding. Exact order is False because a label is missing.

![With only Save predicted, precision is 1.0, recall 0.5 and F1 0.667. Cancel is missing and Exact order is False.](images/vm.jpg)

**Explain the difference.** Predict how the scores would change if your description included both real buttons and an extra Help button. Which measure would fall, precision or recall?

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 06 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 06 --web --live
```

12. In live mode, run audit and then alt. Holo4 transcribes the synthetic image. Qwen4 turns those observations into prose. Decide where any error first appeared.
13. Offline, compare your own description with the template and record untested model behavior as pending. The compare inputs always stay local.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 06 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 06 --test
```

14. Complete your five-row table by running compare Cancel, Save. For each row count matched labels once per expected occurrence. Calculate F1 as twice the matches divided by the total number of predicted and reference labels.
15. In a working copy of 06-vision/lab.py, add an order score to measure. One option divides the longest shared sequence in order by the reference length. Keep precision and recall visible.
16. Add tests in test_lab.py for reversed, duplicated and empty predictions. Run the suite. Explain how an extra label can leave the order score unchanged.
17. Rewrite the description. Design a separate check for keyboard focus, activation and accessible names in a working interface.

## Make a scoring sheet

For each predicted list, write the matched count, missed controls, extra controls, precision, recall, F1 and order result. Then run alt in the editor. Underline one phrase you can verify from the picture and one detail you would add.

## What to submit

- Five predictions with scores and the practical consequence of each mistake.
- An annotated comparison of the observations and draft, plus your corrected description.
- The order metric, its three tests and results.
- A manual accessibility review plan that identifies which checks remain pending.

## If you get stuck

If compare fails, put one space after compare and separate labels with commas. To test an empty prediction, pass an empty button list to measure in test_lab.py.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
