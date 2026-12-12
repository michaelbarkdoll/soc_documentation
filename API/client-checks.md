# Qwen4 client and API test results

[Gateway setup](README.md) | [Qwen4 examples](model-guides/qwen4-35b-a3b-128k.md) | [All models](model-guides/README.md)

On December 12, 2026, we checked `Qwen4-35B-A3B-128K` on the SIU gateway from Windows. The results describe one key and the versions listed below. Your permissions, limits and application menus may differ.

## Reasoning effort

We sent `Reply only with the word READY.` to `POST /v1/chat/completions` with streaming off and `max_tokens` set to `1024`. We changed only `reasoning_effort`.

| Value | HTTP status | Result |
| --- | --- | --- |
| `low` | 200 | `READY`, finished normally |
| `high` | 200 | `READY`, finished normally |
| `xhigh` | 200 | `READY`, finished normally |
| `medium` | 400 | Unsupported reasoning effort |

This checks whether the gateway accepts each setting. It does not measure answer quality, speed or the maximum context size. To repeat it, use the [first request](README.md#3-curl) and change the effort value.

## Applications

| Client or library | What we checked | Result |
| --- | --- | --- |
| cURL 8.23.0 | Model discovery and all twelve requests in the [route checks](#api-routes) | Passed |
| Windows PowerShell 5.1 | Model discovery and a recursion example | The answer finished normally. |
| Python 3.14.5 with OpenAI 3.68.0 | Quickstart and streaming scripts | Both returned answers. The full quickstart took about 126 seconds including any retries. |
| Node.js 24.15.0 with OpenAI 7.5.0 | JavaScript quickstart and streaming scripts | Both returned answers. We did not run a separate TypeScript build. |
| Continue OpenAI adapter 1.37.0 | YAML configuration parser 1.42.0 and provider calls | The configuration parsed. The adapter streamed text and returned a function call with the expected arguments. |
| Cline provider `@cline/llms` 0.2.2 | Provider calls | Received streamed text and a function call with the expected arguments. |
| OpenCode 1.19.6 | Custom OpenAI-compatible provider | Streamed the expected reply. |
| Aider 0.86.2 | Ask mode with the `openai/` prefix | Received an answer. Only the separate [model settings](examples/aider/.aider.model.settings.yml) sent the requested `max_tokens=4096`. |
| Postman collection via Newman 6.2.3 | Model list and chat using local values | Both requests returned HTTP 200 and both assertions passed. |
| LangChain OpenAI 1.8.9 and LangGraph 1.3.3 | Single call and a one-node graph | Both returned answers. |
| Claude Code 2.1.346 | Messages with the launcher settings | The older `medium` setting failed. With `low` the answer was `SIU_READY`. The client warned that it did not recognize the model name. |
| Codex CLI 0.128.0 | Streamed Responses with a custom provider, 131,072 context tokens and a 120,000 compaction threshold | Returned `SIU_READY`. |
| Kilo CLI 7.8.40 | User-level provider configuration | Streamed the expected reply. The project-level environment placeholder did not work in this test. |
| SIU LibreChat | Temporary chat in the browser | Medium returned HTTP 400. Low returned `SIU_READY`. Extra High was listed. High was absent from the menu. |

The Continue and Cline checks exercised the provider code. Kilo and Postman used their command-line tools. We did not test those four graphical interfaces. Coding-client checks used temporary settings and a local relay to keep the assigned key out of those clients. LibreChat used its configured SIU endpoint.

## API routes

Each route returned text and a structured function call with streaming both off and on. We checked the function name and JSON argument without executing the proposed action.

| Endpoint | Text | Streamed text | Function call | Streamed function call |
| --- | --- | --- | --- | --- |
| `POST /v1/chat/completions` | Pass | Pass | Pass | Pass |
| `POST /v1/messages` | Pass | Pass | Pass | Pass |
| `POST /v1/responses` | Pass | Pass | Pass | Pass |

These were short requests. Check multi-turn behavior, edits and tool permissions in a disposable project before using an agent for coursework.

## Limits observed

- The gateway reported 131,072 context tokens. Input, history and output share the window. A 4,096-token response budget is a starting point.
- The test key allowed one active generation. An overlapping request returned HTTP 429 and succeeded after the first request finished.
- The model list also included `Qwen3.8-27B-128K`, which returned HTTP 400 when called. See its [availability check](model-guides/qwen38-27b-128k.md) before relying on that ID.
