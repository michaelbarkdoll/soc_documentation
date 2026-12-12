# Lab 03. Review generated training tickets

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

**60 minutes** plus initial setup. Lab 02 and basic dictionaries.

Why can a ticket have the right label and still be unsuitable training data?

**Augmentation** adds examples. A **paraphrase** restates an incident. **Deduplication** removes copies and near copies. A proposed label can pass a meaning check yet fail a duplicate check.

## What you will learn

- Check proposed labels against original incidents.
- Reject duplicate and protected text.
- Explain why review precedes any addition to training.

## Start here

1. [Download the full Series 7 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip). Extract it and open `START-HERE.html` for the offline materials.
2. Open the `series-07-lora` folder beside it. Complete [the Python 3.12 setup](../SETUP.md). In a checkout, the equivalent folder is `API/labs/series-07-lora`.
3. Start this [numbered walkthrough](walkthrough.md). First try the **offline** command below from the folder containing `run.py`. A local data audit runs with the recorded SIU output.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 03 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 03 --fixture --web
```

Open the address printed in the terminal. Expand **Inspect all evidence**. Press **Ctrl+C** in the terminal before starting another command.

![Four proposals pass the audit. Three duplicates, a protected overlap and a label mismatch are excluded.](images/first.jpg)

*Figure 1. 4 examples pass. 34 training rows in this illustration. The frozen copy is unchanged.* The illustration uses stored SIU answers.

## Experiment

1. **Propose.** Send only six training sources to Qwen4.
2. **Review.** Check the proposed label, meaning and wording.
3. **Filter.** Reject duplicate text and overlap with protected examples.

**Live SIU exercise.** Ask Qwen4 for six paraphrases of training examples. Inspect the separate list for meaning and proposed labels. No live suggestion enters the training file automatically. See [campus access and key setup](https://soc.siu.edu/resources/ai-api-gateway.php). Only synthetic text is used. SIU provides inference. All model updates occur locally.

## Files and submission

[Starter](starter.py) · [Worked code](solved.py) · [Tests](tests.py) · [Data](data.json) · [Recorded example](fixture.json) · [Shared program](../experiment.py)

- Decisions for all nine candidates
- One rejected example with a reason
- The clean training count before and after the change

Include the completed function and answer the [challenge](walkthrough.md#challenge). Leave credentials, adapters, private records and model weights out of your work.

## Rubric

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

[Next lab. Inspect tokens and a local baseline](../04-tokenize/walkthrough.md)
