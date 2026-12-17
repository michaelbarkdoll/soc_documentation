"""One LangChain call. Read the requested tool name before running it."""
import os
import sys
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
from langsmith import tracing_context
from planner import TARGET, choose, make_tools, model, request
from sandbox import Lab
from siu import failure


def inspect(lab, replay):
    tools = make_tools(lab)
    options = ["read_log"]
    prompt = request([lab.summary(lab.test())], options, "Begin with the launch log.")
    print(prompt)
    if not replay and input("Type send for one SIU request: ").strip() != "send":
        print("Canceled before the request.")
        return
    client = None if replay else model()
    action = choose(client, tools, options, prompt)
    print("Requested:", action, TARGET)
    if input("Type run to execute the tool: ").strip() == "run":
        print("Observed:", tools[action].invoke(TARGET))
    else:
        print("Tool not run.")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    print("Offline replay" if args.replay else "Live Qwen4")
    try:
        with tracing_context(enabled=False), Lab() as lab:
            inspect(lab, args.replay)
    except Exception as error:
        if args.replay:
            if isinstance(error, ValueError):
                raise SystemExit("No saved match. Check both edited lines in first_tool.py against step 2, including punctuation.") from None
            raise SystemExit("Replay stopped locally. Check sandbox.py and the project files in step 2.") from None
        raise SystemExit(failure(error)) from None
