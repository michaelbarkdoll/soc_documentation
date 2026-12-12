# SIU AI API user guide

[SIU website](https://soc.siu.edu/resources/ai-api-gateway.php) | [Model guides](model-guides/README.md) | [AI Gateway Labs](labs/README.md) | [Example files](#18-included-files) | [Test results](client-checks.md) | [Troubleshooting](#16-troubleshooting)

The School of Computing runs a LiteLLM gateway for SIU users. Connect to the campus network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/) and have your individually assigned API key ready.

**Want to chat in a browser?** Go straight to [SIU LibreChat](#15-librechat-web-interface). To test the API, [list the models for your key](#2-get-ready-and-discover-the-model) and [send a first request](#3-curl).

| Setting | What to enter |
| --- | --- |
| OpenAI-compatible base URL | `https://api.cs.siu.edu/v1` |
| Claude Code gateway root | `https://api.cs.siu.edu` |
| Qwen4 model ID | `Qwen4-35B-A3B-128K` if listed for your key |
| [Qwen4 reasoning effort](#24-choose-a-qwen4-reasoning-effort) | **`low`, `high` or `xhigh`**. Start with `low`. |
| Context window | `131072` tokens shared by the prompt, conversation history and response |
| Suggested output budget | `4096` tokens where your client offers an output limit |

> **Keep your key private.** Use a local credential field or a hidden terminal prompt. Keep keys out of source files, prompts, screenshots, assignments and browser-side JavaScript.

## 1. Choose the right client

| I want to… | Start here |
| --- | --- |
| Chat without installing software | [LibreChat](#15-librechat-web-interface) |
| Check my connection and key | [cURL or PowerShell](#3-curl) or [Postman](#10-postman) |
| Build a program | [Python](#4-python-openai-sdk), [JavaScript or TypeScript](#5-javascript--typescript-openai-sdk) or [LangChain and LangGraph](#11-langchain-and-langgraph) |
| Work in an editor | [Continue](#6-continue-for-vs-code-or-jetbrains), [Cline](#7-cline-for-vs-code) or [Kilo Code](#14-kilo-code) |
| Work in a terminal | [OpenCode](#8-opencode) or [Aider](#9-aider) |
| Use a coding client with a different API route | [Claude Code](#12-claude-code-through-litellm-advanced) or [Codex CLI](#13-codex-cli-advanced) |
| Analyze a screenshot, search documents, rerank results or classify text | [Model guides with Python and PowerShell examples](model-guides/README.md) |

**Choosing a model.** For chat, see [Qwen4](model-guides/qwen4-35b-a3b-128k.md), [Qwen3.8-27B](model-guides/qwen38-27b.md) or [Qwen3.8-27B-64K](model-guides/qwen38-27b-64k.md). [Holo4](model-guides/holo4-27b.md) accepts an image with a question. [Embeddings](model-guides/qwen3-embedding-4b.md), [reranking](model-guides/qwen3-reranker-4b.md) and [D3-Nano decisions](model-guides/d3-nano.md) each use their own endpoint.

## 2. Get ready and discover the model

### 2.1 Get your key

Use the key issued to you by the department. Ask the gateway administrator if you need access. Available models, budgets and request limits depend on your key.

The commands below start in this repository’s `API` directory. From the repository root, run `cd API`. Use one terminal for setup and testing. If you prefer a self-contained script, the [model examples](model-guides/README.md#run-your-first-example) need only Python 3 or PowerShell.

### 2.2 Set temporary environment variables

Choose one shell. When prompted, enter the key without quotation marks. The prompt hides what you type.

**Windows PowerShell**

```powershell
$env:SIU_AI_BASE_URL = 'https://api.cs.siu.edu/v1'
$env:PYTHONUTF8 = '1'
$secret = Read-Host 'SIU AI key' -AsSecureString
$env:SIU_AI_KEY = [Net.NetworkCredential]::new('', $secret).Password.Trim()
Remove-Variable secret
```

**Bash on Linux, macOS, WSL or Git Bash**

```bash
export SIU_AI_BASE_URL='https://api.cs.siu.edu/v1'
read -r -s -p 'SIU AI key: ' SIU_AI_KEY
printf '\n'
export SIU_AI_KEY
```

These variables are available to processes launched from this terminal. The [environment template](examples/common/.env.example) is for clients that load `.env` files. The shell and SDK examples read the current process environment.

### 2.3 List the models your key can use

Run `GET /v1/models` and look for `Qwen4-35B-A3B-128K` in the returned IDs. Use the exact spelling and capitalization.

**PowerShell**

```powershell
$headers = @{ Authorization = "Bearer $env:SIU_AI_KEY" }
$models = Invoke-RestMethod -Uri "$env:SIU_AI_BASE_URL/models" -Headers $headers
$models.data.id
```

**Bash with cURL**

```bash
curl --fail-with-body --silent --show-error \
  "$SIU_AI_BASE_URL/models" \
  -H "Authorization: Bearer $SIU_AI_KEY"
```

If Qwen4 appears, set the model in the same terminal.

| Shell | Command |
| --- | --- |
| PowerShell | `$env:SIU_AI_MODEL = 'Qwen4-35B-A3B-128K'` |
| Bash | `export SIU_AI_MODEL='Qwen4-35B-A3B-128K'` |

If Qwen4 is missing, use another available chat model and check its [model-specific instructions](model-guides/README.md). A listed model can still fail at request time. On December 12, 2026, [Qwen3.8-27B-128K](model-guides/qwen38-27b-128k.md) was listed but returned HTTP 400.

### 2.4 Choose a Qwen4 reasoning effort

**Qwen4-35B-A3B supports `low`, `high` and `xhigh`.** For Chat Completions, put the optional `reasoning_effort` field alongside `model` and `messages`. Higher effort can take longer and use more tokens.

| API value | When to try it |
| --- | --- |
| `low` | Check your connection, ask a quick question or make a small edit. |
| `high` | Debug code or compare approaches to a multi-step problem. |
| `xhigh` | Work through a difficult problem when a longer wait is acceptable. Some clients label it **Extra High**. |

For example, send this JSON body to `POST /v1/chat/completions` to try `high`.

```json
{
  "model": "Qwen4-35B-A3B-128K",
  "messages": [{"role": "user", "content": "Reply only with the word READY."}],
  "reasoning_effort": "high"
}
```

All three values returned `READY` in the [gateway checks](client-checks.md#reasoning-effort). **`medium` returned HTTP 400.** If an application defaults to Medium, pick a supported setting. A client may expose fewer choices than the API. For a worked example, [trace a binary search in Python or PowerShell](model-guides/qwen4-35b-a3b-128k.md).

## 3. cURL

Use the variables from [section 2](#2-get-ready-and-discover-the-model). Both examples below ask for the same response. Change `low` to `high` or `xhigh` to compare Qwen4 settings. Omit `reasoning_effort` for a model that does not support it.

### 3.1 Send a chat request from Bash

```bash
curl --fail-with-body --silent --show-error \
  "$SIU_AI_BASE_URL/chat/completions" \
  -H "Authorization: Bearer $SIU_AI_KEY" \
  -H "Content-Type: application/json" \
  --data "$(cat <<JSON
{
  "model": "$SIU_AI_MODEL",
  "messages": [{"role": "user", "content": "Reply only with the word READY."}],
  "reasoning_effort": "low",
  "max_tokens": 1024,
  "stream": false
}
JSON
)"
```

Look for `READY` in `choices[0].message.content`. For a longer programming example, run `bash examples/curl/chat.sh`. That script asks for a palindrome checker and leaves effort unset.

### 3.2 Send the same request from PowerShell

```powershell
$body = @{
    model = $env:SIU_AI_MODEL
    messages = @(@{ role = 'user'; content = 'Reply only with the word READY.' })
    reasoning_effort = 'low'
    max_tokens = 1024
    stream = $false
} | ConvertTo-Json -Depth 5

$reply = Invoke-RestMethod -Method Post `
    -Uri "$env:SIU_AI_BASE_URL/chat/completions" `
    -Headers @{ Authorization = "Bearer $env:SIU_AI_KEY" } `
    -ContentType 'application/json' -Body $body -TimeoutSec 120
$reply.choices[0].message.content
```

The final line should print `READY`. If either test fails, check the [HTTP status](#16-troubleshooting) before setting up an application.

## 4. Python OpenAI SDK

Run the [quickstart](examples/python/quickstart.py) for an explanation of list comprehensions. The [streaming example](examples/python/streaming.py) prints pieces of the answer as they arrive. Run the commands from `API` in the terminal where you set the variables. The examples use an isolated environment without requiring shell activation.

**Windows**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r examples/python/requirements.txt
.\.venv\Scripts\python.exe examples/python/quickstart.py
.\.venv\Scripts\python.exe examples/python/streaming.py
```

**macOS or Linux**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r examples/python/requirements.txt
.venv/bin/python examples/python/quickstart.py
.venv/bin/python examples/python/streaming.py
```

To set the effort in your own program, pass `reasoning_effort` to the SDK.

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["SIU_AI_KEY"],
    base_url=os.environ["SIU_AI_BASE_URL"],
)
reply = client.chat.completions.create(
    model=os.environ["SIU_AI_MODEL"],
    messages=[{"role": "user", "content": "Why does binary search need sorted input?"}],
    reasoning_effort="high",
)
print(reply.choices[0].message.content)
```

## 5. JavaScript / TypeScript OpenAI SDK

Use **Node.js 22 or newer** for the [included package](examples/javascript/package.json). Run the SDK in Node.js so the key stays off the web page. The two included programs are JavaScript. TypeScript projects can use the same client settings.

```bash
node --version
cd examples/javascript
npm install
npm start
npm run stream
cd ../..
```

If PowerShell blocks `npm.ps1`, use `npm.cmd` in place of `npm`. The [quickstart](examples/javascript/quickstart.mjs) explains `async/await`. The [streaming program](examples/javascript/streaming.mjs) prints successive chunks.

To try the same client with an explicit effort value, save the following as `examples/javascript/effort.mjs` and run `node examples/javascript/effort.mjs` from the `API` directory.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.SIU_AI_KEY,
  baseURL: process.env.SIU_AI_BASE_URL,
});
const reply = await client.chat.completions.create({
  model: process.env.SIU_AI_MODEL,
  messages: [{ role: "user", content: "Give one example of an async function." }],
  reasoning_effort: "low",
});
console.log(reply.choices[0].message.content);
```

## 6. Continue for VS Code or JetBrains

1. Install Continue from your editor’s marketplace. Open the local Continue configuration.
2. Merge [config.yaml](examples/continue/config.yaml) into `~/.continue/config.yaml` or `%USERPROFILE%\.continue\config.yaml` on Windows. Preserve any models you already use.
3. Use [the Continue key template](examples/continue/.env.example) to add `SIU_AI_KEY` to `~/.continue/.env` or `%USERPROFILE%\.continue\.env`. Keep the secret reference in the YAML.
4. Reload the editor, choose **SIU Qwen4** and ask it to explain a short function.

The template uses `provider: openai`, `apiBase: https://api.cs.siu.edu/v1`, `contextLength: 131072` and `maxTokens: 4096`. It enables chat, edit and apply. Check tool support in a disposable project before enabling agent mode.

## 7. Cline for VS Code

Open Cline settings and choose **OpenAI Compatible**. Use the [provider settings](examples/UI_SETTINGS_REFERENCE.md) or enter these values.

| Field | Value |
| --- | --- |
| Base URL | `https://api.cs.siu.edu/v1` |
| API key | Your individually assigned SIU key |
| Model ID | `Qwen4-35B-A3B-128K` |
| Context window | `131072` |
| Max output tokens | `4096` |

Use **Verify Connection** if available. Leave auto-approval off. Ask Cline to explain one file without editing it, then review any suggested changes.

## 8. OpenCode

1. Merge [opencode.json](examples/opencode/opencode.json) into your project’s `opencode.json`. The provider ID is `siu` and its package is `@ai-sdk/openai-compatible`.
2. Start `opencode`, run `/connect` and select **Other**. Enter `siu` as the provider ID and supply your assigned key in the credential prompt.
3. Run `/models` and choose `siu/Qwen4-35B-A3B-128K`. Ask a short question.

The top-level model includes the `siu/` prefix. The model key inside the provider is `Qwen4-35B-A3B-128K`. The template sets `limit.context` to `131072` and `limit.output` to `4096`. Keep the key out of the JSON.

## 9. Aider

[Install Aider](https://aider.chat/docs/install.html) and open a trusted Git project. Merge [the Aider configuration](examples/aider/.aider.conf.yml) into `.aider.conf.yml` in that project. Aider uses `openai/Qwen4-35B-A3B-128K` as the model name.

Choose one way to provide the key. Use a private `.env` based on [Aider’s template](examples/aider/.env.example), or set the following variables in a terminal dedicated to this SIU project.

**PowerShell**

```powershell
$env:OPENAI_API_KEY = $env:SIU_AI_KEY
$env:OPENAI_API_BASE = $env:SIU_AI_BASE_URL
aider --model "openai/$env:SIU_AI_MODEL" --chat-mode ask
```

**Bash**

```bash
export OPENAI_API_KEY="$SIU_AI_KEY"
export OPENAI_API_BASE="$SIU_AI_BASE_URL"
aider --model "openai/$SIU_AI_MODEL" --chat-mode ask
```

Start in Ask mode and review the answer before allowing edits. If Aider warns about an unknown model, copy [the metadata](examples/aider/.aider.model.metadata.json) to `.aider.model.metadata.json`. Metadata helps Aider report limits. To send an actual `max_tokens` cap, use [the optional settings file](examples/aider/.aider.model.settings.yml) as `.aider.model.settings.yml` in the project.

## 10. Postman

1. Import the [collection](examples/postman/SIU_AI_API.postman_collection.json) and [environment](examples/postman/SIU_AI_Local.postman_environment.json).
2. Select **SIU AI - Local Values**. Set `api_key` to your key as a local secret. Check that `base_url` is `https://api.cs.siu.edu/v1`. Never share or export the populated environment.
3. Send **1 - List available models**. Verify that `model_id` matches an ID in the response.
4. Send **2 - Chat completion**. Expect HTTP 200 and an answer under `choices[0].message.content`.

The collection leaves effort unset. To compare settings, use the [JSON example in section 2.4](#24-choose-a-qwen4-reasoning-effort) as the raw body of the second request.

## 11. LangChain and LangGraph

Use **Python 3.10 or newer**. Create the [Python environment](#4-python-openai-sdk) with a suitable interpreter. Check its version before installing the [framework packages](examples/langchain/requirements.txt).

**Windows**

```powershell
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip install -r examples/langchain/requirements.txt
.\.venv\Scripts\python.exe examples/langchain/quickstart.py
.\.venv\Scripts\python.exe examples/langchain/langgraph_example.py
```

**macOS or Linux**

```bash
.venv/bin/python --version
.venv/bin/python -m pip install -r examples/langchain/requirements.txt
.venv/bin/python examples/langchain/quickstart.py
.venv/bin/python examples/langchain/langgraph_example.py
```

The [LangChain quickstart](examples/langchain/quickstart.py) compares processes and threads. The [LangGraph example](examples/langchain/langgraph_example.py) passes a database question through a single node and prints the answer.

## 12. Claude Code through LiteLLM (advanced)

[Install Claude Code](https://code.claude.com/docs/en/setup), check `claude --version` and set `SIU_AI_KEY` and `SIU_AI_MODEL` as in [section 2](#2-get-ready-and-discover-the-model). On Windows, make sure Git for Windows is available if you use Claude Code’s Bash tool.

| Shell | Run from the `API` directory |
| --- | --- |
| PowerShell | `.\examples\claude-code\start-claude-code.ps1` |
| Bash | `bash examples/claude-code/start-claude-code.sh` |

If your computer restricts PowerShell scripts, leave the execution policy in place. Open Git Bash, repeat the Bash setup in [section 2](#2-get-ready-and-discover-the-model) and run the Bash launcher.

The [PowerShell launcher](examples/claude-code/start-claude-code.ps1) and [Bash launcher](examples/claude-code/start-claude-code.sh) pass your SIU key through `ANTHROPIC_AUTH_TOKEN`. Claude Code appends `/v1/messages` to `ANTHROPIC_BASE_URL=https://api.cs.siu.edu`. An extra `/v1` in that base URL can break routing.

**Check older launchers.** The scripts set these values at startup. If a local copy sets `medium`, edit the script and restart Claude Code. The tested settings were as follows.

| Variable | Value |
| --- | --- |
| `CLAUDE_CODE_EFFORT_LEVEL` | `low` |
| `CLAUDE_CODE_MAX_CONTEXT_TOKENS` | `131072` |
| `CLAUDE_CODE_MAX_OUTPUT_TOKENS` | `4096` |

Use [settings.json.example](examples/claude-code/settings.json.example) for the non-secret settings if you maintain your own configuration. Leave authentication in the environment. A custom model name warning appeared during testing. Send a short message to check whether the route works.

## 13. Codex CLI (advanced)

[Install Codex CLI](https://developers.openai.com/codex/cli/) and check `codex --version`. Codex calls `POST /v1/responses`. A successful Chat Completions test checks a different route.

1. Merge [config.toml](examples/codex/config.toml) into `~/.codex/config.toml` or `%USERPROFILE%\.codex\config.toml`. Keep the four top-level keys above any table headers. Update existing keys to avoid duplicates.
2. Set `SIU_AI_KEY` in the terminal where you will start Codex. The provider reads it through `env_key`.
3. Start `codex` in a test project and ask it to reply with `READY`. If PowerShell blocks the npm-installed `codex.ps1`, use `codex.cmd`. Review any proposed actions before allowing them.

```toml
model = "Qwen4-35B-A3B-128K"
model_provider = "siu"
model_context_window = 131072
model_auto_compact_token_limit = 120000

[model_providers.siu]
name = "SIU AI"
base_url = "https://api.cs.siu.edu/v1"
env_key = "SIU_AI_KEY"
wire_api = "responses"
```

The compaction threshold leaves room for a response and tool activity. The template does not impose a 4,096-token reply cap.

## 14. Kilo Code

1. Open **Settings → Providers → Add Custom**. Choose **OpenAI Compatible**, use provider ID `siu` and name it **SIU AI**.
2. Enter `https://api.cs.siu.edu/v1` and your key in the provider’s credential field. Select `Qwen4-35B-A3B-128K`.
3. Where available, set **Context Window** to `131072` and **Max Output Tokens** to `4096`. Save the provider and ask a short question with automatic approval disabled.

If the fields are hidden, use the [model limits example](examples/UI_SETTINGS_REFERENCE.md) in the `models` object of the `siu` provider in your user `kilo.jsonc`. The user-level configuration worked in the CLI test.

## 15. LibreChat web interface

1. On campus or on the VPN, open [SIU LibreChat](https://chat.cs.siu.edu/). Sign in with your LibreChat account or choose **Sign up** to create one.
2. Start a new chat. Open **Select a model** and choose **SIU LibreChat**.
3. Choose **Set API Key** beside the endpoint, enter your individually assigned SIU AI key and save it. LibreChat supplies the base URL. Keep the key out of the account password field and the conversation.
4. Select **Qwen4-35B-A3B-128K**. In the message box, open **Thinking** and choose **Low**.
5. Send “Reply only with the word READY.” Check that the answer appears.

**Extra High** corresponds to `xhigh` when offered. **Medium** returned HTTP 400. If the menu lacks **High**, use `"reasoning_effort": "high"` in the [API request](#24-choose-a-qwen4-reasoning-effort). If login succeeds but requests fail, check the saved endpoint key and the selected model.

## 16. Troubleshooting

Run the [model list](#23-list-the-models-your-key-can-use) and [chat test](#3-curl) in the same terminal. If both succeed, compare your application’s provider, base URL, credentials and model ID with this guide.

| Symptom | What to check |
| --- | --- |
| Connection failure or timeout | Confirm campus or VPN access. Retry once with a short input. Keep TLS verification enabled. |
| HTTP 400 | Recheck the exact model ID and endpoint. For Qwen4, change `medium` to `low`, `high` or `xhigh` in Chat Completions. Check the Claude launcher or LibreChat Thinking setting if the error returns. |
| HTTP 401 or 403 | Re-enter your assigned key without extra spaces. Confirm model access with the administrator. |
| HTTP 404 | Check for a missing or doubled `/v1`. Most clients use the base ending in `/v1`. Claude Code takes the gateway root. |
| HTTP 429 | Let the active request finish before retrying. The test key allowed one active generation. Check account limits or budget if the error persists. |
| HTTP 5xx | Wait briefly and retry a small request. Report repeated failures with the time and endpoint. |
| Empty or cut-off reply | Check `finish_reason`. If it is `length`, shorten the conversation, lower the effort or allow more output tokens within the context window. |
| Python reports `UnicodeEncodeError` on Windows | Set `$env:PYTHONUTF8 = '1'` in PowerShell before starting Python. This enables UTF-8 for symbols such as ≤ when output is redirected. |
| JavaScript reports `fetch is not defined` | Check `node --version`, use Node.js 22 or newer, reopen the terminal and reinstall dependencies. |
| No matching distribution for `langchain-openai` | Check the virtual environment’s Python version. Create a fresh environment with Python 3.10 or newer. |
| Chat works but tools fail | Try a read-only task in a fresh conversation. Check the client’s tool settings and [tested route](client-checks.md#api-routes). Leave automatic approval off. |

For support, include the client and version, operating system, date and time zone, route, model ID, status code, a redacted error and a small example using public data. Say whether discovery and chat worked. Remove authorization headers and credentials.

## 17. Security and responsible use

- Store your key locally. Keep `.env` and populated Postman environments out of Git. If a key leaks, ask the administrator to revoke and replace it.
- Close the dedicated terminal and any clients launched from it when you finish. The request headers and client variables such as `OPENAI_API_KEY` or `ANTHROPIC_AUTH_TOKEN` can retain a copy of the key.
- Use public or synthetic data for practice. Obtain authorization under SIU policy before submitting restricted university, research, student, personnel or health information.
- Use a disposable project for your first agent test. Keep credentials and unrelated files outside it. Review the proposed commands and inspect `git diff` before accepting changes.
- Follow the instructor’s rules for each assignment, including any citation or disclosure requirements.

## 18. Included files

The [examples directory](examples/) contains the application templates. The [model guides](model-guides/README.md) have their own [standalone Python and PowerShell examples](model-guides/examples/).

| Task | Files |
| --- | --- |
| Set up and test access | [Environment template](examples/common/.env.example), [list models](examples/curl/list-models.sh), [send a chat request](examples/curl/chat.sh) |
| Python | [Requirements](examples/python/requirements.txt), [quickstart](examples/python/quickstart.py), [streaming](examples/python/streaming.py) |
| JavaScript | [Package](examples/javascript/package.json), [quickstart](examples/javascript/quickstart.mjs), [streaming](examples/javascript/streaming.mjs) |
| Continue | [Local configuration](examples/continue/config.yaml), [key template](examples/continue/.env.example) |
| Cline, Kilo Code and LibreChat | [UI settings](examples/UI_SETTINGS_REFERENCE.md) |
| OpenCode | [Provider configuration](examples/opencode/opencode.json) |
| Aider | [Configuration](examples/aider/.aider.conf.yml), [metadata](examples/aider/.aider.model.metadata.json), [optional output cap](examples/aider/.aider.model.settings.yml), [environment](examples/aider/.env.example) |
| Postman | [Collection](examples/postman/SIU_AI_API.postman_collection.json), [environment](examples/postman/SIU_AI_Local.postman_environment.json) |
| LangChain and LangGraph | [Requirements](examples/langchain/requirements.txt), [single call](examples/langchain/quickstart.py), [graph](examples/langchain/langgraph_example.py) |
| Claude Code | [Bash launcher](examples/claude-code/start-claude-code.sh), [PowerShell launcher](examples/claude-code/start-claude-code.ps1), [settings](examples/claude-code/settings.json.example) |
| Codex CLI | [Provider configuration](examples/codex/config.toml), [Bash launcher](examples/codex/start-codex.sh) |

## Official documentation references

- [LiteLLM virtual keys](https://docs.litellm.ai/docs/proxy/user_keys)
- [Continue OpenAI provider](https://docs.continue.dev/customize/model-providers/top-level/openai) and [Cline OpenAI Compatible](https://docs.cline.bot/provider-config/openai-compatible)
- [OpenCode providers](https://opencode.ai/docs/providers/) and [Aider with OpenAI-compatible APIs](https://aider.chat/docs/llms/openai-compat.html)
- [Importing data into Postman](https://learning.postman.com/docs/getting-started/importing-and-exporting/importing-data)
- [LangChain providers and models](https://docs.langchain.com/oss/python/concepts/providers-and-models)
- [Claude Code with LiteLLM](https://docs.litellm.ai/docs/tutorials/claude_non_anthropic_models) and [Claude Code gateways](https://code.claude.com/docs/en/llm-gateway)
- [Codex configuration reference](https://developers.openai.com/codex/config-reference/)
- [Kilo Code OpenAI-compatible providers](https://kilo.ai/docs/ai-providers/openai-compatible)

[Back to the quick settings](#siu-ai-api-user-guide) | [See all model guides](model-guides/README.md)
