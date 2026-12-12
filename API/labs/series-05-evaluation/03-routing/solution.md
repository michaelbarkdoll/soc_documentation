# Lab 03 solution · Score structured replies and routing

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Series 5](../README.md)

**Fix Q4’s cited number without changing its route.** A correctly formatted reply can make a false claim. The status field concerns the answer to a question. A failure connecting to the model is a separate event.

## 1. Grade one row at a time

From the series directory in the activated environment, run these offline examples.

```text
python runner.py 03
python runner.py 03 --change
```

Open [cases.json](data/cases.json). The backslashes in the file escape quotation marks inside a stored string. The exercise passes the decoded reply text to the JSON reader.

| ID | Parses | Contract | Supported claim | Correct route | Reason |
| --- | --- | --- | --- | --- | --- |
| Q1 | Yes | Yes | Yes | Yes | E1 identifies 429. |
| Q2 | Yes | Yes | Yes | Yes | A1 supplies no error code, so null is appropriate. |
| Q3 | Yes | Yes | Yes | No | The fictional parking question belongs outside the gateway queues. |
| Q4 | Yes | Yes | No | Yes | C1 says 400 for medium effort. The reply gives 429. |
| Q5 | Yes | No | No | Yes | The quoted digits are a string. |
| Q6 | No | No | No | Yes | A trailing comma invalidates the reply. |
| Q7 | No reply | No reply | No reply | Yes | The simulated chat service returned HTTP 503. D3 supplied a decision. |

Six chat completions give **5/6** valid JSON and **4/6** objects with the required field and type. Three claims pass when null is allowed. For numeric accuracy, only Q1, Q4, Q5 and Q6 have a reference number and a completed reply. Only Q1 succeeds, so the result is **1/4**. Malformed outputs remain in this denominator. Silently dropping them would reward an unparseable response.

The router completed seven decisions. Q3 alone is misrouted, giving **6/7**. Counting only six completed chats for the router would discard useful evidence.

## 2. Check type and value

The parser in [solved.py](solved.py) checks the structure, rejects nonstandard constants and retains duplicate keys. In [starter.py](starter.py), replace `status_ok` so a number also has to agree with the reference.

```python
def status_ok(value, expected):
    if expected is None:
        return value is None
    return type(value) is int and value == expected
```

An integer 429, a string `"429"` and a floating value `429.0` are different for this contract. Converting everything with `int` would hide mistakes. The changed exercise repairs only Q4. Numeric accuracy becomes **2/4** and overall claims become **4/6**. Parse, contract and route scores stay fixed.

```text
python runner.py 03 --starter
python runner.py 03 --check
python -m pytest -q 03-routing
```

The initial starter incorrectly accepts Q4. It can match the repaired input by accident. Check both runs.

## 3. Try a duplicate field

For `{"status":429,"status":400}` the reader recognizes JSON syntax. A default dictionary reader might keep only 400. Our contract requires exactly one field. The [test](tests/test_03.py) expects `(True, False, False)` for syntax, contract and evidence. Replacing Q4 with that fixture would reduce contract compliance to 3/6.

## 4. Compare two live decisions

On campus or VPN, run `python runner.py 03 --live`. D3-Nano should route Q1 to `limits`. Qwen4 sees E1 and should supply the integer 429. These live checks each have one opportunity. If a request fails, record which route failed and leave the combined trial unscored. Never substitute an HTTP transport error for the status that the question asked about.
