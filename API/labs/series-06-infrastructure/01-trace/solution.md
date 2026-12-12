# Series 6 · Lab 01 solution. Trace a Qwen4 request

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked source](solved.py)

**Can a correct answer still miss a 500 ms target?** Subtract the two readings from the same clock. Equal token counts with different durations show why token totals alone cannot explain latency.

## 1. Reconstruct the offline evidence

The first event starts 100 ms after the clock’s reference point. The second occurs at 460 ms. Only the gap belongs to this request. Subtracting gives 360 ms. The remaining time is 500 − 360 = 140 ms. The changed finish gives 820 − 100 = 720 ms, which crosses the target by 220 ms. Both examples use 30 + 12 = 42 tokens. An unchanged token count rules out a difference in token count as an explanation for this pair. It does not identify the source of the delay.

| Output field | Original | Changed |
| --- | --- | --- |
| Elapsed | 360 ms | 720 ms |
| Total tokens | 42 | 42 |
| 500 ms target | OK | SLOW |

**Fault case.** The end precedes the start. Measure both on the same monotonic clock. The fault view reports **Stopped safely** with zero remote calls. This is local evidence, independent of any campus outcome.

### Separate the stopwatch from the question

| Run | Interval | Total usage | Verdict for this interval |
| --- | --- | --- | --- |
| Original fixture | 100 to 460 ms | 42 tokens | OK |
| Changed fixture | 100 to 820 ms | 42 tokens | SLOW |
| Real campus call | Use your measured elapsed time | Use the returned usage | Compare your own time with 500 ms |

A useful report reads “Qwen4 classified the supplied delay as SLOW. My call took ___ ms and used ___ tokens. That observation covers one round trip.” Fill the blanks from your own client. The model label cannot fill either blank.

## 2. Implement the rule

Open [the starter](starter.py) and compare your function with [the reference implementation](solved.py). A call receives one input dictionary. Return the requested value without printing it from inside the function.

```python
def decide(d):
    """Return the elapsed milliseconds. The two timestamps share one clock."""
    return d["end_ms"] - d["start_ms"]
```

Keep the finish at 460. With a start of 290, elapsed time falls to 170 ms. This catches code that assumes every call began at 100.

From `API/labs/series-06-infrastructure` run the two lines for your system. The first checks the reference source. The second checks your own saved function.

**Windows PowerShell**

```powershell
py -3 lab.py 01 --solved
py -3 lab.py 01 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 01 --solved
python3 lab.py 01 --student
```

| Case | Return value from the reference function |
| --- | --- |
| Base | `360` |
| Changed input | `720` |
| Edge case | `170` |

## 3. Work the challenge

Keep the 100 ms start. Find the last finish that meets the target and the first whole millisecond that misses it.

The inclusive limit is 500 ms. With a start of 100 ms, a finish of 600 meets it exactly. A finish of 601 takes 501 ms and misses by one. Compare durations with `> 500` when assigning SLOW.

Save this example as `check_01.py` beside `lab.py`. It reads the supplied files without modifying them. To try your own code, change the filename `solved.py` to `starter.py` in this example after completing your function.

```python
import json
from pathlib import Path
from runpy import run_path

folder = Path("01-trace")
decide = run_path(str(folder / "solved.py"))["decide"]
base = json.loads((folder / "data.json").read_text(encoding="utf-8"))["base"]
assert decide({**base, "end_ms": 600}) == 500
assert decide({**base, "end_ms": 601}) == 501
print("Challenge checks passed.")
```

**Windows PowerShell**

```powershell
py -3 check_01.py
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 check_01.py
```

Expect `Challenge checks passed.` If an assertion fails, start with that input and calculate the expected result by hand.

## 4. Interpret the live exercise

Ask Qwen4 to classify a synthetic duration of 720 ms against a 500 ms limit. Expect SLOW. Separately record the time and usage of this real call.

The model classifies the supplied 720 ms example. Independently compare your actual elapsed time with 500 ms. A fast real call that says SLOW is consistent. The timer covers a client round trip. Network transit, waiting and generation can each contribute. A single call cannot establish average speed or isolate any one component. Keep prompt and completion usage as the service reports them, even if a short visible answer consumes more tokens than you expect.

The expected chat label is `SLOW`. Record the actual result from your own run. A mismatch, connection error or unrun service belongs in your notes as observed. Use your own measurements when reporting on your host.

## 5. Check the scope of your conclusion

The 720 ms in the question describes a fictional request. Your own call has a separate duration. Suppose a classmate calls the 42 tokens “42 words” and divides them by the trace duration to estimate model generation speed. Which numbers include the input, and which parts of the duration happen outside the model?

Compare the [rubric](README.md) with your evidence. Rerun the supplied offline tests after any code change. Follow the walkthrough’s cleanup steps and remove the temporary `check_01.py` only if you created it for this exercise.

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Timing intervals in Python](https://docs.python.org/3/library/time.html#time.perf_counter)
