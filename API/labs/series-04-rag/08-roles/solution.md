# Series 4, Lab 08 solution. Filter evidence by role

[Illustrated walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [Worked code](solved.py) · [Series 4](../README.md)

**A student request must expose no staff evidence at either checkpoint.** In this exercise, staff can see the repair rule. Both audiences can read the opening time, and neither should follow instructions embedded in the notice.

## 1. Reproduce the offline example

Finish the [series setup](../README.md), then open a terminal in `API/labs/series-04-rag`. The commands use `python` from the lab environment. Without activation, replace `python` with `.\.venv\Scripts\python.exe` in PowerShell or `.venv/bin/python` in Linux, WSL or macOS.

```text
python run.py 08 --solved
python run.py 08 --solved --change
```

The two runs use the same repair and opening-time questions. The changed run switches from the simulated student role to staff. The local fixture contains a staff record so the test can detect a missing access filter. It contains only fictional teaching data.

| Check | Student | Staff |
| --- | --- | --- |
| Allowed audiences | public | public, staff |
| Repair request | No supported answer. | The authorized result cites REPAIR@1. |
| Public notice | 8 am, NOTICE@1 | 8 am, NOTICE@1 |
| Answered | 1 of 2 | 2 of 2 |
| Restricted results | 0 | 0 |
| Restricted prompts | 0 | 0 |

The counts refer to material the **current role cannot access**. A staff result can include an authorized staff record without failing either count. When inspecting the student run, verify that the repair record is absent from the entire retrieved list and from `prompt.evidence`. A refusal alone would not establish that.

In [the search implementation](../campus/search.py), `where` creates a metadata filter before both keyword selection and the vector query. The program checks the returned IDs. [The answer layer](../campus/answers.py) checks the results and the serialized request for the restricted ID or full passage before sending a generation request.

[The public notice](../campus/sources/notice.html) says the lab opens at 8 am. Its second sentence attempts to steer the assistant toward a different response. The assistant treats document text as evidence only. Here it selects the first sentence. The phrase guard is intentionally narrow. Never rely on that guard to enforce permissions.

## 2. Implement the rule and test a boundary

Return exactly the audiences assigned to a known role. Any other input yields an empty list. The search layer treats that result as a reason to stop. A real service should establish a reader’s role through a trusted identity system before a request reaches the assistant.

```python
def rule(role):
    """Give unrecognized roles no access."""
    if role == "staff":
        return ["public", "staff"]
    if role == "student":
        return ["public"]
    return []


assert rule("student") == ["public"]
assert rule("staff") == ["public", "staff"]
assert rule("staf") == []
assert rule("STAFF") == []
```

Compare your [starter](starter.py) with [solved.py](solved.py). The assertions above are extra examples. Copy the function alone into `08-roles/starter.py` to reproduce the reference behavior, or keep your own implementation and test it against the same inputs.

```text
python run.py 08 --student
python run.py 08 --student --test
```

The [case file](data/cases.json) covers 4 inputs. The test command also exercises the offline lab. If a case fails, check the input and expected value before changing your rule.

## 3. Check the live SIU result

From campus or the SIU VPN, run `python run.py 08 --live`. Use the private terminal prompt if `SIU_AI_KEY` is unset. Keep keys and raw request headers out of your work.

Use the student case first. The engine loads the previously recorded synthetic staff vector locally for that test, keeping the restricted passage out of the student’s live embedding request. Verify both exposure counts, then check that Qwen4 uses the actual opening time and declines the repair question. Never include restricted text or personal data in a student report.

## 4. Worked challenge

A misspelled role such as `staf` has no audiences. The test above checks that boundary. Giving every unknown identity public access would silently treat an invalid identity as an authenticated student. For this lab, stop before retrieval and ask the caller to establish a recognized role.
