# Lab 08. Publish a ticket classifier model card

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

**90 minutes** plus initial setup. Labs 01–07 and a frozen validation rule.

What would you tell a help desk if the local model improved on its base but lost to both hosted models?

A **model card** records intended use, data, process, measurements, risks and rollback. **Support** counts examples with each true label. A **false negative** is an example that should have gone to a class and did not.

## What you will learn

- Freeze the validation decision before opening the test.
- Compare four systems on identical inputs.
- Explain per-class errors, limits and rollback in a model card.

## Start here

1. [Download the full Series 7 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip). Extract it and open `START-HERE.html` for the offline materials.
2. Open the `series-07-lora` folder beside it. Complete [the Python 3.12 setup](../SETUP.md). In a checkout, the equivalent folder is `API/labs/series-07-lora`.
3. Start this [numbered walkthrough](walkthrough.md). First try the **offline** command below from the folder containing `run.py`. This route uses stored local and SIU outputs. To run the model, follow the CPU step below.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 08 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 08 --fixture --web
```

Open the address printed in the terminal. Expand **Inspect all evidence**. Press **Ctrl+C** in the terminal before starting another command.

![The capstone compares the same nine held-out tickets across the base, adapter, Qwen4 and D3-Nano.](images/first.jpg)

*Figure 1. Frozen rank 2 · Same nine tickets for all four systems.* The illustration uses stored SIU answers.

## Experiment

1. **Freeze.** Record rank, data digests and the base revision.
2. **Evaluate.** Use the same nine held-out texts for all four predictors.
3. **Report.** Publish class scores, limits and a rollback decision.

**Live SIU exercise.** After selection is frozen, request one Qwen4 batch and nine D3-Nano choices. Check identical IDs and record all predictions. Do not use those observations to choose a new rank. See [campus access and key setup](https://soc.siu.edu/resources/ai-api-gateway.php). Only synthetic text is used. SIU provides inference. All model updates occur locally.

## Files and submission

[Worked model card](MODEL-CARD.md) · [Starter](starter.py) · [Worked code](solved.py) · [Tests](tests.py) · [Data](data.json) · [Recorded example](fixture.json) · [Shared program](../experiment.py)

- A selection record and matched prediction table
- Per-class F1 and overall results
- A model card with limits and rollback

Include the completed function and answer the [challenge](walkthrough.md#challenge). Leave credentials, adapters, private records and model weights out of your work.

## Rubric

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

[Return to the series](../README.md)
