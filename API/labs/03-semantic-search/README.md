# Lab 03. Semantic search engine

[All labs](../README.md) | [Source](lab.py) | [Corpus](corpus.json) | [Tests](test_lab.py) | [Embedding model guide](../../model-guides/qwen3-embedding-4b.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**4 to 6 hours.** You should know Python lists, dictionaries and the dot product of two vectors.

A student working from home asks how to reach university resources. A keyword search finds the campus resources desk. Can a model retrieve the secure connection guide even though the student never mentioned a VPN?

Build a search comparison over ten fictional handbook passages. Measure whether the first relevant result becomes easier to find, then test whether the improvement extends to questions you write yourself.

## Learning objectives

- Split documents into passages while preserving their source IDs.
- Compare term-frequency vectors and learned embeddings using cosine similarity.
- Evaluate ranking quality with top-one accuracy and mean reciprocal rank.

## Setup

1. Download the complete [labs directory](../README.md), including the shared runner. Open a terminal at the repository root. Run `cd API/labs`.
2. Check Python 3.10 or newer with `py -3 --version` on Windows or `python3 --version` on macOS or Linux. The lab uses only the Python standard library.
3. Start offline. The local web interface gives you an editable input and a report. Open the address printed in your terminal. Press Ctrl+C there to stop the server before switching modes.

| Action | Windows PowerShell | macOS or Linux terminal |
| --- | --- | --- |
| Run the sample | `py -3 run.py 03` | `python3 run.py 03` |
| Run the tests | `py -3 run.py 03 --test` | `python3 run.py 03 --test` |
| Open the offline lab | `py -3 run.py 03 --web` | `python3 run.py 03 --web` |
| Open the live lab | `py -3 run.py 03 --web --live` | `python3 run.py 03 --web --live` |

For live requests, connect to the SIU network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Enter your assigned key at the hidden terminal prompt, or use the [gateway setup instructions](../../README.md#22-set-temporary-environment-variables) to set `SIU_AI_KEY`. Keep keys and personal information out of the form. Use synthetic examples throughout.

## Walkthrough

### 1. Inspect the source documents

Open [corpus.json](corpus.json). Each of five documents has a short ID, a title and two paragraphs. The `ingest` function creates a chunk for each paragraph. For example, `vpn.1` means the first paragraph in document `vpn`. The document ID remains available even when the ranking changes.

Read the default question and write down which document should help.

> How do I use university resources from home?

### 2. Build a keyword baseline

In [lab.py](lab.py), `terms` lowercases words and removes common terms. `tfidf` counts words in each passage and downweights terms that appear in many passages. The vocabulary comes entirely from the documents.

For a term appearing in `df` out of `N` passages, this lab uses `weight = 1 + ln((1 + N) / (1 + df))`. The vector coordinate is the term count multiplied by that weight. Find the two words that draw the default query toward `center.1`.

### 3. Compare representations

Offline, `concept_vectors` counts matches in five small lists of related words. These hand-written mappings already reflect the questions in the exercise. Record this as a teaching control.

Live mode sends the questions and passages to `Qwen3-Embedding-4B` in one request. Each question gets a short retrieval instruction. Passages go in as plain text. The five labeled questions and ten paragraphs use 15 vectors. A custom question adds one. Check **Vector dimensions** before trying to compare vectors.

### 4. Rank the chunks

For each query and passage, compute `cosine = dot(query, passage) / (length(query) * length(passage))`. A zero-length vector receives zero. Sort from largest to smallest cosine and use the chunk ID to break ties.

Verify by hand that `[3, 4]` and `[6, 8]` yield 1. Their dot product is 50 and their lengths are 5 and 10. Then check `[1, 0]` against `[0, 1]`. In the report, compare the top passages for the same question. Evaluate their wording before comparing their scores.

### 5. Measure retrieval

Open **First relevant chunk positions**. Each row names the expected document. The first chunk from that document determines its rank. The report shows up to three passages, while evaluation searches the full ranking. Offline methods discard zero-overlap chunks.

- **Top-one accuracy** counts how often the target appears first, divided by the number of labeled questions.
- **Reciprocal rank** is `1 / rank` for a hit and zero for a miss.
- **Mean reciprocal rank** averages that score across the labeled questions.

For example, ranks 1, 2 and a miss produce `(1 + 0.5 + 0) / 3 = 0.5`. A custom question changes the displayed results. The headline metrics still use the same five labels.

## Experiments

1. **Change the wording.** Try `How can I connect to the VPN?` and `I need access from my apartment.` Compare which words the first method can match. Explain any difference in the top passage.
2. **Find a counterexample.** Choose a query that does not belong in the handbook. Check whether the highest ranked result really answers it. Propose one rule for showing “no answer” and one example where your rule could fail.
3. **Evaluate fresh questions.** Ask a classmate for two unseen questions about the corpus. Label their documents first, then run both methods. Compute a second mean reciprocal rank using only those two questions. If a target falls below the visible top three, temporarily increase the slice in `summarize` to show all ten passages.

## Check your work

| Checkpoint | Expected result |
| --- | --- |
| Original corpus | 5 documents and 10 chunks |
| Default keyword result | `center.1` ranks first |
| Default hand-built result | `vpn.1` ranks first |
| Keyword score on the five labels | 1 first place, mean reciprocal rank 0.20 |
| Hand-built score on the five labels | 5 first places, mean reciprocal rank 1.00 |

In one SIU gateway check, the embedding model placed the expected document first for four of the five questions. Its mean reciprocal rank was 0.867. Your model results may vary. The hand-built control's high score reflects how its vocabulary was chosen.

## Deliverables

Submit a comparison of the leading passages with IDs, one explicit cosine calculation, reciprocal ranks for the two unseen questions and a short explanation of one misleading result. Identify which representations ran locally and which required the gateway.

## Rubric

| Criterion | Points |
| --- | ---: |
| Traceable passage IDs and justified keyword baseline | 20 |
| Correct vector calculations and interpretation | 25 |
| Reproducible ranking comparison on fresh questions | 35 |
| Failure analysis and proposed improvement | 20 |

## Extension

Combine both paragraphs in each document and repeat the evaluation with the same labels. Discuss whether larger chunks help recall at the cost of extra reading. Save the original data and test your change on a separate copy.

## Troubleshooting

- **No term overlap.** Inspect `terms`. A question can use vocabulary missing from the corpus.
- **Scores look identical.** Chunk IDs break exact ties. A display rounded to four decimals can also conceal small differences.
- **Mismatch in vector dimensions.** Keep questions and documents in one model space. Check that every input returned a vector of the same length.
