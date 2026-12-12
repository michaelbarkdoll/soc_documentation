# Qwen4 settings for Cline, Kilo Code and LibreChat

Connect to the SIU campus network or VPN. Confirm that `GET /v1/models` lists
`Qwen4-35B-A3B-128K` for your assigned key. See the [gateway guide](../README.md)
for discovery and troubleshooting.

| Setting | Cline | Kilo Code |
| --- | --- | --- |
| Provider | OpenAI Compatible | Custom provider → OpenAI Compatible |
| Custom provider ID | Not needed | `siu` |
| Base URL | `https://api.cs.siu.edu/v1` | `https://api.cs.siu.edu/v1` |
| Model ID | `Qwen4-35B-A3B-128K` | `Qwen4-35B-A3B-128K` |
| Context window | `131072` | `131072` |
| Suggested output budget | `4096` | `4096` |

Enter your assigned key only in the provider's API key field. If Kilo does not
show the token fields, merge this fragment into the `models` object for the
`siu` provider in your user `kilo.jsonc` file. Keep any other model settings.

```json
{
  "Qwen4-35B-A3B-128K": {
    "limit": {
      "context": 131072,
      "output": 4096
    }
  }
}
```

## Reasoning effort

The SIU Qwen4 Chat Completions API accepts `low`, `high` and `xhigh` for
`reasoning_effort`. Start with `low` or omit the field. The value `medium`
can cause HTTP 400. Individual clients may show only a subset of these options.

## SIU LibreChat

1. Sign in to [SIU LibreChat](https://chat.cs.siu.edu/) with your LibreChat account.
2. Open **Select a model** and select **SIU LibreChat**. Use **Set API Key** beside the endpoint if needed.
3. Choose **Qwen4-35B-A3B-128K** and set **Thinking** to **Low**. Use **Extra High** for `xhigh` if available.

Try “Reply with the word ready.” Keep automatic command approval disabled in coding clients and review proposed changes first.
