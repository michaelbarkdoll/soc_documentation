"""Lab 04. Evaluate generated SQL on fictional, read-only enrollment data.

Only a bounded SELECT over the supplied sections table may run. Students can
inspect and edit a proposed statement in the # sql exercise mode.
"""

import csv
from contextlib import closing
from math import isfinite
from pathlib import Path
import re
import sqlite3

TITLE = "Ask your database"
LABEL = "Ask about fictional sections or paste SQL under a # sql line"
DEFAULT = ("Which three CS courses had the highest total enrollment in Fall 2025? "
           "Return course code and total enrollment across sections, largest first.")
BY_SEATS = ("How many open seats does each CS course have in Spring 2026? "
            "Return course code and total open seats across sections, in course code order.")
BY_TERM = ("How many CS enrollments were there in each term? "
           "Return term and total enrollment in alphabetical order by term.")
PROMPTS = [BY_SEATS, BY_TERM,
           "# sql\nSELECT course, enrollment FROM sections WHERE term = 'Fall 2025' "
           "ORDER BY enrollment DESC LIMIT 3"]
SCHEMA = """CREATE TABLE sections (
    course TEXT, title TEXT, term TEXT, section TEXT,
    enrollment INTEGER, capacity INTEGER,
    PRIMARY KEY(course, term, section)
)"""
BRIEF = (
    "Write a single SQLite SELECT query with no commentary, markdown or comments. "
    "Only use the sections table below. Each row represents one section. "
    "The course field contains codes such as CS101 and MATH101. "
    "Restrict CS courses with course LIKE 'CS%'. "
    "The term strings are exactly 'Fall 2025' and 'Spring 2026'. "
    "Open seats = capacity - enrollment. Use only SUM, MIN, MAX, AVG, COUNT or ROUND "
    "as functions. Return just the requested columns in the requested order. "
    "Name calculated columns explicitly. If impossible, return UNSUPPORTED.\n" + SCHEMA
)
# Use canned SQL only in offline mode. Check returned values, never SQL wording.
EXAMPLES = {
    DEFAULT: (
        """SELECT course, SUM(enrollment) AS total
FROM sections
WHERE term = 'Fall 2025' AND course LIKE 'CS%'
GROUP BY course
ORDER BY total DESC, course
LIMIT 3""",
        [("CS101", 49), ("CS201", 42), ("CS240", 37)],
    ),
    BY_SEATS: (
        """SELECT course, SUM(capacity - enrollment) AS open_seats
FROM sections
WHERE term = 'Spring 2026' AND course LIKE 'CS%'
GROUP BY course
ORDER BY course""",
        [("CS101", 1), ("CS201", 15), ("CS240", 2), ("CS330", 4), ("CS420", 3)],
    ),
    BY_TERM: (
        """SELECT term, SUM(enrollment) AS total
FROM sections
WHERE course LIKE 'CS%'
GROUP BY term
ORDER BY term""",
        [("Fall 2025", 170), ("Spring 2026", 148)],
    ),
}
FUNCTIONS = {"sum", "min", "max", "avg", "count", "round", "like", "glob"}
MAX_ROWS = 15
MAX_SQL = 1200


def authorize(action, name, column, schema, origin):
    if action == sqlite3.SQLITE_SELECT:
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_READ and name == "sections":
        # SQLite can omit the database name on column-free COUNT(*) scans.
        if schema == "main" or (schema is None and column == ""):
            return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_FUNCTION and (column or "").lower() in FUNCTIONS:
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def fixture():
    """Build a private database, then enable all guards before returning it."""
    path = Path(__file__).with_name("sections.csv")
    with path.open(encoding="utf-8-sig", newline="") as source:
        records = list(csv.DictReader(source))
    db = sqlite3.connect(":memory:")
    try:
        db.execute(SCHEMA)
        db.executemany(
            """INSERT INTO sections VALUES
            (:course, :title, :term, :section, :enrollment, :capacity)""", records)
        db.commit()
        db.execute("PRAGMA query_only = ON")
        db.set_authorizer(authorize)
        return db
    except Exception:
        db.close()
        raise


