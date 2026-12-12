"""Run the reference checks, or add --student to check starter.py."""
import argparse

p = argparse.ArgumentParser()
p.add_argument("--student", action="store_true")
if p.parse_args().student:
    from starter import choose as subject
else:
    from solved import choose as subject

cases = [
    (({4: 1.0, 2: 1.0},), 2),
    (({2: 0.75, 4: 0.8},), 4),
    (({8: 0.8, 4: 0.8, 2: 0.7},), 4),
    (({},), ValueError)
]
for args, expected in cases:
    try:
        actual = subject(*args)
    except NotImplementedError:
        raise SystemExit("Finish the TODO in starter.py, save it and try again.") from None
    except ValueError:
        if expected is ValueError:
            continue
        raise
    if actual != expected:
        raise SystemExit(f"Input {args!r} expected {expected!r}, got {actual!r}")
print("Lab 06 coding exercise passed", len(cases), "cases.")
