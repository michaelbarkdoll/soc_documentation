# Lab 02 solution. Compare prompts and streamed replies

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**Keep one question fixed while changing the instruction.** The two offline answers are both 31 characters long. Only the second turns the topic into a practice question.

## 1. Compare the two roles

Open [data/cases.json](data/cases.json). In **Original** the system asks for a short sentence for a beginner. In **Change** it asks for a practice question. The human message asks “What will I learn in CS210?” and supplies the same title and description both times.

`ChatPromptTemplate.from_messages` creates the template. `PROMPT.invoke(fields).to_messages()` fills the placeholders and produces two LangChain messages. Read the first message’s `type` as `system` and the second as `human`. Keeping the human question fixed makes the change in style easy to inspect.

## 2. Keep the entire stream

The starter uses `pieces[:1]`. Slicing there preserves only the first piece, so the original reply appears as a single C. Replace `collect` in `starter.py`.

```python
def collect(stream):
    pieces = [piece for piece in stream if piece]
    return len(pieces), "".join(pieces)
```

An empty string contributes no characters. A string containing one space can separate two words, so avoid stripping each piece. A separator inserted by `" ".join` would add spaces inside words when pieces contain individual letters.

```python
assert collect(["My", "", " course", "!", ""]) == (3, "My course!")
assert collect(["a", " ", "b"]) == (3, "a b")
assert collect([]) == (0, "")
```

## 3. Read the two comparisons

**Original** reconstructs “CS210 teaches database queries.” **Change** reconstructs “Can you query a table in CS210?” Both match a complete `invoke` of the same saved answer. The blank example contains a single space. It produces one piece but no readable answer, so Comparison reports Review.

The [LangChain test model](https://reference.langchain.com/python/langchain-core/language_models/fake_chat_models/FakeListChatModel) streams the saved response character by character. A live stream can deliver several characters together. The program reports the count after collecting the reply. The browser displays the finished result. A second live call could vary in wording, so the live comparison uses one stream and skips the second request.

## Check your own work

Use the activated environment in `API/labs/series-03-langchain`. Run these commands after saving `02-messages/starter.py`. The first three exercise your edits. The last command checks the supplied reference and its browser forms.

```text
python run.py 02 --starter
python run.py 02 --starter --case change
python run.py 02 --starter --case error
python verify.py --lab 02 --ui
```
