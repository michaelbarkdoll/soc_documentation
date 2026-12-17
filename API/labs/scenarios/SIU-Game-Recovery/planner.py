"""LangChain gives Qwen4 only the tools offered at this decision."""
from pathlib import Path
from typing import Literal
from hashlib import sha256
import json
from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
import httpx
from siu import BASE_URL, MODEL, private_key

TARGET = {"build": "practice"}
ROOT = Path(__file__).resolve().parent


def make_tools(lab):
    @tool
    def read_log(build: Literal["practice"]) -> str:
        """Read the short game boot log for this build."""
        return lab.log()

    @tool
    def read_settings(build: Literal["practice"]) -> str:
        """Read only the display and controller settings."""
        return lab.settings()

    @tool
    def inspect_input(build: Literal["practice"]) -> str:
        """Inspect the line that decides whether the pad can send Start."""
        return lab.input_line()

    @tool
    def check_effect(build: Literal["practice"]) -> str:
        """Check the build for the menu glow resource. No edit."""
        return lab.effect()

    @tool
    def retest(build: Literal["practice"]) -> str:
        """Repeat the two predefined tests on the unchanged build."""
        return lab.summary(lab.test())

    @tool
    def try_preset(build: Literal["practice"]) -> str:
        """Request Sam's compatibility preset. Requires human approval."""
        return lab.edit("try_preset")

    @tool
    def disable_glow(build: Literal["practice"]) -> str:
        """Request only the removal of menu glow. Requires human approval."""
        return lab.edit("disable_glow")

    @tool
    def restore(build: Literal["practice"]) -> str:
        """Restore the original snapshot and verify it."""
        return lab.restore()

    actions = [read_log, read_settings, inspect_input, check_effect, retest,
               try_preset, disable_glow, restore]
    return {action.name: action for action in actions}


def model():
    return ChatOpenAI(
        base_url=BASE_URL, api_key=private_key(), model=MODEL,
        use_responses_api=False, temperature=0, reasoning_effort="low",
        max_tokens=1024, timeout=60, max_retries=0,
        http_client=httpx.Client(follow_redirects=False, trust_env=False, timeout=60),
    )


def request(notes, options, goal):
    return (
        "You are testing a fictional game called Firefly Relay. The menu must open "
        "and the controller must send Start. Use one listed tool with the required argument build set to practice. "
        "Choose the next useful action from the evidence. Do not claim success.\n"
        + "Observed: " + " | ".join(notes)
        + "\nOptions: " + ", ".join(options) + "\nTask: " + goal
    )


def choose(client, tools, options, prompt):
    if client is None:
        records = json.loads((ROOT / "decisions.json").read_text(encoding="utf-8"))
        key = sha256(prompt.encode()).hexdigest()
        if key not in records or records[key]["request"] != prompt:
            raise ValueError("No matching replay. Check your rule or use the supplied example.")
        reply = AIMessage(content="", tool_calls=[{"id": "local", "name": records[key]["action"],
                                                 "args": TARGET, "type": "tool_call"}])
    else:
        offered = [tools[name] for name in options]
        reply = client.bind_tools(offered, tool_choice="required").invoke(prompt)
    if len(reply.tool_calls) != 1 or reply.invalid_tool_calls:
        raise ValueError("No single valid tool request. Stop for review.")
    call = reply.tool_calls[0]
    if call["name"] not in options or call["args"] != TARGET:
        raise ValueError("Action outside this step. Stop for review.")
    return call["name"]
