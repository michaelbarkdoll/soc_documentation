# Lab 05. SIU knowledge assistant

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**8–12 hours**  Python collections, vectors and search fundamentals.

You are building a gateway help assistant that must cite its answer or admit that the information is missing. Trace a successful answer and a refusal, then improve one failure with a tested code change.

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
py -3 run.py 05 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 05 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

Find the question about connecting to the gateway from home. In corpus.md, look at the two paragraphs in section A. Which one would you quote to answer that question?

![The SIU knowledge assistant practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. In 05-knowledge/corpus.md, find section A. Count its two paragraphs below the source link. They become A1 and A2 in the report.
4. Read the home-access question under Ask one question about gateway access, models or common errors. Predict which paragraph supports an answer.

**Figure 1. The starting screen**

![The question box asks, “How do I connect to the gateway from home?”](images/start.jpg)

## Can you verify the answer from its source?

5. Choose **Run experiment**. Read Answer, including the bracketed ID. Find the matching paragraph in corpus.md and compare the exact words.
6. Under **Initial order**, record the first four IDs. The first row in Evidence gives the best local word match. Copy its Cosine value and inspect the Reranker column.
7. Compare **Selected ID** with Reference ID under Evaluation. Check Source against the guide link in the collection. The teaching passages paraphrase that guide.

**Figure 2. The first result**

![Local TF-IDF selects A1 from the gateway guide. It says to use the SIU VPN off campus and connect directly on campus.](images/result.jpg)

## Check your result

The home question selects A1 with a cosine score near 0.519. The answer copies A1 from the local collection. A citation tells you where to check the claim.

**In your notes**  Record the exact sentence that supports the answer. Then hide the answer and check whether a student could follow the instructions from that sentence alone.

## Ask about something outside the collection

8. Open **Load a sample input** and choose “Where can I buy a parking pass?” Run it. Look for Insufficient evidence in the collection.
9. Check **Initial order** and the first Evidence row. A passage can appear first even when every passage scores zero. Record **Selected ID** and the reason in Source.
10. Now enter “What about my parking budget?” Run again. Which word appears in the first passage? Is it about parking?
11. Record both outcomes. Explain how one shared word can let an irrelevant answer pass the check in run.

**Figure 3. The parking pass question**

![The parking query returns “Insufficient evidence in the collection.” The passage shares no content term with the query.](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Choose Run experiment. Under Experiment results, read the citation at the end of Answer. Scroll past Source and Method to Initial order.
2. Read the four candidate IDs from top to bottom. A1 and A2 are the first two paragraphs of section A. B1 and B2 come from section B.
3. Find A1 in Evidence and compare its text with Answer. The offline assistant uses the first candidate here and appends its ID so you can trace the quotation.

![Initial order lists four candidate passages in sequence, A1, A2, B1 and B2.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Open Load a sample input and choose `Which Qwen4 reasoning effort settings are supported?` Select Run experiment.
2. At the top of Experiment results, read Answer. The passage names low, high and xhigh for Chat Completions. It says medium produces HTTP 400.
3. Find [C1] at the end of the answer. Open corpus.md and check the first paragraph of section C. Compare all three settings and the warning about medium.
4. Compare Source with the link in section C. Then scroll down to Selected ID and Evaluation. The selected and reference IDs should both be C1.

![The answer cites C1 for Qwen4 effort levels low, high and xhigh. It reports HTTP 400 for medium and links to the SIU guide.](images/vm.jpg)

**Explain the difference.** Imagine a draft that cites C1 but recommends medium. Which sentence in the source would you use to correct it? Explain why a valid citation alone cannot establish accuracy.

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 05 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 05 --web --live
```

12. Live mode uses Qwen3 embeddings to shortlist passages, a Qwen3 reranker to reorder them and Qwen4 to choose an ID or decline. Compare **Initial order**, Evidence and **Selected ID**.
13. Offline, record the local ordering and mark reranking as off. You can still check the selection against the passage.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 05 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 05 --test
```

14. Run **Default** and all four sample questions. Time each run. Record the first candidate, first Evidence row ID, selected and reference IDs. Score retrieval on four answerable questions and final choices on all five. Report the refusal separately.
15. In a copy of 05-knowledge/lab.py, change TOP_K from 4 to 2. Restart and repeat with the same inputs. Restore 4 before testing.
16. Write three fresh questions and label them from corpus.md. Develop with two. Save the third for the final check.
17. Improve one failure in lab.py. Add tests in test_lab.py for the failure and a previously correct answer. Run the suite and report any new errors.

## Record where the answer went wrong

Use one row per question. Mark whether the correct passage reached the shortlist, survived ranking and actually supported the answer. A bad shortlist calls for a different fix than a good passage paired with a wrong selection.

## What to submit

- A comparison table for both shortlist lengths, with times, stage IDs and correct denominators.
- Three labeled questions and a record of which you held back.
- Your code change, two tests and the test results.
- A trace of one failure and a trade-off your change introduces.

## If you get stuck

If Evaluation is missing, use the exact sample question, including punctuation. Custom questions need your own reference label and a manual check.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
