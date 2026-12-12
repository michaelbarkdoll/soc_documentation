"""Optional offline review with a real learner at the keyboard."""

from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import solved


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    with TemporaryDirectory() as folder:
        result = solved.experiment("normal", False, Path(folder), manual=True)
        for label, value in result.items():
            print(f"{label}: {value}")
