# Explain a short program with Qwen 3.8 27B

[All models](README.md) | [Python](#python) | [PowerShell](#windows-powershell) | [Expected result](#check-your-result) | [Troubleshooting](#troubleshooting)

Use this model for a programming question, a short explanation or a first chat request. In this exercise, you predict the output of a Python expression and check the model’s explanation against the interpreter.

| SIU gateway setting | Value |
| --- | --- |
| Model ID | `Qwen3.8-27B` |
| Request | `POST https://api.cs.siu.edu/v1/chat/completions` |
| Gateway-reported input limit | 32,768 tokens |
| Read the result from | `choices[0].message.content` |

## Before you start

Connect to the SIU campus network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php#get-ready-and-discover-the-model) to check that `GET /v1/models` lists `Qwen3.8-27B` for your key.

Choose either example below. Both read `SIU_AI_KEY` if set or prompt for your assigned key in the terminal. Keep the key out of source files, browser code and messages. Use public or synthetic data for practice.

## Ask about a Python range

The `messages` array contains one question. The model sees the expression as text. It has no access to your files or Python interpreter in this example. `max_tokens` sets a budget for the answer, including any reasoning the model generates.

### Python

Save the code as `qwen38-27b.py` or use the [example file](examples/qwen38-27b.py). Run `py qwen38-27b.py` on Windows or `python3 qwen38-27b.py` on macOS or Linux. It uses only the Python 3 standard library.

```python
import getpass
import json
import os
from http.client import HTTPSConnection

payload = {
    "model": "Qwen3.8-27B",
    "messages": [{
        "role": "user",
        "content": (
            "What does list(range(2, 9, 3)) return in Python? Give the "
            "list first, then explain the stopping rule in one "
            "sentence."
        ),
    }],
    "max_tokens": 1024,
}

key = (os.getenv("SIU_AI_KEY") or getpass.getpass("SIU AI key: ")).strip()
if not key:
    raise SystemExit("An SIU AI key is required.")

conn = HTTPSConnection("api.cs.siu.edu", timeout=120)
try:
    conn.request("POST", "/v1/chat/completions", json.dumps(payload), {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {key}",
    })
    response = conn.getresponse()
    if response.status != 200:
        raise SystemExit(f"HTTP {response.status} for {payload['model']}")
    result = json.load(response)
finally:
    conn.close()

answer = result["choices"][0]
print((answer["message"]["content"] or "").strip())
if answer["finish_reason"] == "length":
    print("The reply hit the token limit.")
```

### Windows PowerShell

Paste this block into a PowerShell terminal or, if permitted on your computer, run the [PowerShell example](examples/qwen38-27b.ps1) from its folder.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $prompt = (
        "What does list(range(2, 9, 3)) return in Python? Give the " +
        "list first, then explain the stopping rule in one " +
        "sentence."
    )
    $body = @{
        model = 'Qwen3.8-27B'
        messages = @(@{ role = 'user'; content = $prompt })
        max_tokens = 1024
    } | ConvertTo-Json -Depth 6
    $token = $env:SIU_AI_KEY
    if (-not $token) {
        $secret = Read-Host 'SIU AI key' -AsSecureString
        $token = [Net.NetworkCredential]::new('', $secret).Password
    }
    try {
        $response = Invoke-WebRequest -UseBasicParsing -Method Post `
            -Uri 'https://api.cs.siu.edu/v1/chat/completions' `
            -Headers @{ Authorization = "Bearer $($token.Trim())" } `
            -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) `
            -TimeoutSec 120 -MaximumRedirection 0 -ErrorAction Stop
        $stream = $response.RawContentStream
        $stream.Position = 0
        $reader = [IO.StreamReader]::new($stream, [Text.Encoding]::UTF8)
        try {
            $reply = $reader.ReadToEnd() | ConvertFrom-Json
        } finally {
            $reader.Dispose()
        }
        ([string]$reply.choices[0].message.content).Trim()
        if ($reply.choices[0].finish_reason -eq "length") {
            Write-Warning "The reply hit the token limit."
        }
    } finally {
        $token = $null
        $secret = $null
    }
}
```

## Check your result

Look for `[2, 5, 8]`. Python starts at 2, adds 3 each time and excludes the stop value 9. Verify the result locally by running `print(list(range(2, 9, 3)))` in Python.

## Ask a follow-up

To continue the conversation, send the original user message, the previous answer as a message with `role` set to `assistant`, then a new `user` message such as “What changes if the stop value is 8?” Include only the turns the model needs. The expected list is now `[2, 5]`.

## Troubleshooting

- **Empty or incomplete answer** — Check `choices[0].finish_reason`. If it is `length`, increase `max_tokens` or ask a shorter question.
- **Input too long** — Trim prior messages or choose `Qwen3.8-27B-64K` if your key lists it.
- **HTTP 401 or 403** — Check your assigned key and model access. Never send the key in a support request.
- **HTTP 429** — Let the active request finish before retrying. If the error persists, check your quota with the gateway administrator.

## Further reading

- [Qwen3.8-27B model card](https://huggingface.co/Qwen/Qwen3.8-27B)
- [LiteLLM Chat Completions](https://docs.litellm.ai/docs/completion)
