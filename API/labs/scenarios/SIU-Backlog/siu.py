"""Private terminal connection to the SIU AI API Gateway."""
from getpass import getpass, GetPassWarning
import os
import sys
import warnings

MODEL = "Qwen4-35B-A3B-128K"
BASE_URL = "https://api.cs.siu.edu/v1"


def private_key():
    key = os.getenv("SIU_AI_KEY", "").strip()
    if not key:
        if not sys.stdin.isatty():
            raise SystemExit("Use an interactive terminal for private key entry.")
        with warnings.catch_warnings():
            warnings.simplefilter("error", GetPassWarning)
            try:
                key = getpass("SIU API key (hidden): ").strip()
            except (GetPassWarning, EOFError):
                raise SystemExit("No private prompt available. No request sent.") from None
    if not key or not key.isascii() or any(c.isspace() for c in key):
        raise SystemExit("Missing or invalid key. No request sent.")
    return key


def connect():
    try:
        import httpx
        from openai import OpenAI
    except ImportError:
        raise SystemExit("Missing gateway packages. Install requirements.txt with this project's Python.") from None
    # The end point is fixed. No automatic retry, proxy or redirect.
    return OpenAI(api_key=private_key(), base_url=BASE_URL, timeout=60,
                  max_retries=0, http_client=httpx.Client(trust_env=False,
                                                         follow_redirects=False))


def failure(error):
    status = getattr(error, "status_code", 0)
    if status in (401, 403):
        return "Access denied. Check the private key and model access."
    if status == 429:
        return "Rate limited. Stop here and try later."
    return "No usable response. Check campus or VPN access and model status."


def ask(client, question):
    reply = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": question}],
        reasoning_effort="low",
        max_tokens=1024,
        temperature=0,
    )
    if not reply.choices or reply.choices[0].finish_reason != "stop":
        raise ValueError("Incomplete answer.")
    text = reply.choices[0].message.content
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Empty answer.")
    return text.strip()


if __name__ == "__main__":
    try:
        with connect() as client:
            ids = [item.id for item in client.models.list()]
    except Exception as error:
        raise SystemExit(failure(error)) from None
    if MODEL not in ids:
        raise SystemExit("This key cannot see " + MODEL)
    print("Available:", MODEL)
