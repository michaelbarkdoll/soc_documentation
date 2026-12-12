# Lab 03. Semantic search engine

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**4–6 hours**  Python lists, dictionaries and vector dot products.

A student asks how to use university resources from home. You will compare two search methods, check which passages actually help and write a short recommendation based on two questions the system has never seen.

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
py -3 run.py 03 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 03 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

In Search the fictional campus handbook, read the question about using university resources from home. Which words describe what the person needs, and which simply describe the university?

![The Semantic search engine practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Open 03-semantic-search/corpus.json. Each document has two paragraphs. A label such as vpn.1 identifies paragraph one of the vpn document.
4. Read Search the fictional campus handbook in the browser. Leave the question unchanged. Predict which document should help the student and write down one reason.

**Figure 1. The starting screen**

![The handbook search box asks, “How do I use university resources from home?”](images/start.jpg)

## Which passage answers the question?

5. Choose **Run experiment**. Under Corpus, check that the search has ten paragraph chunks. Find Vector dimensions to see how many numbers represent each passage.
6. In Keyword results, copy the first Chunk ID and underline the words it shares with the question. Does the passage explain how to connect from home?
7. Repeat with Hand-built concepts results. Read the passage before judging the score. Look up both IDs in corpus.json to check the source wording.

**Figure 2. The first result**

![TF-IDF ranks center first but misses vpn, print, books and git. Hand-built concepts rank all five targets first.](images/result.jpg)

## Check your result

Keyword search puts center.1 first because it contains “university resources.” The hand-built word groups connect “home” with remote access and return vpn.1. Only the latter explains how to connect.

**In your notes**  Mark each passage helpful or unhelpful before looking at the scores. Record the rank of the first helpful passage for each method.

## Change the wording and measure the ranking

8. Scroll up and replace the question with “How can I connect to the VPN?” Choose **Run experiment**. Record the first chunk for both methods.
9. Try “I need access from my apartment.” Compare the keyword passage with your previous one. Find the matching word in the passage itself.
10. Find **First relevant chunk positions**. Each row scores one fixed question. A rank of 1 earns one point, rank 2 earns half and a miss earns zero.
11. Average those five scores and compare with Five labeled questions. Your custom text changes the displayed search results while the five-question evaluation stays fixed.

**Figure 3. The five fixed questions**

![TF-IDF scores 1/5 for first place and 0.2 for mean reciprocal rank. Hand-built concepts score 5/5 and 1.0.](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Select Run experiment. Under Experiment results, check that Question repeats the home-access question. Corpus should report 10 paragraph chunks.
2. Find Vector dimensions immediately below Corpus. TF-IDF uses 98 word features. The hand-built method uses five groups of related words. Both methods represent the same ten passages.
3. Scroll to the two result lists. Read the first passage in each and decide whether it helps someone connect from home.

![The home-access query searches ten chunks. TF-IDF uses 98 dimensions and hand-built concepts use five.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Open Load a sample input and select `Can I keep a borrowed textbook longer?` Confirm the wording in the search box and choose Run experiment.
2. Scroll past Keyword results to Hand-built concepts results. Read the Chunk and Score columns. Both books.1 and books.2 score 1.0.
3. Read each Passage. The first tells you to select Renew before the due date. The second tells you how to place a hold when all copies are checked out.
4. Write down which passage answers the question. Explain why identical scores can hide a difference between renewing an existing loan and reserving another copy.

![Both library passages score 1.0. The first explains renewal before the due date. The second explains placing a hold.](images/vm.jpg)

**Explain the difference.** Try asking about a book that has no available copies. Which passage would you want first? Compare your prediction with the search results and explain any mismatch.

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 03 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 03 --web --live
```

12. In live mode, Qwen3-Embedding-4B represents the questions and passages as learned vectors. Repeat the default query. Compare the first relevant position and the text of the leading passage.
13. Offline, compare TF-IDF keyword weighting with the hand-built concept groups. Explain how choosing those groups for this handbook might influence the result.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 03 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 03 --test
```

14. In 03-semantic-search/lab.py, read terms, tfidf and cosine. Explain how common words are removed and rare words receive more weight. For vectors [3, 4] and [6, 8], divide their dot product by the product of their lengths.
15. Get two new questions from a partner. Agree on the target document for each before searching. Record its first rank in each method. If needed, change ranking[:3] to ranking[:10] in summarize in a copy and restart.
16. Compute mean reciprocal rank separately for these two questions. Keep the built-in five-question scores separate.
17. Ask something the handbook cannot answer. Suggest one rule for withholding misleading results and name a useful query it might reject.

## Keep a search log

Use one row per question and method. Include the target, the first result, its relevance, the first correct rank and the reciprocal score. A correct result in fourth place contributes 0.25.

## What to submit

- Two leading passages for the default query, with chunk IDs and your relevance judgment.
- One cosine calculation with intermediate values.
- A table of two fresh questions, targets, ranks and means for each method.
- A misleading result, a proposed improvement and the limits of your offline or live comparison.

## If you get stuck

If you see No term overlap, check which words remain after filtering. Only terms in the passages have keyword weights. Record a miss rather than guessing a rank.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
