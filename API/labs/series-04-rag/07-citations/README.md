# Series 4, Lab 07. Answer with evidence or decline

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

**[Open the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md) · [Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides and speaker notes](instructor.pptx)

**Time** 90–120 minutes  
**Preparation** Substring tests and Lab 06  
**Live task** Qwen4 through SIU

**Which part of a retrieved passage actually proves the answer?** A parking question and a loan question both sound like campus business. The handbook documents only one. Your assistant must distinguish a related search result from proof.

A citation connects a claim to a source. Citation support checks whether that source actually backs the claim. Abstention means deliberately withholding an answer when the evidence is insufficient.

## Objectives

- Verify a quotation against an allowed source.
- Distinguish a relevant topic from a supported fact.
- Explain a refusal without inventing a replacement answer.

## Begin offline

Use the [series setup](../README.md) to install Python 3.12, Chroma 1.5.5 and pypdf 6.8.0 from [requirements.txt](../requirements.txt). Open a terminal in `API/labs/series-04-rag`. These commands run the offline checks and start the browser exercise. The last command stays open until you press Ctrl+C.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 07 --test
.\.venv\Scripts\python.exe run.py 07 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 07 --test
.venv/bin/python run.py 07 --web
```

1. **Predict.** Read the camera policy. Copy a short phrase that establishes both the number and the unit. Next write a plausible sentence that would mean something different.
2. **Run.** Open the printed URL. Select **Run example**. Run the loan question. Locate the returned ID, open its passage and find the exact words that support the duration. Expand Inspect the trace and compare the evidence with the answer.
3. **Change.** Select **Try the change**. Ask about weekend parking fees. Decide whether any source states a price. A ranking can list passages even when no passage contains the answer.
4. **Verify.** The changed run declines the question. No answer and no supported citation are recorded. A made-up fee with an unrelated citation would be worse. Open **Inspect the trace** and check the fields `prompt`, `decision`, `citation`, `answer`.
5. **Explain.** Which is harder to notice, a missing citation or a genuine quotation attached to the wrong claim? Give an example.

## Your code

Open [`07-citations/starter.py`](starter.py) and find `rule(quote, passage)`. Trim the quotation. Return True only if it is nonempty and appears verbatim in the passage. Preserve case. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[' 48 hours ', 'Return in 48 hours.']`. Each item is a separate argument. Predict the return value on paper, then check it against `True`. [tests.py](tests.py) checks 4 cases before the web examples run.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 07 --student --test
.\.venv\Scripts\python.exe run.py 07 --student
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 07 --student --test
.venv/bin/python run.py 07 --student
```

The first command checks your rule with the fixtures. The second prints the experiment trace using your rule. See [the worked code](solved.py) after your attempt.

## Live SIU task

Connect to campus or VPN. Enter your key privately when prompted and use only the synthetic examples. Use Qwen4 to select evidence from the supplied records. Inspect the live decision and source. Try the unsupported question only after predicting whether any available passage can support a fee. Check `/v1/embeddings`, `/v1/chat/completions` under `calls`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 07 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 07 --live
```

## Challenge

Write one unanswerable camera question and one supported one. Draft the shortest honest response to each. Explain why quoting a real but irrelevant sentence would pass one check and fail another.

**If you get stuck.** If a quotation that looks right is rejected, compare capitalization, punctuation and internal spaces. Trim the ends only. Never loosen the rule simply to make a generated answer pass.

**Cleanup.** Stop the server, save your work and remove only this lab’s generated `.s04/07` directory when you finish. See the [walkthrough](walkthrough.md) for setup, trace examples and full cleanup steps.

## What to submit

- A prediction, first result and changed result. Include **Answered, Declined and Supported citations**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Answered, Declined and Supported citations using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen4 result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Lesson data](lesson.json) · [Starting evidence](../campus/sources/loans.html) · [Launcher](../run.py) · [Implementation](../engine.py) · [All illustrated labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip)
