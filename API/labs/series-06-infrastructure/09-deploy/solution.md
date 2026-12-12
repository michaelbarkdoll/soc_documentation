# Series 6 · Lab 09 solution. Diagnose a broken Compose deployment

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked source](solved.py)

**How can a valid Compose deployment send its client to the wrong port?** Compare the two numbers, then verify reachability. Correcting 18639 to 18633 removes the simulated mismatch. A separate probe establishes whether the service actually responds.

## 1. Reconstruct the offline evidence

The client tries to reach 18639 while the intended proxy listens at 18633. The equality check fails and the simulated readiness result is 503. Changing the client target to 18633 makes both numbers agree and the simulation returns 200. This isolates the effect of one setting. The real deployment still needs a probe after the correction.

| Output field | Original | Changed |
| --- | --- | --- |
| Client target | 18639 | 18633 |
| Proxy port | 18633 | 18633 |
| Ready | False | True |
| HTTP status | 503 | 200 |

**Fault case.** The probe failed. Inspect the client port before restarting. The fault view reports **Stopped safely** with zero remote calls. This is local evidence, independent of any campus outcome.

### Check the predicted deployment sequence

| Checkpoint | Client target | Client readiness | Proxy liveness |
| --- | --- | --- | --- |
| After up | 18633 | 200 | 200 |
| After break | 18639 | 503 | 200 |
| After rollback | 18633 | 200 | 200 |

These are the acceptance criteria for the isolated deployment. Record your own status values alongside them. The useful clue is a client failure while the proxy continues responding. If both probes fail, this table does not establish a single port mismatch. Start with the failed baseline.

## 2. Implement the rule

Open [the starter](starter.py) and compare your function with [the reference implementation](solved.py). A call receives one input dictionary. Return the requested value without printing it from inside the function.

```python
def decide(d):
    """Return whether the configured and expected port numbers match."""
    return d["configured_port"] == d["expected_port"]
```

A client target of 18634 fails even though the number differs by just one. A small numerical difference still identifies a different endpoint.

From `API/labs/series-06-infrastructure` run the two lines for your system. The first checks the reference source. The second checks your own saved function.

**Windows PowerShell**

```powershell
py -3 lab.py 09 --solved
py -3 lab.py 09 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 09 --solved
python3 lab.py 09 --student
```

| Case | Return value from the reference function |
| --- | --- |
| Base | `False` |
| Changed input | `True` |
| Edge case | `False` |

## 3. Work the challenge

Set both fixture ports to the same unused number. Explain why equality can pass even when no service listens there.

Set both numbers to the same hypothetical unused port. The local comparison returns True, but no connection was attempted. This shows why a configuration check and a readiness probe answer different questions. Keep this exercise in memory. Do not open or contact an arbitrary port.

Save this example as `check_09.py` beside `lab.py`. It reads the supplied files without modifying them. To try your own code, change the filename `solved.py` to `starter.py` in this example after completing your function.

```python
import json
from pathlib import Path
from runpy import run_path

folder = Path("09-deploy")
decide = run_path(str(folder / "solved.py"))["decide"]
base = json.loads((folder / "data.json").read_text(encoding="utf-8"))["base"]
assert decide({"configured_port": 19990, "expected_port": 19990}) is True
assert decide({"configured_port": 19990, "expected_port": 18633}) is False
print("Challenge checks passed.")
```

**Windows PowerShell**

```powershell
py -3 check_09.py
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 check_09.py
```

Expect `Challenge checks passed.` If an assertion fails, start with that input and calculate the expected result by hand.

## 4. Interpret the live exercise

Ask Qwen4 to compare the two fictional port numbers. Expect MISMATCH. Verify recovery on your own local stack.

The model sees two public teaching numbers and should return MISMATCH. In the real sandbox record a successful baseline, the controlled fault and a healthy response after rollback. If the proxy stays reachable while client readiness fails, investigate the client’s destination first. The restored health check is the recovery evidence. A diagnosis from a model alone cannot prove repair.

The expected chat label is `MISMATCH`. Record the actual result from your own run. A mismatch, connection error or unrun service belongs in your notes as observed. Use your own measurements when reporting on your host.

## 5. Check the scope of your conclusion

An integer can be a valid port number while still pointing to the wrong service. A valid Compose file can contain a wrong port. What additional test would prove that the client found its intended destination after startup?

Compare the [rubric](README.md) with your evidence. Rerun the supplied offline tests after any code change. Follow the walkthrough’s cleanup steps and remove the temporary `check_09.py` only if you created it for this exercise.

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Compose startup order and health checks](https://docs.docker.com/compose/how-tos/startup-order/) · [Docker Compose service networking](https://docs.docker.com/compose/how-tos/networking/)
