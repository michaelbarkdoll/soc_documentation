"""Reusable building blocks for the first six labs."""

import json
from pathlib import Path

from langchain_core.document_loaders import BaseLoader
from langchain_core.documents import Document
from langchain_core.language_models.fake_chat_models import FakeListChatModel

from planner import gateway


def fixture(module, case):
    """Resolve teaching data relative to the lab, even when the terminal moves."""
    if case not in ("normal", "change", "error"):
        raise ValueError("Use normal, change or error.")
    path = Path(module).with_name("data") / "cases.json"
    return json.loads(path.read_text(encoding="utf-8"))[case]


def model(live, reply):
    """The offline chat model reads a script. It cannot generate a new answer."""
    return gateway.chat() if live else FakeListChatModel(responses=[reply])


class CatalogLoader(BaseLoader):
    """Load one document per section of a small fictional course bulletin."""

    def __init__(self, path: Path):
        self.path = path

    def lazy_load(self):
        source = "data/" + self.path.name
        sections = self.path.read_text(encoding="utf-8").strip().split("\n## ")
        seen = set()
        for section in sections:
            header, _, body = section.removeprefix("## ").partition("\n")
            course, _, title = header.partition(" | ")
            if not course or not title or not body.strip() or course in seen:
                raise ValueError("Each source needs a unique course, title and body.")
            seen.add(course)
            yield Document(
                page_content=body.strip(),
                metadata={"source": source, "course": course, "title": title},
            )
