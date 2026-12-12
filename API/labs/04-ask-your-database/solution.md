# Lab 04 solution · Ask your database

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**CS101 leads with 49 enrollments.** Its sections contain 26 and 23 enrollments. Sorting individual CS sections puts CS201 first with 42.

From `API/labs`, run `py -3 run.py 04 --web` on Windows or `python3 run.py 04 --web` on macOS or Linux. Open the address printed in the terminal. These examples work offline.

Open [sections.csv](sections.csv). Each row represents one section, identified by course, term and section together. The same person could be enrolled in more than one course. Without student IDs, we can count enrollments but cannot count distinct people.

## Compare three rankings

For each SQL block, put `# sql` alone on the first line of the editor. Paste the block underneath and select **Run experiment**. The lab runs your query against a temporary database and skips the model.

### 1. All subjects, individual sections

```sql
SELECT course, enrollment
FROM sections
WHERE term = 'Fall 2025'
ORDER BY enrollment DESC
LIMIT 3
```

**Result** · MATH101 80, CS201 42, CS101 26. Both the subject and the unit of analysis are wrong.

### 2. CS only, individual sections

```sql
SELECT course, enrollment
FROM sections
WHERE term = 'Fall 2025' AND course LIKE 'CS%'
ORDER BY enrollment DESC
LIMIT 3
```

**Result** · CS201 42, CS101 26, CS330 24. The largest section belongs to CS201. CS101 has a second section missing from that top three.

### 3. CS courses across sections

```sql
SELECT course, SUM(enrollment) AS total
FROM sections
WHERE term = 'Fall 2025' AND course LIKE 'CS%'
GROUP BY course
ORDER BY total DESC, course
LIMIT 3
```

**Result** · CS101 49, CS201 42, CS240 37. Add all matching sections before limiting the result. The secondary sort stabilizes ties. A recorded live Qwen4 proposal returned the expected names, numbers and order using a different sum alias. Column aliases can vary.

## Check the counts by hand

| Course | Fall 2025 enrollments | Spring 2026 enrollments | Spring open seats |
| --- | ---: | ---: | ---: |
| CS101 | 26 + 23 = 49 | 30 + 29 = 59 | (30 − 30) + (30 − 29) = 1 |
| CS201 | 42 | 30 | 45 − 30 = 15 |
| CS240 | 19 + 18 = 37 | 22 | 24 − 22 = 2 |
| CS330 | 24 | 20 | 24 − 20 = 4 |
| CS420 | 18 | 17 | 20 − 17 = 3 |
| Total | 170 | 148 | 25 |

For **Open seats by course**, subtract enrollment from capacity for every Spring section before summing.

```sql
SELECT course, SUM(capacity - enrollment) AS open_seats
FROM sections
WHERE term = 'Spring 2026' AND course LIKE 'CS%'
GROUP BY course
ORDER BY course
```

The five rows give 1, 15, 2, 4 and 3 open seats in course order, matching a recorded gateway trial. For **Enrollments by term**, keep the subject filter, remove the term filter and use the term as the grouping field.

```sql
SELECT term, SUM(enrollment) AS total
FROM sections
WHERE course LIKE 'CS%'
GROUP BY term
ORDER BY term
```

The two totals are 170 and 148. That is 22 fewer CS enrollments in Spring. The data cannot tell us how many people left or changed courses.

## Explain the rejected input

`SELECT course FROM sections; SELECT title FROM sections` leaves an interior semicolon. The `clean` check in [lab.py](lab.py) rejects it before execution with “Use one statement with no SQL comments.” A single trailing semicolon would be removed. One acceptable replacement is `SELECT course, title FROM sections`, which returns all 15 section records with repeated course values. `SELECT DISTINCT course, title FROM sections ORDER BY course` is appropriate if you want unique pairs.

The database is query-only and the authorizer restricts reads and functions. Those restrictions limit what can be requested. They cannot decide whether sections were grouped correctly. Use the CSV to validate meaning.

## Identify full Fall CS sections

Before running the query, scan the matching records for identical enrollment and capacity. Only CS330 section 001 is full, at 24 of 24.

```sql
SELECT course, section, enrollment, capacity
FROM sections
WHERE term = 'Fall 2025' AND course LIKE 'CS%'
  AND enrollment = capacity
ORDER BY course, section
```

The expected result is `(CS330, '001', 24, 24)`. The leading zeros belong to the text identifier. Omitting the term filter also includes Spring CS101 section 001. An equivalent expression such as `capacity - enrollment = 0` is valid. Ask for the four named fields in order when comparing the natural-language live proposal. An offline custom question requires manual SQL. I checked this row against the CSV offline. No live comparison is claimed for this custom question.

## Check your result

From `API/labs`, run `py -3 run.py 04 --test` on Windows or `python3 run.py 04 --test` on macOS or Linux. Expect seven passing tests. In the browser, select **Default** to compare your grouped totals with the saved example. Only the exact example questions have automatic reference checks.
