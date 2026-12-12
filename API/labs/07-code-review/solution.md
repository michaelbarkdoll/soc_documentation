# Lab 07 solution · Automated code review and testing

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**The static checker finds the expensive loop but misses its effect on the answer.** One left-hand ID can be appended twice when the right list contains a duplicate. The smallest counterexample needs only three input values.

From `API/labs`, run `py -3 run.py 07 --web` on Windows or `python3 run.py 07 --web` on macOS or Linux. Open the address printed in the terminal. These examples work offline.

## 1. Read the changes before proposing a repair

Compare [grades before](grades.before.txt) with [grades after](grades.after.txt), then [catalog before](catalog.before.txt) with [catalog after](catalog.after.txt). Lines beginning with a minus disappear from the original. Lines beginning with a plus enter the revision. Count the lines in **Current source** starting at 1, including blank lines, or use a text editor with line numbers. Trace the examples by hand. Keep the text samples and any model suggestions out of the Python interpreter.

| File and line | Rule and function | Minimal evidence | Repair |
| --- | --- | --- | --- |
| grades.after.txt 3 | boundary / passed | At 70 the contract expects True and the new expression gives False. Inputs 69 and 71 agree with the contract. | Include equality at 70. |
| grades.after.txt 6 | mutable / feedback | Call with Ada and then Lin, omitting the log. Lin sees both names because the default list survives across calls. | Use None and allocate a new list only when the log is omitted. |
| catalog.after.txt 4–5 | nested / common | With three left and four right entries, a complete nested scan performs 12 comparisons. Doubling both lengths raises the count to 48. | Build a set of the right IDs and scan the left in order. |
| catalog.after.txt 7 | duplicates / common | Left [7], right [7, 7] appends twice. Expected [7], observed by hand [7, 7]. | Stop the inner scan after the first match, or use the membership set. |
| catalog.after.txt 13 | boundary / in_stock | At zero units the revision gives True. The contract says zero is unavailable. | Require a positive quantity. |

The original catalog preserves repetitions on the left. Left [7, 7] and right [7] should produce [7, 7]. Converting the entire result to a set would destroy that behavior and the ordering.

The revised search has Θ(nm) equality comparisons and output storage up to nm in the presence of repeated matches. A right-side set costs expected O(m) construction time and up to O(m) extra space. Scanning the left then takes expected O(n). The supplied branch estimate for revised common is four, from two loops, one condition and the initial point. It is two for the clean comprehension. These values do not measure elapsed time.

## 2. Measure the original review

Run `grades`, `catalog`, `grades clean` and `catalog clean` separately. Each clean run compares the original with itself, so any finding counts as a false positive.

Count distinct rule/function pairs. A repeated report of the same pair adds no hit. A malformed row rejected before scoring is separate from a false positive. A syntactically valid finding can still describe the wrong line or test.

| Input | Truth | Static hits / false positives | Qwen4 hits / false positives | Union hits / false positives | Rejected |
| --- | ---: | --- | --- | --- | --- |
| grades | 2 | 2 / 0 | 2 / 0 | 2 / 0 | 0 |
| catalog | 3 | 2 / 0 | 3 / 0 | 3 / 0 | 0 |
| grades clean | 0 | 0 / 0 | Unmeasured | Unmeasured | Unmeasured |
| catalog clean | 0 | 0 / 0 | Unmeasured | Unmeasured | Unmeasured |

The live numbers come from one recorded SIU response per changed example. Live results for the clean controls were unavailable in that comparison. If a model reported one validly formatted but incorrect finding on a clean input, that would count as one false positive. A rejected record would go in its own column.

Original static catalog precision is 2/2 and recall is 2/3, displayed as 0.667. Adding duplicates/common raises union recall to 3/3 in the recorded trial. With zero reference items, recall is N/A. With no predictions, precision is N/A.

## 3. Teach the checker to recognize repeated appends

The checker reads Python syntax trees. It can recognize a nested `for`, an equality comparison and an append call without executing the function. The new rule checks for that specific combination.

In [lab.py](lab.py), keep the existing rule IDs and labels. Add the following helper above `static_checks`. The helper looks for two differently named loop variables, one equality branch and one append of the outer variable. It skips inner scans with an explicit break or other additional statements.

