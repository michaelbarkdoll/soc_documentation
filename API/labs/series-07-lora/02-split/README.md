# Lab 02. Keep related tickets together

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

**45 minutes** plus initial setup. Lab 01 and Python sets.

If T13 and T14 describe the same failure in different words, is one a fair test of a model trained on the other?

A **group** collects variants of one incident. A **split** assigns groups to different jobs. Train to learn, validate to choose and test to estimate performance after selection. **Leakage** lets earlier decisions benefit from data reserved for later checks.

## What you will learn

- Assign whole scenario groups to one split.
- Verify the checksum of nine approved labels.
- Catch an intentional overlap before training.

## Start here

1. [Download the full Series 7 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip). Extract it and open `START-HERE.html` for the offline materials.
2. Open the `series-07-lora` folder beside it. Complete [the Python 3.12 setup](../SETUP.md). In a checkout, the equivalent folder is `API/labs/series-07-lora`.
3. Start this [numbered walkthrough](walkthrough.md). First try the **offline** command below from the folder containing `run.py`. A local data audit runs with the recorded SIU output.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 02 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 02 --fixture --web
```

Open the address printed in the terminal. Expand **Inspect all evidence**. Press **Ctrl+C** in the terminal before starting another command.

![Thirty training, nine validation and nine sealed test tickets belong to disjoint scenario groups.](images/first.jpg)

*Figure 1. No groups cross the split. All nine reviewed test tickets match the seal.* The illustration uses stored SIU answers.

## Experiment

1. **Group.** Keep each paraphrase with its original scenario.
2. **Seal.** Check the reviewed test file against a fixed SHA-256 digest.
3. **Audit.** Make the mail group appear in two splits and confirm the stop.

**Live SIU exercise.** Have Qwen4 pair six training paraphrases. Compare each suggested pair with the group assignments. No test ticket goes to SIU in this lab. See [campus access and key setup](https://soc.siu.edu/resources/ai-api-gateway.php). Only synthetic text is used. SIU provides inference. All model updates occur locally.

## Files and submission

[Starter](starter.py) · [Worked code](solved.py) · [Tests](tests.py) · [Data](data.json) · [Recorded example](fixture.json) · [Shared program](../experiment.py)

- Counts for all three splits
- The checksum prefix and group check
- A blocked overlap and its correction

Include the completed function and answer the [challenge](walkthrough.md#challenge). Leave credentials, adapters, private records and model weights out of your work.

## Rubric

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

[Next lab. Review generated training tickets](../03-augment/walkthrough.md)
