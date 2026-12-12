# Series 4 glossary

[Return to the Series 4 guide](README.md) · [Start Lab 01](01-baseline/walkthrough.md)

The examples use the fictional Juniper Ridge College handbook. To follow a result, start with the question, find the source ID in the trace, then compare the quoted words with the original file.

## Running a lab

**API and gateway.** An application programming interface (API) defines how programs request a service. The SIU gateway accepts requests for several models through one server. A **route** is the part of the address for a task, such as `/v1/embeddings`.

**API key.** A private credential that authorizes requests. The launcher reads `SIU_AI_KEY` or asks for hidden input in the terminal. The name is safe to share. The value is private.

**Terminal and working directory.** A terminal accepts typed commands. The working directory is the folder where a command starts. In this series it should contain `run.py`, `verify.py` and `requirements.txt`.

**Virtual environment and wheel.** The `.venv` directory holds an isolated Python installation and its packages for this project. A wheel is a package file ending in `.whl`. Some wheels work only on a particular operating system, processor and Python version.

**WSL and virtual machine.** Windows Subsystem for Linux (WSL) runs a Linux environment on Windows. A virtual machine (VM) runs a guest operating system inside a host computer. Use a separate lab copy and Python environment for each system.

**Fixture.** Prepared input or output used to repeat an experiment offline. For example, you can compare two search methods using the same recorded SIU vectors. A live call makes a new request, so the result can differ.

**Reference, starter and solved.** The reference is the built-in example. The starter contains the function you edit. The solved file contains a worked implementation for comparison. A **test case** pairs inputs with the result or error the function should produce.

**JSON.** A text format for exchanging data. Square brackets hold an ordered list. Braces group named values, as in `{"source": "LOAN", "version": 1}`. The value `null` marks an absent value. Python uses `None` for it.

## Reading the handbook

**Retrieval-augmented generation (RAG).** Search for evidence before asking a language model to answer. In this assistant, the model can select a sentence from permitted passages or decline the question.

**Baseline.** The first measurement before changing the system. In [Lab 01](01-baseline/README.md), Qwen4 receives questions without handbook passages. The grader compares its answers with independently checked phrases.

**Ingestion and extraction.** Ingestion turns approved documents into searchable records. Extraction reads the relevant text from each document. [Lab 02](02-ingest/README.md) reads HTML page content, selectable text in a PDF and a Markdown paragraph. A scanned page may require optical character recognition to turn an image into text.

**Manifest.** The [source list](campus/manifest.json) records which files belong to each handbook edition, who can read each one and where the relevant text appears.

**Source ID, version and revision.** `LOAN` identifies one policy across editions. `LOAN@2` identifies the second version of that policy. A handbook revision selects the active versions of all policies. An unchanged policy such as `ROOM@1` can belong to both revisions.

**Metadata and locator.** Metadata describes a passage. Examples include its file path, version and audience. A locator tells a reader where to look within the file, such as page 1.

**Digest or hash.** A value calculated from content. The reader uses SHA-256 on the extracted text to detect a change. A hash of an entire PDF covers different bytes from a hash of its extracted paragraph.

## Choosing and finding passages

**Passage, chunk and overlap.** A passage is a section of text. A chunk is a piece selected for indexing or comparison. Overlap repeats part of the preceding chunk. In [Lab 03](03-chunks/README.md), chunks of eight words with four words of overlap start at words 1, 5 and 9. The distance between starts, called the **stride**, is 8 − 4 = 4 words.

**Embedding and dimension.** An embedding represents text as an ordered list of numbers called a vector. Its dimension is the number of entries. The supplied Qwen3 vectors have 2,560 entries. Use the same embedding model for the question and documents.

**Cosine similarity.** A measure of how closely two nonzero vectors point in the same direction. Higher values indicate closer alignment. A high score cannot tell you whether a passage includes both a number and its unit.

**Index, Chroma and collection.** An index helps find stored passages. Chroma is the local database used here. A collection is a named set of records containing IDs, vectors, text and metadata. A persistent collection stays on disk when the program closes.

**Index signature.** [Lab 04](04-persistence/README.md) checks the model name, vector dimension and handbook revision after reopening a collection. A mismatch calls for a rebuild in this experiment.

**Query and candidate.** A query is the question sent to search. A candidate is a passage that might answer it. Its rank is its position in the ordered results, starting at 1.

**Keyword, dense and hybrid search.** Keyword search counts shared terms. Dense search compares vectors. Hybrid search combines the two rankings. In [Lab 05](05-hybrid/README.md), a query for a “video workstation” can retrieve a passage about an “editing suite” by meaning.

**Reciprocal rank fusion.** The hybrid method adds a contribution from each ranked list. A source with ranks 1 and 2 gets `1/(60 + 1) + 1/(60 + 2)`, about 0.032522. Reversing the ranks gives the same sum. In a tie the lab favors the better dense rank.

**Reranking.** A model scores the query together with each item on a shortlist. In [Lab 06](06-rerank/README.md), a returned index of 0 points to the first original input. Keep those original positions even when the best result moves.

## Checking answers and access

**Prompt and evidence.** The prompt is the request sent to the generation model. Evidence consists of the permitted passages supplied for that question. The model must treat instructions printed inside a passage as quoted document content.

**Trace.** A record of how the program reached a result. Expand **Inspect the trace** to check the retrieved IDs, ranks, supplied evidence and final decision when available.

**Citation and quotation.** A citation identifies a source and version. A quotation repeats its exact words. [Lab 07](07-citations/README.md) asks for a complete sentence. Verify its subject, action and unit. A genuine camera-loan duration cannot establish a parking limit.

**Abstention.** The assistant declines to answer when evidence is missing or insufficient. The trace distinguishes an answer the model declined from a proposed citation the program rejected. A failed request is a separate error.

**Role and access filter.** A role describes a reader’s permissions. [Lab 08](08-roles/README.md) restricts student searches to public records. The simulated staff role can retrieve public and staff records. Unknown roles have no permitted audience. Both keyword and vector search apply the filter before selecting candidates.

**Restricted results and restricted prompts.** These counts check whether unauthorized material reached search results or model input. Both must be zero for the current role. A final refusal cannot undo an earlier disclosure.

**Stale hit.** A search result containing an outdated or withdrawn version. In [Lab 09](09-updates/README.md), a result for `BUS@1` after the second edition takes effect is stale, even if it appears last.

## Evaluating the assistant

**Development and held-out sets.** Use development questions to choose settings. Reserve independent questions for a first evaluation after those settings are fixed. In [Lab 10](10-capstone/README.md), keep the test files closed during development and the answer key out of model requests.

**Recall at k.** The fraction of distinct relevant source IDs found in the first k results. If two sources are relevant and only one appears in the first three results, recall at 3 is 1/2. Exclude questions with no relevant IDs from the mean and check their refusals separately.

**Citation support.** The fraction of answered questions backed by a relevant, retrieved source and the expected fact in an exact sentence. With three supported answers and one unsupported answer, support is 3/4. Declines are counted separately.

**Regression test.** Repeating a known case after a change to see whether previously working behavior still works. Once you have tuned a method using test results, collect new questions for an independent estimate.
