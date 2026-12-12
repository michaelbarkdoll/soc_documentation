# Series 4, Lab 01. Measure unaided answers

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

**[Open the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md) · [Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides and speaker notes](instructor.pptx)

**Time** 60–90 minutes  
**Preparation** Python strings, lists and functions  
**Live task** Qwen4 through SIU

**Would you lend a camera for as long as a chatbot suggests?** At fictional Juniper Ridge College a student wants a camera for a weekend. Before you give the model a handbook, find out how often its unaided answers agree with the college.

A baseline is a score before an intervention. A reference answer is a fact you checked independently. Here a match means the expected phrase appears in the answer.

## Objectives

- Write two answerable questions and one deliberately unsupported one.
- Check each expected phrase against an approved passage.
- Score unaided answers and explain the limits of phrase matching.

## Begin offline

Use the [series setup](../README.md) to install Python 3.12, Chroma 1.5.5 and pypdf 6.8.0 from [requirements.txt](../requirements.txt). Open a terminal in `API/labs/series-04-rag`. These commands run the offline checks and start the browser exercise. The last command stays open until you press Ctrl+C.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 01 --test
.\.venv\Scripts\python.exe run.py 01 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 01 --test
.venv/bin/python run.py 01 --web
```

1. **Predict.** Open campus/sources/loans.html. Read the sentence inside the page. Open rooms.pdf in the same directory. Record the loan duration and reservation desk before you look at any model output.
2. **Run.** Open the printed URL. Select **Run example**. Open campus/dev.json in a text editor. Follow A and B across question, relevant and expected. Keep the expected answers on the grading side. In the browser, compare the two response rows with your notes.
3. **Change.** Select **Try the change**. Add the evening shuttle question to the same two questions. Check its boarding location in campus/sources/shuttle.md first. A refusal counts as a miss when a source contains the answer.
4. **Verify.** One of three answers matches. The third response admits uncertainty. The original two scores did not change. The denominator increased to three. Open **Inspect the trace** and check the fields `question`, `expected`, `answer`, `match`.
5. **Explain.** Would the answer “Do not return it after 48 hours” pass the phrase check? Explain why you would still need a reader.

## Your code

Open [`01-baseline/starter.py`](starter.py) and find `rule(answer, expected)`. Normalize case and whitespace, then check for a nonempty reference phrase inside the response. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `['Collect in  48 HOURS.', '48 hours']`. Each item is a separate argument. Predict the return value on paper, then check it against `True`. [tests.py](tests.py) checks 4 cases before the web examples run.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 01 --student --test
.\.venv\Scripts\python.exe run.py 01 --student
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 01 --student --test
.venv/bin/python run.py 01 --student
```

The first command checks your rule with the fixtures. The second prints the experiment trace using your rule. See [the worked code](solved.py) after your attempt.

## Live SIU task

Connect to campus or VPN. Enter your key privately when prompted and use only the synthetic examples. Send just the development questions to Qwen4. Record how many answers match, how many decline and one statement you could not verify. Keep the handbook and answer key out of the prompt. Check `/v1/chat/completions` under `calls`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 01 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 01 --live
```

## Challenge

Write a question about returning accessories. Record the exact answer, source ID and a plausible but incomplete response. Score it by hand, then add a test that exposes a weakness in the rule.

**If you get stuck.** If the score changes unexpectedly, check whether you used --live or the changed set. Only the offline fixtures reproduce the displayed counts.

**Cleanup.** Stop the server, save your work and remove only this lab’s generated `.s04/01` directory when you finish. See the [walkthrough](walkthrough.md) for setup, trace examples and full cleanup steps.

## What to submit

- A prediction, first result and changed result. Include **Matches**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Matches using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen4 result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Lesson data](lesson.json) · [Starting evidence](../campus/dev.json) · [Launcher](../run.py) · [Implementation](../engine.py) · [All illustrated labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip)
