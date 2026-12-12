"""One reproducible run. Validation controls selection. Only evaluation reads test labels for scoring."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory, mkdtemp
from tasks import (LABELS, approved, audit, baselines, closest, digest, folder, group_task,
                   heldout, match, metrics, partition, propose, read, review, split, advice, SEAL)
from setup_model import REVISION

TRAIN = "6537f17947ae6c1191860d876927a33feae3a33f417079011350bd192dd463ce"
VALID = "c57d6c023fc7a0c80e6fa9fd12f135373b5e5c0830e81663b9540f67c7e333b9"
RUNS = Path("runs")


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")


def dataset():
    train, val = read(3, "training.json"), split()[1]
    if (digest(train), digest(val)) != (TRAIN, VALID):
        raise ValueError("The frozen training or validation data changed. Restore the course files.")
    return train, val


def model():
    from engine import TicketModel
    return TicketModel(LABELS)


def winner(results):
    return max(results, key=lambda r: (r["score"], -r["rank"]))


def fit(rank):
    train, val = dataset()
    m = model()
    texts = [r["text"] for r in val]
    before = m.predict(texts)
    stats = m.train(train, rank=rank, lr=0.005, epochs=6)
    if not stats["changed"]:
        raise RuntimeError("No low-rank weight changed. Do not report a completed update.")
    out = m.predict(texts)
    return m, dict(rank=rank, stats=stats, base=before, predictions=out, score=metrics(val, out)["macro_f1"])


def select(extra=False):
    """Choose on validation only. The optional challenge cannot replace the release plan."""
    results = [fit(rank)[1] for rank in ([2, 4, 8] if extra else [2, 4])]
    return dict(trials=results, rank=winner(results)["rank"])


def freeze(path):
    plan = dict(revision=REVISION, train=TRAIN, validation=VALID, seal=SEAL, seed=73,
                lr=0.005, epochs=6, criterion="highest validation macro F1, lower rank on ties",
                selection=select())
    write(path / "selection.json", plan)
    return plan


def roundtrip(path, plan):
    train, val = dataset()
    pick = plan["selection"]
    chosen = winner(pick["trials"])
    m, result = fit(pick["rank"])
    if result["predictions"] != chosen["predictions"]:
        raise ValueError("Validation predictions changed before export.")
    where = path / "adapter"
    m.save(where)
    restored = model()
    restored.load(where)
    texts = [r["text"] for r in val]
    live = restored.predict(texts)
    off = restored.predict(texts, disable=True)
    again = restored.predict(texts)
    if not (live == result["predictions"] == again and off == result["base"]):
        raise ValueError("Reload or rollback changed predictions.")
    return restored, dict(rank=pick["rank"], base=off, predictions=live, reenabled=again,
                          reload_equal=True, rollback_equal=True)


def local(n, change=False, save=True):
    """Run on CPU. Never use held-out labels to select weights."""
    train, val = dataset()
    if n == 4:
        m = model()
        return {"tokens": {r["id"]: m.tokenize(r["text"]) for r in val},
                "base": m.predict([r["text"] for r in val])}
    if n == 5:
        return fit(2 if change else 4)[1]
    if n == 6:
        return select(change)
    if save:
        RUNS.mkdir(exist_ok=True)
        path = Path(mkdtemp(prefix=f"lab{n:02d}-", dir=RUNS))
    else:
        scratch = TemporaryDirectory()
        path = Path(scratch.name)
    try:
        plan = freeze(path)
        restored, record = roundtrip(path, plan)
        if n == 7:
            return record
        # The on-disk selection and all model parameters are fixed before loading test inputs.
        if json.loads((path / "selection.json").read_text(encoding="utf-8")) != plan:
            raise ValueError("Selection changed.")
        test = heldout()
        texts = [r["text"] for r in test]
        return dict(rank=record["rank"], selection=plan["selection"],
                    base=restored.predict(texts, disable=True), adapter=restored.predict(texts))
    finally:
        if not save:
            scratch.cleanup()
        else:
            print("Local selection and adapter directory:", path)


def siu_run(n, api, result):
    train, val = split()
    if n == 1:
        return baselines(api, read(1), train)
    if n == 2:
        return group_task(api, train)
    if n == 3:
        return propose(api, train)
    if n == 6:
        chosen = winner(result["trials"])
        return advice(api, val, chosen["base"] if chosen["score"] == 1 else chosen["predictions"])
    rows = heldout() if n == 8 else val
    out = {"Qwen4": api.classify(rows)}
    if n == 8:
        out["D3-Nano"] = [api.d3(r["text"]) for r in rows]
    return out


def run(n, *, change=False, fixture=False, api=None, save=True):
    train, val = split()
    result = {}
    if n == 2:
        audit(train, val, heldout())
    if n == 3 and approved() != read(3, "training.json"):
        raise ValueError("Reviewed data and training copy differ.")
    if n >= 4:
        key = "alternate" if change and n in (5, 6) else "local"
        result = read(n, "fixture.json")[key] if fixture else local(n, change, save)
    if api is not None:
        remote = siu_run(n, api, result)
    else:
        obj = read(n, "fixture.json")
        remote = obj["siu"] if n >= 4 else obj
    return dict(lab=n, change=change, cpu=(n >= 4 and not fixture), live=api is not None,
                local=result, siu=remote)


def scoreline(rows, out):
    s = metrics(rows, out)
    return f"{s['correct']}/{len(rows)}", f"{s['macro_f1']:.3f}"


def display(record):
    """Same observations in the accessible terminal and browser views."""
    n, change, result, remote = (record[k] for k in ("lab", "change", "local", "siu"))
    train, val = split()
    details = []
    if n == 1:
        rows = read(1)
        hints = [closest(r["text"], train) for r in rows]
        if change:
            head = ["Probe", "Match", "Training example"]
            table = [[r["id"], h["id"], h["text"]] for r, h in zip(rows, hints)]
            message = "Retrieval adds labeled examples to the prompt. It changes no model weights."
        else:
            head = ["Ticket", "Expected", "Qwen4", "With retrieval", "D3-Nano"]
            table = [[r["id"], r["label"]] + [remote[k][i] for k in ("Qwen4", "retrieval", "D3-Nano")] for i, r in enumerate(rows)]
            message = "Compare three predictions for each ticket. A tie on three examples leaves room for uncertainty."
        details = [f'{r["id"]}  {r["text"]}' for r in rows]
    elif n == 2:
        if change:
            groups = read(2, "groups.json")
            groups["validation"].append("mail")
            try:
                partition(train + val, groups)
            except ValueError:
                message = "Blocked. The mail group cannot appear in both training and validation."
            else:
                raise RuntimeError("Leakage was missed.")
            head = ["Probe", "Qwen4 match", "Same group?"]
            lookup = {r["id"]: r["group"] for r in train}
            table = [[a, b, str(lookup[a] == lookup[b])] for a, b in remote.items()]
        else:
            head = ["Split", "Tickets", "Groups", "Use"]
            table = [[part, len(rows), len(set(r["group"] for r in rows)), why] for part, rows, why in
                     [("Train", train, "Learn"), ("Validation", val, "Choose rank"), ("Test", heldout(), "Evaluate once")]]
            message = "No groups cross the split. All nine reviewed test tickets match the seal."
        details = ["Test SHA-256  " + SEAL, "Qwen4 pairs  " + json.dumps(remote)]
    elif n == 3:
        proposals = read(3)
        if change:
            proposals[0]["review"] = "hold"
        good, why = review(proposals, train, val, heldout())
        head = ["Review outcome", "Count", "IDs"]
        table = [[v, why.count(v), ", ".join(p["id"] for p, w in zip(proposals, why) if w == v)] for v in dict.fromkeys(why)]
        message = f"{len(good)} examples pass. {len(train)+len(good)} training rows in this illustration. The frozen copy is unchanged."
        details = ["Separate Qwen4 proposals for review only. They cannot update training.json."] + [
            f'{x["id"]} from {x["source"]} · {x["label"]} · {x["text"]}' for x in remote]
    elif n == 4:
        k = read(4)["alternate" if change else "example"]
        row = next(r for r in val if r["id"] == k)
        message = f'{k} · {row["text"]}'
        head = ["Model", "Prediction", "Correct", "Macro F1"]
        table = [[name, out[val.index(row)], *scoreline(val, out)] for name, out in [("Base", result["base"]), ("Qwen4", remote["Qwen4"])]]
        details = ["Tokens  " + "  ".join(result["tokens"][k]), "The base has a newly initialized classification head."]
    elif n == 5:
        stats = result["stats"]
        proof = "LoRA weights changed." if record["cpu"] else "Recorded LoRA update."
        message = f'Rank {result["rank"]} · {stats["trainable"]:,} of {stats["total"]:,} parameters trainable. {proof}'
        head = ["Validation", "Correct", "Macro F1"]
        table = [[key, *scoreline(val, out)] for key, out in [("Base", result["base"]), ("Adapter", result["predictions"]), ("Qwen4", remote["Qwen4"])]]
        details = ["Mean loss by epoch  " + " → ".join(f"{v:.3f}" for v in stats["losses"]),
                   f'Low-rank weights  {stats["lora"]}   •   Classifier  {stats["head"]}',
                   f'Optimizer steps  {stats["steps"]}   •   Frozen base  {stats["base"]:,}']
    elif n == 6:
        message = f'Rank {result["rank"]} wins on validation. ' + ("Exploratory run only." if change else "Ties go to the smaller rank.")
        head = ["Rank", "Trainable", "Correct", "Macro F1"]
        table = [[t["rank"], t["stats"]["trainable"], *scoreline(val, t["predictions"])] for t in result["trials"]]
        details = [remote["pattern"], "Proposed probe  " + remote["probe"],
                   "Qwen4 examined " + ("base errors." if winner(result["trials"])["score"] == 1 else "adapter errors.")]
    elif n == 7:
        key = "base" if change else "predictions"
        message = "Adapter disabled. Original predictions restored." if change else "Reloaded predictions match. Re-enabling also matches."
        head = ["Mode", "Correct", "Macro F1"]
        table = [[k, *scoreline(val, out)] for k, out in [("Disabled" if change else "Reloaded",result[key]), ("Qwen4", remote["Qwen4"])]]
        details = [r["id"] + "  " + result[key][i] + "   •   Qwen4  " + remote["Qwen4"][i] for i, r in enumerate(val)]
    else:
        test = heldout()
        message = f'Frozen rank {result["rank"]} · Same nine tickets for all four systems.'
        outputs = {"Base": result["base"], "Adapter": result["adapter"], **remote}
        head = ["System", "Access F1", "Network F1", "Printing F1"] if change else ["System", "Correct", "Macro F1"]
        table = []
        for name, pred in outputs.items():
            scores = metrics(test, pred)
            cells = [f'{scores["classes"][k]["f1"]:.3f}' for k in LABELS] if change else list(scoreline(test, pred))
            table.append([name, *cells])
        details = ["Three examples per class. A single error changes accuracy by 11.1 percentage points."]
    if n in (4, 5, 6, 8):
        refs = heldout() if n == 8 else val
        pred = ({"Base": result["base"], "Adapter": result["adapter"], **remote} if n == 8 else
                {str(t["rank"]): t["predictions"] for t in result["trials"]} if n == 6 else
                {"Base": result["base"], **({"Adapter": result["predictions"]} if n == 5 else {}), **remote})
        details += [r["id"] + "  Expected " + r["label"] + "  |  " + "  |  ".join(f"{k} {p[i]}" for k, p in pred.items()) for i,r in enumerate(refs)]
    return message, head, table, details
