# Series 6 · Lab 02 solution. Package a non-root client

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Illustrated walkthrough](walkthrough.md) · [Worked source](solved.py)

**Should a process that is running but missing its secret accept a request?** Use logical AND. Each condition can fail independently. The UID 0 case rules out a policy that checks only for a mounted secret.

## 1. Reconstruct the offline evidence

For the first input, 10001 > 0 and the availability flag is true. That row is ready and returns 200. The second input changes only the flag. A positive ID cannot compensate for the missing token, so the simulated check reports 503. The fault changes the account to UID 0. The presence of a secret cannot compensate for the wrong account either.

| Output field | Original | Changed |
| --- | --- | --- |
| User ID | 10001 | 10001 |
| Secret present | True | False |
| Ready | True | False |
| HTTP status | 200 | 503 |

**Fault case.** User 0 is root. Set a positive USER in the client image. The fault view reports **Stopped safely** with zero remote calls. This is local evidence, independent of any campus outcome.

### Check the container recipe

The client stage inherits the Python runtime and the bootstrap entry point from `base`. It copies the student client and its fixture, then selects the non-root user. The line `USER 10001:10001` sets the default identity for the process. The Compose file specifies the same user and schedules an HTTP check for `/health` on port 18632.

The offline truth table has four rows.

| Positive UID | Required secret present | Decision |
| --- | --- | --- |
| No | No | Block |
| No | Yes | Block |
| Yes | No | Block |
| Yes | Yes | Ready |

The real deployment also depends on the configured proxy. If both flags look right but the client still fails, compare its configured port with the running proxy. Check the reported UID at runtime because a launcher can override a setting in the image.

## 2. Implement the rule

Open [the starter](starter.py) and compare your function with [the reference implementation](solved.py). A call receives one input dictionary. Return the requested value without printing it from inside the function.

```python
def decide(d):
    """Return a Boolean. Require a positive user ID and a runtime secret."""
    return d["uid"] > 0 and d["mounted"]
```

The supplied root case catches an implementation that simply echoes `mounted`. An implementation that only checks the UID fails the missing-secret case. A conjunction handles both.

From `API/labs/series-06-infrastructure` run the two lines for your system. The first checks the reference source. The second checks your own saved function.

**Windows PowerShell**

```powershell
py -3 lab.py 02 --solved
py -3 lab.py 02 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 02 --solved
python3 lab.py 02 --student
```

| Case | Return value from the reference function |
| --- | --- |
| Base | `True` |
| Changed input | `False` |
| Edge case | `False` |

## 3. Work the challenge

Test UID 0 with a mounted secret. Explain why a credential by itself cannot make this client ready.

With UID 0, both possible values of the second flag must lead to False. With a positive UID, the decision tracks the flag. Four small tests cover all combinations of the two conditions.

Save this example as `check_02.py` beside `lab.py`. It reads the supplied files without modifying them. To try your own code, change the filename `solved.py` to `starter.py` in this example after completing your function.

```python
import json
from pathlib import Path
from runpy import run_path

folder = Path("02-client")
decide = run_path(str(folder / "solved.py"))["decide"]
base = json.loads((folder / "data.json").read_text(encoding="utf-8"))["base"]
for uid, present, expected in (
    (0, True, False), (0, False, False),
    (10001, False, False), (10001, True, True),
):
    assert decide({"uid": uid, "mounted": present}) is expected
print("Challenge checks passed.")
```

**Windows PowerShell**

```powershell
py -3 check_02.py
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 check_02.py
```

Expect `Challenge checks passed.` If an assertion fails, start with that input and calculate the expected result by hand.

## 4. Interpret the live exercise

Ask Qwen4 whether a client with UID 10001 and a missing secret may take work. Expect BLOCK. Compare that decision with your local rule.

The SIU task contains a hypothetical UID and flag only. BLOCK is correct because one required condition fails. Your running container should instead meet the checks with its own local token. Cite the numeric UID, the readiness result and the model label separately. A positive UID reduces the privileges of the process. It does not prove the image or the network is secure.

The expected chat label is `BLOCK`. Record the actual result from your own run. A mismatch, connection error or unrun service belongs in your notes as observed. Use your own measurements when reporting on your host.

## 5. Check the scope of your conclusion

A process can keep running even if a required credential is unavailable. How would you demonstrate that a secret was available without including the secret itself, an environment dump or the contents of a mounted file in your report?

Compare the [rubric](README.md) with your evidence. Rerun the supplied offline tests after any code change. Follow the walkthrough’s cleanup steps and remove the temporary `check_02.py` only if you created it for this exercise.

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [Dockerfile USER and HEALTHCHECK instructions](https://docs.docker.com/reference/dockerfile/#user) · [Runtime secrets in Compose](https://docs.docker.com/compose/how-tos/use-secrets/)
