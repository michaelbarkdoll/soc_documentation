# Series 6 · Lab 07 solution. Limit concurrent work and fallback requests

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked source](solved.py)

**How many of five jobs finish if one of four attempts must remain available for fallback?** Subtract the one reserved attempt, enforce a floor of zero and cap by demand. Slot count changes when jobs run. The request budget limits how many jobs can finish.

## 1. Reconstruct the offline evidence

At budget four, the first wave sends J1 and J2. J1 fails and J2 finishes. The next wave sends backup and J3. The backup finishes J1. This gives three completed jobs, four attempts spent, a peak of two active requests and two deferred jobs. At budget six the same first two waves leave room for J4 and J5 together. All five finish. Peak concurrency stays at two.

| Output field | Original | Changed |
| --- | --- | --- |
| Finished | 3 | 5 |
| Spent | 4 | 6 |
| Peak in flight | 2 | 2 |
| Deferred | 2 | 0 |

**Fault case.** No requests remain. Defer new work, including fallback. The fault view reports **Stopped safely** with zero remote calls. This is local evidence, independent of any campus outcome.

### Account for every attempt

| Wave | Work in the two slots | Requests spent so far | Jobs finished so far |
| --- | --- | --- | --- |
| 1 | J1 fails, J2 succeeds | 2 | 1 |
| 2 | Backup for J1 and primary for J3 | 4 | 3 |
| 3, only with six attempts | J4 and J5 | 6 | 5 |

Two slots allow two attempts per wave. Spending four attempts still finishes only three jobs because the first attempt for J1 failed. Reducing to one slot could stretch the same work over more waves. The reservation and total demand would stay the same.

## 2. Implement the rule

Open [the starter](starter.py) and compare your function with [the reference implementation](solved.py). A call receives one input dictionary. Return the requested value without printing it from inside the function.

```python
def decide(d):
    """Count completed jobs. Reserve one request for a fallback. Do not exceed jobs."""
    return min(d["jobs"], max(0, d["budget"] - 1))
```

With budget zero, subtracting the reserve would give −1. The floor of zero prevents an impossible negative number of jobs. With budget ten, the ceiling of five jobs prevents reporting work that never arrived.

From `API/labs/series-06-infrastructure` run the two lines for your system. The first checks the reference source. The second checks your own saved function.

**Windows PowerShell**

```powershell
py -3 lab.py 07 --solved
py -3 lab.py 07 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 07 --solved
python3 lab.py 07 --student
```

| Case | Return value from the reference function |
| --- | --- |
| Base | `3` |
| Changed input | `5` |
| Edge case | `0` |

## 3. Work the challenge

Give the worker one attempt and then zero. Show that neither run admits fresh work or returns a negative count.

With exactly one attempt the policy keeps it in reserve. It cannot safely begin J1, whose fallback is already required by this scenario. With zero attempts even a fallback would be impossible. Both budgets yield zero completions.

Save this example as `check_07.py` beside `lab.py`. It reads the supplied files without modifying them. To try your own code, change the filename `solved.py` to `starter.py` in this example after completing your function.

```python
import json
from pathlib import Path
from runpy import run_path

folder = Path("07-limits")
decide = run_path(str(folder / "solved.py"))["decide"]
base = json.loads((folder / "data.json").read_text(encoding="utf-8"))["base"]
assert decide({**base, "budget": 1}) == 0
assert decide({**base, "budget": 0}) == 0
assert decide({**base, "budget": 10}) == 5
print("Challenge checks passed.")
```

**Windows PowerShell**

```powershell
py -3 check_07.py
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 check_07.py
```

Expect `Challenge checks passed.` If an assertion fails, start with that input and calculate the expected result by hand.

## 4. Interpret the live exercise

Ask Qwen4 whether to start fresh work after three of four attempts have been spent and one is reserved. Expect DEFER.

For the SIU question the last available attempt is still reserved. Spending it on a new primary would leave no recovery attempt. DEFER protects that reservation. In the displayed local schedule, the backup actually consumes the reserved attempt. This is a request-count policy with a single known failure. Different failure assumptions would change the calculation.

The expected chat label is `DEFER`. Record the actual result from your own run. A mismatch, connection error or unrun service belongs in your notes as observed. Use your own measurements when reporting on your host.

## 5. Check the scope of your conclusion

Two slots limit simultaneous work. A slot can be reused when its job finishes. If three attempts were already spent and one was still reserved, why would scheduling a fourth primary put recovery at risk?

Compare the [rubric](README.md) with your evidence. Rerun the supplied offline tests after any code change. Follow the walkthrough’s cleanup steps and remove the temporary `check_07.py` only if you created it for this exercise.

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [LiteLLM fallback behavior](https://docs.litellm.ai/docs/proxy/reliability) · [Python queues with deque](https://docs.python.org/3/library/collections.html#collections.deque)
