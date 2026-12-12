"""Small shared pieces for the six LangGraph exercises."""

from operator import add
from typing import Annotated
from typing_extensions import TypedDict

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langgraph.graph import END, START, StateGraph

from planner.catalog import check_prerequisite
from planner.chains import model


def draft(live: bool, reply: str, task: str, facts: str) -> str:
    """Send only synthetic facts. This string never selects a graph edge."""
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Write one plain English sentence of at most 25 words. "
                   "Use only the fictional facts provided. Never claim enrollment."),
        ("human", "{task}\nFacts: {facts}"),
    ])
    chain = prompt | model(live, reply) | StrOutputParser()
    return chain.invoke({"task": task, "facts": facts}).strip()


def evaluate(course: str, completed: list[str]) -> tuple[str, str]:
    """The catalog, independent of the draft, owns the decision."""
    try:
        answer = check_prerequisite.invoke({"course": course, "completed": completed})
    except ValueError:
        return "unknown", "unverified"
    if answer["eligible"]:
        return "eligible", "none"
    return "blocked", ", ".join(answer["missing"])


def thread(name: str) -> dict:
    return {"configurable": {"thread_id": name}, "recursion_limit": 16}


class Memory(TypedDict, total=False):
    completed: list[str]
    course: str
    decision: str
    missing: str
    history: Annotated[list[str], add]  # Append new events rather than replacing old ones.


def memory_graph(saver):
    """Save a record on the first invocation and use it on a later invocation."""
    def consult(state: Memory) -> dict:
        if "course" not in state:
            return {"history": ["saved"]}
        decision, missing = evaluate(state["course"], state["completed"])
        return {"decision": decision, "missing": missing,
                "history": [f"{state['course']} {decision}"]}

    builder = StateGraph(Memory)
    builder.add_node("consult", consult)
    builder.add_edge(START, "consult")
    builder.add_edge("consult", END)
    return builder.compile(checkpointer=saver)
