"""Run the reference checks, or add --student to check starter.py."""
import argparse

p = argparse.ArgumentParser()
p.add_argument("--student", action="store_true")
if p.parse_args().student:
    from starter import overlap as subject
else:
    from solved import overlap as subject

cases = [
    (('reset email password', 'reset class password'), 0.5),
    (('mail mail', 'mail'), 1),
    (('', ''), 0),
    (('a', 'b'), 0)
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
print("Lab 01 coding exercise passed", len(cases), "cases.")
