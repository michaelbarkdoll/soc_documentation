# Use Qwen4-35B-A3B for reasoning and code questions

[All models](README.md) | [Python](#python) | [PowerShell](#windows-powershell) | [Expected result](#check-your-result) | [Troubleshooting](#troubleshooting)

Use Qwen4 for chat, programming help and questions that require several steps. This example checks a small algorithm with a known result. The [SIU client guide](https://soc.siu.edu/resources/ai-api-gateway.php) covers the broader application setup.

| SIU gateway setting | Value |
| --- | --- |
| Model ID | `Qwen4-35B-A3B-128K` |
| Request | `POST https://api.cs.siu.edu/v1/chat/completions` |
| Reasoning effort | `low`, `high` or `xhigh` |
| Gateway-reported context | 131,072 tokens shared by the prompt, history and response |
| Read the result from | `choices[0].message.content` |

## Before you start

Connect to the SIU campus network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php#get-ready-and-discover-the-model) to check that `GET /v1/models` lists `Qwen4-35B-A3B-128K` for your key.

Choose either example below. Both read `SIU_AI_KEY` if set or prompt for your assigned key in the terminal. Keep the key out of source files, browser code and messages. Use public or synthetic data for practice.

## Choose a reasoning effort

Set `reasoning_effort` at the top level of the Chat Completions request, alongside `model` and `messages`. Use the lowercase spelling in the first column.

| API value | When to try it |
| --- | --- |
| `low` | Quick questions, short code traces or an initial connection check |
| `high` | Problems with several steps, such as comparing two algorithms |
| `xhigh` | A difficult problem where you can allow more time for the model to reason |

To test `high` in Postman or another REST client, use the endpoint above with bearer authentication and this JSON body.

```json
{
  "model": "Qwen4-35B-A3B-128K",
  "messages": [{"role": "user", "content": "Reply with only READY."}],
  "reasoning_effort": "high"
}
```

In SIU tests on December 12, 2026, all three levels returned HTTP 200 and `READY`. The gateway rejected **`medium`** with HTTP 400. A client can send this value automatically, so check its saved settings if a request fails.

## Trace a binary search

The examples use `low` for a short trace. To compare the settings, keep the prompt fixed and replace `"low"` with `"high"` or `"xhigh"` in either example. Higher effort can use more time and tokens. The examples allow 1,024 output tokens. If the reply is cut short, try raising `max_tokens` to 4,096.

### Python

Save the code as `qwen4-35b-a3b-128k.py` or use the [example file](examples/qwen4-35b-a3b-128k.py). Run `py qwen4-35b-a3b-128k.py` on Windows or `python3 qwen4-35b-a3b-128k.py` on macOS or Linux. It uses only the Python 3 standard library.

```python
import getpass
import json
import os
from http.client import HTTPSConnection

payload = {
    "model": "Qwen4-35B-A3B-128K",
    "messages": [{
        "role": "user",
        "content": (
            "Using zero-based indexing, binary search [3, 7, 11, 15, "
            "19, 23, 27] for 23. Give the midpoint indices visited in "
            "order and the final index. Use at most two sentences."
        ),
    }],
    "max_tokens": 1024,
    "reasoning_effort": "low",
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

Paste this block into a PowerShell terminal or, if permitted on your computer, run the [PowerShell example](examples/qwen4-35b-a3b-128k.ps1) from its folder.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $prompt = (
        "Using zero-based indexing, binary search [3, 7, 11, 15, " +
        "19, 23, 27] for 23. Give the midpoint indices visited in " +
        "order and the final index. Use at most two sentences."
    )
    $body = @{
        model = 'Qwen4-35B-A3B-128K'
        messages = @(@{ role = 'user'; content = $prompt })
        max_tokens = 1024
        reasoning_effort = "low"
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

The first midpoint is index `3`, which holds 15. The search continues in the right half and finds 23 at index `5`. The visited indices are `3, 5` and the answer is `5`.

## Choose the right client settings

| Client | Setting to check |
| --- | --- |
| OpenAI-compatible chat clients | Use `https://api.cs.siu.edu/v1` as the base URL. Choose `low`, `high` or `xhigh` if the client exposes `reasoning_effort`. |
| LibreChat | Select **SIU LibreChat** and the exact Qwen4 ID. Open **Thinking** and choose **Low** or **Extra High**. The menu checked at SIU did not offer **High**. Use the API examples above to request `high`. |
| Claude Code | Set `ANTHROPIC_BASE_URL` to `https://api.cs.siu.edu`. The tested launcher used `CLAUDE_CODE_EFFORT_LEVEL=low`. The client appends `/v1/messages`. |
| Codex CLI | Set the custom provider base URL to `https://api.cs.siu.edu/v1` and `wire_api` to `responses`. |

The SIU tests returned text and structured tool calls from Chat Completions, Messages and Responses with streaming on and off. Keep command approvals enabled and review any proposed changes.

## Troubleshooting

- **HTTP 400 mentioning reasoning effort** — Change any saved `medium` setting to a supported value. Check the launcher too, since it may restore `medium` on startup.
- **Truncated output** — Inspect `finish_reason` and shorten the request or increase the output budget.
- **HTTP 401 or 403** — Check your assigned key and model access. Never send the key in a support request.
- **HTTP 429** — Let the active request finish before retrying. If the error persists, check your quota with the gateway administrator.

## Further reading

- [LiteLLM Chat Completions](https://docs.litellm.ai/docs/completion)
- [LiteLLM supported endpoints](https://docs.litellm.ai/docs/supported_endpoints)
- [Claude Code gateways](https://code.claude.com/docs/en/llm-gateway)
- [Codex configuration reference](https://developers.openai.com/codex/config-reference/)
