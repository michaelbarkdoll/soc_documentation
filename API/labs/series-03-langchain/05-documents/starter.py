"""Lab 05. Label catalog excerpts and carry the source through splitting."""

from pathlib import Path

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter

from planner.chains import CatalogLoader, fixture, model


def split_sources(documents, size):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size, chunk_overlap=0, add_start_index=True
    )
    chunks = splitter.split_documents(documents)
    for chunk in chunks:
        meta = chunk.metadata
        # TODO: Append @ and this chunk's start_index to the course code.
        meta["id"] = meta["course"]
    return chunks


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    data = fixture(__file__, case)
    path = Path(__file__).with_name("data") / data["source"]
    try:
        documents = CatalogLoader(path).load()
    except ValueError as exc:
        return {
            "Source": "data/" + path.name, "Load": "Stopped",
            "Chat calls": "0", "Error": str(exc),
        }
    chunks = split_sources(documents, data["size"])
    selected = [chunk for chunk in chunks if chunk.metadata["course"] == data["course"]]
    first = selected[0]
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Classify this excerpt. Return only one label. "
                   "Choose SQL, PYTHON, DESIGN or OTHER."),
        ("human", "{text}"),
    ])
    client = model(live, data["reply"])
    label = (prompt | client | StrOutputParser()).invoke({"text": first.page_content})
    label = label.strip().upper()
    result = {
        "Documents": str(len(documents)),
        "Size limit": f"{data['size']} characters",
        "Source": first.metadata["source"],
        "Course chunks": str(len(selected)),
        "IDs": ", ".join(c.metadata["id"] for c in selected),
        "First excerpt": first.page_content.replace("\n", " "),
        "Topic": label if label in {"SQL", "PYTHON", "DESIGN", "OTHER"} else "Review",
    }
    if result["Topic"] != "SQL":
        result["Error"] = "Check the topic against the first SQL sentence."
    return result
