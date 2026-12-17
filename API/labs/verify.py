"""Compare the current labs with the www2 release and run offline starter checks."""
from hashlib import sha256
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import subprocess
import sys
from urllib.parse import urljoin
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
DOWNLOADS = ROOT.parent / "downloads"
PROJECTS = ROOT / "scenarios"
SITE = ROOT / "www2"
BASE = "https://www2.cs.siu.edu/~mbarkdoll/"
DIRECTORY = BASE + "ai-labs/"
SERIES = ("labs/", "n8n/labs/", "lang-ai-agents/labs/", "mlops/labs/")

# Expected observations from the starters, including the problems students fix.
CASES = [
    ("Code-Explainer", ["route.py"], "main.py"),
    ("Backlog", ["classify.py"], "My print job says Paused."),
    ("Ticket-Router", ["check_project.py", "examples/with-policy.json"], "PASS · wires"),
    ("Game-Recovery", ["sandbox.py"], "Original: Menu FAIL, controller PASS"),
    ("Campus-Assistant", ["assistant.py"], "R1 | active |"),
    ("Assistant-Tests", ["evaluate.py"], "Selected: P1 P2 Q1 Q2 Q3 Q4 Q5 Q6"),
    ("Service-Desk", ["service.py"], "Within 4 seconds: 2 of 6"),
    ("Ticket-Adapter", ["adapt.py"], "Overlap | threads 1, 2, 3"),
]


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def public_url(path):
    name = path.relative_to(SITE).as_posix()
    # The introductory series predates the other folders in this checkout.
    if not name.startswith(("ai-labs/", *SERIES[1:])):
        name = "labs/" + name
    return BASE + name.removesuffix("index.html")


class PageLinks(HTMLParser):
    def __init__(self, url):
        super().__init__()
        self.url = url
        self.links = []
        self.breadcrumb = []
        self.footer = []
        self.section = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("aria-label") == "Breadcrumb":
            self.section = self.breadcrumb
        elif tag == "footer":
            self.section = self.footer
        target = attrs.get("href") or attrs.get("src")
        if target:
            dest = urljoin(self.url, target)
            if tag == "a" and self.section is not None:
                self.section.append(dest)
            if dest.startswith(BASE):
                path = dest.split("#", 1)[0].split("?", 1)[0]
                self.links.append(path.removesuffix("index.html"))

    def handle_endtag(self, tag):
        if tag == "footer" or (tag == "ol" and self.section is self.breadcrumb):
            self.section = None


def verify_navigation(paths):
    site = {public_url(path): path for path in paths}
    homes = [BASE + series for series in SERIES]
    require(len(site) == len(paths) and DIRECTORY in site, "Check the directory mapping.")
    downloads = set()
    pages = 0
    for url, path in site.items():
        if path.suffix != ".html":
            continue
        page = PageLinks(url)
        page.feed(path.read_text(encoding="utf-8"))
        page.close()
        for link in page.links:
            require(link in site, f"Missing target on {url}: {link}")
            if link.endswith(".zip"):
                downloads.add(link)
        if url == DIRECTORY:
            require([link for link in page.links if link in homes] == homes,
                    "Check the four series links and their order.")
            require("https://api.cs.siu.edu/soc/status" in page.footer, "Missing model status link.")
        else:
            home = next(h for h in homes if url.startswith(h))
            expected = [DIRECTORY] if url == home else [DIRECTORY, home]
            require(page.breadcrumb[:len(expected)] == expected, f"Check breadcrumbs on {url}")
            if url not in (BASE + "labs/projects/scenario-3/game/",
                           BASE + "labs/projects/scenario-3/example-comparison.html"):
                require(page.footer[:len(expected)] == expected, f"Check footer on {url}")
        pages += 1
    require(downloads == {url for url in site if url.endswith(".zip")}, "Unlinked ZIP file.")
    for link in sorted(downloads):
        with ZipFile(site[link]) as archive:
            require("START-HERE.html" in archive.namelist() and archive.testzip() is None,
                    f"Check the start page and integrity of {link}")
    print(f"Verified navigation on {pages} pages and {len(downloads)} linked ZIPs.")


def verify_site():
    entries = (ROOT / "www2.sha256").read_text(encoding="ascii").splitlines()
    expected = {}
    for line in entries:
        digest, name = line.split("  ", 1)
        require(name not in expected, f"Duplicate manifest entry: {name}")
        expected[name] = digest
    files = {p.relative_to(ROOT).as_posix(): p for p in SITE.rglob("*") if p.is_file()}
    require(len(files) == 408 and files.keys() == expected.keys(),
            f"Check the site inventory: {files.keys() ^ expected.keys()}")
    for name, path in files.items():
        require(sha256(path.read_bytes()).hexdigest() == expected[name], f"Changed: {name}")
    print(f"{len(files)} site files match the release manifest.")
    verify_navigation(files.values())


def verify_project(number, name):
    folder = PROJECTS / ("SIU-" + name)
    filename = folder.name + ".zip"
    web = SITE if number == 0 else SITE / "projects"
    archive = DOWNLOADS / filename
    require(archive.read_bytes() == (web / "downloads" / filename).read_bytes(),
            f"{filename} differs from the website ZIP.")
    with ZipFile(archive) as z:
        names = z.namelist()
        require("START-HERE.html" in names and len(names) == len(set(names)),
                f"Check the file list in {filename}.")
        files = {p.relative_to(folder).as_posix(): p for p in folder.rglob("*")
                 if p.is_file() and "__pycache__" not in p.parts}
        require(set(names) == files.keys(),
                f"Project and ZIP differ for {name}: {set(names) ^ files.keys()}")
        for member, path in files.items():
            require(z.read(member) == path.read_bytes(), f"Changed: {path}")
            if member.endswith(".json"):
                json.loads(path.read_bytes())
            elif member.endswith(".py"):
                compile(path.read_bytes(), str(path), "exec")
    return folder


def main():
    verify_site()
    names = {"SIU-" + name + ".zip" for name, _, _ in CASES}
    require({p.name for p in DOWNLOADS.glob("*.zip")} == names, "Check the eight ZIP names.")
    env = {k: v for k, v in os.environ.items() if k.upper() in
           {"PATH", "SYSTEMROOT", "TEMP", "TMP", "TMPDIR", "WINDIR", "LANG", "HOME",
            "USERPROFILE", "HOMEDRIVE", "HOMEPATH", "PATHEXT", "COMSPEC"}}
    for number, (name, args, expected) in enumerate(CASES):
        folder = verify_project(number, name)
        result = subprocess.run([sys.executable, "-B", "-X", "utf8", *args],
                                cwd=folder, env=env, timeout=40, check=True,
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                encoding="utf-8")
        require(expected in result.stdout, f"Scenario {number} expected {expected!r}.")
        print(f"Scenario {number} ({name}) passed ZIP, source and starter checks.")


if __name__ == "__main__":
    main()
