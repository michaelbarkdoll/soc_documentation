# Series 6 · Lab 06 solution. Recover a queue after a timeout or 429

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked source](solved.py)

**Does a third response help if the queue allows only two attempts?** Count each consumed event, including the first. Stop on 200 or exhaustion. The two-attempt worker stops before success even though 200 exists later in the fixture.

## 1. Reconstruct the offline evidence

Attempt one times out at virtual second 0. The worker schedules attempt two at second 1. It sees a 429 at second 1 and waits two more seconds. At second 3, attempt three reaches 200. With a limit of two, the worker instead stops at second 1. It never schedules the final two-second wait because it cannot make a third attempt. The timeouts and waits are data in a local simulation.

| Output field | Original | Changed |
| --- | --- | --- |
| Attempts | 3 | 2 |
| Virtual clock | 3 s | 1 s |
| Job | complete | parked |

**Fault case.** Two timeouts spent the limit. Park the job for review. The fault view reports **Stopped safely** with zero remote calls. This is local evidence, independent of any campus outcome.

### Compare the two virtual timelines

| Time | Event | Limit of three | Limit of two |
| --- | --- | --- | --- |
| 0 s | timeout | Schedule attempt 2 | Schedule attempt 2 |
| 1 s | 429 | Schedule attempt 3 for second 3 | Park the job |
| 3 s | 200 | Complete the job | No attempt |

A retry starts later only if another attempt is available. The terminal’s wall clock barely advances because the worker stores the next due time as a number. Do not sleep or contact a remote server to produce these times.

## 2. Implement the rule

Open [the starter](starter.py) and compare your function with [the reference implementation](solved.py). A call receives one input dictionary. Return the requested value without printing it from inside the function.

```python
def decide(d):
    """Count attempts through the first 200, the end of events or the attempt limit."""
    used = 0
    for event in d["events"][:d["max_attempts"]]:
        used += 1
        if event == "200":
            break
    return used
```

A 200 followed by 429 consumes just one event. Continuing to count after success would report a failure the worker should never see.

From `API/labs/series-06-infrastructure` run the two lines for your system. The first checks the reference source. The second checks your own saved function.

**Windows PowerShell**

```powershell
py -3 lab.py 06 --solved
py -3 lab.py 06 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 06 --solved
python3 lab.py 06 --student
```

| Case | Return value from the reference function |
| --- | --- |
| Base | `3` |
| Changed input | `2` |
| Edge case | `1` |

## 3. Work the challenge

Move 200 to the first position. Count how many later events the worker should consume and how long it should wait.

When the first event is 200, the virtual time is still zero and no retry is needed. In a separate example with a limit of four but only one timeout in the data, count one event. Do not invent responses after the list ends.

Save this example as `check_06.py` beside `lab.py`. It reads the supplied files without modifying them. To try your own code, change the filename `solved.py` to `starter.py` in this example after completing your function.

```python
import json
from pathlib import Path
from runpy import run_path

folder = Path("06-queue")
decide = run_path(str(folder / "solved.py"))["decide"]
base = json.loads((folder / "data.json").read_text(encoding="utf-8"))["base"]
assert decide({**base, "events": ["200", "timeout", "429"]}) == 1
assert decide({"events": ["timeout"], "max_attempts": 4}) == 1
print("Challenge checks passed.")
```

**Windows PowerShell**

```powershell
py -3 check_06.py
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 check_06.py
```

Expect `Challenge checks passed.` If an assertion fails, start with that input and calculate the expected result by hand.

## 4. Interpret the live exercise

Ask Qwen4 what to do after a fictional 429 with Retry-After of two seconds and an attempt remaining. Expect WAIT. Send no retry traffic.

The supplied problem says another attempt is available and asks about a two-second Retry-After value. WAIT respects that delay. In the changed local case no attempt remains, so the worker parks the job. A real 429 on your single campus request is a separate condition. Stop the exercise and follow SIU guidance. Never generate traffic to reproduce a rate limit.

The expected chat label is `WAIT`. Record the actual result from your own run. A mismatch, connection error or unrun service belongs in your notes as observed. Use your own measurements when reporting on your host.

## 5. Check the scope of your conclusion

A timeout leaves the outcome unknown. Repeating an operation that writes data could apply it twice. A server might receive and complete work even if the answer never reaches you. How would you check the status of a payment or a file creation before attempting the operation again?

Compare the [rubric](README.md) with your evidence. Rerun the supplied offline tests after any code change. Follow the walkthrough’s cleanup steps and remove the temporary `check_06.py` only if you created it for this exercise.

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [HTTP 429 in RFC 6585 section 4](https://www.rfc-editor.org/rfc/rfc6585#section-4) · [Retry-After in RFC 9110 section 10.2.3](https://www.rfc-editor.org/rfc/rfc9110#section-10.2.3) · [Python queues with deque](https://docs.python.org/3/library/collections.html#collections.deque)
