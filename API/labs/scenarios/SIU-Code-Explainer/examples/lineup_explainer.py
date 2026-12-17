from pathlib import Path
from time import perf_counter
from openai import APIError
from siu import MODEL, connect

program = Path("lineup.py").read_text(encoding="utf-8-sig")
question = (
    "What order will these people appear in? Explain why. "
    "Does this preserve the first arrival of each person? "
    "Suggest one example that would reveal a mistake.\n\n"
    + program
)
print(question)

if input("Send this message to Qwen4 through the SIU gateway? [y/N] ").strip().lower() != "y":
    raise SystemExit("Stopped. No request sent.")

client = connect()
start = perf_counter()
try:
    reply = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": question}],
        reasoning_effort="low",
        max_tokens=1024,
    )
except APIError as error:
    raise SystemExit("Chat request failed: " + type(error).__name__) from None

elapsed = perf_counter() - start
choice = reply.choices[0]
print("Finished:", choice.finish_reason)
print("Seconds:", round(elapsed, 2))
if reply.usage:
    print("Total tokens:", reply.usage.total_tokens)
if not choice.message.content:
    raise SystemExit("Qwen4 returned no explanation. Check the finish reason.")
print("Qwen4 explanation:")
print(choice.message.content)
