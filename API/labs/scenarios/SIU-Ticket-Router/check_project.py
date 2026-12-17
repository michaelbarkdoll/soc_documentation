"""Read the practice export as data. No workflow is run and no key is needed."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
EXPECTED = ROOT / "examples" / "with-policy.json"


def check_handbook(code, reference):
    """Compare the short Step 4 block as text without executing exported JavaScript."""
    # The supplied block uses one line per entry. Preserve every character
    # inside each line, including the spaces inside the approved instructions.
    def lines(text):
        return [line.strip(" \t") for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
                if line.strip(" \t")]

    actual, expected = lines(code), lines(reference)
    for i, wanted in enumerate(expected):
        if i >= len(actual) or actual[i] != wanted:
            return (f"Check Handbook against Step 4 at line {i + 1}, skipping blank lines. "
                    f"Expected: {wanted}")
    if len(actual) > len(expected):
        return f"Check Handbook against Step 4. Remove extra code after line {len(expected)}, skipping blank lines."
    return ""


def check(doc):
    ref = json.loads(EXPECTED.read_text(encoding="utf-8"))
    actual = {n["name"]: n for n in doc["nodes"]}
    if len(actual) != len(doc["nodes"]) or set(actual) != {n["name"] for n in ref["nodes"]}:
        return "Check the node names and count against the step 6 backup."
    if doc.get("active") or doc.get("pinData"):
        return "Keep the practice workflow inactive. Remove pinned examples before testing."
    if doc["connections"] != ref["connections"]:
        return "Check the output wires. Start with Needs staff? and Route."
    for wanted in ref["nodes"]:
        name = wanted["name"]
        node = actual[name]
        if node.get("credentials") or node.get("disabled") or node["type"] != wanted["type"]:
            return "Check the node type, credentials and enabled state for " + name
        options = node["parameters"]
        if name == "Needs staff?":
            conditions = options["conditions"]["conditions"]
            if len(conditions) != 1:
                return "Keep just one condition in Needs staff? as shown in step 6."
            operator = conditions[0].get("operator") or {}
            if operator.get("type") != "boolean" or operator.get("operation") != "true":
                return "In Needs staff?, set the comparison to Boolean → is true. Rerun the four tests and export again."
            rule = conditions[0]["leftValue"]
            if "".join(rule.split()) != "={{$json.exam_blocked!==false||$json.attempts>=1}}":
                return "Revisit the rule in step 6."
        elif name == "Handbook":
            detail = check_handbook(options["jsCode"], wanted["parameters"]["jsCode"])
            if detail:
                return detail
        elif name in ("Classify", "Draft") and options["url"] != wanted["parameters"]["url"]:
            return "Use the local practice URL in " + name
    return ""


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Save your exported file as evening.json. Run check_project.py evening.json")
    try:
        detail = check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError):
        raise SystemExit("Check that you exported the finished workflow to evening.json.") from None
    if detail:
        raise SystemExit(detail)
    print("PASS · wires, policy, handbook and local destinations")
    print("Verify the actual receipts in n8n before handing off.")
