# Rank search results with Qwen3 Reranker 4B

[All models](README.md) | [Python](#python) | [PowerShell](#windows-powershell) | [Expected result](#check-your-result) | [Troubleshooting](#troubleshooting)

Use the reranker when you already have a few candidate passages and want to put the most relevant one first. It compares a question with each passage. Your application supplies the text and keeps the source links.

| SIU gateway setting | Value |
| --- | --- |
| Model ID | `Qwen3-Reranker-4B` |
| Request | `POST https://api.cs.siu.edu/v1/rerank` |
| Gateway-reported input limit | 8,192 tokens |
| Read the result from | `results[].index` and `results[].relevance_score` |

## Before you start

Connect to the SIU campus network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use the [gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php#get-ready-and-discover-the-model) to check that `GET /v1/models` lists `Qwen3-Reranker-4B` for your key.

Choose either example below. Both read `SIU_AI_KEY` if set or prompt for your assigned key in the terminal. Keep the key out of source files, browser code and messages. Use public or synthetic data for practice.

## Select the two best passages

The correct answer is deliberately second in the input list. Set `top_n` to 2 to keep the best two matches. Pass ordinary strings in `documents`, even if you used vector search to find them.

### Python

Save the code as `qwen3-reranker-4b.py` or use the [example file](examples/qwen3-reranker-4b.py). Run `py qwen3-reranker-4b.py` on Windows or `python3 qwen3-reranker-4b.py` on macOS or Linux. It uses only the Python 3 standard library.

```python
import getpass
import json
import os
from http.client import HTTPSConnection

question = "How can I reach the gateway from home?"
documents = [
    "Use Git to track source code changes.",
    "Connect to the SIU VPN to use the gateway off campus.",
    "A database index speeds up a search.",
]
payload = {
    "model": "Qwen3-Reranker-4B",
    "query": question,
    "documents": documents,
    "top_n": 2,
}

key = (os.getenv("SIU_AI_KEY") or getpass.getpass("SIU AI key: ")).strip()
if not key:
    raise SystemExit("An SIU AI key is required.")

conn = HTTPSConnection("api.cs.siu.edu", timeout=120)
try:
    conn.request("POST", "/v1/rerank", json.dumps(payload), {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {key}",
    })
    response = conn.getresponse()
    if response.status != 200:
        raise SystemExit(f"HTTP {response.status} for {payload['model']}")
    result = json.load(response)
finally:
    conn.close()

for match in result["results"]:
    i = match["index"]
    score = match["relevance_score"]
    print(f"Document {i}: {score:.6f}  {documents[i]}")
```

### Windows PowerShell

Paste this block into a PowerShell terminal or, if permitted on your computer, run the [PowerShell example](examples/qwen3-reranker-4b.ps1) from its folder.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $question = 'How can I reach the gateway from home?'
    $documents = @(
        'Use Git to track source code changes.'
        'Connect to the SIU VPN to use the gateway off campus.'
        'A database index speeds up a search.'
    )
    $body = @{
        model = 'Qwen3-Reranker-4B'
        query = $question
        documents = $documents
        top_n = 2
    } | ConvertTo-Json -Depth 5
    $token = $env:SIU_AI_KEY
    if (-not $token) {
        $secret = Read-Host 'SIU AI key' -AsSecureString
        $token = [Net.NetworkCredential]::new('', $secret).Password
    }
    try {
        $reply = Invoke-RestMethod -Method Post `
            -Uri 'https://api.cs.siu.edu/v1/rerank' `
            -Headers @{ Authorization = "Bearer $($token.Trim())" } `
            -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) `
            -TimeoutSec 120 -MaximumRedirection 0 -ErrorAction Stop
        foreach ($match in $reply.results) {
            $i = $match.index
            "Document {0}: {1:F6}  {2}" -f $i, $match.relevance_score, $documents[$i]
        }
    } finally {
        $token = $null
        $secret = $null
    }
}
```

## Check your result

Look at the first result. The SIU test returned index `1`, which refers to the second original document. Here is the first line from the Python example.

```text
Document 1: 0.817107  Connect to the SIU VPN to use the gateway off campus.
```

The score can vary. Compare the ranking within a request. A match can rank first even when none of the supplied passages answers the question.

## Keep the right source with each result

If you have records with a title, URL and text, send just the text in the same order as the records. For each result, use its zero-based `index` to look up the original record. Keep the order of `results` when displaying the final list.

For a large collection, first use [Qwen3-Embedding-4B](qwen3-embedding-4b.md) at `/v1/embeddings` to find a shortlist. Rerank those passages with the original question. Each returned index then refers to the shortlist.

## Troubleshooting

- **Missing passages** — Check `top_n`. Increase it up to the number of documents you supplied.
- **Wrong document beside a score** — Keep the original list intact until you have looked up all the indices.
- **HTTP 400** — Send a nonempty `query` and a nonempty array of text strings to `/v1/rerank`. Shorten long passages so the query and each passage fit together.
- **HTTP 401 or 403** — Check your assigned key and model access. Never send the key in a support request.
- **HTTP 429** — Let the active request finish before retrying. If the error persists, check your quota with the gateway administrator.

## Further reading

- [Qwen3 Reranker 4B model card](https://huggingface.co/Qwen/Qwen3-Reranker-4B)
- [LiteLLM reranking requests](https://docs.litellm.ai/docs/rerank)
