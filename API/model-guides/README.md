# SIU AI Gateway model guides

Choose a task and check that your key can access the listed model. Each guide includes Python and PowerShell examples, expected results and troubleshooting steps. See the [API guide](../README.md) for application setup or the [SIU website](https://soc.siu.edu/resources/ai-api-gateway.php) for campus access.

## Choose a model

| What do you want to do? | Guide | API route |
| --- | --- | --- |
| Trace an algorithm or use a client with 128K context | [Qwen4-35B-A3B-128K](qwen4-35b-a3b-128k.md) | `/v1/chat/completions` |
| Explain a short piece of code | [Qwen3.8-27B](qwen38-27b.md) | `/v1/chat/completions` |
| Compare versions of a document | [Qwen3.8-27B-64K](qwen38-27b-64k.md) | `/v1/chat/completions` |
| Identify labels in a screenshot | [Holo4-27B](holo4-27b.md) | `/v1/chat/completions` |
| Search text by meaning | [Qwen3-Embedding-4B](qwen3-embedding-4b.md) | `/v1/embeddings` |
| Order a shortlist of passages by relevance | [Qwen3-Reranker-4B](qwen3-reranker-4b.md) | `/v1/rerank` |
| Sort a request into a predefined category | [D3-Nano](d3-nano.md) | `/v1/decisions` |

**[Qwen4 reasoning effort](qwen4-35b-a3b-128k.md#choose-a-reasoning-effort)** — Chat Completions accepts `low`, `high` and `xhigh` for `reasoning_effort`. The examples start with `low`. The gateway rejected `medium` with HTTP 400.

**Availability check** — On December 12, 2026, [Qwen3.8-27B-128K](qwen38-27b-128k.md) appeared in the model list but returned HTTP 400 when called. If your key has access, use the [Qwen4 example](qwen4-35b-a3b-128k.md) for 128K chat.

## Run your first example

1. Connect to the campus network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Have your individually assigned SIU AI key ready.
2. Open a terminal in the [model examples folder](examples/). From the repository root, run `cd API/model-guides/examples`. Use a current Python 3 installation or PowerShell 5.1 or later. No additional Python packages are needed.
3. List the model IDs for your key using [list-models.py](examples/list-models.py) or the [PowerShell discovery steps](https://soc.siu.edu/resources/ai-api-gateway.php#list-the-models-your-key-can-use). Copy the exact ID, including capitalization.
4. The commands below run the Qwen4 example. If your key lists a different model, substitute the filename from its guide. If your computer restricts PowerShell script files, paste the complete PowerShell block from the guide into your terminal. Leave your execution policy in place.

### Windows with Python

```powershell
py list-models.py
py qwen4-35b-a3b-128k.py
```

### macOS or Linux with Python

```bash
python3 list-models.py
python3 qwen4-35b-a3b-128k.py
```

The examples use the current terminal’s `SIU_AI_KEY` value if present. Otherwise they ask for the key. Enter it only at the private prompt. If your terminal warns that it cannot hide input, cancel and use a local terminal with hidden input support. Never paste a key into a chat, screenshot, shared file or browser script.

## Try a search workflow

The embedding, reranking and decision examples all use fictional questions about getting help from off campus.

1. **[Classify the request](d3-nano.md).** D3-Nano suggests the topic `network` and separately estimates whether the question concerns a VPN.
2. **[Find candidate passages](qwen3-embedding-4b.md).** The embedding example compares a question with three passages using cosine similarity.
3. **[Order the candidates](qwen3-reranker-4b.md).** The reranker accepts plain text and returns the indices of the strongest matches. Use the original passage at each index to preserve its source.

Each example runs independently. They use different response formats and score scales. For an application, keep each passage’s identifier and link alongside its text.

## Understand the limits

The SIU gateway URL is `https://api.cs.siu.edu`. Add the route from the table once. Clients configured with a base URL ending in `/v1` usually add the final route themselves. All examples use HTTPS and a bearer token.

The token limits in these guides come from SIU’s model metadata. The examples use smaller output budgets and short inputs, so they do not measure the maximum context capacity. Run requests one at a time to reduce HTTP 429 errors.
