# Series 6 · Lab 05 solution. Route chat and embedding requests

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked source](solved.py)

**Which request can rank a rollback note, and which one can name the action to take?** Route embed and chat separately. Vector similarity identifies the closer note. The chat label is an independent interpretation of the incident.

## 1. Reconstruct the offline evidence

The embed task maps to `/v1/embeddings`. It uses `Qwen3-Embedding-4B` and accepts input text. Read each vector from `data[].embedding` and associate it with the right item through `data[].index`. The chat task instead maps to `/v1/chat/completions`. It uses `Qwen4-35B-A3B-128K`, accepts messages and returns answer text under `choices[0].message.content`.

| Output field | Original | Changed |
| --- | --- | --- |
| Model | Qwen3-Embedding-4B | Qwen4-35B-A3B-128K |
| Route | /v1/embeddings | /v1/chat/completions |
| Output | vector | text |

**Fault case.** No audio route exists here. Choose embed or chat. The fault view reports **Stopped safely** with zero remote calls. This is local evidence, independent of any campus outcome.

### Match the response to the task

| Task | Request field | What to inspect |
| --- | --- | --- |
| Search | `input` | A vector for the query and each note |
| Chat | `messages` | The assistant’s label |

If a vector response arrives out of order, use the returned index to recover the input position before comparing candidates. An excellent similarity score attached to the wrong note would still produce an incorrect recommendation. If both candidate scores tie, report the tie instead of claiming the ranking settles the question.

## 2. Implement the rule

Open [the starter](starter.py) and compare your function with [the reference implementation](solved.py). A call receives one input dictionary. Return the requested value without printing it from inside the function.

```python
def decide(d):
    """Map embed and chat to their API paths. Return "unsupported" otherwise."""
    routes = {"embed": "/v1/embeddings", "chat": "/v1/chat/completions"}
    return routes.get(d["task"], "unsupported")
```

The test uses audio. The route table has no audio entry. Returning `unsupported` preserves the caller’s ability to report the error locally.

From `API/labs/series-06-infrastructure` run the two lines for your system. The first checks the reference source. The second checks your own saved function.

**Windows PowerShell**

```powershell
py -3 lab.py 05 --solved
py -3 lab.py 05 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 05 --solved
python3 lab.py 05 --student
```

| Case | Return value from the reference function |
| --- | --- |
| Base | `/v1/embeddings` |
| Changed input | `/v1/chat/completions` |
| Edge case | `unsupported` |

## 3. Work the challenge

Try a third task called summarize. Decide how to handle it before sending data. Explain why an unknown task should have no default route.

`summarize` sounds like a reasonable chat task. It still lacks an entry. Require an explicit mapping, request format and test before supporting another task. A misspelling should also stay local.

Save this example as `check_05.py` beside `lab.py`. It reads the supplied files without modifying them. To try your own code, change the filename `solved.py` to `starter.py` in this example after completing your function.

```python
import json
from pathlib import Path
from runpy import run_path

folder = Path("05-routing")
decide = run_path(str(folder / "solved.py"))["decide"]
base = json.loads((folder / "data.json").read_text(encoding="utf-8"))["base"]
assert decide({"task": "summarize"}) == "unsupported"
assert decide({"task": "embde"}) == "unsupported"
print("Challenge checks passed.")
```

**Windows PowerShell**

```powershell
py -3 check_05.py
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 check_05.py
```

Expect `Challenge checks passed.` If an assertion fails, start with that input and calculate the expected result by hand.

## 4. Interpret the live exercise

Embed a recovery query and two candidate notes. Expect the rollback note ahead of the cafeteria note. Ask Qwen4 to name the recovery action and check for ROLLBACK.

The recovery query should rank the rollback text above the cafeteria text. Cosine similarity compares vector direction. For an arithmetic check, a query vector (1, 0) has cosine 1 with (2, 0) and 0 with (0, 2). These are toy values. Record the scores or order from your own live request. Independently check the Qwen4 label ROLLBACK. Both observations support selecting a recovery procedure. Neither performs the procedure.

The expected chat label is `ROLLBACK`. Record the actual result from your own run. A mismatch, connection error or unrun service belongs in your notes as observed. Use your own measurements when reporting on your host.

## 5. Check the scope of your conclusion

An embedding is a numerical representation. To use it for search, compare it with the other vectors. A rollback note can be close in meaning to “restore service after a bad release.” Does a high score say whether anyone has actually applied that rollback?

Compare the [rubric](README.md) with your evidence. Rerun the supplied offline tests after any code change. Follow the walkthrough’s cleanup steps and remove the temporary `check_05.py` only if you created it for this exercise.

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SIU embedding example and response format](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md) · [LiteLLM model configuration](https://docs.litellm.ai/docs/proxy/configs)
