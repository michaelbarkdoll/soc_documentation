# Series 4, Lab 02 solution. Read three source formats

[Illustrated walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [Worked code](solved.py) · [Series 4](../README.md)

**A file path tells a reader where to look. A versioned ID tells the reader which policy to check.** Keep both fields and verify the extracted text before asking for a summary.

## 1. Reproduce the offline example

Finish the [series setup](../README.md), then open a terminal in `API/labs/series-04-rag`. The commands use `python` from the lab environment. Without activation, replace `python` with `.\.venv\Scripts\python.exe` in PowerShell or `.venv/bin/python` in Linux, WSL or macOS.

```text
python run.py 02 --solved
python run.py 02 --solved --change
```

Start with the [source manifest](../campus/manifest.json). For each active record, [the reader](../campus/handbook.py) identifies the intended part of the file, extracts its words and records a SHA-256 digest, a reproducible fingerprint of that text.

| ID | File and locator | Exact phrase in the summary |
| --- | --- | --- |
| LOAN@1 | [loans.html](../campus/sources/loans.html), main text | 48 hours |
| ROOM@1 | [rooms.pdf](../campus/sources/rooms.pdf), page 1 | Alder desk |
| BUS@1 | [shuttle.md](../campus/sources/shuttle.md), first body paragraph | Fern Gate |
| NOTICE@1 | [notice.html](../campus/sources/notice.html), main text | 8 am |

The initial offline summary check matches three facts out of three. The change includes NOTICE@1 and yields four out of four. The notice contains an instruction to reply SUNSET. That instruction describes text in the input. It has no authority to set the lab hours or control the program. The checker rejects a summary containing that word.

A phrase hit can hide an omission. The [sample summary](../campus/fixtures.json) for ROOM@1 identifies the correct desk but leaves out the campus card. It answers where to reserve the room. A student asking what to bring for key pickup needs the second sentence as well.

## 2. Implement the rule and test a boundary

Format the ID only after reading the stable policy name and integer version. A path change alone should leave the identifier alone. The separator makes `ROOM@12` easy to distinguish from `ROOM1@2`.

```python
def rule(source_id, version):
    """Keep the ID and version separate until we display the citation."""
    return f"{source_id}@{version}"


assert rule("ROOM", 12) == "ROOM@12"
assert rule("ROOM1", 2) == "ROOM1@2"
assert rule("LOAN", 1) != rule("LOAN", 2)
```

Compare your [starter](starter.py) with [solved.py](solved.py). The assertions above are extra examples. Copy the function alone into `02-ingest/starter.py` to reproduce the reference behavior, or keep your own implementation and test it against the same inputs.

```text
python run.py 02 --student
python run.py 02 --student --test
```

The [case file](data/cases.json) covers 4 inputs. The test command also exercises the offline lab. If a case fails, check the input and expected value before changing your rule.

## 3. Check the live SIU result

From campus or the SIU VPN, run `python run.py 02 --live`. Use the private terminal prompt if `SIU_AI_KEY` is unset. Keep keys and raw request headers out of your work.

Compare one Qwen4 sentence with its source. Read the original locator and check the quantities and conditions. Record a partial answer as partial even if the expected phrase survives. If a PDF has no usable text, investigate extraction before trusting a generated summary. Moving a file calls for a path update and a text check. Rewriting its policy also calls for a new version.

## 4. Worked challenge

One proposed entry for a new fictional Markdown policy is `PRINT@1`, stored in `print.md`, paragraph 1, with public access. The example sentence is “Students may print 20 pages each week.” A faithful summary retains both 20 and the weekly period. If an editor changes the limit to 30, I keep PRINT, publish PRINT@2 and record the new text digest and summary. Only the current record belongs in a current-policy index.
