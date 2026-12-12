# Running the collection checks

Run `python verify.py` on a **fresh copy**. This checks both offline reports, the starter, a missing key, a simulated API outage and the known regression. It expects each starter to need work. Keep a separate copy for your edits.

After editing a starter, use `python runner.py 01 --check` (replace 01 with your number) to compare the original and changed results. An exit code of 1 with **Review** is a useful failure. Exit 0 means both examples match. Add another test before drawing a conclusion. Run `python -m pytest -q` to check the supplied reference code and fixtures.

The CI job uses no model credentials. It runs the healthy gate first. The injected regression must print HOLD and exit 1. A crash, unexpected success or mismatched exit code fails CI.
