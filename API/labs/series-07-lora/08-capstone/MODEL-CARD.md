# Model card for the Series 7 ticket classifier

[Capstone guide](README.md) · [Recorded outputs](fixture.json) · [Setup and license](../SETUP.md) · [Verification](../TESTING.md)

**Decision on December 12, 2026. Keep this classifier as a classroom example.** One network request went to the access queue. Both SIU services answered all nine examples correctly. Nine simple synthetic cases cannot justify routing real incidents without a person checking them.

## Intended use

Students compare prompt design, retrieval and local adaptation on short English messages. The router has three choices. It cannot abstain, detect urgent incidents or route multiple problems in one ticket. Do not connect it to a service desk, use it for account decisions, or send real tickets or private details to a model.

## Inputs and training

- The local base is [Google’s two-layer uncased BERT](https://huggingface.co/google/bert_uncased_L-2_H-128_A-2/tree/30b0a37ccaaa32f332884b96992754e246e48c5f) at `30b0a37ccaaa32f332884b96992754e246e48c5f`, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). The ticket head starts randomly with seed 73. The base has 4,386,307 frozen parameters. This is a deliberately weak zero-update baseline.
- The source contains 30 synthetic training messages from 15 scenarios and nine validation scenarios. A human reviewer approved all nine held-out labels before augmentation. The [seal](../02-split/seal.json) protects the ordered test rows. [Six paraphrases](../03-augment/fixture.json) came from Qwen4 using only training text. Label review and overlap checks retained four, for [34 training rows](../03-augment/training.json). Group assignments and near-duplicate checks reduce leakage but cannot rule out shared vocabulary or pretraining exposure.
- CPU PyTorch 2.12.1, Transformers 4.57.6 and PEFT 0.18.1. One compute thread, at most 64 tokens, batch size 8, seed 73, AdamW at 0.005, weight decay 0.01, six epochs and 30 optimizer steps. The low-rank matrices act on query and value in both layers. Alpha equals twice the rank. LoRA dropout is zero. The trained classifier copy adds 387 values.
- Ranks 2 and 4 both scored validation macro F1 of 1.000. The declared tie rule selected rank 2 before loading test rows for scoring. The final adapter trains 2,048 low-rank values plus 387 head values, or 2,435 of 4,388,742. Rank 8 was an exploratory validation exercise. It could not change this decision.
- The selected adapter was refit with the same seed and checked after reloading. Its validation predictions matched the selected trial. No further selection used test results. No weights are distributed. No model was trained or deployed at SIU.

## Matched comparison

All four systems received the same nine texts with the same three possible labels. Only the scorer uses the gold labels. Qwen4-35B-A3B-128K received an ID-to-text batch with low reasoning effort and no retrieved examples. D3-Nano received one choice request per message. Both used the same routing definitions. The local classifier processed tokenized texts. The methods differ in size, pretraining, batching and instructions. This comparison measures routing on these inputs. It cannot isolate the effect of LoRA from the trained head or compare compute costs.

| System | Correct | Accuracy | Macro F1 |
| --- | ---: | ---: | ---: |
| Frozen base with random head | 3/9 | 0.333 | 0.259 |
| Rank 2 adapter and head | 8/9 | 0.889 | 0.886 |
| SIU Qwen4 | 9/9 | 1.000 | 1.000 |
| SIU D3-Nano | 9/9 | 1.000 | 1.000 |

### Per-class results

Each route has three examples. Precision, recall and F1 use zero for an undefined denominator. Compute macro F1 before rounding.

| System | Route | Precision | Recall | F1 |
| --- | --- | ---: | ---: | ---: |
| Base | access | 0.000 | 0.000 | 0.000 |
| Base | network | 0.333 | 0.333 | 0.333 |
| Base | printing | 0.333 | 0.667 | 0.444 |
| Adapter | access | 0.750 | 1.000 | 0.857 |
| Adapter | network | 1.000 | 0.667 | 0.800 |
| Adapter | printing | 1.000 | 1.000 | 1.000 |
| Qwen4 | access | 1.000 | 1.000 | 1.000 |
| Qwen4 | network | 1.000 | 1.000 | 1.000 |
| Qwen4 | printing | 1.000 | 1.000 | 1.000 |
| D3-Nano | access | 1.000 | 1.000 | 1.000 |
| D3-Nano | network | 1.000 | 1.000 | 1.000 |
| D3-Nano | printing | 1.000 | 1.000 | 1.000 |

### Prediction ledger

| ID | Reviewed | Base | Adapter | Qwen4 | D3-Nano |
| --- | --- | --- | --- | --- | --- |
| H01 | access | printing | access | access | access |
| H02 | access | printing | access | access | access |
| H03 | network | network | network | network | network |
| H04 | printing | network | printing | printing | printing |
| H05 | printing | printing | printing | printing | printing |
| H06 | network | printing | access | network | network |
| H07 | printing | printing | printing | printing | printing |
| H08 | access | network | access | access | access |
| H09 | network | printing | network | network | network |

H06 says “The courtyard Wi-Fi loses its connection every few minutes.” The adapter routes it to access. This adds a false positive for access and a false negative for network. Network recall falls by one third. A different interpretation of the word “connection” is one possible hypothesis. The result does not explain the model’s internal decision.

## Reproduction and rollback

1. Complete [setup](../SETUP.md). Run `python run.py 08 --fixture` to inspect the stored comparison. Run `python run.py 08` for a fresh local fit with the recorded SIU responses or `python run.py 08 --live` for new inference. Hosted results may change. Keep the released rule fixed.
2. Inspect `selection.json` in the printed local run directory. Archive the seed, split digests and score sheet without sharing adapters or secrets. Use `python run.py 07 --change` to repeat the rollback check on validation.
3. For a wrong revision, changed group, failed reload, harmful route or unexplained shift, stop automatic routing. In the exercise use `predict(texts, disable=True)` and verify equality to the original labels. The base is a troubleshooting reference. A person should decide where unresolved requests go.
4. Before any new selection experiment, build a fresh reviewed holdout. These public test IDs have been seen. Test ambiguous requests, language variety, typos and uneven class frequencies. Human approval and a separate deployment review would be necessary before considering any real service.
