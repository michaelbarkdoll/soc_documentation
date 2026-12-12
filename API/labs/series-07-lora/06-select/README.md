# Lab 06. Select a rank on validation

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

**75 minutes** plus initial setup. Lab 05 and the definition of F1.

If two ranks have equal validation F1, what should the experiment choose before seeing the test?

**Validation** means measuring candidates on data set aside for choosing settings. **Macro F1** gives each route equal weight. A **tie rule** specifies what to do when scores are exactly equal.

## What you will learn

- Compare two ranks with a fixed evaluation rule.
- Resolve ties before viewing test results.
- Check an error hypothesis against validation evidence.

## Start here

1. [Download the full Series 7 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip). Extract it and open `START-HERE.html` for the offline materials.
2. Open the `series-07-lora` folder beside it. Complete [the Python 3.12 setup](../SETUP.md). In a checkout, the equivalent folder is `API/labs/series-07-lora`.
3. Start this [numbered walkthrough](walkthrough.md). First try the **offline** command below from the folder containing `run.py`. This route uses stored local and SIU outputs. To run the model, follow the CPU step below.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 06 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 06 --fixture --web
```

Open the address printed in the terminal. Expand **Inspect all evidence**. Press **Ctrl+C** in the terminal before starting another command.

![The comparison shows rank 2 and rank 4 validation scores, trainable counts and the selected rank.](images/first.jpg)

*Figure 1. Rank 2 wins on validation. Ties go to the smaller rank.* The illustration uses stored SIU answers.

## Experiment

1. **Compare.** Fit ranks 2 and 4 independently.
2. **Select.** Use the highest mean class F1, then the smaller rank.
3. **Probe.** Ask Qwen4 for an explanation or an untested situation.

**Live SIU exercise.** Ask Qwen4 to examine validation mistakes. If none occur, ask it to name a blind spot and propose a harder probe. Treat its explanation as a hypothesis. See [campus access and key setup](https://soc.siu.edu/resources/ai-api-gateway.php). Only synthetic text is used. SIU provides inference. All model updates occur locally.

## Files and submission

[Starter](starter.py) · [Worked code](solved.py) · [Tests](tests.py) · [Data](data.json) · [Recorded example](fixture.json) · [Shared program](../experiment.py)

- A ranked validation table
- The tie rule and winning rank
- One new validation probe with a predicted label

Include the completed function and answer the [challenge](walkthrough.md#challenge). Leave credentials, adapters, private records and model weights out of your work.

## Rubric

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

[Next lab. Reload and roll back an adapter](../07-reload/walkthrough.md)
