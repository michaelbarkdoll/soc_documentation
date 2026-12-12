# Find related passages with Qwen3 Embedding 4B

[All models](README.md) | [Python](#python) | [PowerShell](#windows-powershell) | [Expected result](#check-your-result) | [Troubleshooting](#troubleshooting)

How can a search for “from home” find a passage that says “off campus”? An embedding represents the meaning of a passage as a list of numbers called a vector. Compare the vector for a question with the vectors for possible answers to find a match.

| SIU gateway setting | Value |
| --- | --- |
| Model ID | `Qwen3-Embedding-4B` |
| Request | `POST https://api.cs.siu.edu/v1/embeddings` |
| Gateway-reported input limit | 8,192 tokens |
| Read the result from | `data[].index` and `data[].embedding` |

## Before you start

Connect to the SIU campus network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php#get-ready-and-discover-the-model) to check that `GET /v1/models` lists `Qwen3-Embedding-4B` for your key.

Choose either example below. Both read `SIU_AI_KEY` if set or prompt for your assigned key in the terminal. Keep the key out of source files, browser code and messages. Use public or synthetic data for practice.

## Search three short passages

Send the question and all three passages in one request. The first input gives the model a search instruction and the question. The remaining inputs contain only the passages. Both examples use cosine similarity to rank the passages by how closely their vectors align with the question.

### Python

Save the code as `qwen3-embedding-4b.py` or use the [example file](examples/qwen3-embedding-4b.py). Run `py qwen3-embedding-4b.py` on Windows or `python3 qwen3-embedding-4b.py` on macOS or Linux. It uses only the Python 3 standard library.

```python
import getpass
import json
import os
from http.client import HTTPSConnection
from math import sqrt

question = "How can I reach the gateway from home?"
documents = [
    "Use Git to track source code changes.",
    "Connect to the SIU VPN to use the gateway off campus.",
    "A database index speeds up a search.",
]
query = "Instruct: Find passages that answer a student question.\nQuery: " + question
payload = {
    "model": "Qwen3-Embedding-4B",
    "input": [query, *documents],
    "encoding_format": "float",
}

key = (os.getenv("SIU_AI_KEY") or getpass.getpass("SIU AI key: ")).strip()
if not key:
    raise SystemExit("An SIU AI key is required.")

conn = HTTPSConnection("api.cs.siu.edu", timeout=120)
try:
    conn.request("POST", "/v1/embeddings", json.dumps(payload), {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {key}",
    })
    response = conn.getresponse()
    if response.status != 200:
        raise SystemExit(f"HTTP {response.status} for {payload['model']}")
    result = json.load(response)
finally:
    conn.close()

rows = sorted(result["data"], key=lambda row: row["index"])
vectors = [row["embedding"] for row in rows]
print("Vectors:", len(vectors), "Dimensions:", len(vectors[0]))


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sqrt(sum(x * x for x in a))
    norm_b = sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)


matches = [(cosine(vectors[0], v), text)
           for v, text in zip(vectors[1:], documents)]
for score, text in sorted(matches, reverse=True):
    print(f"{score:.3f}  {text}")
```

### Windows PowerShell

Paste this block into a PowerShell terminal or, if permitted on your computer, run the [PowerShell example](examples/qwen3-embedding-4b.ps1) from its folder.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $question = 'How can I reach the gateway from home?'
    $documents = @(
        'Use Git to track source code changes.'
        'Connect to the SIU VPN to use the gateway off campus.'
        'A database index speeds up a search.'
    )
    $query = "Instruct: Find passages that answer a student question.`nQuery: $question"
    $body = @{
        model = 'Qwen3-Embedding-4B'
        input = @($query) + $documents
        encoding_format = 'float'
    } | ConvertTo-Json -Depth 5
    $token = $env:SIU_AI_KEY
    if (-not $token) {
        $secret = Read-Host 'SIU AI key' -AsSecureString
        $token = [Net.NetworkCredential]::new('', $secret).Password
    }
    try {
        $reply = Invoke-RestMethod -Method Post `
            -Uri 'https://api.cs.siu.edu/v1/embeddings' `
            -Headers @{ Authorization = "Bearer $($token.Trim())" } `
            -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) `
            -TimeoutSec 120 -MaximumRedirection 0 -ErrorAction Stop
        $rows = @($reply.data | Sort-Object index)
        $q = $rows[0].embedding
        "Vectors: $($rows.Count) Dimensions: $($q.Count)"
        $matchesByScore = foreach ($row in $rows[1..($rows.Count - 1)]) {
            $v = $row.embedding
            $dot = $a = $b = 0.0
            for ($i = 0; $i -lt $q.Count; $i++) {
                $dot += $q[$i] * $v[$i]
                $a += $q[$i] * $q[$i]
                $b += $v[$i] * $v[$i]
            }
            [pscustomobject]@{
                Score = $dot / [Math]::Sqrt($a * $b)
                Passage = $documents[$row.index - 1]
            }
        }
        $matchesByScore | Sort-Object Score -Descending | ForEach-Object {
            "{0:F3}  {1}" -f $_.Score, $_.Passage
        }
    } finally {
        $token = $null
        $secret = $null
    }
}
```

## Check your result

The gateway returned four vectors of 2,560 numbers each. Input index 0 is the question. The VPN passage is the second document, so it has input index 2. The Python test produced this ranking, rounded to three decimal places.

| Cosine similarity | Passage |
| ---: | --- |
| 0.565 | Connect to the SIU VPN to use the gateway off campus. |
| 0.355 | A database index speeds up a search. |
| 0.338 | Use Git to track source code changes. |

A higher score means the vectors point in more similar directions. Use the ranking to choose passages. The scores are not probabilities.

## Build a reusable search index

1. Divide a larger document into passages with stable identifiers and source links.
2. Embed each passage once. Save its vector with its identifier, text, model ID and vector length.
3. For each new question, embed the instructed query with the same model and settings. Retrieve the closest passages.
4. To rank the shortlist, send the plain question and the selected passages to [Qwen3-Reranker-4B](qwen3-reranker-4b.md) at `/v1/rerank`.

## Troubleshooting

- **No vectors in the response** — Check that the route ends in `/embeddings` and the body contains `input`. Chat clients that only send `messages` cannot run this example.
- **Unexpected rankings** — Sort by the returned index before pairing passages with vectors. Rebuild the index if you change models or dimensions.
- **Input too long** — Split long passages and try a smaller batch.
- **HTTP 401 or 403** — Check your assigned key and model access. Never send the key in a support request.
- **HTTP 429** — Let the active request finish before retrying. If the error persists, check your quota with the gateway administrator.

## Further reading

- [Qwen3 Embedding 4B model card and query format](https://huggingface.co/Qwen/Qwen3-Embedding-4B)
- [LiteLLM embeddings](https://docs.litellm.ai/docs/embedding/supported_embedding)
