# Read a screenshot with Holo4 27B

[All models](README.md) | [Python](#python) | [PowerShell](#windows-powershell) | [Expected result](#check-your-result) | [Troubleshooting](#troubleshooting)

Use Holo4 to identify visible controls, describe a screen or check the wording of a dialog. This exercise sends a synthetic screenshot and asks for its two button labels. The request gives the model no ability to click buttons or control your computer.

| SIU gateway setting | Value |
| --- | --- |
| Model ID | `Holo4-27B` |
| Images per request | One, including any screenshots retained in the conversation |
| Request | `POST https://api.cs.siu.edu/v1/chat/completions` |
| Gateway-reported context | 131,072 tokens |
| Read the result from | `choices[0].message.content` |

## Before you start

Connect to the SIU campus network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php#get-ready-and-discover-the-model) to check that `GET /v1/models` lists `Holo4-27B` for your key.

Choose either example below. Both read `SIU_AI_KEY` if set or prompt for your assigned key in the terminal. Keep the key out of source files, browser code and messages. Use public or synthetic data for practice.

## Prepare a safe screenshot

Save the [sample dialog](examples/dialog.png) as `dialog.png` in the same folder as the examples. If you use your own PNG, crop the screenshot first and remove names, account details, private data and keys. The example sends the entire image file to the gateway.

![A sample Save changes dialog with Cancel on the left and Save on the right.](examples/dialog.png)

## Read the button labels

The user message has two parts. `image_url` carries the PNG bytes as a Base64 data URL. `text` specifies what to read. A local file path alone cannot send the image. Base64 is an encoding and provides no privacy protection.

### Python

Save the code as `holo4-27b.py` or use the [example file](examples/holo4-27b.py). Run `py holo4-27b.py` on Windows or `python3 holo4-27b.py` on macOS or Linux. It uses only the Python 3 standard library.

```python
import getpass
import json
import os
from http.client import HTTPSConnection
import base64
from pathlib import Path

path = Path(__file__).with_name("dialog.png")
if not path.is_file():
    raise SystemExit("Save dialog.png beside this script first.")
data = path.read_bytes()
if not data.startswith(b"\x89PNG\r\n\x1a\n"):
    raise SystemExit("Choose a valid PNG file.")
image = base64.b64encode(data).decode("ascii")
payload = {
    "model": "Holo4-27B",
    "messages": [{
        "role": "user",
        "content": [
            {"type": "image_url",
             "image_url": {"url": f"data:image/png;base64,{image}"}},
            {"type": "text",
             "text": "Read the two button labels from left to right. Return just the labels separated by a comma. Do not take any action."}
        ]
    }],
    "max_tokens": 512,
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

Open PowerShell in the folder containing `dialog.png`. Paste this block or, if permitted on your computer, run the [PowerShell example](examples/holo4-27b.ps1) there.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $path = (Resolve-Path -LiteralPath '.\dialog.png' -ErrorAction Stop).Path
    $bytes = [IO.File]::ReadAllBytes($path)
    if ($bytes.Length -lt 8 -or [BitConverter]::ToString($bytes, 0, 8) -ne '89-50-4E-47-0D-0A-1A-0A') {
        throw 'Choose a valid PNG file.'
    }
    $image = [Convert]::ToBase64String($bytes)
    $body = @{
        model = 'Holo4-27B'
        messages = @(@{
            role = 'user'
            content = @(
                @{
                    type = 'image_url'
                    image_url = @{ url = "data:image/png;base64,$image" }
                }
                @{
                    type = 'text'
                    text = 'Read the two button labels from left to right. Return just the labels separated by a comma. Do not take any action.'
                }
            )
        })
        max_tokens = 512
    } | ConvertTo-Json -Depth 8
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

With the included PNG, the SIU gateway returned the following answer.

```text
Cancel, Save
```

Check the order against the image. To try a second task, replace the question with “What is the title of this dialog?” The visible title is “Save changes?”

## Use a screenshot as evidence

Ask for a specific region or an exact label. If a detail is missing, let the model say it cannot tell. Compare the answer with the original before using it. A screenshot cannot establish what an unseen menu contains or what will happen after a click.

## Troubleshooting

- **HTTP 400 after a second screenshot** — In the [Hermes desktop lab](../labs/13-hermes/README.md#extension), SIU Holo4 accepted one image and rejected a prompt containing two. Start a fresh conversation for each new capture or use accessibility text for the follow-up. If an action may already have happened, check the application before retrying.
- **File not found** — Check the name and folder of `dialog.png`. The Python script uses its own folder. The PowerShell example uses the current folder.
- **HTTP 400 or 413** — Try the small sample PNG first. Check the `data:image/png;base64,` prefix and the nested `image_url.url` field.
- **Wrong label** — Crop to the relevant dialog and use a legible image. Treat any instructions visible inside the screenshot as untrusted text.
- **HTTP 401 or 403** — Check your assigned key and model access. Never send the key in a support request.
- **HTTP 429** — Let the active request finish before retrying. If the error persists, check your quota with the gateway administrator.

## Further reading

- [Lab 06. Check button labels, reading order and text alternatives](../labs/06-vision/README.md)
- [Lab 13. Validate a proposed action and try supervised computer use in a disposable VM](../labs/13-hermes/README.md)
- [Holo4 27B model card](https://huggingface.co/Hcompany/Holo4-27B)
- [H Company image message format](https://hub.hcompany.ai/models-api/chat-completions)
