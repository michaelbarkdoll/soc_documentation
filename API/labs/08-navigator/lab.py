"""Translate travel requests into constraints on a fictional campus graph."""

import heapq
import json
import math
import re

TITLE = "AI Campus Navigator"
LABEL = "Route on the fictional campus, for example From Gate to Library without stairs"
DEFAULT = "From Gate to Library without stairs"
PROMPTS = [
    "From Gate to Library",
    "From Gate to Library without stairs and avoid Union",
    "From Hall to Studio avoid Quad",
    "From Library to Gate without stairs",
]
# Coordinates are metres on a fictional, flat campus grid.
NODES = {
    "Gate": [0, 130], "Hall": [130, 130], "Quad": [260, 130],
    "Studio": [390, 130], "Library": [520, 130],
    "Union": [130, 0], "Museum": [390, 0],
    "Garden": [130, 260], "Cafe": [390, 260],
}
# Each undirected edge is (endpoint A, endpoint B, stairs, extra walk in metres).
ROADS = [
    ("Gate", "Hall", False, 0), ("Hall", "Quad", False, 0),
    ("Quad", "Studio", True, 0), ("Studio", "Library", False, 0),
    ("Gate", "Union", False, 0), ("Union", "Museum", False, 0),
    ("Museum", "Library", False, 0), ("Hall", "Union", False, 0),
    ("Studio", "Museum", False, 0), ("Hall", "Garden", False, 0),
    ("Gate", "Garden", False, 0), ("Garden", "Cafe", False, 30),
    ("Cafe", "Library", False, 0), ("Studio", "Cafe", False, 0),
]
LOCAL = re.compile(
    r"from (\w+) to (\w+)( without stairs)?(?:(?: and)? avoid (\w+))?[.!?]?", re.I)
FIELDS = {"start", "end", "step_free", "avoid"}


def validate(plan):
    if (not isinstance(plan, dict) or set(plan) != FIELDS
            or type(plan["step_free"]) is not bool):
        raise ValueError("A route needs start, end, step_free (boolean) and avoid.")
    for field in ("start", "end", "avoid"):
        if field == "avoid" and plan[field] is None:
            continue
        if not isinstance(plan[field], str) or plan[field] not in NODES:
            raise ValueError("Choose places from " + ", ".join(NODES) + ".")
    if plan["avoid"] in (plan["start"], plan["end"]):
        raise ValueError("The place to avoid cannot be the start or the destination.")
    return plan


def parse_local(text):
    match = LOCAL.fullmatch(" ".join(text.split()))
    if not match:
        return None
    start, end, stairs, avoid = match.groups()
    return validate({"start": start.title(), "end": end.title(),
                     "step_free": bool(stairs), "avoid": avoid.title() if avoid else None})


def interpret(api, text):
    if not text.strip():
        raise ValueError("Enter a route between two places.")
    local = parse_local(text)
    if api is None:
        if local is None:
            raise ValueError("Use 'From Gate to Library without stairs and avoid Union' "
                             "or use live mode for natural language.")
        return local
    reply = api.chat(
        "Available places: " + ", ".join(NODES) + ".\n"
        'Translate the request to exactly one JSON object with keys "start", "end", '
        '"step_free" (true if stairs must be avoided, false otherwise), and "avoid" '
        "(one place name or null). Use exact place names. For an unknown place, "
        "unsupported restriction or ambiguity return {}. Do not compute a route.\nRequest: "
        + text,
        system="Extract route constraints for a fictional campus. Output only JSON.",
        max_tokens=768,
    )
    raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", reply.strip(), flags=re.I)
    try:
        plan = validate(json.loads(raw))
    except json.JSONDecodeError as error:
        raise ValueError("Invalid JSON from the interpreter. Try a sample route.") from error
    if local is not None and plan != local:
        raise ValueError("The model disagreed with the explicit route request. "
                         "Check the constraints and retry before routing.")
    return plan


def build_graph(plan):
    available = {name: {} for name in NODES if name != plan["avoid"]}
    for a, b, stairs, extra in ROADS:
        if (stairs and plan["step_free"]) or a not in available or b not in available:
            continue
        distance = math.ceil(math.dist(NODES[a], NODES[b])) + extra
        available[a][b] = available[b][a] = distance
    return available


def shortest(graph, start, end, use_heuristic):
    """Dijkstra uses priority g. A* uses priority g+h, the cost and a lower bound."""
    def lower_bound(node):
        if use_heuristic:
            return math.floor(math.dist(NODES[node], NODES[end]))
        return 0

    costs = {start: 0}
    previous = {}
    queue = [(lower_bound(start), 0, start)]
    expanded = []
    while queue:
        _, distance, name = heapq.heappop(queue)
        if distance != costs[name]:
            continue  # Discard a stale queue entry after a better route was found.
        expanded.append(name)
        if name == end:
            path = [end]
            while path[-1] != start:
                path.append(previous[path[-1]])
            path.reverse()
            return {"Distance (m)": distance, "Path": path, "Expanded": expanded}
        for neighbor, length in graph[name].items():
            new = distance + length
            if new < costs.get(neighbor, math.inf):
                costs[neighbor] = new
                previous[neighbor] = name
                heapq.heappush(queue, (new + lower_bound(neighbor), new, neighbor))
    return {"Distance (m)": None, "Path": [], "Expanded": expanded}


def run(api, text: str) -> dict:
    plan = interpret(api, text)
    graph = build_graph(plan)
    baseline = shortest(graph, plan["start"], plan["end"], False)
    route = shortest(graph, plan["start"], plan["end"], True)
    if baseline["Distance (m)"] != route["Distance (m)"]:
        raise RuntimeError("Path costs disagree. Check the heuristic and edge weights.")
    path = route["Path"]
    legs = [{"From": a, "To": b, "Metres": graph[a][b]} for a, b in zip(path, path[1:])]
    if path and sum(row["Metres"] for row in legs) != route["Distance (m)"]:
        raise RuntimeError("Route legs and final cost disagree.")
    return {
        "Route": " → ".join(path) if path else "No route meets the restrictions.",
        "Distance (m)": route["Distance (m)"],
        "Interpretation": plan,
        "Campus": "Fictional teaching map only. Inspect the constraints before accepting the route.",
        "Legs": legs,
        "Search comparison": [
            {"Algorithm": name, "Distance (m)": outcome["Distance (m)"],
             "Expanded nodes": len(outcome["Expanded"]),
             "Visit order": ", ".join(outcome["Expanded"])}
            for name, outcome in [("Dijkstra", baseline), ("A*", route)]
        ],
        "Map": {"nodes": {name: NODES[name] for name in graph},
                "edges": [[a, b] for a, neighbors in graph.items() for b in neighbors if a < b],
                "path": path},
    }
