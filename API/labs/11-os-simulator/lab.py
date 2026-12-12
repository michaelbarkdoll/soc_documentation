"""An event-driven CPU simulator and three related OS experiments. No system processes run."""

from collections import deque
from statistics import mean


# All intervals are half open. A lower priority number is more urgent.
WORKLOAD = [
    {"id": "P1", "arrival": 0, "burst": 7, "priority": 3},
    {"id": "P2", "arrival": 1, "burst": 3, "priority": 1},
    {"id": "P3", "arrival": 2, "burst": 2, "priority": 2},
    {"id": "P4", "arrival": 4, "burst": 1, "priority": 4},
]
REFERENCES = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
ALLOCATIONS = ["+A:8", "+B:6", "+C:8", "-B", "+D:12", "-C", "+E:12"]
POLICIES = ("FCFS", "SJF", "Priority", "RR")


def bounded(value, low, high, field):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{field} must be an integer from {low} through {high}.")
    return value


def schedule(jobs, policy, quantum=2):
    """Simulate one CPU, no I/O and zero dispatch overhead. Equal arrivals keep input order."""
    if policy not in POLICIES:
        raise ValueError(f"Choose one of {', '.join(POLICIES)}.")
    bounded(quantum, 1, 20, "quantum")
    if not isinstance(jobs, list) or not 1 <= len(jobs) <= 8:
        raise ValueError("Provide one to eight jobs.")
    table = {}
    for job in jobs:
        if not isinstance(job, dict):
            raise ValueError("Each job must be an object with id, arrival, burst and priority.")
        name = job.get("id")
        if (not isinstance(name, str) or not name.isascii() or not name.isalnum()
                or len(name) > 8 or name in table or name == "idle"):
            raise ValueError("Use unique alphanumeric job IDs of 1 to 8 characters, excluding idle.")
        table[name] = {k: bounded(job.get(k), low, high, k)
                       for k, low, high in (("arrival", 0, 100), ("burst", 1, 25), ("priority", 0, 99))}
    pending = deque(sorted(table, key=lambda p: table[p]["arrival"]))
    remaining = {p: job["burst"] for p, job in table.items()}
    ready, trace = [], []
    first, finish = {}, {}
    now = 0

    def admit():
        while pending and table[pending[0]]["arrival"] <= now:
            ready.append(pending.popleft())

    while pending or ready:
        if not ready and now < table[pending[0]]["arrival"]:
            start = table[pending[0]]["arrival"]
            trace.append(["idle", now, start])
            now = start
        admit()
        if policy in ("SJF", "Priority"):
            field = "burst" if policy == "SJF" else "priority"
            # min() keeps the earliest ready job when two keys tie.
            pid = min(ready, key=lambda p: table[p][field])
            ready.remove(pid)
        else:
            pid = ready.pop(0)
        first.setdefault(pid, now)
        step = min(remaining[pid], quantum) if policy == "RR" else remaining[pid]
        trace.append([pid, now, now + step])
        now += step
        remaining[pid] -= step
        admit()  # Arrival at the time slice boundary precedes the requeued job.
        if remaining[pid]:
            ready.append(pid)
        else:
            finish[pid] = now

    metrics = {}
    for pid, job in table.items():
        turnaround = finish[pid] - job["arrival"]
        metrics[pid] = {
            "first": first[pid], "finish": finish[pid],
            "turnaround": turnaround, "wait": turnaround - job["burst"],
            "response": first[pid] - job["arrival"],
        }
    averages = {field: round(mean(v[field] for v in metrics.values()), 3)
                for field in ("wait", "response", "turnaround")}
    return {"trace": trace, "jobs": metrics, "averages": averages}


def replace_pages(pages, capacity, policy):
    """Show the frame contents after each reference. The leftmost page is the next victim."""
    bounded(capacity, 1, 8, "frames")
    if policy not in ("FIFO", "LRU"):
        raise ValueError("Choose FIFO or LRU.")
    if not isinstance(pages, list) or not 1 <= len(pages) <= 40:
        raise ValueError("Provide one to forty page references.")
    frames, trace = [], []
    faults = 0
    for page in pages:
        bounded(page, 0, 999, "page")
        miss = page not in frames
        evicted = None
        if miss:
            faults += 1
            if len(frames) == capacity:
                evicted = frames.pop(0)
            frames.append(page)
        elif policy == "LRU":
            frames.remove(page)
            frames.append(page)
        trace.append({"page": page, "miss": miss, "evicted": evicted, "frames": frames.copy()})
    return {"faults": faults, "hits": len(pages) - faults, "trace": trace}


