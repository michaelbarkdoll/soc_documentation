# Gateway reference collection

These short teaching passages paraphrase the linked SIU guide. The source IDs are stable under edits within a paragraph. Adding a paragraph changes later IDs in that section.

## A · Network access

[Connect to the gateway](https://soc.siu.edu/resources/ai-api-gateway.php#get-ready-and-discover-the-model)

To use the gateway from home or another off-campus location, connect to the SIU VPN first. Users on the campus network can connect directly.

Request an individual API key from the department. Which models you can access and how many requests you can make depend on your key.

## B · Model discovery

[List available models](https://soc.siu.edu/resources/ai-api-gateway.php#list-the-models-your-key-can-use)

Send GET /v1/models to list the models available to your key. Copy an exact model ID from the response, including capitalization.

Most OpenAI-compatible clients use https://api.cs.siu.edu/v1 as the base URL. A client that appends its own version prefix needs a different setting.

## C · Qwen4

[Choose a reasoning effort](https://soc.siu.edu/resources/ai-api-gateway.php#qwen4-reasoning)

Qwen4-35B-A3B-128K supports low, high and xhigh for reasoning effort on Chat Completions. The gateway rejects medium with HTTP 400.

The Qwen4 context window holds 131,072 tokens across the prompt, history and answer. A suggested starting budget for output is 4,096 tokens.

## D · Browser chat

[Use LibreChat](https://soc.siu.edu/resources/ai-api-gateway.php#librechat-web-interface)

Sign in with your LibreChat account password. Choose the SIU LibreChat endpoint and enter your API key through Set API Key.

For a first Qwen4 message in LibreChat, choose Low in the Thinking menu. Extra High corresponds to xhigh when that option is available.

## E · Common errors

[Resolve connection errors](https://soc.siu.edu/resources/ai-api-gateway.php#troubleshooting-1)

HTTP 429 can indicate overlapping requests, a rate limit or an exhausted budget. Let any active request finish before retrying.

For HTTP 401 or 403, check the key for stray spaces and confirm that you have permission to use the selected model. Keep the key out of support requests.

## F · Credentials

[Handle the key safely](https://soc.siu.edu/resources/ai-api-gateway.php#security-and-responsible-use)

If a key leaks or was exposed in a public repository, revoke and replace it. Keep the replacement key out of source code and screenshots.

Store the key in a local environment variable or the application's credential field. Exclude private .env files from Git.