```python
def repeated_append(outer):
    if not isinstance(outer.target, ast.Name) or len(outer.body) != 1:
        return None
    inner = outer.body[0]
    if not isinstance(inner, ast.For) or not isinstance(inner.target, ast.Name):
        return None
    if len(inner.body) != 1 or inner.orelse:
        return None
    branch = inner.body[0]
    if not isinstance(branch, ast.If) or len(branch.body) != 1 or branch.orelse:
        return None
    cond = branch.test
    if not (isinstance(cond, ast.Compare) and len(cond.ops) == 1
            and isinstance(cond.ops[0], ast.Eq)
            and isinstance(cond.left, ast.Name)
            and isinstance(cond.comparators[0], ast.Name)):
        return None
    names = {outer.target.id, inner.target.id}
    if len(names) != 2 or {cond.left.id, cond.comparators[0].id} != names:
        return None
    stmt = branch.body[0]
    if not isinstance(stmt, ast.Expr) or not isinstance(stmt.value, ast.Call):
        return None
    call = stmt.value
    if (isinstance(call.func, ast.Attribute) and call.func.attr == "append"
            and isinstance(call.func.value, ast.Name)
            and len(call.args) == 1 and not call.keywords
            and isinstance(call.args[0], ast.Name)
            and call.args[0].id == outer.target.id):
        return stmt.lineno
    return None
```

Inside `static_checks`, add the following lines inside the `for loop in ...` block at the same indentation as the existing `if any(...)` check for a nested loop. Keep the existing warning for quadratic cost.

```python
            line = repeated_append(loop)
            if line is not None:
                findings.append({
                    "Rule": "duplicates", "Function": name, "Line": line,
                    "Test": "Trace [7] against [7, 7]. Expect one output."
                })
```

This can miss equivalent code with local aliases or additional statements. It can also warn about an intentional operation that returns one row per matching pair. Verify the function's promise before treating a warning as a defect.

## 4. Verify the new behavior and the exceptions

In a copy of [test_lab.py](test_lab.py), replace the two assertions about missed findings and recall inside `Review.test_catalog` with the lines below. Keep its other assertions. The new rule reports the previously missed append on line 7, so the old expected recall of 0.667 no longer applies.

```python
        self.assertEqual(out["Static evaluation"]["Missed"], [])
        self.assertEqual(out["Static evaluation"]["Recall"], 1.0)
```

Add these three methods inside `Review`. The first checks the line number. The second checks that a `break` prevents a warning. The third rejects a comparison outside the rule’s scope.

```python
    def test_repeated_append(self):
        findings = lab.run(None, "catalog")["Static findings"]
        hits = [f["Line"] for f in findings if f["Rule"] == "duplicates"]
        self.assertEqual(hits, [7])

    def test_break_prevents_duplicate(self):
        src = lab.read_source("catalog", "after")
        src = src.replace("result.append(item)", "result.append(item)\n                break")
        findings, _, _ = lab.static_checks(lab.functions(src))
        self.assertFalse(any(f["Rule"] == "duplicates" for f in findings))

    def test_other_comparison(self):
        src = lab.read_source("catalog", "after").replace("item == candidate", "item < candidate")
        findings, _, _ = lab.static_checks(lab.functions(src))
        self.assertFalse(any(f["Rule"] == "duplicates" for f in findings))
```

## Check your result

From `API/labs`, run `py -3 run.py 07 --test` on Windows or `python3 run.py 07 --test` on macOS or Linux. The 12 original tests with the two revised assertions and three new tests should all pass. Restart the browser experiment to check each input again.

| Input | Original static hits | Revised static hits | Revised false positives |
| --- | ---: | ---: | ---: |
| grades | 2 | 2 | 0 |
| catalog | 2 | 3 | 0 |
| grades clean | 0 | 0 | 0 |
| catalog clean | 0 | 0 | 0 |

**My recommendation.** Automate boundary checks when the contract supplies an exact cutoff and expected results. Flag shared mutable defaults for review. A person should decide whether each matching pair deserves a separate output and whether the input sizes justify a performance change. The rule has only been checked on a narrow family of loops.
