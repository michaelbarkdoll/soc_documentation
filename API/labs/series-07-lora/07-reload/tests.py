"""Run the reference checks, or add --student to check starter.py."""
import argparse

p = argparse.ArgumentParser()
p.add_argument("--student", action="store_true")
if p.parse_args().student:
    from starter import matches as subject
else:
    from solved import matches as subject

cases = [
    ((['a', 'n'], ['n', 'p'], ['n', 'p'], ['a', 'n']), True),
    ((['a'], ['p'], ['p'], ['p']), False),
    (([], [], [], []), False),
    ((['a'], ['n', 'p'], ['p', 'n'], ['a']), False),
    ((['a'], ['n', 'p'], ['n', 'p'], ['a']), False)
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
print("Lab 07 coding exercise passed", len(cases), "cases.")
