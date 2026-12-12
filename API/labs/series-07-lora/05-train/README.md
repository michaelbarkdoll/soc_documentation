# Lab 05. Train a small LoRA adapter

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

**75 minutes** plus initial setup. Lab 04 and a verified CPU setup.

If the base stays frozen, why can predictions change after an optimizer step?

**LoRA** learns two small matrices for each selected projection. Their inner dimension is the **rank**. The original weights stay frozen. A separate copy of the three-class output head learns alongside the adapter. An **epoch** visits all training rows once.

## What you will learn

- Distinguish frozen and trainable parameters.
- Read the loss over six epochs.
- Compare local predictions with Qwen4 on validation.

## Start here

1. [Download the full Series 7 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip). Extract it and open `START-HERE.html` for the offline materials.
2. Open the `series-07-lora` folder beside it. Complete [the Python 3.12 setup](../SETUP.md). In a checkout, the equivalent folder is `API/labs/series-07-lora`.
3. Start this [numbered walkthrough](walkthrough.md). First try the **offline** command below from the folder containing `run.py`. This route uses stored local and SIU outputs. To run the model, follow the CPU step below.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 05 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 05 --fixture --web
```

Open the address printed in the terminal. Expand **Inspect all evidence**. Press **Ctrl+C** in the terminal before starting another command.

![The rank 4 run trains 4,483 parameters. The table compares the base, adapter and Qwen4.](images/first.jpg)

*Figure 1. Rank 4 · 4,483 of 4,390,790 parameters trainable. Recorded LoRA update.* The illustration uses stored SIU answers.

## Experiment

1. **Freeze.** Start with the same seeded base.
2. **Adapt.** Train query and value updates and a copy of the classifier.
3. **Compare.** Read the loss trace and the three validation rows.

**Live SIU exercise.** Ask Qwen4 for the nine validation routes. Compare its predictions with the untuned and adapted local outputs. See [campus access and key setup](https://soc.siu.edu/resources/ai-api-gateway.php). Only synthetic text is used. SIU provides inference. All model updates occur locally.

## Files and submission

[Starter](starter.py) · [Worked code](solved.py) · [Tests](tests.py) · [Data](data.json) · [Recorded example](fixture.json) · [Shared program](../experiment.py)

- Counts for two ranks
- First and final loss values
- A validation disagreement or a matching prediction

Include the completed function and answer the [challenge](walkthrough.md#challenge). Leave credentials, adapters, private records and model weights out of your work.

## Rubric

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

[Next lab. Select a rank on validation](../06-select/walkthrough.md)
