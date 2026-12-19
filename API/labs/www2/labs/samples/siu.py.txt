"""SIU connection settings. Run this file to check model access."""
from getpass import getpass, GetPassWarning
import os
import sys
import warnings

from openai import APIError, OpenAI

MODEL = "Qwen4-35B-A3B-128K"


def connect():
    key = os.getenv("SIU_AI_KEY", "").strip()
    if not key:
        if not sys.stdin.isatty():
            raise SystemExit("Open an interactive terminal to enter the key.")
        with warnings.catch_warnings():
            warnings.simplefilter("error", GetPassWarning)
            try:
                key = getpass("SIU API key (hidden): ").strip()
            except (GetPassWarning, EOFError):
                raise SystemExit("Private input unavailable. No request sent.") from None
    if not key:
        raise SystemExit("No key supplied. No request sent.")
    return OpenAI(
        base_url="https://api.cs.siu.edu/v1",
        api_key=key,
        timeout=45,
        max_retries=0,
    )


if __name__ == "__main__":
    client = connect()
    try:
        catalog = client.models.list()
    except APIError as error:
        raise SystemExit("Catalog request failed: " + type(error).__name__) from None

    names = [model.id for model in catalog.data]
    if MODEL not in names:
        raise SystemExit("SIU replied, but this key cannot see " + MODEL)
    print("Available:", MODEL)
