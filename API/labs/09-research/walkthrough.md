# Lab 09. Multi-agent research assistant

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**12–18 hours**  Python dictionaries, vectors, retrieval and tests.

Your department wants to know whether caching always saves time. Trace a summary back to its fictional studies, catch a claim that reverses the evidence and build a checker that can flag the mistake.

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
py -3 run.py 09 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 09 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

Locate Research question. The starting question asks about both latency and freshness. Write down what you would need to know to answer each part.

![The Multi-agent research assistant practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Open 09-research/studies.json beside the browser. For S1, S2 and S3, note what was measured and under which conditions.
4. Leave How does caching affect latency and freshness? in Research question. Predict which studies a two-result search might miss.

**Figure 1. The starting screen**

![The research question asks, “How does caching affect latency and freshness?”](images/start.jpg)

## Which two studies were missing?

5. Select **Run experiment**. Read Plan and copy the required study IDs into your notes.
6. Find Ranking. Mark the first two IDs. Use studies.json to see why the top result, about resizing a window, does not answer the caching question.
7. In **Coverage checks**, compare the missing list for width 2 with the list for width 8. Which studies did the expanded search recover?
8. Read Report. Match one sentence to the finding and limitation under Evidence.

**Figure 2. The first result**

![At the two-result cutoff, S2 and S3 are missing. The eight-result check finds every required study.](images/result.jpg)

## Check your result

Only S1 among the first two results belongs to the three required studies. Recall at two is 1/3. Expanding to all eight cards recovers both missing conditions.

**In your notes**  Recall at two is the fraction of required studies found in the first two results. If the question needs three studies, even two good hits leave a gap.

## Check how the question changes the evidence

9. Replace the whole question with Does a cache always reduce latency? Select **Run experiment**. Compare Plan with your first run. Which measurement dropped out?
10. Check that S1 and S3 both appear in the first two positions. Compare the starting and ending times for repeated queries and distinct queries.
11. Now ask Does caching improve student grades? Run again. Under Transitions, look for Abstain before retrieval.
12. Record the empty Evidence list. Leave recall undefined here because there are no required studies to count.

**Figure 3. The question about latency alone**

![For the latency question, the two-result check finds no missing or invalid studies. Accepted is True.](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Select Run experiment. Below the question and collection description, find Plan. The requested studies are S1, S2 and S3.
2. Follow Transitions in order. Circle Analyze top 2 and Analyze top 8 in your notes. Each is followed by Verify quotes.
3. Scroll to Coverage checks. Identify the missing IDs that made a broader search necessary. Then find those IDs under Evidence.

![Plan lists S1, S2 and S3. Transitions shows two results analyzed first, then eight before review and writing.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Return to Research question. Enter `Does caching improve student grades?` and select Run experiment.
2. Find Plan again. This time it shows None. Read both entries under Transitions and locate Abstain before retrieval.
3. Check the Report message and the empty Evidence list. The collection cannot answer this question. It supplies no evidence for either a positive or a negative effect on grades.

![The workflow stops before retrieval. Report says the evidence is insufficient and Evidence shows None.](images/vm.jpg)

**Explain the difference.** Replace “student grades” with “freshness” in the question. Which card would you expect the planner to request, and what could it tell you?

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 09 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 09 --web --live
```

13. With access, run the original question once. The gateway embeds, reranks, reviews and writes. Compare the first two IDs and one cited sentence against the offline run.
14. Offline, trace the same steps in lab.py. Mark which stages use term counts or quotations. Keep rankings separate from your judgment of the summary.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 09 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 09 --test
```

15. Build a five-question table with the two changed questions, How does reranking affect speed and quality? and two of your own. Include one outside the vocabulary. Calculate recall at two and final coverage where defined.
16. Open test_draft_checker_requires_human_semantic_review in 09-research/test_lab.py. Why does the original audit accept a reversed claim?
17. In a copy of lab.py, add check_direction. Match each claim to its cited card. Compare both quantities and units in order. Return needs review for unparseable claims.
18. Keep the baseline test. Add cases for an accurate quote, reversal, changed units, unrelated source and a sentence without numbers. Run the tests and explain a limitation.

## Audit a single claim

Copy a sentence from the draft. Put the cited study, workload, starting value, ending value and units next to it. If a number is present but the direction changed, explain why the reader would reach the wrong conclusion.

## What to submit

- The checker, new tests and test output.
- Your five-question table and a trace of one expansion or abstention.
- A short report on speed and freshness citing the fictional studies and their limitations.
- One comparison of a claim with the original card.

## If you get stuck

If the planner declines a supported topic, include a measurement such as latency or freshness. Use one topic at a time and inspect Plan before changing the search.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
