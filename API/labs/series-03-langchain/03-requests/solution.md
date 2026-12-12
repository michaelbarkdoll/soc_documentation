# Lab 03 solution. Validate a typed course request

[Walkthrough](walkthrough.md) · [Starter](starter.py) · [Solved source](solved.py) · [Tests](tests.py)

**The parser should reject a string containing digits when a number is required.** The starter silently converts the string `"12"` to an integer. That hides a formatting error in the model’s response.

## 1. Define the contract

Keep the imports in `starter.py`. Replace the class definition with this version.

```python
class CourseRequest(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    course: str = Field(pattern=r"^[A-Z]{2,5}[0-9]{3}$")
    term: Literal["fall", "spring"]
    max_credits: int = Field(ge=1, le=18)
```

`strict=True` blocks the quoted-number conversion. `extra="forbid"` rejects invented fields such as `enroll`. The expression inside `Field` checks the shape of the course code. The term must be one of two strings. The fictional exercise allows a maximum credit load from 1 through 18.

## 2. Try the boundaries

The chain asks for an object with three fields, then `CourseRequest.model_validate_json(raw)` checks the actual text it received. A well-written prompt helps the model but cannot replace validation.

| JSON value for max_credits | Outcome | Rule |
| --- | --- | --- |
| `0` | Rejected | Below the minimum |
| `1` | Accepted | Inclusive lower endpoint |
| `18` | Accepted | Inclusive upper endpoint |
| `19` | Rejected | Above the maximum |
| `"12"` | Rejected | String instead of integer |

Use [the fixtures](data/cases.json) to trace **Original** to CS301, fall and 12. **Change** should preserve CS301 and switch to spring and 9. In **Error**, the model reply contains a quoted number. The program displays the failing field and error type without printing the original message.

## 3. Find a case that the schema accepts incorrectly

```python
raw = '{"course":"CS301","term":"spring","max_credits":12}'
request = CourseRequest.model_validate_json(raw)
assert request.term == "spring"
```

That record is valid. If the learner asked for fall, the extracted term is wrong. The exercise compares `request.model_dump()` with a labeled expected record and reports the disagreement. In a new case without labels, show the interpreted values to the learner for confirmation.

CS999 also fits the code pattern. A separate catalog lookup must reject it. For background, see [Pydantic strict mode](https://docs.pydantic.dev/latest/concepts/strict_mode/).

## Check your own work

Use the activated environment in `API/labs/series-03-langchain`. Run these commands after saving `03-requests/starter.py`. The first three exercise your edits. The last command checks the supplied reference and its browser forms.

```text
python run.py 03 --starter
python run.py 03 --starter --case change
python run.py 03 --starter --case error
python verify.py --lab 03 --ui
```
