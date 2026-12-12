"""A fictional teaching catalog. No registration or student records."""
from typing import Annotated
from langchain_core.tools import tool
from pydantic import BaseModel, ConfigDict, Field, StrictStr


def course(title, prereq, description, credits=3):
    return dict(title=title, prereq=prereq, description=description, credits=credits)


COURSES = {
    "CS101": course("Python Foundations", None, "Write programs with loops, functions and lists."),
    "CS201": course("Data Structures", "CS101", "Implement stacks, queues and trees in Python."),
    "CS210": course("Databases", "CS101", "Use SQL joins and design relational database tables."),
    "CS301": course("Algorithms", "CS201", "Compare shortest path algorithms and analyze time complexity."),
    "CS320": course("Data Visualization", "CS210", "Turn stored data into readable charts and dashboards."),
    "ART100": course("Digital Design", None, "Explore color and typography in digital compositions.")
}


class PrerequisiteInput(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    course: StrictStr
    completed: Annotated[list[StrictStr], Field(max_length=len(COURSES))]


@tool(args_schema=PrerequisiteInput)
def check_prerequisite(course: str, completed: list[str]) -> dict:
    """Check a fictional course against completed course IDs. No registration occurs."""
    if course not in COURSES:
        raise ValueError("Unknown course ID")
    if any(code not in COURSES for code in completed):
        raise ValueError("Unknown completed course ID")
    if len(completed) != len(set(completed)):
        raise ValueError("Duplicate completed course ID")
    required = COURSES[course]["prereq"]
    missing = [required] if required and required not in completed else []
    return {"course": course, "eligible": not missing, "missing": missing}
