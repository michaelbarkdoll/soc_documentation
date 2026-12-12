"""Launch the local MLflow UI without propagating the SIU key."""
import os
from pathlib import Path

from tracker import configure


if __name__ == "__main__":
    store = Path(__file__).resolve().parent / ".tracking"
    if not (store / "runs.db").exists():
        raise SystemExit("First run python runner.py 08 from the series directory.")
    for name in list(os.environ):
        if name.upper().startswith(("SIU_", "MLFLOW_", "OTEL_", "DATABRICKS_")):
            del os.environ[name]
    configure(store)
    print("Open http://127.0.0.1:5055 and choose SIU S05. Press Ctrl+C to stop.", flush=True)
    from mlflow.cli import cli
    cli.main(args=["server", "--workers", "1", "--host", "127.0.0.1",
                   "--port", "5055", "--backend-store-uri", "sqlite:///runs.db"])
