# Lab 07. Reload and roll back an adapter

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

**60 minutes** plus initial setup. Lab 06 and enough space for a small local adapter.

If a saved adapter loads without an error, how do you know it still does the same work?

An **adapter** stores learned changes. A **round trip** saves them and reads them into a fresh base. **Rollback** disables those changes so the previous behavior can be checked.

## What you will learn

- Save a local adapter with its identity.
- Reload it on the pinned base and compare outputs.
- Disable and restore the adapter without retraining.

## Start here

1. [Download the full Series 7 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip). Extract it and open `START-HERE.html` for the offline materials.
2. Open the `series-07-lora` folder beside it. Complete [the Python 3.12 setup](../SETUP.md). In a checkout, the equivalent folder is `API/labs/series-07-lora`.
3. Start this [numbered walkthrough](walkthrough.md). First try the **offline** command below from the folder containing `run.py`. This route uses stored local and SIU outputs. To run the model, follow the CPU step below.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 07 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 07 --fixture --web
```

Open the address printed in the terminal. Expand **Inspect all evidence**. Press **Ctrl+C** in the terminal before starting another command.

![The reloaded adapter matches its saved predictions. The validation table includes Qwen4.](images/first.jpg)

*Figure 1. Reloaded predictions match. Re-enabling also matches.* The illustration uses stored SIU answers.

## Experiment

1. **Save.** Record the selection before saving the adapter.
2. **Reload.** Attach it to a new copy of the pinned base.
3. **Disable.** Check all nine original predictions and re-enable the adapter.

**Live SIU exercise.** Compare Qwen4 on validation with the reloaded model, then check what the local rollback changes. The adapter stays on your computer. See [campus access and key setup](https://soc.siu.edu/resources/ai-api-gateway.php). Only synthetic text is used. SIU provides inference. All model updates occur locally.

## Files and submission

[Starter](starter.py) · [Worked code](solved.py) · [Tests](tests.py) · [Data](data.json) · [Recorded example](fixture.json) · [Shared program](../experiment.py)

- The selection and adapter paths
- Nine reload and rollback comparisons
- A Qwen4 disagreement or agreement

Include the completed function and answer the [challenge](walkthrough.md#challenge). Leave credentials, adapters, private records and model weights out of your work.

## Rubric

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

[Next lab. Publish a ticket classifier model card](../08-capstone/walkthrough.md)
