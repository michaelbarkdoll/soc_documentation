# AI Gateway Series 7 — AI Model Customization

[Download the illustrated ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S07-Illustrated.zip) · [Setup](SETUP.md) · [Glossary](GLOSSARY.md) · [Test record](TESTING.md) · [PDF checks](PDF-CHECKS.md)

A student says a booklet is stuck in a queue. Should that ticket go to the account team, the network team or the print desk? In eight labs you will compare two SIU services with a small model you train on your CPU. You will also decide whether the results justify using the classifier.

**SIU provides inference only.** The two SIU services return predictions or text suggestions. PyTorch and Hugging Face PEFT train a local low-rank adaptation (LoRA) and a copy of the classifier. No model is trained or deployed on campus infrastructure. This course uses invented English tickets. Do not submit real support records or secrets.

## Your first ten minutes

1. Extract the entire ZIP. Open **START-HERE.html** and choose **Lab 01** for a guide that works without an internet connection.
2. Open the **series-07-lora** folder in a terminal. In Git it is `API/labs/series-07-lora`. Find `run.py` and the eight numbered folders.
3. With Python 3.12 installed, use `py -3.12 run.py 01 --fixture --web` in Windows PowerShell or `python3.12 run.py 01 --fixture --web` in Ubuntu. A fixture is a stored example. No model, package download or API key is required for the fixture exercises.
4. Open the local address printed in the terminal, expand **Inspect all evidence**, and check V01. What evidence makes this an access issue? Stop the viewer with **Ctrl+C**. Add `--change` to reveal the retrieved example.
5. Follow [setup](SETUP.md) before the CPU exercises. Budget 15–30 minutes for installation. Allow about 8½ hours for the eight labs. Each worked solution is available after you try the task.

## Choose a lab

| Lab and student guide | Minutes | Illustrated steps | Example answer |
| --- | ---: | --- | --- |
| [01. Choose a customization strategy](01-baselines/README.md) | 45 | [Compare three routing methods](01-baselines/walkthrough.md) | [Solution 01](01-baselines/solution.md) |
| [02. Keep related tickets together](02-split/README.md) | 45 | [Audit groups and verify the seal](02-split/walkthrough.md) | [Solution 02](02-split/solution.md) |
| [03. Review generated training tickets](03-augment/README.md) | 60 | [Review six Qwen4 suggestions](03-augment/walkthrough.md) | [Solution 03](03-augment/solution.md) |
| [04. Inspect tokens and a local baseline](04-tokenize/README.md) | 60 | [Measure an untuned classifier](04-tokenize/walkthrough.md) | [Solution 04](04-tokenize/solution.md) |
| [05. Train a small LoRA adapter](05-train/README.md) | 75 | [Count weights and trace loss](05-train/walkthrough.md) | [Solution 05](05-train/solution.md) |
| [06. Select a rank on validation](06-select/README.md) | 75 | [Choose fairly and challenge an explanation](06-select/walkthrough.md) | [Solution 06](06-select/solution.md) |
| [07. Reload and roll back an adapter](07-reload/README.md) | 60 | [Check saved and disabled outputs](07-reload/walkthrough.md) | [Solution 07](07-reload/solution.md) |
| [08. Publish a ticket classifier model card](08-capstone/README.md) | 90 | [Evaluate the frozen choice](08-capstone/walkthrough.md) | [Solution 08](08-capstone/solution.md) |

Open a student guide for the editable Word handout, tagged PDF, teaching slides, starter file, completed program, lesson data and tests. Each exercise has two actual browser views. **First run** and **Changed example** label the two conditions. The source label at the top tells you whether a response came from a local calculation, an offline fixture or live SIU inference.

## Run modes

From this folder, use the virtual environment interpreter in [setup](SETUP.md) where the examples say `python`. Replace 05 with any lab number from 01 through 08.

| Command | What happens |
| --- | --- |
| `python run.py 05 --fixture` | Inspect a recorded training run and saved gateway responses. |
| `python run.py 05` | Train locally with the pinned assets and use recorded SIU answers. Labs 01–03 do local data work only. |
| `python run.py 05 --change --web` | Change one condition and show the result in a read-only browser view. The terminal also shows the evidence. |
| `python run.py 05 --live` | Run the local exercise and request live SIU inference. The key stays out of the browser. |
| `python run.py 05 --test` | Test the reference exercise, its negative case and both fixture reports. |
| `python verify.py` | Check the full series offline with the Python standard library. |
| `python verify.py --platform` | Add local CPU training and real reload checks. |

For live work, use the campus network or SIU VPN. See [gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php), [Qwen4](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) and [D3-Nano](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/d3-nano.md). The program uses a private `SIU_AI_KEY` or a hidden prompt. It checks `GET /v1/models` before live inference. Run one comparison at a time. If a route fails, record it and continue with a clearly labeled fixture.

## Experiment rules

- Write a prediction before reading the corresponding solution. Do all three first labs before modifying training code.
- Follow the declared split. Thirty synthetic training tickets become 34 after review. Nine validation tickets select the rank. Nine human-reviewed test labels were sealed before augmentation. The [test digest](02-split/seal.json) detects edits. Keep test text and the answer sheet closed until the capstone.
- All fits start from the [same revision](setup_model.py) with seed 73, one compute thread, at most 64 tokens per ticket, batch size 8, six epochs and a learning rate of 0.005. The official comparison chooses between ranks 2 and 4 by validation macro F1, breaking exact ties toward the smaller rank. The optional rank 8 exercise leaves this rule unchanged.
- The [model card](08-capstone/MODEL-CARD.md) includes per-class scores, the mistaken route and rollback. It is an example of a public teaching report. For a new experiment, reserve a fresh independent test set.
- Keep `assets`, `runs` and `.venv` local. Follow [cleanup](SETUP.md) after the course. The repository and student ZIP omit model weights and adapters.
