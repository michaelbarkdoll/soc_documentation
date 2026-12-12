# Lab 04. Inspect tokens and a local baseline

[Series 7](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Walkthrough](walkthrough.md) · [Solution](solution.md)

[Word handout](handout.docx) · [Tagged PDF](handout.pdf) · [Slides with speaker notes](instructor.pptx)

**60 minutes** plus initial setup. Labs 01–03, Python 3.12 and the pinned model files.

Will the same benchmark get a different score just because the screen displays a different ticket?

A **tokenizer** splits text into units for the model. BERT adds `[CLS]` at the start and `[SEP]` at the end. The **head** converts the encoded representation into scores for access, network and printing.

## What you will learn

- Inspect word pieces and special tokens.
- Measure the untuned classifier on validation.
- Compare it with the SIU reference.

## Start here

1. [Download the full Series 7 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip). Extract it and open `START-HERE.html` for the offline materials.
2. Open the `series-07-lora` folder beside it. Complete [the Python 3.12 setup](../SETUP.md). In a checkout, the equivalent folder is `API/labs/series-07-lora`.
3. Start this [numbered walkthrough](walkthrough.md). First try the **offline** command below from the folder containing `run.py`. This route uses stored local and SIU outputs. To run the model, follow the CPU step below.

**Windows PowerShell**
```powershell
.\.venv\Scripts\python.exe run.py 04 --fixture --web
```

**Ubuntu on WSL or a Linux VM**
```bash
.venv/bin/python run.py 04 --fixture --web
```

Open the address printed in the terminal. Expand **Inspect all evidence**. Press **Ctrl+C** in the terminal before starting another command.

![The validation display shows V01, the local base prediction and the Qwen4 comparison.](images/first.jpg)

*Figure 1. V01 · I forgot the password for the grading system.* The illustration uses stored SIU answers.

## Experiment

1. **Encode.** Inspect the token sequence for the password ticket.
2. **Predict.** Read one of three output labels from the local classifier.
3. **Benchmark.** Score nine validation predictions against Qwen4.

**Live SIU exercise.** Ask Qwen4 to label the same nine validation texts. Compare its errors with the base. Keep test rows sealed. See [campus access and key setup](https://soc.siu.edu/resources/ai-api-gateway.php). Only synthetic text is used. SIU provides inference. All model updates occur locally.

## Files and submission

[Starter](starter.py) · [Worked code](solved.py) · [Tests](tests.py) · [Data](data.json) · [Recorded example](fixture.json) · [Shared program](../experiment.py)

- Token sequences for V01 and V04
- Two validation score rows
- One limit of a random classification head

Include the completed function and answer the [challenge](walkthrough.md#challenge). Leave credentials, adapters, private records and model weights out of your work.

## Rubric

| Points | Evidence |
| ---: | --- |
| 2 | A prediction written before running, with a reason. |
| 3 | Two labeled observations, exact commands and an input or ticket ID. |
| 3 | Correct explanation using the results, plus the coding exercise and its checks. |
| 2 | A justified challenge answer, one limitation and a proposed follow-up. |

[Next lab. Train a small LoRA adapter](../05-train/walkthrough.md)
