# Series 6 · Lab 10 solution. Roll back and verify recovery

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked source](solved.py)

**When a new release fails, which version should serve requests and how will you verify it?** Read from the newest release backward. The first healthy pair wins. Stop if no pair qualifies. Verify the restored client and proxy before comparing one request on each path.

## 1. Reconstruct the offline evidence

Blue is older and healthy. Green is newer and failed. Starting at green and checking backward selects blue and calls for a rollback. If both flags are true, the first pair encountered is green, so keep the new release. If neither is healthy, stop. The names describe the fixture’s release choices. The Linux deployment exercise restores settings in a disposable project.

| Output field | Original | Changed |
| --- | --- | --- |
| Latest | green | green |
| Selected | blue | green |
| Action | roll back | keep |

**Fault case.** Both releases failed. Stop sending and investigate. The fault view reports **Stopped safely** with zero remote calls. This is local evidence, independent of any campus outcome.

### Decide when to resume work

| Evidence | Decision |
| --- | --- |
| No healthy release | Stop and investigate |
| Old release healthy, new release failing | Roll back locally |
| Health restored, model answers disagree | Keep the incident open |
| Both checks pass and the paired probe agrees | Record recovery and close the sandbox |

Record the expected project name `siu-s06` before starting. Keep the controller’s final message confirming there are no remaining project containers. That observation checks cleanup. It says nothing about other Docker projects, which should remain untouched.

## 2. Implement the rule

Open [the starter](starter.py) and compare your function with [the reference implementation](solved.py). A call receives one input dictionary. Return the requested value without printing it from inside the function.

```python
def decide(d):
    """Choose the newest healthy release from oldest to newest. Otherwise return "stop"."""
    for name, ok in reversed(list(zip(d["releases"], d["healthy"]))):
        if ok:
            return name
    return "stop"
```

With two failed flags the correct decision is `stop`. Always falling back to blue would route work to a failed release.

From `API/labs/series-06-infrastructure` run the two lines for your system. The first checks the reference source. The second checks your own saved function.

**Windows PowerShell**

```powershell
py -3 lab.py 10 --solved
py -3 lab.py 10 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 10 --solved
python3 lab.py 10 --student
```

| Case | Return value from the reference function |
| --- | --- |
| Base | `blue` |
| Changed input | `green` |
| Edge case | `stop` |

## 3. Work the challenge

Set both health flags to false. Verify that your rule returns stop and explain why a blind rollback could fail.

A third candidate exposes assumptions about fixed names. If blue and green are healthy but amber fails, select green. If every candidate fails, stop. Keeping the flags paired with names avoids assigning green’s health to amber.

Save this example as `check_10.py` beside `lab.py`. It reads the supplied files without modifying them. To try your own code, change the filename `solved.py` to `starter.py` in this example after completing your function.

```python
import json
from pathlib import Path
from runpy import run_path

folder = Path("10-rollback")
decide = run_path(str(folder / "solved.py"))["decide"]
base = json.loads((folder / "data.json").read_text(encoding="utf-8"))["base"]
assert decide({"releases": ["blue", "green"], "healthy": [False, False]}) == "stop"
assert decide({"releases": ["blue", "green", "amber"],
               "healthy": [True, True, False]}) == "green"
print("Challenge checks passed.")
```

**Windows PowerShell**

```powershell
py -3 check_10.py
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 check_10.py
```

Expect `Challenge checks passed.` If an assertion fails, start with that input and calculate the expected result by hand.

## 4. Interpret the live exercise

Ask Qwen4 to choose between healthy blue and failed green. Expect BLUE. After local recovery compare the direct and proxy paths.

The policy check should select BLUE. Confirm readiness and compare results through the direct and restored alias paths before resuming work. A successful response with a wrong label is still a reason to pause. Record the failing step and report what was actually observed. At the end, verify the dedicated project is down. Keep unrelated projects, model caches and earlier lab files untouched.

The expected chat label is `BLUE`. Record the actual result from your own run. A mismatch, connection error or unrun service belongs in your notes as observed. Use your own measurements when reporting on your host.

## 5. Check the scope of your conclusion

An older release can also be unhealthy. Require evidence before sending traffic to it. What can you conclude if client readiness returns 200 after rollback but the restored alias still gives the wrong answer?

Compare the [rubric](README.md) with your evidence. Rerun the supplied offline tests after any code change. Follow the walkthrough’s cleanup steps and remove the temporary `check_10.py` only if you created it for this exercise.

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Compose project isolation](https://docs.docker.com/compose/how-tos/project-name/) · [What docker compose down removes](https://docs.docker.com/reference/cli/docker/compose/down/)
