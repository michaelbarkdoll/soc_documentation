"""Run the reference checks, or add --student to check starter.py."""
import argparse

p = argparse.ArgumentParser()
p.add_argument("--student", action="store_true")
if p.parse_args().student:
    from starter import clip as subject
else:
    from solved import clip as subject

cases = [
    ((['my', 'log', '##in'], 4), ['[CLS]', 'my', 'log', '[SEP]']),
    (([], 2), ['[CLS]', '[SEP]']),
    ((['print'], 64), ['[CLS]', 'print', '[SEP]']),
    (([], 1), ValueError)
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
print("Lab 04 coding exercise passed", len(cases), "cases.")
