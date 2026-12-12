"""Record one already projected result to a local database."""
import json
import os
import sys
from pathlib import Path


def configure(directory):
    directory.mkdir(parents=True, exist_ok=True)
    os.chdir(directory)
    os.environ["MLFLOW_DISABLE_TELEMETRY"] = "true"
    os.environ["MLFLOW_ENABLE_ASYNC_TRACE_LOGGING"] = "false"
    os.environ["MLFLOW_TRACKING_URI"] = "sqlite:///runs.db"
    os.environ["MLFLOW_TRACKING_USERNAME"] = "student"
    os.environ["MLFLOW_TRACKING_INSECURE_TLS"] = "false"


def write(fields):
    import mlflow
    mlflow.set_tracking_uri("sqlite:///runs.db")
    mlflow.set_experiment("SIU S05")
    name = fields["source"] + "-" + fields["version"]
    with mlflow.start_run(run_name=name) as run:
        mlflow.log_params({key: fields[key] for key in
                           ("version", "version_hash", "dataset", "source")})
        with mlflow.start_span(name="score-selector") as span:
            span.set_inputs({"case_id": fields["case_id"], "version": fields["version"]})
            span.set_outputs({"selected": fields["selected"], "correct": fields["correct"]})
            mlflow.update_current_trace(tags={"evaluation_run": run.info.run_id})
            trace_id = span.trace_id
        mlflow.log_metric("exact_match", fields["correct"])
        mlflow.set_tag("trace_id", trace_id)

    persisted = mlflow.get_run(run.info.run_id)
    trace = mlflow.get_trace(trace_id)
    if (persisted.data.metrics["exact_match"] != fields["correct"]
            or persisted.data.params["version_hash"] != fields["version_hash"]
            or persisted.data.tags["trace_id"] != trace_id
            or trace is None or not trace.data.spans
            or trace.data.spans[0].outputs["selected"] != fields["selected"]):
        raise RuntimeError("The stored result differs from the submitted record.")
    return {"trace": "score-selector", "run": name}


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "write":
        raise SystemExit("Use python runner.py 08 from the series directory.")
    configure(Path(sys.argv[2]).resolve())
    print(json.dumps(write(json.load(sys.stdin))))
