# Series 6 · Lab 08 solution. Read a redacted operations dashboard

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked source](solved.py)

**Can four quick requests hide a fifth request that crosses the latency target?** Count from one after sorting. Rank five selects the largest of five values. At twenty observations the rank is nineteen, so one slowest request can lie above p95.

## 1. Reconstruct the offline evidence

Sorted durations are 120, 160, 200, 240 and 680 ms. The median is 200 ms. The rank is the ceiling of 4.75, so read item five at index four. Its value is 680 ms, giving ALERT. Replacing 680 with 260 leaves the middle value unchanged and brings p95 to 260 ms, giving OK. The sample count remains five. The change in the slowest response is visible at p95 but hidden by the median.

| Output field | Original | Changed |
| --- | --- | --- |
| Samples | 5 | 5 |
| Median | 200 ms | 200 ms |
| p95 | 680 ms | 260 ms |
| Health | ALERT | OK |

**Fault case.** No measurements. Report unknown instead of zero latency. The fault view reports **Stopped safely** with zero remote calls. This is local evidence, independent of any campus outcome.

### Decide what belongs in the dashboard

| Candidate field | Keep? | Reason |
| --- | --- | --- |
| Number of samples | Yes | It helps interpret p95. |
| Median and p95 in ms | Yes | They summarize typical and slower responses. |
| Threshold state | Yes | It shows which interval needs investigation. |
| Request body, identifiers and headers | No | They may contain private data or credentials. |

The field list in `metrics` is deliberately small. Adding a new field to an incoming event should not automatically expose it in the report. A dashboard that has no samples reports unknown health.

## 2. Implement the rule

Open [the starter](starter.py) and compare your function with [the reference implementation](solved.py). A call receives one input dictionary. Return the requested value without printing it from inside the function.

```python
def decide(d):
    """Return nearest-rank p95 in milliseconds for a nonempty list. Sort a copy."""
    from math import ceil
    times = sorted(d["latencies"])
    return times[ceil(0.95 * len(times)) - 1]
```

The supplied longer list starts with 900 and has nineteen 10s. Sorting puts 900 last. Rank 19 is still 10 ms. A program that always returns the maximum would fail here.

From `API/labs/series-06-infrastructure` run the two lines for your system. The first checks the reference source. The second checks your own saved function.

**Windows PowerShell**

```powershell
py -3 lab.py 08 --solved
py -3 lab.py 08 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 08 --solved
python3 lab.py 08 --student
```

| Case | Return value from the reference function |
| --- | --- |
| Base | `680` |
| Changed input | `260` |
| Edge case | `10` |

## 3. Work the challenge

Use 20 durations where 18 equal 100 ms, one is 490 ms and one is 900 ms. Which value becomes p95? Explain why.

With eighteen 100s, one 490 and one 900, rank 19 selects 490 ms. The single 900 ms observation lies above that percentile. Small groups of five have very coarse ranks. Use a larger representative sample to describe long-term experience.

Save this example as `check_08.py` beside `lab.py`. It reads the supplied files without modifying them. To try your own code, change the filename `solved.py` to `starter.py` in this example after completing your function.

```python
import json
from pathlib import Path
from runpy import run_path

folder = Path("08-dashboard")
decide = run_path(str(folder / "solved.py"))["decide"]
base = json.loads((folder / "data.json").read_text(encoding="utf-8"))["base"]
samples = [900, 490] + [100] * 18
assert decide({"latencies": samples}) == 490
assert samples[:2] == [900, 490]
print("Challenge checks passed.")
```

**Windows PowerShell**

```powershell
py -3 check_08.py
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 check_08.py
```

Expect `Challenge checks passed.` If an assertion fails, start with that input and calculate the expected result by hand.

## 4. Interpret the live exercise

Ask Qwen4 to classify a synthetic p95 of 680 ms against a 500 ms target. Expect ALERT. Compare with local health separately.

Qwen4 should return ALERT for 680 ms against 500 ms. That is a judgment about the supplied sample. A real readiness probe can still pass because it checks whether an endpoint answers. The offline metrics function selects sample count, median, p95 and a status. It leaves raw request details out of the aggregate. Report only those safe fields, the readiness outcome and the policy label.

The expected chat label is `ALERT`. Record the actual result from your own run. A mismatch, connection error or unrun service belongs in your notes as observed. Use your own measurements when reporting on your host.

## 5. Check the scope of your conclusion

Five observations put p95 at the maximum. A larger sample can place p95 below the maximum. Would you publish a request body to help explain a spike? Identify a useful numerical measurement that would reveal less information.

Compare the [rubric](README.md) with your evidence. Rerun the supplied offline tests after any code change. Follow the walkthrough’s cleanup steps and remove the temporary `check_08.py` only if you created it for this exercise.

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Prometheus on interpreting distributions and quantiles](https://prometheus.io/docs/practices/histograms/) · [Rounding up in Python](https://docs.python.org/3/library/math.html#math.ceil)
