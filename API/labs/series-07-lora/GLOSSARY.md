# Series 7 glossary

[Series directory](README.md) · [Local setup](SETUP.md) · [Model card](08-capstone/MODEL-CARD.md)

## Routing and data

- **Ticket** means a short message asking the help desk for help. The three destinations are **access** for accounts and login problems, **network** for internet connectivity and **printing** for printers, jobs and output.
- **Label** is the expected route. A **prediction** is the route a classifier chooses. Compare both for the same ticket ID.
- A **prompt** describes the task in words. **Retrieval** finds relevant existing examples and adds them to the prompt. **Tuning** changes numerical parameters through training.
- **Inference** means using an existing model to predict an answer. SIU supplies this service. All updates in this series happen on your computer.
- A **baseline** is a result you can compare with a proposed change. A **fixture** is a saved input or output for repeatable practice. A **probe** is a test question designed to reveal one behavior.
- A **scenario group** keeps different wordings of one incident together. A **split** assigns each group to one purpose. Use **training** examples to fit parameters, **validation** examples to choose settings and **held-out test** examples for a final evaluation.
- **Leakage** means information from another split shapes what you learn or select, making estimates unreliable. A **seal** records the approved content as a SHA-256 fingerprint. It detects edits. It cannot keep a public file secret.
- **Augmentation** creates more training examples. **Deduplication** removes repeated or very similar examples. A **paraphrase** changes the wording of an incident while preserving its meaning.

## Local model

- A **token** is a unit of input. A **tokenizer** may divide a word into parts. For instance, BERT divides `login` into `log` and `##in`. The prefix `##` marks a continuation.
- **BERT** is a text encoder. It turns the tokens into numerical representations using the surrounding words. Its **classification head** converts that representation into a score for each route. Here the head starts with random numbers.
- A **parameter** is one number in the model. A **frozen** parameter stays fixed. A **gradient** indicates how a small change could affect the training objective. An **optimizer** uses gradients to update trainable parameters.
- **PyTorch** computes gradients and trains the classifier. **Transformers** supplies BERT and its tokenizer. **PEFT** means parameter-efficient fine-tuning. It lets us train only a small portion of a model.
- **LoRA** means low-rank adaptation. Instead of changing a large matrix of frozen weights, it learns two thin matrices whose product contributes an update. Their shared inner dimension is the **rank**. The saved **adapter** contains these changes and the trained classifier copy.
- **Attention** combines information from different tokens. A **query** represents what a token looks for. A **value** represents information another token can contribute. This lab adds LoRA to the query and value projections in each of two layers.
- A **batch** is a group of examples processed together. An **epoch** is one pass over the training rows. **Loss** measures prediction error on training examples. A lower loss alone cannot tell you how the classifier handles new incidents.
- The **learning rate** sets the size of an optimizer update. A **seed** sets the starting state for random operations. Pinning a seed and software versions makes a run easier to repeat. Machines can still differ.

## Evaluation

Pick one label, such as network. A **true positive** (TP) is a network ticket sent to network. A **false positive** (FP) is a different ticket sent there. A **false negative** (FN) is a network ticket sent elsewhere.

| Measure | Calculation | Question |
| --- | --- | --- |
| Support | TP + FN | How many tickets really belong here? |
| Precision | TP / (TP + FP) | Of the tickets sent here, how many belong? |
| Recall | TP / (TP + FN) | Of the tickets that belong, how many arrived? |
| Class F1 | 2TP / (2TP + FP + FN) | How well does the classifier balance precision and recall? |
| Macro F1 | Sum of the three class F1 scores divided by three | How does it perform when each route counts equally? |
| Accuracy | Correct predictions divided by all tickets | What fraction went to the expected queue? |

Use zero for an undefined ratio in this exercise. Round only for display. When two network tickets arrive correctly, none are sent there in error and one goes elsewhere, F1 is 4 / 5 = 0.800.

A **model card** records what was tested, how it performed, where it can fail and when to stop using it. A **rollback** returns to the previous behavior. Lab 07 checks rollback by disabling the adapter and comparing every prediction with the original baseline.
