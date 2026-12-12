# Lab 05 solution. Split a catalog and label the sources

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**Use the course code and the starting character together.** Two excerpts about databases can share a source file and course code. The position tells the reader where each excerpt starts.

## 1. Follow the source

In [data/catalog.md](data/catalog.md), find the CS210 heading. The loader in [planner/chains.py](../planner/chains.py) keeps the heading fields in metadata. Its `page_content` starts at the W in “Write a SQL query”. Offsets count characters within that course body.

| Sentence | Characters | Starting offset |
| --- | ---: | ---: |
| Write a SQL query to join two database tables. | 46 | 0 |
| Match a course code to its instructor. | 38 | 47 |
| Explain why one course can appear twice. | 40 | 86 |

A newline takes one character after each of the first two sentences. The first two lines together need 85 characters. They fit within the original limit of 90, but the third line needs another 41 characters including the separating newline.

## 2. Label each excerpt

Replace `split_sources` in `starter.py`. The splitter carries the course metadata forward and adds the start index.

```python
def split_sources(documents, size):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size, chunk_overlap=0, add_start_index=True
    )
    chunks = splitter.split_documents(documents)
    for chunk in chunks:
        meta = chunk.metadata
        meta["id"] = f"{meta['course']}@{meta['start_index']}"
    return chunks
```

**Original** gives `CS210@0` and `CS210@86`. **Change** reduces the limit to 55. The first two lines no longer fit together, so the middle line now gets its own ID, `CS210@47`. The first line still mentions SQL, making SQL a defensible topic for both examples.

At 45 characters even the first sentence is too long. The [recursive splitter](https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter) can split at a word boundary inside the sentence. Check whether that smaller excerpt still provides enough information to classify it.

## 3. Verify and preserve the evidence

In [tests.py](tests.py), recover each excerpt with `originals[course][int(offset):].startswith(chunk.page_content)`. This tests both the ID and the text it identifies.

The same starting offset can describe different lengths. Keep the source path, catalog version and quoted text or end position to reproduce an exact excerpt. When [broken.md](data/broken.md) repeats CS210, the loader stops before a model call. Two headings with the same code would make a position ambiguous.

## Check your own work

Use the activated environment in `API/labs/series-03-langchain`. Run these commands after saving `05-documents/starter.py`. The first three exercise your edits. The last command checks the supplied reference and its browser forms.

```text
python run.py 05 --starter
python run.py 05 --starter --case change
python run.py 05 --starter --case error
python verify.py --lab 05 --ui
```
