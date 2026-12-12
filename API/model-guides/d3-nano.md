# Classify short requests with D3-Nano

[All models](README.md) | [Python](#python) | [PowerShell](#windows-powershell) | [Expected result](#check-your-result) | [Troubleshooting](#troubleshooting)

Use D3-Nano to answer a defined question about a piece of text. A help desk, for example, could suggest a topic for each incoming request. The result contains named answers and scores that a program can read directly.

| SIU gateway setting | Value |
| --- | --- |
| Model ID | `D3-Nano` |
| Request | `POST https://api.cs.siu.edu/v1/decisions` |
| Gateway-reported input limit | 4,096 tokens |
| Read the result from | `answers[]`, using each answer’s `name` and `type` |

## Before you start

Connect to the SIU campus network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php#get-ready-and-discover-the-model) to check that `GET /v1/models` lists `D3-Nano` for your key.

Choose either example below. Both read `SIU_AI_KEY` if set or prompt for your assigned key in the terminal. Keep the key out of source files, browser code and messages. Use public or synthetic data for practice.

## Identify a topic and check for a VPN question

Send one fictional request with two questions. Give each question a unique name so your code can find its answer.

| Question type | What you supply | What you read |
| --- | --- | --- |
| `predicate` | A yes or no question | `probability` estimates how likely the answer is yes. |
| `choice` | A question and an array of allowed values | `choice` holds the selected value. `probabilities` lists the values and their scores. |

### Python

Save the code as `d3-nano.py` or use the [example file](examples/d3-nano.py). Run `py d3-nano.py` on Windows or `python3 d3-nano.py` on macOS or Linux. It uses only the Python 3 standard library.

```python
import getpass
import json
import os
from http.client import HTTPSConnection

payload = {
    "model": "D3-Nano",
    "input": "I am off campus. How do I connect to the SIU VPN?",
    "questions": [
        {
            "name": "vpn_help",
            "type": "predicate",
            "instructions": "Is the sender asking for help connecting to a VPN?"
        },
        {
            "name": "topic",
            "type": "choice",
            "instructions": "Which topic best matches this request?",
            "choices": [
                {"value": "printing"},
                {"value": "network"},
                {"value": "library"}
            ]
        }
    ]
}

key = (os.getenv("SIU_AI_KEY") or getpass.getpass("SIU AI key: ")).strip()
if not key:
    raise SystemExit("An SIU AI key is required.")

conn = HTTPSConnection("api.cs.siu.edu", timeout=120)
try:
    conn.request("POST", "/v1/decisions", json.dumps(payload), {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {key}",
    })
    response = conn.getresponse()
    if response.status != 200:
        raise SystemExit(f"HTTP {response.status} for {payload['model']}")
    result = json.load(response)
finally:
    conn.close()

answers = {item["name"]: item for item in result["answers"]}
print("Topic:", answers["topic"]["choice"])
print("VPN question:", round(answers["vpn_help"]["probability"], 3))
```

### Windows PowerShell

Paste this block into a PowerShell terminal or, if permitted on your computer, run the [PowerShell example](examples/d3-nano.ps1) from its folder.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $body = @{
        model = 'D3-Nano'
        input = 'I am off campus. How do I connect to the SIU VPN?'
        questions = @(
            @{
                name = 'vpn_help'
                type = 'predicate'
                instructions = 'Is the sender asking for help connecting to a VPN?'
            }
            @{
                name = 'topic'
                type = 'choice'
                instructions = 'Which topic best matches this request?'
                choices = @(
                    @{ value = 'printing' }
                    @{ value = 'network' }
                    @{ value = 'library' }
                )
            }
        )
    } | ConvertTo-Json -Depth 6
    $token = $env:SIU_AI_KEY
    if (-not $token) {
        $secret = Read-Host 'SIU AI key' -AsSecureString
        $token = [Net.NetworkCredential]::new('', $secret).Password
    }
    try {
        $reply = Invoke-RestMethod -Method Post `
            -Uri 'https://api.cs.siu.edu/v1/decisions' `
            -Headers @{ Authorization = "Bearer $($token.Trim())" } `
            -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) `
            -TimeoutSec 120 -MaximumRedirection 0 -ErrorAction Stop
        $topic = $reply.answers | Where-Object { $_.name -eq 'topic' }
        $vpn = $reply.answers | Where-Object { $_.name -eq 'vpn_help' }
        "Topic: $($topic.choice)"
        "VPN question: {0:F3}" -f $vpn.probability
    } finally {
        $token = $null
        $secret = $null
    }
}
```

## Check your result

On the SIU gateway the sample returned the following result.

```text
Topic: network
VPN question: 0.997
```

The number is the model’s estimate for this specific question. It does not measure the accuracy of a help desk workflow. Try “Where can I print a poster?” with the same two questions. In the SIU test, the topic changed to `printing` and the VPN score dropped to `0.001`. Your scores may vary.

## Choose useful categories

Write labels that cover the examples you expect. For a real queue, include an `other` option and review uncertain items. Test several known examples before using a cutoff. Avoid sending identifiable support tickets, account details or credentials.

This example sends a single non-streaming request. A chat client that sends only `messages` cannot submit a Decisions request.

## Troubleshooting

- **HTTP 400** — Verify the route is `/v1/decisions`. Use `input` and `questions`. Each choice must be an object with a `value` field, such as `{"value": "network"}`.
- **Unexpected topic** — Check that your choices describe distinct categories and that the instructions match the question.
- **HTTP 401 or 403** — Check your assigned key and model access. Never send the key in a support request.
- **HTTP 429** — Let the active request finish before retrying. If the error persists, check your quota with the gateway administrator.

## Further reading

- [LiteLLM Decisions question types and response fields](https://docs.litellm.ai/docs/decisions)
- [D3-Nano model card](https://huggingface.co/vllm-sr/d3-nano)
