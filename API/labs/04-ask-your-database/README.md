# Lab 04. Ask your database

[All labs](../README.md) | [Source](lab.py) | [Fictional enrollment records](sections.csv) | [Tests](test_lab.py) | [Qwen4](../../model-guides/qwen4-35b-a3b-128k.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**5 to 8 hours.** You should know Python functions, relational tables and the basics of SQL.

Which computer science course enrolled the most students? A query can run perfectly and still count the wrong thing. Translate a student's question into SQL, inspect a result alongside the original records and demonstrate how a plausible answer can fail.

The lab uses 15 synthetic section records in a temporary SQLite database. Each row represents a section. The totals count course enrollments. A student taking two courses would contribute twice. The dataset contains no student identities.

## Learning objectives

- Specify the subject, term and counting unit before generating SQL.
- Explain how a read-only connection and an authorizer restrict a query.
- Reconcile the returned rows with independently calculated totals.

## Setup

1. Download the complete [labs directory](../README.md), including the shared runner. Open a terminal at the repository root. Run `cd API/labs`.
2. Check Python 3.10 or newer with `py -3 --version` on Windows or `python3 --version` on macOS or Linux. The lab uses only the Python standard library.
3. Start offline. The local web interface gives you an editable input and a report. Open the address printed in your terminal. Press Ctrl+C there to stop the server before switching modes.

| Action | Windows PowerShell | macOS or Linux terminal |
| --- | --- | --- |
| Run the sample | `py -3 run.py 04` | `python3 run.py 04` |
| Run the tests | `py -3 run.py 04 --test` | `python3 run.py 04 --test` |
| Open the offline lab | `py -3 run.py 04 --web` | `python3 run.py 04 --web` |
| Open the live lab | `py -3 run.py 04 --web --live` | `python3 run.py 04 --web --live` |

For live requests, connect to the SIU network or [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Enter your assigned key at the hidden terminal prompt, or use the [gateway setup instructions](../../README.md#22-set-temporary-environment-variables) to set `SIU_AI_KEY`. Keep keys and personal information out of the form. Use synthetic examples throughout.

## Walkthrough

### 1. Inspect the data

Open [sections.csv](sections.csv) in a text editor or spreadsheet. Identify the fields that distinguish two offerings of the same course. The primary key combines `course`, `term` and `section`.

| Field | Example | Meaning |
| --- | --- | --- |
| `course` | CS101 | A subject prefix and course number |
| `title` | Computing Foundations | Course title |
| `term` | Fall 2025 | Academic term |
| `section` | 001 | A section within that course and term |
| `enrollment` | 26 | Enrollments in the section |
| `capacity` | 30 | Available seats when the section opened |

Before running the sample, predict which course wins. Check whether any course has more than one section. Keep the Fall 2025 rows separate from Spring 2026.

### 2. Ask the default question

> Which three CS courses had the highest total enrollment in Fall 2025? Return course code and total enrollment across sections, largest first.

Run the default offline example. Inspect the SQL, the result rows and the chart with exact values. Offline mode recognizes three example questions and uses saved statements. Live mode asks `Qwen4-35B-A3B-128K` to generate a query from the question, schema and constraints. The lab keeps the CSV rows on your machine.

### 3. Examine the safeguards

Trace `clean`, `fixture`, `authorize` and `select` in [lab.py](lab.py). The program builds a fresh in-memory database from the synthetic CSV for each run. It then enables query-only mode. A separate authorizer limits reads and SQL functions. The program also bounds the statement length, execution work and returned rows.

Both model proposals and manual statements follow the same checks. A rejected query has no result table. Keep these exercises confined to the provided practice database. They demonstrate a narrow classroom design for synthetic data.

### 4. Reproduce a wrong result

Paste the block into the web editor, including the `# sql` first line. This mode skips the model even when the server runs with `--live`.

```sql
# sql
SELECT course, enrollment
FROM sections
WHERE term = 'Fall 2025'
ORDER BY enrollment DESC
LIMIT 3
```

The first result is MATH101 with 80 enrollments. Add a filter for course codes beginning with CS and predict which row moves to the top. Then change the query to aggregate sections by course and order by the resulting totals. Record the winner after each change.

### 5. Validate independently

Compare your grouped result with the original CSV. Use the course code as the group key and add the enrollment values by hand. The runner compares the returned values and row order against a reference for each of the three exact sample questions. A different column alias is acceptable.

For a new live question or a manual statement, design your own check. A query that runs successfully can omit a course, use the wrong term or double-count rows.

## Experiments

1. **Seat availability.** Select the Spring 2026 open-seats example. Compute `capacity - enrollment` for both CS101 sections. Sum the differences. Compare the result with the SQL output.
2. **Term totals.** Select the term comparison. Reconcile the two values with the CSV. Name one reason these totals cannot answer how many distinct students attended.
3. **Rejected input.** Enter `# sql` followed on the next line by `SELECT course FROM sections; SELECT title FROM sections`. Record which check stopped the two statements. Use a single SELECT with both columns to answer the same question.
4. **New question.** Find every Fall 2025 CS section with no open seats. Write an expected result before asking the live model. Compare the returned values with your own SQL and explain any differences.

## Check your work

| Fall 2025 CS course | Section enrollments | Total |
| --- | --- | ---: |
| CS101 | 26 and 23 | 49 |
| CS201 | 42 | 42 |
| CS240 | 19 and 18 | 37 |

After filtering by subject alone, the largest single CS section is CS201 with 42. After grouping, CS101 leads with 49. Spring CS101 has one open seat. The term totals are 170 in Fall 2025 and 148 in Spring 2026.

## Deliverables

Submit the three versions of the ranking query, the corresponding winners, your calculations for two section totals and one rejected-input report. Include the expected rows and actual results for the new question. Explain why enforcing permissions and verifying meaning are separate tasks.

## Rubric

| Criterion | Points |
| --- | ---: |
| Schema interpretation and independent totals | 20 |
| Subject filter, aggregation and ordering | 30 |
| Correct explanation of a rejected statement | 20 |
| New question, independent check and error analysis | 30 |

## Extension

Add a fictional course with two sections whose combined enrollment ties another course. Define a secondary sort and test that a rerun returns the same order. Update any reference rows and test expectations affected by the new fixture.

## Troubleshooting

- **Unknown question offline.** Select an exact sample or use `# sql` on its own first line. A custom natural-language question requires live mode.
- **Query rejected.** Check the statement count, table name, function list and 15-row limit. Rephrase the question before changing any safeguards.
- **Reference mismatch.** Verify the term and subject first. Inspect the grouping key and column order before comparing values.
