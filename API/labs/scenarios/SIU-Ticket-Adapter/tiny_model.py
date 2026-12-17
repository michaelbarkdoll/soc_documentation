"""A frozen word scorer plus two trainable factors. Python standard library only."""
import json
import math
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
LABELS = ("Printing", "Network", "Accounts")
WORDS = ("printer", "paper", "wifi", "internet", "login", "password", "dawgnet", "dawgtag")
W = ((2, 2, 0, 0, 0, 0, 0, 0),
     (0, 0, 2, 2, 0, 0, 0, 0),
     (0, 0, 0, 0, 2, 2, 0, 0))
START = ((.1, -.1, .1, -.1, .1, -.1, .1, -.1),
         (.1, .1, -.1, .1, -.1, -.1, .1, .1))
DEMO = "My DawgTag stopped working."
FILE = ROOT / "adapter.json"


def groups(split):
    """Return the three sets only if each thread belongs to exactly one."""
    rows = json.loads((ROOT / "tickets.json").read_text(encoding="utf-8"))
    parts = {"train": [], "validation": [], "test": []}
    assignments = {}
    for row in rows:
        name = split(row)
        if name not in parts:
            raise SystemExit("Check the three return values in split.")
        parts[name].append(row)
        assignments.setdefault(row["thread"], set()).add(name)
    overlap = sorted(key for key, names in assignments.items() if len(names) > 1)
    if overlap:
        print("Overlap | threads", ", ".join(map(str, overlap)))
        return None
    if not all(parts.values()):
        raise SystemExit("Every set needs examples. Check split.")
    print("Split |", " | ".join(f"{name} {len(items)}" for name, items in parts.items()))
    return parts


def encode(text):
    words = set(re.findall("[a-z]+", text.lower()))
    return [int(word in words) for word in WORDS]


def multiply(matrix, vector):
    return [sum(w * x for w, x in zip(row, vector)) for row in matrix]


def scores(x, adapter=None):
    base = multiply(W, x)
    if adapter is None:
        return base
    a, b = adapter
    correction = multiply(b, multiply(a, x))
    return [s + change for s, change in zip(base, correction)]


def predict(text, adapter=None):
    values = scores(encode(text), adapter)
    # max keeps the first winner in a tie. Even an empty vector gets a label.
    return LABELS[values.index(max(values))]


def count(rows, adapter=None):
    return sum(predict(row["text"], adapter) == row["label"] for row in rows)


def train(rows, rank):
    """Gradient descent on mean softmax cross-entropy. Only A and B change."""
    if rank not in (1, 2) or not rows:
        raise ValueError("Use training examples and rank 1 or 2.")
    a = [list(row) for row in START[:rank]]
    b = [[0.0] * rank for _ in LABELS]
    examples = [(encode(row["text"]), LABELS.index(row["label"])) for row in rows]
    for _ in range(60):
        da = [[0.0] * len(WORDS) for _ in range(rank)]
        db = [[0.0] * rank for _ in LABELS]
        for x, target in examples:
            hidden = multiply(a, x)
            z = scores(x, (a, b))
            weights = [math.exp(value - max(z)) for value in z]
            total = sum(weights)
            error = [w / total for w in weights]
            error[target] -= 1
            # Accumulate both gradients before changing either factor.
            for k in range(rank):
                for i in range(len(LABELS)):
                    db[i][k] += error[i] * hidden[k]
                signal = sum(b[i][k] * error[i] for i in range(len(LABELS)))
                for j, present in enumerate(x):
                    da[k][j] += signal * present
        step = 0.5 / len(examples)
        for k in range(rank):
            for j in range(len(WORDS)):
                a[k][j] -= step * da[k][j]
            for i in range(len(LABELS)):
                b[i][k] -= step * db[i][k]
    return a, b


def save(adapter, path=FILE):
    a, b = adapter
    # Save the correction separately. W stays in this Python file.
    data = {"base": "campus-8-v1", "rank": len(a), "A": a, "B": b}
    path.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def load(path=FILE):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        r, a, b = data["rank"], data["A"], data["B"]
        if data["base"] != "campus-8-v1" or type(r) is not int or r not in (1, 2):
            raise ValueError
        for matrix, height, width in [(a, r, len(WORDS)), (b, len(LABELS), r)]:
            if not isinstance(matrix, list) or len(matrix) != height:
                raise ValueError
            for row in matrix:
                if not isinstance(row, list) or len(row) != width:
                    raise ValueError
                for number in row:
                    if type(number) not in (int, float) or not math.isfinite(number):
                        raise ValueError
        return a, b
    except (OSError, ValueError, OverflowError, KeyError, TypeError):
        raise SystemExit("Cannot read adapter.json. Run adapt.py again after step 6.") from None


def report(rows, adapter):
    """Use the reserved examples only when asked for the final comparison."""
    print(f"Test | base {count(rows)}/{len(rows)} | adapted {count(rows, adapter)}/{len(rows)}")
    for row in rows:
        answer = predict(row["text"], adapter)
        if answer != row["label"]:
            print(f"Miss {row['id']} | {row['text']} | predicted {answer} | expected {row['label']}")
