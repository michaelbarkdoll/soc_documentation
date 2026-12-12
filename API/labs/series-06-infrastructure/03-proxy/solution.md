# Series 6 · Lab 03 solution. Compare a proxy alias with a direct call

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked source](solved.py)

**If a local name and a direct request reach the same model, what evidence should agree?** Resolve campus-chat by exact key. A missing name has no destination. Compare Tokyo on both paths, then consult the configured mapping to establish the intended upstream.

## 1. Reconstruct the offline evidence

The table has one exact key, `campus-chat`. It leads to `Qwen4-35B-A3B-128K`. The name `retired` has no entry, so the correct action is to stop. Choosing the only configured model as a default would make a typo look successful and hide a configuration mistake.

| Output field | Original | Changed |
| --- | --- | --- |
| Alias | campus-chat | retired |
| Upstream model | Qwen4-35B-A3B-128K | unmapped |
| Decision | route | stop |

**Fault case.** The alias is absent. Check the exact spelling before sending. The fault view reports **Stopped safely** with zero remote calls. This is local evidence, independent of any campus outcome.

### Explain the two authentication steps

| Leg | Destination | Name in the model request | Credential source |
| --- | --- | --- | --- |
| Direct | SIU gateway | Qwen4-35B-A3B-128K | SIU_AI_KEY |
| Via LiteLLM, first leg | Loopback port 18633 | campus-chat | S06_TOKEN |
| Via LiteLLM, second leg | SIU gateway | Qwen4-35B-A3B-128K | SIU_AI_KEY |

The two legs in the proxy route represent one forwarded inference. The comparison therefore asks SIU to answer twice. Do not run the direct-only command again when you already have the pair.

## 2. Implement the rule

Open [the starter](starter.py) and compare your function with [the reference implementation](solved.py). A call receives one input dictionary. Return the requested value without printing it from inside the function.

```python
def decide(d):
    """Look up the exact alias. Return "unmapped" if it is missing."""
    return d["routes"].get(d["alias"], "unmapped")
```

The test changes the first character to uppercase. `Campus-chat` and `campus-chat` differ as dictionary keys. Automatic lowercasing would conceal this mismatch.

From `API/labs/series-06-infrastructure` run the two lines for your system. The first checks the reference source. The second checks your own saved function.

**Windows PowerShell**

```powershell
py -3 lab.py 03 --solved
py -3 lab.py 03 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 03 --solved
python3 lab.py 03 --student
```

| Case | Return value from the reference function |
| --- | --- |
| Base | `Qwen4-35B-A3B-128K` |
| Changed input | `unmapped` |
| Edge case | `unmapped` |

## 3. Work the challenge

Try Campus-Chat in a copy of the fixture. Decide whether changing letter case should silently select a route.

The changed spelling `Campus-Chat` is another missing key. The proxy operator could add an explicit second entry if both names should be valid. Until that happens the model remains unmapped.

Save this example as `check_03.py` beside `lab.py`. It reads the supplied files without modifying them. To try your own code, change the filename `solved.py` to `starter.py` in this example after completing your function.

```python
import json
from pathlib import Path
from runpy import run_path

folder = Path("03-proxy")
decide = run_path(str(folder / "solved.py"))["decide"]
base = json.loads((folder / "data.json").read_text(encoding="utf-8"))["base"]
assert decide({**base, "alias": "Campus-Chat"}) == "unmapped"
assert decide({**base, "routes": {}}) == "unmapped"
print("Challenge checks passed.")
```

**Windows PowerShell**

```powershell
py -3 check_03.py
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 check_03.py
```

Expect `Challenge checks passed.` If an assertion fails, start with that input and calculate the expected result by hand.

## 4. Interpret the live exercise

Ask Qwen4 for the capital of Japan. Expect Tokyo. With the stack running, compare one direct answer with one through campus-chat.

The direct path is client → SIU with the campus model ID. The second is client → local LiteLLM with `campus-chat` → SIU with the configured ID. A local token authenticates the first leg to LiteLLM. Only the connection to SIU uses the SIU credential. Both responses should name Tokyo. Their agreement checks a known fact. The alias entry and the two request destinations establish how you asked for it. Comparing two times once cannot establish the typical cost of using a proxy.

The expected chat label is `TOKYO`. Record the actual result from your own run. A mismatch, connection error or unrun service belongs in your notes as observed. Use your own measurements when reporting on your host.

## 5. Check the scope of your conclusion

Two models can both answer Tokyo. Check the route table before attributing either answer to a model. Would seeing the same city in two answers prove that both requests used the same network path? Identify an additional piece of configuration evidence.

Compare the [rubric](README.md) with your evidence. Rerun the supplied offline tests after any code change. Follow the walkthrough’s cleanup steps and remove the temporary `check_03.py` only if you created it for this exercise.

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [LiteLLM model list and provider configuration](https://docs.litellm.ai/docs/proxy/configs)
