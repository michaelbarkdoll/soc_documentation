# Series 4, Lab 03. Choose passage boundaries

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

**[Open the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md) · [Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides and speaker notes](instructor.pptx)

**Time** 75–105 minutes  
**Preparation** List slices and Lab 02  
**Live task** Qwen3 embeddings through SIU

**What if the number 48 ends one passage and the word hours starts the next?** A student asks how long a camera loan lasts. The search engine can return a passage containing the right number while leaving its unit behind.

A chunk is a slice of text. Overlap repeats words across neighboring slices. An embedding is a list of numbers used to compare meaning. The stride is the distance between starts.

## Objectives

- Calculate the next window start by hand.
- Compare 8-word and 16-word chunks on one question.
- Measure how often a complete fact survives each split.

## Begin offline

Use the [series setup](../README.md) to install Python 3.12, Chroma 1.5.5 and pypdf 6.8.0 from [requirements.txt](../requirements.txt). Open a terminal in `API/labs/series-04-rag`. These commands run the offline checks and start the browser exercise. The last command stays open until you press Ctrl+C.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 03 --test
.\.venv\Scripts\python.exe run.py 03 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 03 --test
.venv/bin/python run.py 03 --web
```

1. **Predict.** Count the words in the first sentence of loans.html. Mark words 8 and 9. Write which of two consecutive 8-word windows would contain both the quantity and unit without overlap.
2. **Run.** Open the printed URL. Select **Run example**. Look at the windows for each size. Find the source offsets for 48 and hours. Compare the highest similarity with the text that would be sent to the answer writer.
3. **Change.** Select **Try the change**. Repeat four words at each boundary. Calculate the new starts for size 8. Compare words 5 through 12 with the first eight words. Leave the question and source unchanged.
4. **Verify.** The combined count rises to seven chunks. Two now carry the complete phrase. One is the overlapping short window and one is the original long window. Open **Inspect the trace** and check the fields `start`, `end`, `size`, `text`, `cosine`.
5. **Explain.** Would you prefer the highest scoring passage if it has only the number? Give a reason that depends on the answer the student needs.

## Your code

Open [`03-chunks/starter.py`](starter.py) and find `rule(size, overlap)`. Return the distance between consecutive window starts. Reject negative overlap or overlap at least as large as size with ValueError. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[8, 0]`. Each item is a separate argument. Predict the return value on paper, then check it against `8`. [tests.py](tests.py) checks 5 cases before the web examples run.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 03 --student --test
.\.venv\Scripts\python.exe run.py 03 --student
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 03 --student --test
.venv/bin/python run.py 03 --student
```

The first command checks your rule with the fixtures. The second prints the experiment trace using your rule. See [the worked code](solved.py) after your attempt.

## Live SIU task

Connect to campus or VPN. Enter your key privately when prompted and use only the synthetic examples. Use Qwen3 to embed both passage sizes and the loan question. Compare the top window for each size with its exact wording. Record the offsets and whether the complete phrase survived. Check `/v1/embeddings` under `calls`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 03 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 03 --live
```

## Challenge

On paper use 10-word windows with 2 words of overlap. List every span until the last word, calculate the stride and identify all spans containing the duration.

**If you get stuck.** An overlap equal to the size would advance zero words. Keep overlap nonnegative and smaller than size. Recount the last partial window only once.

**Cleanup.** Stop the server, save your work and remove only this lab’s generated `.s04/03` directory when you finish. See the [walkthrough](walkthrough.md) for setup, trace examples and full cleanup steps.

## What to submit

- A prediction, first result and changed result. Include **Complete chunks**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Complete chunks using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen3 embeddings result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Lesson data](lesson.json) · [Starting evidence](../campus/sources/loans.html) · [Launcher](../run.py) · [Implementation](../engine.py) · [All illustrated labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip)
