# Lab 05. SIU knowledge assistant

[All labs](../README.md) | [Reference collection](corpus.md) | [Source](lab.py) | [Tests](test_lab.py)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**Time** 8–12 hours · **Level** Intermediate · **Prerequisites** Python collections, vectors and basic information retrieval

A student asks how to connect from home. Your assistant must find a passage that answers the question, show the exact evidence and give the student a way to verify it. If the student asks about a parking pass, the same assistant should decline to guess.

Build and evaluate a small retrieval-augmented generation (RAG) pipeline. The reference application gives the model a deliberately narrow job. It can select one of four supplied passages or abstain. Python retrieves the quotation and source URL directly from the collection. Your project is to discover which questions this design handles well and improve one failure case.

## Learning objectives

- Split documents into passages while preserving source identifiers.
- Compare lexical search, embedding retrieval and reranking on identical questions.
- Trace errors to retrieval, ordering, evidence selection or the final evidence check.

## Setup

Run one line at a time. The web server stays open until you press Ctrl+C. Reserve the last command in each block for the optional live phase.

1. Download the full `API/labs` directory. From the repository root run `cd API/labs`. Use Python 3.10 or newer. The reference implementation uses only the standard library.
2. Use your platform's commands below. The first run is offline. Open the local address printed by `--web` to try additional questions. Press Ctrl+C in the terminal to stop the server.
3. For the live phase, connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Run the last command in your platform's block. Enter your assigned key at the hidden prompt or use an existing `SIU_AI_KEY` environment variable. Keep credentials out of questions and reports.

**Windows PowerShell**

```powershell
py -3 run.py 05
py -3 run.py 05 --test
py -3 run.py 05 --web
py -3 run.py 05 --live
```

**macOS or Linux**

```bash
python3 run.py 05
python3 run.py 05 --test
python3 run.py 05 --web
python3 run.py 05 --live
```

One live query normally makes three sequential requests. The gateway receives your question and the twelve teaching passages. Use the included public text. In offline mode the local vectorizer scores words, reranking stays off and the first candidate becomes the proposed answer.

## Walkthrough

1. **Inspect the collection.** Open [corpus.md](corpus.md). Each of six sections links to the SIU guide and contains two paragraphs. `read_passages` converts the first paragraph of section A to `A1` and retains the URL. Check that the question about connecting from home belongs to that paragraph.
2. **Trace the first search.** Run the offline example. Locate `Initial order`. The first passage is `A1`, with a cosine score near 0.519. Term frequency counts occurrences. Inverse document frequency gives rarer words greater weight. The query and all passages share one vocabulary. Cosine similarity divides the dot product by the product of the vector lengths.
3. **Inspect the live pipeline.** [Qwen3-Embedding-4B](../../model-guides/qwen3-embedding-4b.md) embeds the question and passages in one batch. `retrieve` keeps the four largest cosine scores. [Qwen3-Reranker-4B](../../model-guides/qwen3-reranker-4b.md) scores those candidates against the question. Its index `0` refers to the first entry of the shortlist. Read `reorder` to see how it maps back to the original passage.
4. **Verify the selection.** [Qwen4](../../model-guides/qwen4-35b-a3b-128k.md) sees only the reranked candidates. Inspect `Selected ID`, `Answer` and `Source`. Follow the source link and check the passage against the published guide. The passage is quoted from the local teaching collection, which paraphrases the website.
5. **Trigger an abstention.** Use the parking question below. The application rejects unknown IDs and requires at least one shared content term. That small check can miss a legitimate paraphrase or accept a passage with a coincidental word match. Find examples of both.

## Experiments

Choose samples in the web interface or append `--text "Where can I buy a parking pass?"` to a run command. Use the exact text below to activate automatic evaluation.

| Question | Reference ID |
| --- | --- |
| How do I connect to the gateway from home? | A1 |
| Which Qwen4 reasoning effort settings are supported? | C1 |
| How do I list the available models? | B1 |
| What should I do about HTTP 429? | E1 |
| Where can I buy a parking pass? | NONE |

**Experiment A — Locate the error.** For each question record the first candidate, first reranked passage, selected ID, reference ID and elapsed seconds. Count how many of the four answerable questions include the reference in the shortlist. Divide by four for retrieval recall at four. Score final selections over all five questions. Report the parking refusal separately.

**Experiment B — Change one variable.** In a working copy change `TOP_K` from `4` to `2`. Keep the collection and questions fixed. Repeat the comparison, then restore `4` before running the original tests. Compare rank positions rather than subtracting the cosine and reranker scores, which have different scales.

**Build requirement.** Add three new questions with independently checked reference labels. Keep two for development and one unseen until the end. Implement a rule that improves one identified failure, such as recognizing a common synonym. Add a regression test for the failure and a second test protecting a previously correct answer. Report any regression.

## Check your work

- The offline default returns a quotation ending in `[A1]` and a working link. The parking example returns `NONE`.
- The included test suite checks malformed embeddings, duplicate indices, invalid citations and the five reference cases. No live key is required for those tests.
- In a live run, inspect the three entries under `calls`. Distinguish a rejected request from an incorrect selection. A valid citation can still support the wrong answer.

## Deliverables

Submit the code change, two or more new tests, a results table and a short account of one failed query. Show the evidence as it moved through the pipeline. Remove personal data and credentials.

## Rubric

| Criterion | Points |
| --- | ---: |
| Correct source mapping and end-to-end trace | 25 |
| Controlled comparison with correct denominators | 25 |
| Implemented change and two regression tests | 30 |
| Evidence-based discussion of failures and trade-offs | 20 |

## Extension

Cache passage vectors by a hash of the text and model ID. Rerun the same questions after changing one passage. Show which vectors need recomputing and verify that citations still refer to the right text.

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| The model returns an unfamiliar ID | Examine the shortlist and the selection prompt. Keep the ID check enabled. |
| A relevant paraphrase returns NONE | Check the final word-overlap rule and compare it with the retrieval order. |
| HTTP 403 or 429 | Check access to all three models and run one request sequence at a time. |
| The reference scores changed after editing | Restore the original paragraphs and `TOP_K`, then rerun the tests. |

[Gateway troubleshooting](../../README.md#16-troubleshooting)
