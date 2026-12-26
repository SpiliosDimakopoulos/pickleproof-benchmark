"""Raises the drawn classes on a runner: python p3/hand3.py build|pool OUT SHARD SHARDS COMMIT

Same wheels as the run of the packages, each in an environment of its own. Prints counts.
"""

import json
import os
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / os.environ.get("ROUND", "p3")  # the folder with the lists of the round
sys.path.insert(0, str(HERE.parent / "a1"))
from a1 import install, run  # noqa: E402


def main():
    mode, target, shard, shards = sys.argv[1], Path(sys.argv[2]).resolve(), *map(int, sys.argv[3:5])
    commit = sys.argv[5]
    target.mkdir(parents=True, exist_ok=True)
    needs = DATA / "needs.json"  # {project: more packages that a raise site needs}
    needs = json.loads(needs.read_text("utf-8")) if needs.exists() else {}
    wanted = {}
    for kind, rows in json.loads((DATA / "drawn.json").read_text("utf-8"))["drawn"].items():
        for row in rows:
            wanted.setdefault(row["project"], {})[row["cls"]] = {**row, "kind": kind}
    lists = [DATA / "chosen.json", *sorted(DATA.glob("more?.json"))]  # the 60, and the lots of the round
    chosen = [p for file in lists for p in json.loads(file.read_text("utf-8"))["chosen"]]
    found = []
    for project in [p for p in chosen if p["project"] in wanted][shard::shards]:
        name = project["project"]
        work = Path(tempfile.mkdtemp())
        out = work / "out"
        out.mkdir()
        rows = []
        try:
            code, python, _ = install(project, work, out, commit)
            if code == 0 and name in needs:
                code = run([python, "-m", "pip", "install", "--quiet", *needs[name]], out / "log", 600, work)
            shutil.copy(HERE.parent / "a1/pool/a1_pool.py", work)
            shutil.copy(HERE / "pool/pool3.py", work)
            shutil.copy(DATA / "pool/cases3.py", work)
            (work / "empty").mkdir()
            (work / "drawn.json").write_text(json.dumps(list(wanted[name].values())), "utf-8")
            command = [python, work / "pool3.py", mode, work / "drawn.json", work / "rows.json"]
            run(command, out / "log", 1200, work / "empty")
            rows = json.loads((work / "rows.json").read_text("utf-8"))
        except Exception as error:
            print(name, type(error).__name__, error)
            log = out / "log"
            print(log.read_text("utf-8", "replace")[-1500:] if log.exists() else "")
        seen = {row["cls"]: row for row in rows}
        for cls, row in wanted[name].items():
            lost = {"pool": "no answer", "detail": "the run failed"}
            found.append({**row, **seen.get(cls, lost)})
        shutil.rmtree(work, ignore_errors=True)
    (target / f"hand-{mode}-{shard}.json").write_text(json.dumps(found, indent=1), "utf-8")
    print(Counter((row["kind"], row["pool"]) for row in found))
    for row in found:
        if mode == "build" and row["pool"] != "built":
            print("not built:", row["cls"], row.get("detail"))


if __name__ == "__main__":
    main()
