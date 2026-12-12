"""Lab 01. Connect a course request to a LangChain chat model."""

from pathlib import Path
import re

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser

from planner.catalog import COURSES
from planner.chains import fixture, model


def names_course(answer, course):
    """Check every course identifier against this request."""
    # TODO: Find complete course codes with re.findall.
    # Require at least one and reject any different code.
    return False


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    example = fixture(__file__, case)
    course = example["course"]
    row = COURSES.get(course)
    if row is None:
        return {
            "Course": course, "Lookup": "No match", "Chat calls": "0",
            "Error": "Unknown course. Check the fictional catalog first.",
        }

    # gateway.chat() configures ChatOpenAI using the SIU quickstart pattern.
    client = model(live, example["reply"])
    messages = [
        SystemMessage("Explain one fictional course in one short sentence. "
                      "Use the supplied facts and include the course code."),
        HumanMessage(f"{course} | {row['title']} | {row['description']}"),
    ]
    answer = (client | StrOutputParser()).invoke(messages).strip()
    result = {
        "Course": course,
        "Title": row["title"],
        "Client": type(client).__name__,
        "Answer": answer,
        "Code check": "Match" if names_course(answer, course) else "Review",
    }
    if result["Code check"] == "Review":
        result["Error"] = "Check the code in the answer before sharing."
    return result
