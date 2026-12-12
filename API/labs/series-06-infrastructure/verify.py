"""Run all ten offline suites and Linux configuration guards, without Docker."""
import platform
import subprocess
import sys
from checks import run_tests
from operations import ROOT, LABS

if __name__ == "__main__":
    print(platform.system(), platform.python_version())
    run_tests([lab[:2] for lab in LABS])
    subprocess.run([sys.executable, "-B", str(ROOT / "stack" / "test_stack.py")], check=True)
    print("Series 6 offline checks passed. Live and service checks are separate.")
