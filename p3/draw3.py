"""The by-hand draw of PROTOCOL3.md.

    python p3/draw3.py order RESULTS p3/chosen.json    writes p3/order.json, the whole shuffled lists
    python p3/draw3.py pick                            goes down them with p3/judged.tsv, writes p3/drawn.json
    python p3/draw3.py lot 1 RESULTS                   puts the classes of p3/more1.json behind them (from round 13 on)

judged.tsv: class, yes or no (does the library itself raise it), and the place or the reason. "pick" says
which classes it still needs. It never looks past the class that fills a group. If a list ends before its group
is full, and the round has a more1.json, `pick` asks for that lot and writes nothing. `lot` takes only the lot
that `pick` asks for, and only for the groups that are not full.
"""

import json
import os
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / os.environ.get("ROUND", "p3")  # the folder with the lists of the round
sys.path.insert(0, str(HERE.parent / "a1"))
from facts import classes, load  # noqa: E402

SEED = {"p3": 20261225, "p4": 20261226, "p5": 20261227, "p6": 20261228, "p7": 20261229, "p8": 20261230, "p9": 20261231, "p10": 20270101, "p11": 20270102, "p12": 20270103, "p13": 20270104, "p14": 20270105, "p15": 20270106, "p16": 20270107}[DATA.name]
WANTED = {"crash": 20, "fine": 20, "carries": 10}
MOST = 2  # of one project, in each group
TOOL = {"p14": "4f3e5afe91f235b612d3737b0f9e3858706a4e44", "p15": "0d54f33df1b5897c2583b7e70d5736e42a1e1862", "p16": "2675a084e7f8c42ef2730878b150e7382685e76e"}  # the 60 and every lot have to be of this commit
LOTS = 3  # more1.json to more3.json, chosen and committed with chosen.json


def shuffled(results, chosen, lot=None):
    """The classes of each group. A lot has a shuffle of its own, from the same seed and its name."""
    projects = load(results, chosen)
    lost = [project["project"] for project in projects if "lost" in project]
    if lost:
        raise SystemExit(f"void, not all projects of {Path(chosen).name} are in {results}: {' '.join(lost)}")
    tool = TOOL.get(DATA.name)
    if tool and any(project.get("commit") != tool for project in projects):
        raise SystemExit(f"void, {results} is not of {tool}")
    rows = [row for project in projects for row in classes(project)]
    kept = {id(r) for r in rows if r.get("a", {}).get("carries")}
    groups = {
        "crash": [r for r in rows if r["says a"] == "crash"],
        "fine": [r for r in rows if r["says a"] == "ok" and r["own constructor"] and id(r) not in kept],
        "carries": [r for r in rows if id(r) in kept],
    }
    out = {}
    for kind, mine in groups.items():
        mine.sort(key=lambda r: (r["cls"], r["project"]))
        random.Random(f"{SEED}-{kind}" + (f"-{lot}" if lot else "")).shuffle(mine)
        out[kind] = [
            {"project": r["project"], "cls": r["cls"], "carries": r.get("a", {}).get("carries") or {}}
            for r in mine
        ]
    return out


def order(results, chosen):
    old = DATA / "order.json"
    if old.exists() and '"lot"' in old.read_text("utf-8"):
        raise SystemExit("a lot was taken already, the order stands")
    out = shuffled(results, chosen)
    (DATA / "order.json").write_text(json.dumps(out, indent=1) + "\n", "utf-8")
    print({kind: len(mine) for kind, mine in out.items()})


def lot(number, results):
    if (DATA / "drawn.json").exists():
        raise SystemExit("the draw is made, no lot runs after it")
    name, short = wanting()
    if name != f"more{number}":
        raise SystemExit(f"more{number} is not the lot that is needed now: {name}")
    lists = json.loads((DATA / "order.json").read_text("utf-8"))
    for kind, rows in shuffled(results, DATA / f"{name}.json", name).items():
        if kind in short:
            lists[kind] = [row for row in lists[kind] if row.get("lot") != name]  # of a try that broke off
            lists[kind] += [{**row, "lot": name} for row in rows]
            print(kind, len(rows), "classes more, from", len({row["project"] for row in rows}), "projects")
    (DATA / "order.json").write_text(json.dumps(lists, indent=1) + "\n", "utf-8")
    with (DATA / "lots.txt").open("a", encoding="utf-8") as log:
        log.write(f"{name} {' '.join(short)}\n")


def wanting():
    """The lot that is needed now, if there is one left, and the groups that it is for."""
    drawn, _, open_ = go_down(quiet=True)
    short = [kind for kind in drawn if len(drawn[kind]) < WANTED[kind]]
    log = DATA / "lots.txt"  # the lots that were taken
    number = len(log.read_text("utf-8").splitlines() if log.exists() else []) + 1
    left = number <= LOTS and (DATA / f"more{number}.json").exists()
    return (f"more{number}" if short and left and not any(open_.values()) else None), short


def pick():
    drawn, passed, open_ = go_down()
    if any(open_.values()):
        return
    name, short = wanting()
    if short:
        print("not full:", *short, "->", f"run {name}.json" if name else "no lot is left, the marks of these fail")
    if not name:
        text = json.dumps({"drawn": drawn, "passed over": passed}, indent=1)
        (DATA / "drawn.json").write_text(text + "\n", "utf-8")


def go_down(quiet=False):
    lines = (DATA / "judged.tsv").read_text("utf-8").splitlines() if (DATA / "judged.tsv").exists() else []
    judged = {cls: said for cls, said, _ in (line.split("\t") for line in lines if line.strip())}
    if set(judged.values()) - {"yes", "no"}:
        raise SystemExit("judged.tsv takes yes or no")
    drawn, passed, open_ = {}, {}, {}
    taken = set()  # a class stands in one group only
    for kind, rows in json.loads((DATA / "order.json").read_text("utf-8")).items():
        count, mine, no, todo = Counter(), [], [], []
        for row in rows:
            if len(mine) + len(todo) == WANTED[kind]:
                break
            if count[row["project"]] == MOST or row["cls"] in taken | {r["cls"] for r in mine + todo}:
                continue
            said = judged.get(row["cls"])
            if said == "no":
                no.append(row["cls"])
                continue
            count[row["project"]] += 1
            (todo if said is None else mine).append(row)
        taken.update(row["cls"] for row in mine)
        drawn[kind], passed[kind], open_[kind] = mine, no, todo
    for kind, todo in () if quiet else open_.items():
        print(kind, len(drawn[kind]), "drawn,", len(passed[kind]), "passed over,", len(todo), "to judge")
        for row in todo:
            print("  ", row["project"], row["cls"], row["carries"] or "")
    return drawn, passed, open_


if __name__ == "__main__":
    {"order": order, "pick": pick, "lot": lot}[sys.argv[1]](*sys.argv[2:4])
