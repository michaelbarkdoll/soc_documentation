"""The game's repair rules and the functions your graph will connect."""
import argparse
import os
from typing import TypedDict
from uuid import uuid4

# The project uses LangSmith RunTree in memory, without sending data to a service.
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
from langsmith import tracing_context
from langgraph.graph import END
from langgraph.types import Command, interrupt
from sandbox import Lab, EDITS
from planner import TARGET, choose, make_tools, model, request
from record import Trace, save
from siu import failure


class State(TypedDict, total=False):
    turns: int
    edits: int
    history: list[str]
    tried: list[str]
    action: str
    observation: str
    version: str
    route: str
    outcome: str


def suggestions(state, check_first):
    used = set(state["tried"])
    if "read_log" not in used:
        return ["read_log"], "Begin with the launch log."
    if not check_first and "try_preset" not in used:
        return ["try_preset"], "Ask to test Sam's preset as a controlled first experiment."
    if "check_effect" not in used:
        if check_first and "Menu glow failed to load." in state["history"]:
            return ["check_effect"], "Check the effect named in the log before editing."
        available = [name for name in ("check_effect", "read_settings", "retest", "inspect_input")
                     if name not in used]
        return available, "Choose the check that best distinguishes a missing effect from an input problem."
    available = [name for name in ("disable_glow", "try_preset") if name not in used]
    return available, "Request a remaining edit. Prefer preserving controller input."


class Nodes:
    def __init__(self, lab, trace, client, recommend, check_first, chooser=choose):
        self.lab = lab
        self.trace = trace
        self.client = client
        self.tools = make_tools(lab)
        self.recommend = recommend
        self.check_first = check_first
        self.chooser = chooser

    def plan(self, state):
        if state["turns"] >= 6 or self.lab.used >= 2:
            return {"route": END, "outcome": "Unresolved: limit reached"}
        options, goal = suggestions(state, self.check_first)
        if not options:
            return {"route": END, "outcome": "Unresolved: no unused actions"}
        prompt = request(state["history"], options, goal)
        name = self.chooser(self.client, self.tools, options, prompt)
        if name not in options:
            raise ValueError("Unrecognized action")
        turn = state["turns"] + 1
        route = "review" if name in EDITS else "act"
        self.trace.log("llm", "Plan", {"prompt": prompt, "offered": options},
                       {"turn": turn, "requested": name, "build": "practice"})
        return {"action": name, "turns": turn, "route": route,
                "version": self.lab.version(), "tried": state["tried"] + [name]}

    def next_step(self, state):
        return state["route"]

    def review(self, state):
        name = state["action"]
        # interrupt can restart this node. Do not change the game before it returns.
        approved = interrupt({"change": name, "settings": EDITS[name], "version": state["version"]})
        self.trace.log("chain", "Review", {"change": name, "version": state["version"]},
                       {"decision": "approved" if approved is True else "declined"})
        if approved is not True:
            return {"route": END, "outcome": "Unresolved: declined, no edit applied"}
        self.lab.authorize(name, state["version"])
        return {"route": "act"}

    def act(self, state):
        name = state["action"]
        result = self.tools[name].invoke(TARGET)
        self.trace.log("tool", name, TARGET, {"observed": result})
        return {"observation": result, "edits": self.lab.used}

    def observe(self, state):
        name = state["action"]
        notes = state["history"] + [state["observation"]]
        if name not in EDITS:
            return {"history": notes, "route": "plan"}
        tests = self.lab.test()
        evidence = self.lab.summary(tests)
        passes = self.recommend(dict(tests)) is True
        verified = passes and self.lab.qualifies(tests)
        self.trace.log("tool", "Both tests", {"version": tests["version"]},
                       {"outcome": evidence, "recommendation": passes, "verified": verified})
        if verified:
            return {"route": END, "history": notes + [evidence],
                    "outcome": "Ready for physical playtest: menu glow disabled"}
        return {"route": "restore", "history": notes + [evidence]}

    def restore(self, state):
        observed = self.tools["restore"].invoke(TARGET)
        self.trace.log("tool", "Restore", {"after": state["action"]}, {"observed": observed})
        limited = self.lab.used >= 2 or state["turns"] >= 6
        return {"history": state["history"] + [observed], "outcome":
                "Unresolved: limit reached" if limited else "Unresolved: restored after failed check"}


def confirm(proposal):
    print("Proposed:", proposal["change"], "on", proposal["version"], proposal["settings"])
    return input("Type approve to test this version, or press Enter to decline: ").strip() == "approve"


def investigate(lab, build, recommend, check_first, client=None, approve=confirm, chooser=choose):
    trace = Trace(lab.case, "file first" if check_first else "preset first",
                  "live" if client is not None else "replay")
    config = {"configurable": {"thread_id": str(uuid4())}, "recursion_limit": 50}
    outcome = "Unresolved: no verified change"
    try:
        with tracing_context(enabled=False):
            nodes = Nodes(lab, trace, client, recommend, check_first, chooser)
            app = build(nodes)
            initial = lab.test()
            baseline = lab.summary(initial)
            trace.log("tool", "Baseline", {"version": initial["version"]}, {"observed": baseline})
            state = app.invoke({"turns": 0, "edits": 0, "history": [baseline], "tried": []}, config)
            while state.get("__interrupt__"):
                vote = approve(state["__interrupt__"][0].value)
                state = app.invoke(Command(resume=vote), config)
            outcome = state.get("outcome", outcome)
            if outcome.startswith("Ready") and not lab.qualifies(lab.latest or {}):
                outcome = "Unresolved: stale tests"
    except (Exception, KeyboardInterrupt) as exc:
        if type(exc).__module__.startswith(("openai", "httpx")):
            print(failure(exc))
        print("Stopped:", type(exc).__name__, "Check the selected mode, saved example and tools.")
        outcome = "Unresolved: investigation stopped"
    if not outcome.startswith("Ready"):
        try:
            if lab.path.read_bytes() != lab.original:
                trace.log("tool", "Emergency restore", {}, {"observed": lab.restore()})
        except (OSError, RuntimeError):
            outcome = "Unresolved: restore failed, stop and inspect"
    print(outcome)
    return trace.finish(outcome)


def run(build, recommend, check_first):
    parser = argparse.ArgumentParser()
    parser.add_argument("--replay", action="store_true")
    parser.add_argument("--encore", action="store_true")
    args = parser.parse_args()
    if args.replay:
        print("Offline replay. Qwen4 choices are saved. Game tests still run locally.")
        client = None
    else:
        print("Live Qwen4. Up to six requests containing only fictional observations and tool names.")
        if input("Type send to begin: ").strip() != "send":
            raise SystemExit("Canceled before the request.")
        client = model()
    with Lab("encore" if args.encore else "club") as lab:
        record = investigate(lab, build, recommend, check_first, client)
        save(record)
        if record["result"].startswith("Ready"):
            print("Test the result in game/index.html. Choose the glow-only repair.")
        elif record["result"].startswith("Unresolved: limit"):
            print("Stop. Hand off the original build, test results and your next question.")
