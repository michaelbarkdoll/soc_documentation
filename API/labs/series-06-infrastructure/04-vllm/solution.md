# Series 6 · Lab 04 solution. Serve a small model with vLLM

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked source](solved.py)

**What does a successful response tell you if the answer is wrong?** Normalize case and check for paris. The two fixtures distinguish a matching city from a different one. A separate review catches negation and ambiguous answers.

## 1. Reconstruct the offline evidence

The first string becomes `" paris."` after case normalization. The five characters of `paris` are consecutive. The leading space and trailing period do not matter to a substring check. The second string, `" lyon."`, does not contain them. Both inputs have city names, so merely checking for a nonempty string would accept the wrong city.

| Output field | Original | Changed |
| --- | --- | --- |
| Completion | Paris. | Lyon. |
| Contains Paris | True | False |

**Fault case.** The completion is empty. Check model readiness and output length. The fault view reports **Stopped safely** with zero remote calls. This is local evidence, independent of any campus outcome.

### Interpret a real CPU observation

In a Linux CPU setup check, vLLM served `tiny-local` and continued “The capital of France is” with “Paris. Paris is a city known for its historical landmarks,”. The call returned HTTP 200 and reported five prompt tokens and twelve completion tokens. The continuation reached its twelve-token allowance and ended mid-sentence. The city can still be checked independently. The fixture uses just the city and punctuation so it can be scored without a running model.

The model was [SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct), released under Apache-2.0. Compare your server’s revision with [the pinned download](../stack/prepare.sh). Record the answer from your own run separately. The tiny server uses a text completion endpoint. The SIU gateway uses a chat endpoint.

## 2. Implement the rule

Open [the starter](starter.py) and compare your function with [the reference implementation](solved.py). A call receives one input dictionary. Return the requested value without printing it from inside the function.

```python
def decide(d):
    """Return whether the substring paris occurs, ignoring letter case."""
    return "paris" in d["text"].casefold()
```

The fixture `"PARIS, France."` still contains the target after normalization. That protects against an unnecessarily strict case-sensitive comparison.

From `API/labs/series-06-infrastructure` run the two lines for your system. The first checks the reference source. The second checks your own saved function.

**Windows PowerShell**

```powershell
py -3 lab.py 04 --solved
py -3 lab.py 04 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 04 --solved
python3 lab.py 04 --student
```

| Case | Return value from the reference function |
| --- | --- |
| Base | `True` |
| Changed input | `False` |
| Edge case | `True` |

## 3. Work the challenge

Try “Paris is wrong” against your rule. Explain the false positive and propose a stricter test for a one-word answer.

The sentence “Paris is wrong” passes the substring check even though it rejects the intended answer. For a one-word answer contract, trim spaces and final punctuation before checking equality. Keep this stricter scoring rule separate from the assignment’s required substring test.

Save this example as `check_04.py` beside `lab.py`. It reads the supplied files without modifying them. To try your own code, change the filename `solved.py` to `starter.py` in this example after completing your function.

```python
import json
from pathlib import Path
from runpy import run_path

folder = Path("04-vllm")
decide = run_path(str(folder / "solved.py"))["decide"]
base = json.loads((folder / "data.json").read_text(encoding="utf-8"))["base"]
negative = "Paris is wrong"
assert decide({"text": negative}) is True
def single_city(text):
    return text.strip().rstrip(".!?").casefold() == "paris"
assert single_city(" Paris.")
assert not single_city(negative)
print("Challenge checks passed.")
```

**Windows PowerShell**

```powershell
py -3 check_04.py
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 check_04.py
```

Expect `Challenge checks passed.` If an assertion fails, start with that input and calculate the expected result by hand.

## 4. Interpret the live exercise

Ask Qwen4 for the capital of France. Expect Paris. Compare its chat reply with a completion from the tiny local model.

A completion extends the supplied text. A chat answer is a message in a conversation. Compare the city each conveys, then compare your text test with a human reading. One task cannot rank the overall quality of the models. Even if both answer Paris, the input formats, server hardware and network paths differ. Report an incorrect city as a real observation. A failed content check is distinct from a server that never started.

The expected chat label is `PARIS`. Record the actual result from your own run. A mismatch, connection error or unrun service belongs in your notes as observed. Use your own measurements when reporting on your host.

## 5. Check the scope of your conclusion

A healthy server can generate an incorrect answer. A text match can also accept a negated claim. A server returns a successful HTTP status with a fluent but incorrect sentence. Which check passed? Which evidence would you use to explain the mistake to an instructor?

Compare the [rubric](README.md) with your evidence. Rerun the supplied offline tests after any code change. Follow the walkthrough’s cleanup steps and remove the temporary `check_04.py` only if you created it for this exercise.

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SmolLM2-135M-Instruct model card and Apache-2.0 license](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) · [vLLM CPU installation requirements](https://docs.vllm.ai/en/latest/getting_started/installation/cpu/) · [Serving a model online with vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/)
