"""The by-hand draw of PROTOCOL3.md.

    python p3/draw3.py order RESULTS p3/chosen.json    writes p3/order.json, the whole shuffled lists
    python p3/draw3.py pick                            goes down them with p3/judged.tsv, writes p3/drawn.json

judged.tsv: class, yes or no (does the library itself raise it), and the place or the reason. "pick" says
which classes it still needs. It never looks past the class that fills a group.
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

SEED = {"p3": 20261225, "p4": 20261226, "p5": 20261227, "p6": 20261228, "p7": 20261229, "p8": 20261230, "p9": 20261231, "p10": 20270101, "p11": 20270102, "p12": 20270103, "p13": 20270104}[DATA.name]
WANTED = {"crash": 20, "fine": 20, "carries": 10}
MOST = 2  # of one project, in each group


def order(results, chosen):
    rows = [row for project in load(results, chosen) for row in classes(project)]
    kept = {id(r) for r in rows if r.get("a", {}).get("carries")}
    groups = {
        "crash": [r for r in rows if r["says a"] == "crash"],
        "fine": [r for r in rows if r["says a"] == "ok" and r["own constructor"] and id(r) not in kept],
        "carries": [r for r in rows if id(r) in kept],
    }
    out = {}
    for kind, mine in groups.items():
        mine.sort(key=lambda r: (r["cls"], r["project"]))
        random.Random(f"{SEED}-{kind}").shuffle(mine)
        out[kind] = [
            {"project": r["project"], "cls": r["cls"], "carries": r.get("a", {}).get("carries") or {}}
            for r in mine
        ]
    (DATA / "order.json").write_text(json.dumps(out, indent=1) + "\n", "utf-8")
    print({kind: len(mine) for kind, mine in out.items()})


def pick():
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
            if count[row["project"]] == MOST or row["cls"] in taken:
                continue
            said = judged.get(row["cls"])
            if said == "no":
                no.append(row["cls"])
                continue
            count[row["project"]] += 1
            (todo if said is None else mine).append(row)
        taken.update(row["cls"] for row in mine)
        drawn[kind], passed[kind], open_[kind] = mine, no, todo
    for kind, todo in open_.items():
        print(kind, len(drawn[kind]), "drawn,", len(passed[kind]), "passed over,", len(todo), "to judge")
        for row in todo:
            print("  ", row["project"], row["cls"], row["carries"] or "")
    if not any(open_.values()):
        text = json.dumps({"drawn": drawn, "passed over": passed}, indent=1)
        (DATA / "drawn.json").write_text(text + "\n", "utf-8")


if __name__ == "__main__":
    order(*sys.argv[2:4]) if sys.argv[1] == "order" else pick()
