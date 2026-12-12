"""Read the small known formats in sources/. This is not a general web crawler."""
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class MainText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.inside = False
        self.words = []

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.inside = True

    def handle_endtag(self, tag):
        if tag == "main":
            self.inside = False

    def handle_data(self, text):
        if self.inside:
            self.words.append(text)


def extract(path):
    if path.suffix == ".html":
        parser = MainText()
        parser.feed(path.read_text(encoding="utf-8"))
        raw = " ".join(parser.words)
    elif path.suffix == ".md":
        raw = path.read_text(encoding="utf-8").split("\n\n")[1]
    elif path.suffix == ".pdf":
        from pypdf import PdfReader
        # This one-page text PDF has a known section heading. Stop on format drift.
        raw = " ".join(PdfReader(path).pages[0].extract_text().split())
        raw = raw.partition("Reservations and key pickup")[2]
    else:
        raise ValueError("Unknown source format.")
    text = " ".join(raw.split())
    if not text:
        raise ValueError(f"Missing text in {path.name}. Check the source layout.")
    return text


def handbook(revision=1, *, staff=False, label=None):
    """Each record is one short section. The stable source survives a revision."""
    if revision not in (1, 2):
        raise ValueError("Choose revision 1 or 2.")
    records = {}
    for item in read("manifest.json"):
        if revision not in item["revisions"] or (not staff and item["access"] != "public"):
            continue
        source, version = item["source"], item["version"]
        key = f"{source}@{version}"
        if label is not None and label(source, version) != key:
            raise ValueError("Keep the source ID, @ sign and integer version together.")
        if key in records or any(r["source"] == source for r in records.values()):
            raise ValueError("Each active source needs a single version.")
        path = HERE / "sources" / item["file"]
        text = extract(path)
        records[key] = {"id": key, "source": source, "version": version,
                        "path": "campus/sources/" + item["file"], "locator": item["locator"],
                        "access": item["access"], "text": text, "sha256": digest(text)}
    return records


def chunks(text, size, overlap, stride=None):
    """Use zero-based internal offsets, stopping once the last word is included."""
    step = stride(size, overlap) if stride else size - overlap
    if not 0 <= overlap < size or step != size - overlap:
        raise ValueError("Use size minus overlap, with 0 <= overlap < size.")
    words = text.split()
    result = []
    for start in range(0, len(words), step):
        end = min(len(words), start + size)
        result.append({"start": start + 1, "end": end, "text": " ".join(words[start:end])})
        if end == len(words):
            break
    return result
