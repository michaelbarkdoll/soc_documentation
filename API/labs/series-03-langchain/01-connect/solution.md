# Lab 01 solution. Connect a course assistant to SIU Qwen4

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**A course code is a useful first check.** A student asks for CS101, and a model explains algorithms in CS301. Even a fluent answer needs correction when the identifier changes.

## 1. Trace the client

Follow the [SIU LangChain quickstart](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/examples/langchain/quickstart.py) into [planner/gateway.py](../planner/gateway.py). The shared client uses `ChatOpenAI` with `https://api.cs.siu.edu/v1`, `Qwen4-35B-A3B-128K`, low reasoning effort and a key supplied at runtime. The exercise turns off automatic retries to keep one comparison to one request.

In [solved.py](solved.py), follow the catalog lookup into `messages`. The system instruction asks for a sentence. The human message supplies the requested ID, title and description. LangChain's `|` connects the client to a parser that extracts the reply text.

```python
answer = (client | StrOutputParser()).invoke(messages).strip()
```

Offline, the client reads [a saved reply](data/cases.json). It exercises the same extraction step even if you disconnect from the network. In live mode, the model may word the sentence differently.

## 2. Check a complete identifier

Replace `names_course` in `starter.py`. The starter already imports `re`.

```python
def names_course(answer, course):
    codes = re.findall(r"\b[A-Z]{2,5}[0-9]{3}\b", answer.upper())
    return bool(codes) and all(code == course for code in codes)
```

Each `\b` marks a word boundary. The pattern looks for two to five letters followed by three digits. An extra digit keeps `CS1010` from passing as `CS101`. The explicit nonempty check matters because `all([])` returns true.

## 3. Interpret the evidence

| Input for a CS101 request | Result | Reason |
| --- | --- | --- |
| `Try cs101.` | Match | The code becomes uppercase. |
| `CS1010` | Review | No complete identifier matches the pattern. |
| `Take CS101 or CS301.` | Review | The second code conflicts with the request. |
| `CS101 teaches advanced algorithms.` | Match | The code is correct but the claim still needs review. |

Check the final row against [the catalog](../planner/catalog.py). CS101 covers loops, functions and lists. The identifier test alone misses that factual error.

The supplied **Original** reply names CS101. **Change** names CS210 and discusses database queries. **Error** requests CS999, so the catalog lookup stops before constructing a client. A zero call count is the expected outcome.

## Check your own work

Use the activated environment in `API/labs/series-03-langchain`. Run these commands after saving `01-connect/starter.py`. The first three exercise your edits. The last command checks the supplied reference and its browser forms.

```text
python run.py 01 --starter
python run.py 01 --starter --case change
python run.py 01 --starter --case error
python verify.py --lab 01 --ui
```
