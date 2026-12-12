"""Run the reference checks, or add --student to check starter.py."""
import argparse

p = argparse.ArgumentParser()
p.add_argument("--student", action="store_true")
if p.parse_args().student:
    from starter import f1 as subject
else:
    from solved import f1 as subject

cases = [
    ((2, 0, 1), 0.8),
    ((3, 1, 0), 0.8571428571428571),
    ((0, 0, 0), 0),
    ((-1, 0, 0), ValueError),
    ((3, 0, 0), 1)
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
print("Lab 08 coding exercise passed", len(cases), "cases.")
