"""Run directly or via the series test runner."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from checks import checks_for

Lab05 = checks_for("05")

if __name__ == "__main__":
    unittest.main()