def allocate(operations, capacity=32, policy="first"):
    """Contiguous blocks, no compaction. A failed allocation leaves the map unchanged."""
    bounded(capacity, 1, 1024, "memory")
    if policy not in ("first", "best"):
        raise ValueError("Choose first or best fit.")
    if not isinstance(operations, list) or not 1 <= len(operations) <= 30:
        raise ValueError("Supply 1 to 30 operations, for example +A:8 or -A.")
    holes, occupied, trace = [(0, capacity)], {}, []
    for op in operations:
        if not isinstance(op, str) or len(op) < 2 or not op[1].isascii() or not op[1].isupper():
            raise ValueError("Use +A:8 to allocate or -A to free.")
        name = op[1]
        if op[0] == "+" and op[2:3] == ":" and op[3:].isdecimal():
            size = bounded(int(op[3:]), 1, 1024, "allocation")
            if name in occupied:
                raise ValueError(f"{name} already owns a block.")
            candidates = [hole for hole in holes if hole[1] >= size]
            if candidates:
                base, length = (candidates[0] if policy == "first"
                                else min(candidates, key=lambda h: h[1]))
                holes.remove((base, length))
                if length > size:
                    holes.append((base + size, length - size))
                    holes.sort()
                occupied[name] = (base, size)
                outcome = f"allocated at {base}"
            elif sum(length for _, length in holes) >= size:
                outcome = "external fragmentation"
            else:
                outcome = "insufficient space"
        elif op[0] == "-" and len(op) == 2 and name in occupied:
            blocks = sorted(holes + [occupied.pop(name)])
            holes = []
            for base, length in blocks:
                if holes and holes[-1][0] + holes[-1][1] == base:
                    start, prev = holes.pop()
                    holes.append((start, prev + length))
                else:
                    holes.append((base, length))
            outcome = "released"
        else:
            raise ValueError(f"Invalid operation or release of an unallocated block: {op!r}.")
        trace.append({"operation": op, "result": outcome, "holes": [list(h) for h in holes]})
    return trace


def deadlock(waits):
    """Find a cycle for single-instance resources, one outstanding request per process."""
    if not isinstance(waits, dict) or len(waits) > 20:
        raise ValueError("Supply a wait-for mapping with at most twenty edges.")
    for pid in [*waits, *waits.values()]:
        if not isinstance(pid, str) or not pid.isascii() or not pid.isalnum() or len(pid) > 8:
            raise ValueError("Use short alphanumeric process IDs in the wait-for graph.")
    for source in waits:
        path = []
        node = source
        while node in waits:
            if node in path:
                return path[path.index(node):] + [node]
            path.append(node)
            node = waits[node]
    return []


def gantt(trace):
    """A text Gantt chart. Use a compact interval list when the timeline is long."""
    if trace[-1][2] > 80:
        return " | ".join(f"{p} [{a},{b})" for p, a, b in trace)
    lanes = {}
    for p, a, b in trace:
        lane = lanes.setdefault(p, ["."] * trace[-1][2])
        lane[a:b] = "#" * (b - a)
    ticks = "".join(str(i % 10) for i in range(trace[-1][2]))
    return "\n".join([f"{'tick':>8}  {ticks}"] + [
        f"{p:>8}  {''.join(lane)}" for p, lane in lanes.items()
    ])


TITLE = "AI Operating Systems Simulator"
DEFAULT = "rr 2"
PROMPTS = ["rr 1", "rr 8", "priority", "sjf", "fcfs", "paging 3", "paging 4",
           "memory first", "memory best", "deadlock P1>P2 P2>P3 P3>P1",
           "deadlock P1>P2 P2>P3", "rr 2 A/0/4/1 B/2/3/1 C/10/1/2"]
LABEL = "Experiment, e.g. rr 2, paging 3, memory first, or deadlock P1>P2 P2>P1"


def integers(words):
    if any(not w.isascii() or not w.isdecimal() or len(w) > 4 for w in words):
        raise ValueError("Use small nonnegative whole numbers for times, sizes and page IDs.")
    return [int(w) for w in words]


