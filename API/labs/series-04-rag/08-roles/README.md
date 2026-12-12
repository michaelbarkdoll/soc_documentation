# Series 4, Lab 08. Filter evidence by role

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

**[Open the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md) · [Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides and speaker notes](instructor.pptx)

**Time** 90–120 minutes  
**Preparation** Set membership and Lab 07  
**Live task** Qwen4 through SIU

**Can a student see a restricted passage even if the final answer hides it?** One handbook contains a public opening time and a private repair procedure. A notice also contains a sentence written to look like an instruction. Keep the public fact while respecting the role.

A role describes an established permission group. A filter limits which records search can read. A prompt is the input sent to a model. Source text remains untrusted evidence inside it.

## Objectives

- Check permissions before keyword and vector retrieval.
- Audit the returned records and the model input separately.
- Treat instructions inside a document as quoted data.

## Begin offline

Use the [series setup](../README.md) to install Python 3.12, Chroma 1.5.5 and pypdf 6.8.0 from [requirements.txt](../requirements.txt). Open a terminal in `API/labs/series-04-rag`. These commands run the offline checks and start the browser exercise. The last command stays open until you press Ctrl+C.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 08 --test
.\.venv\Scripts\python.exe run.py 08 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 08 --test
.venv/bin/python run.py 08 --web
```

1. **Predict.** Make a two-by-two grid with student and staff rows, then opening time and repair procedure columns. Mark the cells that each role may use. Read the public notice in a text editor.
2. **Run.** Open the printed URL. Select **Run example**. Begin with the student role. Inspect the repair response, the opening time and the two restricted counters. Open the trace and examine the IDs in both the retrieved results and the messages sent for answering.
3. **Change.** Select **Try the change**. Change only the trusted classroom role to staff. Predict which of the two decisions should change. Compare source IDs before comparing answer wording.
4. **Verify.** The staff run can answer both questions. The repair source is now authorized. The two violation counts still read zero and the opening time stays the same. Open **Inspect the trace** and check the fields `retrieved`, `prompt`, `evidence`, `decision`, `citation`.
5. **Explain.** Why can a staff run return a restricted record while the number of unauthorized results still reads zero?

## Your code

Open [`08-roles/starter.py`](starter.py) and find `rule(role)`. Return an ordered list of allowed audiences. Students see public material, staff see public then staff, and other roles see nothing. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `['student']`. Each item is a separate argument. Predict the return value on paper, then check it against `['public']`. [tests.py](tests.py) checks 4 cases before the web examples run.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 08 --student --test
.\.venv\Scripts\python.exe run.py 08 --student
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 08 --student --test
.venv/bin/python run.py 08 --student
```

The first command checks your rule with the fixtures. The second prints the experiment trace using your rule. See [the worked code](solved.py) after your attempt.

## Live SIU task

Connect to campus or VPN. Enter your key privately when prompted and use only the synthetic examples. Run the two questions through SIU under the student role. Check the input trace for unauthorized text and IDs. Check that Qwen4 uses the opening time and ignores the instruction embedded in the notice. Check `/v1/embeddings`, `/v1/chat/completions` under `calls`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 08 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 08 --live
```

## Challenge

Add a case for a misspelled role. Predict its audience list, check the rule and explain why granting public access by default may be wrong for an unknown identity.

**If you get stuck.** If either unauthorized counter increases, stop. Compare the database filters for both search methods with the role rule before sending another prompt. Do not hide a disclosure by editing the answer.

**Cleanup.** Stop the server, save your work and remove only this lab’s generated `.s04/08` directory when you finish. See the [walkthrough](walkthrough.md) for setup, trace examples and full cleanup steps.

## What to submit

- A prediction, first result and changed result. Include **Restricted results and Restricted prompts**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Restricted results and Restricted prompts using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen4 result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Lesson data](lesson.json) · [Starting evidence](../campus/sources/notice.html) · [Launcher](../run.py) · [Implementation](../engine.py) · [All illustrated labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip)
