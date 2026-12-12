"""Lab 03. Turn a chat reply into a validated planning request."""

from pathlib import Path
from typing import Literal

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, ConfigDict, Field, ValidationError

from planner.chains import fixture, model


class CourseRequest(BaseModel):
    # TODO: Reject automatic type conversions and unexpected keys.
    model_config = ConfigDict()
    course: str = Field(pattern=r"^[A-Z]{2,5}[0-9]{3}$")
    term: Literal["fall", "spring"]
    # TODO: Set an inclusive credit range of 1 through 18.
    max_credits: int


def parse_request(raw):
    return CourseRequest.model_validate_json(raw)


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    data = fixture(__file__, case)
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Extract a request. Return only a JSON object with course "
                   "(uppercase code), term (fall or spring, lowercase), and "
                   "max_credits (a JSON integer). No other keys or Markdown."),
        ("human", "{question}"),
    ])
    # A malformed fixture makes the error exercise reproducible.
    client = model(live and case != "error", data["reply"])
    raw = (prompt | client | StrOutputParser()).invoke(data)
    result = {"Question": data["question"], "Client": type(client).__name__}
    try:
        request = parse_request(raw)
    except ValidationError as exc:
        reason = exc.errors(include_input=False, include_url=False)[0]
        field = ".".join(map(str, reason["loc"])) or "document"
        return {**result, "Validation": "Rejected",
                "Error": f"{field} failed {reason['type']}. Check the JSON type and value."}
    result.update({
        "Course": request.course,
        "Term": request.term,
        "Credit limit": str(request.max_credits),
        "Validation": "Accepted",
    })
    # This checks the extraction against a labeled exercise, not student eligibility.
    if request.model_dump() != data["expected"]:
        result["Error"] = "The types passed but a value disagrees with the question."
    return result