def parse_jobs(words):
    jobs = []
    for word in words:
        fields = word.split("/")
        if len(fields) != 4:
            raise ValueError("Use ID/arrival/burst/priority for each custom job.")
        arrival, burst, priority = integers(fields[1:])
        jobs.append({"id": fields[0], "arrival": arrival, "burst": burst, "priority": priority})
    return jobs or WORKLOAD


def cpu_experiment(policy, args):
    quantum = integers(args[:1])[0] if policy == "RR" and args else 2
    jobs = parse_jobs(args[1:] if policy == "RR" else args)
    runs = {p: schedule(jobs, p, quantum) for p in POLICIES}
    selected = runs[policy]
    last = jobs[-1]["id"]
    other = "Priority" if policy != "Priority" else "RR"
    wait = selected["jobs"][last]["wait"]
    other_wait = runs[other]["jobs"][last]["wait"]
    summary = (
        f"{last} waited {wait} ticks under {policy} and {other_wait} under {other}. "
        "Compute waiting time as finish minus arrival minus CPU burst. "
        "Compare the dispatch order before generalizing from a single workload."
    )
    return {
        "Policy": policy, "RR quantum": quantum, "Workload": jobs,
        "Timeline": [{"process": p, "start": a, "end": b} for p, a, b in selected["trace"]],
        "Gantt chart": gantt(selected["trace"]),
        "Per job": [{"process": p, **m} for p, m in selected["jobs"].items()],
        "Mean ticks": [{"policy": p, **runs[p]["averages"]} for p in POLICIES],
        "Comparison timeline": " ".join(f"{p}[{a},{b})" for p, a, b in runs[other]["trace"]),
        "Check": summary,
    }


def run(api, text):
    """Parse a small command language. The simulator is authoritative for every number."""
    words = text.split()
    if not words or len(text) > 500:
        raise ValueError("Enter one experiment of up to 500 characters.")
    cmd, args = words[0].lower(), words[1:]
    policies = {p.lower(): p for p in POLICIES}
    if cmd in policies:
        data = cpu_experiment(policies[cmd], args)
    elif cmd == "paging":
        nums = integers(args)
        frames = nums[0] if nums else 3
        pages = nums[1:] or REFERENCES
        a, b = (replace_pages(pages, frames, p) for p in ("FIFO", "LRU"))
        data = {
            "Frames": frames, "Pages": pages, "FIFO faults": a["faults"], "LRU faults": b["faults"],
            "References": [
                {"page": f["page"], "FIFO": f["frames"], "FIFO miss": f["miss"],
                 "LRU": l["frames"], "LRU miss": l["miss"]}
                for f, l in zip(a["trace"], b["trace"])
            ],
            "Check": "The leftmost frame holds the next victim. Only LRU changes order on a hit.",
        }
    elif cmd == "memory":
        policy = args[0].lower() if args else "first"
        data = {"Policy": policy, "Memory units": 32,
                "Allocation trace": allocate(args[1:] or ALLOCATIONS, policy=policy),
                "Check": "Each free block is [base, size]. Compare total free space with the largest block."}
    elif cmd == "deadlock":
        waits = {}
        for edge in args or ["P1>P2", "P2>P1"]:
            parts = edge.split(">")
            if len(parts) != 2 or parts[0] in waits:
                raise ValueError("Use one holder per blocked process, for example P1>P2 P2>P1.")
            waits[parts[0]] = parts[1]
        cycle = deadlock(waits)
        data = {"Waits for": waits, "Cycle": cycle, "Deadlock": bool(cycle),
                "Check": "An edge A>B means A waits for a resource held by B. Each resource has one instance."}
    else:
        raise ValueError("Choose fcfs, sjf, priority, rr, paging, memory or deadlock.")

    if api is not None:
        import json
        facts = {k: v for k, v in data.items() if k != "Gantt chart"}
        explanation = api.chat(
            "Explain one observable result in this simulation using at least one exact value or "
            "transition from the supplied trace. Give one follow-up experiment. "
            "Use at most 90 words. Lower numeric priority wins. SJF and Priority are nonpreemptive. "
            "RR admits arrivals at the boundary before requeuing the previous job.\n"
            + json.dumps(facts, separators=(",", ":")),
            system="You are an operating systems instructor. Use only the supplied observations.",
            max_tokens=2048,
        )
        data["AI explanation"] = (
            "Unverified model output. Recompute every number from the trace before using it.\n\n"
            + explanation
        )
    else:
        data["Study prompt"] = "Predict a change to one input, rerun, then explain the first differing decision."
    return data