def clean(proposal):
    query = proposal.strip()
    wrapped = re.fullmatch(r"\x60{3}(?:sqlite|sql)?\s*(.*?)\s*\x60{3}", query, re.I | re.S)
    if wrapped:
        query = wrapped.group(1)
    query = query.removesuffix(";").strip()
    if len(query) > MAX_SQL or not re.match(r"SELECT\b", query, re.I):
        raise ValueError("Supply one SELECT of at most 1,200 characters.")
    if any(part in query for part in ("\x00", ";", "--", "/*")):
        raise ValueError("Use one statement with no SQL comments.")
    if not re.search(r"\bFROM\s+[\x22\x60\[]?sections\b", query, re.I):
        raise ValueError("Read the supplied sections table.")
    return query


def select(db, proposal):
    """Guard the query independently of model instructions and user intent."""
    sql = clean(proposal)
    ticks = 0

    def limit_work():
        nonlocal ticks
        ticks += 1
        return ticks > 200  # Stop at about 20,000 SQLite virtual machine steps.

    db.set_progress_handler(limit_work, 100)
    try:
        cursor = db.execute(sql)
        names = [description[0] for description in cursor.description]
        if len(set(names)) != len(names) or len(names) > 6:
            raise ValueError("Use up to six uniquely named columns.")
        result = cursor.fetchmany(MAX_ROWS + 1)
        if len(result) > MAX_ROWS:
            raise ValueError("Group the rows or limit the result to 15 rows.")
        if any(isinstance(value, bytes)
               or (isinstance(value, float) and not isfinite(value))
               for row in result for value in row):
            raise ValueError("Return plain text and finite numbers.")
        return sql, names, result
    finally:
        db.set_progress_handler(None, 0)


def bars(rows):
    if not rows or any(len(row) != 2 or not isinstance(row[1], (int, float))
                       or row[1] < 0 for row in rows):
        return []
    maximum = max(row[1] for row in rows) or 1
    return [{"Group": label, "Value": value, "Relative size": "#" * round(20 * (value / maximum))}
            for label, value in rows]


def run(api, text):
    question = text.strip() or DEFAULT
    expected = None
    if len(question) > 1300:
        raise ValueError("Keep the question or SQL exercise under 1,300 characters.")
    if question.splitlines()[0].strip().lower() == "# sql":
        mode, proposal = "Student SQL", question.partition("\n")[2]
    elif api is not None:
        mode = "Qwen4"
        proposal = api.chat(question, system=BRIEF, effort="low", max_tokens=1100)
        if question in EXAMPLES:
            expected = EXAMPLES[question][1]
    elif question in EXAMPLES:
        mode = "Local example"
        proposal, expected = EXAMPLES[question]
    else:
        return {"Status": "Choose one of the three example questions in offline mode.",
                "Alternative": "Put # sql on a separate first line above your own SELECT."}
    try:
        with closing(fixture()) as db:
            sql, columns, rows = select(db, proposal)
    except (sqlite3.Error, ValueError, OverflowError) as error:
        return {"Source": mode, "Status": "Query rejected", "Reason": str(error),
                "Proposed SQL": proposal[:MAX_SQL], "Action": "Review the schema and try again."}
    verdict = "Inspect the result against sections.csv."
    if expected is not None:
        verdict = ("Matches the reference rows." if rows == expected else
                   "Mismatch. Check course prefix, term, grouping, sort order and columns.")
    report = {"Source": mode, "SQL": sql, "Row count": len(rows),
              "Result": [dict(zip(columns, row)) for row in rows],
              "Check": verdict}
    chart = bars(rows)
    if chart:
        report["Chart with exact values"] = chart
    if expected is not None and rows != expected:
        report["Expected rows"] = [list(row) for row in expected]
    return report
