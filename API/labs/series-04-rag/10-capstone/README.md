# Series 4, Lab 10. Evaluate unseen questions

[Series 4](../README.md) · [Glossary](../glossary.md) · [Test record](../TESTING.md)

**[Open the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md) · [Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides and speaker notes](instructor.pptx)

**Time** 120–180 minutes  
**Preparation** Labs 01 through 09 and basic averages  
**Live task** Qwen3 and Qwen4 through SIU

**Would you release a system that gets every fact right but exposes one private passage?** The review team has withheld a small set of questions. Freeze your rules and acceptance criteria before you run the evaluation. Use the current handbook and keep the answer key outside retrieval and generation.

A held-out set contains questions kept separate during development. Recall measures evidence found. Citation support measures answers backed by evidence. Unauthorized disclosures are counted separately.

## Objectives

- Freeze a release checklist before seeing results.
- Measure retrieval, support, refusal and freshness separately.
- Make a release decision with a zero-disclosure requirement.

## Begin offline

Use the [series setup](../README.md) to install Python 3.12, Chroma 1.5.5 and pypdf 6.8.0 from [requirements.txt](../requirements.txt). Open a terminal in `API/labs/series-04-rag`. Before your first run, freeze your evaluation criteria. Use the walkthrough to run the blind experiment before doing regression checks. The last command stays open until you press Ctrl+C.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 10 --test
.\.venv\Scripts\python.exe run.py 10 --web
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 10 --test
.venv/bin/python run.py 10 --web
```

1. **Predict.** Keep the heldout files closed. List the revision, audience and cutoff you will test. Decide whether a single leak would block release even if the recall score were perfect.
2. **Run.** Open the printed URL. Select **Run example**. Run the sealed evaluation once at k equal to 1. Record the aggregate metrics before inspecting individual cases. For each supported answer, verify the source version and quotation. For each refusal, explain what evidence was missing or disallowed.
3. **Change.** Select **Try the change**. Increase the cutoff from 1 to 3 using the same frozen questions and rules. This is a planned comparison. Do not edit the handbook or prompt after reading the test questions.
4. **Verify.** With three candidates, the fixture still supports all three answers, declines two questions and records no unauthorized evidence. A larger shortlist did not improve the measured outcome on this small sample. Open **Inspect the trace** and check the fields `retrieved`, `prompt`, `citation`, `recall`, `correct`.
5. **Explain.** What would you withhold if retrieval were perfect but an unsupported question still received an answer? Name the check that would catch it.

## Your code

Open [`10-capstone/starter.py`](starter.py) and find `rule(relevant, retrieved, k)`. For positive k return the fraction of distinct relevant IDs found in the first k results. Return None when no evidence is expected. Replace the line starting with `raise NotImplementedError`, keep the function name and save.

In [data/cases.json](data/cases.json) the first input list is `[['A', 'B'], ['A', 'A', 'B'], 2]`. Each item is a separate argument. Predict the return value on paper, then check it against `0.5`. [tests.py](tests.py) checks 4 cases before the web examples run.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 10 --student --test
.\.venv\Scripts\python.exe run.py 10 --student
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 10 --student --test
.venv/bin/python run.py 10 --student
```

The first command checks your rule with the fixtures. The second prints the experiment trace using your rule. See [the worked code](solved.py) after your attempt.

## Live SIU task

Connect to campus or VPN. Enter your key privately when prompted and use only the synthetic examples. Run the held-out evaluation with SIU embeddings, reranking and Qwen4. Compare evidence IDs, support, declines, current policy and both access counters with the checklist. Keep failures visible in the release decision. Check `/v1/embeddings`, `/v1/rerank`, `/v1/chat/completions` under `calls`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe run.py 10 --live
```

**Linux, WSL or macOS**

```bash
.venv/bin/python run.py 10 --live
```

## Challenge

Design two new evaluation categories without reusing a test question. Give one failure condition for each. Explain how you would collect a new blind set after changing your rules.

**If you get stuck.** If the answer counts look good but an access counter is nonzero, block release. Investigate allowed IDs before any rerun. Keep the first score and label any subsequent use of this set as regression testing.

**Cleanup.** Stop the server, save your work and remove only this lab’s generated `.s04/10` directory when you finish. See the [walkthrough](walkthrough.md) for setup, trace examples and full cleanup steps.

## What to submit

- A prediction, first result and changed result. Include **Recall@k, Citation support and Declined**, a case or source ID and enough of the trace to check your explanation.
- Your `starter.py` and one additional edge case with the expected and observed result. Keep the supplied fixtures intact.
- A live SIU comparison, the challenge response and a short answer to the discussion question. If access fails, label the attempt incomplete and record the safe diagnostic. Never supply a key or a terminal history.

## Rubric

| Evidence | Points | Full credit |
| --- | ---: | --- |
| Prediction and trace | 4 | Predict before running, verify both cases and explain the change in Recall@k, Citation support and Declined using an actual trace field. |
| Code and testing | 3 | Implement the rule, pass the supplied cases and explain one additional edge case. |
| Evaluation | 3 | Distinguish a real Qwen3 and Qwen4 result from a fixture, complete the challenge and identify a limitation that affects your conclusion. |

**Total** 10 points. The worked solution illustrates one defensible approach. Keep your own reasoning and report differences honestly.

[Lesson data](lesson.json) · [Starting evidence](../campus/manifest.json) · [Launcher](../run.py) · [Implementation](../engine.py) · [All illustrated labs](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S04-Illustrated.zip)
