"""Lab 02. Compare role-separated templates, whole replies and streams."""

from pathlib import Path

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from planner.catalog import COURSES
from planner.chains import fixture, model


PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Use only this fictional catalog record. Include the course code. {style}"),
    ("human", "What will I learn in {course}? {title}. {description}"),
])


def collect(stream):
    """Count nonempty text pieces and reconstruct the answer in arrival order."""
    # TODO: Keep all nonempty pieces, count them and join without a separator.
    pieces = [piece for piece in stream if piece]
    return len(pieces[:1]), "".join(pieces[:1])


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    data = fixture(__file__, case)
    row = COURSES[data["course"]]
    fields = {"style": data["style"], "course": data["course"],
              "title": row["title"], "description": row["description"]}
    messages = PROMPT.invoke(fields).to_messages()
    client = model(live and case != "error", data["reply"])
    chain = PROMPT | client | StrOutputParser()
    # Compare against a second offline replay. Keep live use to a single stream.
    whole = None if live else chain.invoke(fields)
    count, text = collect(chain.stream(fields))
    result = {
        "Roles": " then ".join(message.type for message in messages),
        "Style": data["style"],
        "Question": messages[1].content.partition("?")[0] + "?",
        "Text pieces": str(count),
        "Stream": text if text.strip() else "(blank)",
        "Comparison": "Live stream only" if live else
                      "Same as invoke" if whole == text and text.strip() else "Review",
    }
    if not text.strip():
        result["Error"] = "Only whitespace arrived. Check for a blank stream."
    return result
