# Lab 01. Choose a customization strategy

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

**45 minutes** plus initial setup. Basic Python lists and terminal commands.

The ticket says the student forgot a password for a grading system. Would a password example from an online class be useful even though the sites differ?

A **prompt** gives the model instructions. **Retrieval** adds an example chosen from existing data. **Tuning** changes learned numbers. Only the third choice needs training. D3-Nano answers a structured choice question. Qwen4 returns a mapping from ticket ID to label.

## What you will learn

- Compare a fixed instruction with a retrieved example.
- Record predictions from both SIU routes.
- Name a reason to try local tuning.

## Start here

1. [Download the full Series 7 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip). Extract it and open `START-HERE.html` for the offline materials.
2. Open the `series-07-lora` folder beside it. Complete [the Python 3.12 setup](../SETUP.md). In a checkout, the equivalent folder is `API/labs/series-07-lora`.
3. Start this [numbered walkthrough](walkthrough.md). First try the **offline** command below from the folder containing `run.py`. A local data audit runs with the recorded SIU output.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 01 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 01 --fixture --web
```

Open the address printed in the terminal. Expand **Inspect all evidence**. Press **Ctrl+C** in the terminal before starting another command.

![All three routing methods agree with the expected labels for the three validation probes.](images/first.jpg)

*Figure 1. Compare three predictions for each ticket. A tie on three examples leaves room for uncertainty.* The illustration uses stored SIU answers.

## Experiment

1. **Prompt.** State the three categories and predict the route for V01.
2. **Retrieve.** Find the most similar training text by word overlap.
3. **Compare.** Use the same three tickets for Qwen4 and D3-Nano.

**Live SIU exercise.** Ask Qwen4 to classify the probes twice, with and without retrieved training examples. Ask D3-Nano for one choice per probe. See [campus access and key setup](https://soc.siu.edu/resources/ai-api-gateway.php). Only synthetic text is used. SIU provides inference. All model updates occur locally.

## Files and submission

[Starter](starter.py) · [Worked code](solved.py) · [Tests](tests.py) · [Data](data.json) · [Recorded example](fixture.json) · [Shared program](../experiment.py)

- A three-row prediction table
- The matching example for V01
- A reason to keep or change the simplest approach

Include the completed function and answer the [challenge](walkthrough.md#challenge). Leave credentials, adapters, private records and model weights out of your work.

## Rubric

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

[Next lab. Keep related tickets together](../02-split/walkthrough.md)
