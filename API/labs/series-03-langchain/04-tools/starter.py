"""Lab 04. Validate a proposed tool call before one read-only lookup."""

from pathlib import Path

from langchain_core.messages import AIMessage
from pydantic import ValidationError

from planner.catalog import PrerequisiteInput, check_prerequisite
from planner.chains import fixture
from planner.gateway import chat


def proposal(data, live):
    if live:
        client = chat().bind_tools([check_prerequisite], tool_choice="check_prerequisite")
        return client.invoke(data["question"])
    return AIMessage(content="", tool_calls=[{
        "name": "check_prerequisite", "args": data["reply"], "id": "fixture"
    }])


def matches_request(proposed, expected):
    """Changing the argument types and changing the student's facts are distinct risks."""
    # TODO: Validate proposed with PrerequisiteInput, convert to a dict,
    # then compare with the exact course and completed list in expected.
    return False


def dispatch(message, expected):
    if message.invalid_tool_calls or len(message.tool_calls) != 1:
        raise ValueError("Expected exactly one well-formed call.")
    call = message.tool_calls[0]
    if call["name"] != check_prerequisite.name:
        raise ValueError("Unknown tool.")
    if not matches_request(call["args"], expected):
        raise ValueError("The proposal differs from the request. No lookup.")
    return check_prerequisite.invoke(call["args"])


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    data = fixture(__file__, case)
    online = live and case != "error"
    message = proposal(data, online)
    result = {
        "Source": "Qwen4 native tool call" if online else "Offline tool fixture",
        "Requested": data["request"]["course"],
        "Completed": ", ".join(data["request"]["completed"]),
        "Tool calls proposed": str(len(message.tool_calls)),
    }
    try:
        check = dispatch(message, data["request"])
    except ValidationError:
        return {**result, "Error": "Invalid arguments. Use a course and a list of completed codes."}
    except ValueError as exc:
        return {**result, "Error": str(exc)}
    return {
        **result, "Tool": check_prerequisite.name,
        "Decision": "Eligible" if check["eligible"] else "Blocked",
        "Missing": ", ".join(check["missing"]) or "None",
    }
