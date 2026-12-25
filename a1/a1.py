"""Runs part A1 for some of the chosen projects, each in an environment of its own.

    python a1/a1.py chosen.json OUT SHARD SHARDS [COMMIT]

Without COMMIT it tests 0.1.0 from PyPI with a1_pool.py, else that commit of pickleproof with a1b_pool.py.

For each project OUT/<project>/ gets result.json, the output of the command, `pip freeze` and the rows
of the pool. Only counts are printed.
"""

import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import urllib.request
from collections import Counter
from pathlib import Path

from wheelread import exception_classes

HERE = Path(__file__).resolve().parent
TOOL = (
    "pickleproof==0.1.0 "
    "--hash=sha256:d89e041040b9691157877eee4d8f474d748e8c655ca1a1048eb9df93b632e701\n"
)
SOURCE = "git+https://github.com/SpiliosDimakopoulos/pickleproof@"


def run(command, log, limit, cwd):
    """Exit code, or "timeout". Kills everything the command started."""
    with open(log, "ab") as out:
        child = subprocess.Popen(
            [str(part) for part in command],
            stdin=subprocess.DEVNULL,
            stdout=out,
            stderr=subprocess.STDOUT,
            cwd=cwd,
            start_new_session=True,
        )
        try:
            return child.wait(limit)
        except subprocess.TimeoutExpired:
            return "timeout"
        finally:
            try:
                os.killpg(child.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            child.wait()


def read_lines(path):
    rows = []
    for line in path.read_text("utf-8").splitlines() if path.exists() else ():
        try:
            rows.append(json.loads(line))
        except ValueError:
            pass  # cut off by a kill
    return rows


def install(project, work, out, commit):
    wheel = work / project["wheel"]
    with urllib.request.urlopen(project["url"], timeout=300) as answer, wheel.open("wb") as file:
        shutil.copyfileobj(answer, file)
    if hashlib.sha256(wheel.read_bytes()).hexdigest() != project["sha256"]:
        raise RuntimeError("wrong hash")
    python = work / "env/bin/python"
    subprocess.run([sys.executable, "-m", "venv", work / "env"], check=True)
    (work / "tool.txt").write_text(TOOL, "utf-8")
    pip = [python, "-m", "pip", "--disable-pip-version-check", "install", "--quiet"]
    again = ["--force-reinstall", "--no-deps", "--require-hashes"]
    log = out / "install.log"
    code = run([*pip, wheel], log, 1200, work)
    if code == 0:
        command = [*pip, *again, "-r", work / "tool.txt"]
        if commit:
            command = [*pip, "--force-reinstall", "--no-deps", SOURCE + commit]
        if run(command, log, 300, work) != 0:
            raise RuntimeError("pickleproof itself did not install")
        run([python, "-m", "pip", "freeze"], out / "freeze.txt", 120, work)
    return code, python, wheel


def probe(python, classes, work, folder):
    """What the classes are at run time by (module, qualname), the modules that kill, and if it ended."""
    seen, dead, target = {}, [], work / "probe.jsonl"
    for _ in range(12):
        target.unlink(missing_ok=True)
        ask = {"classes": classes, "dead": dead, "skip": list(seen)}
        (work / "ask.json").write_text(json.dumps(ask), "utf-8")
        run([python, work / "probe.py", work / "ask.json", target], work / "probe.log", 600, folder)
        rows = read_lines(target)
        seen.update({tuple(r["key"]): r for r in rows if "key" in r})
        last = rows[-1] if rows else {}
        if last.get("done"):
            return seen, dead, True
        if "looking" in last:
            seen[tuple(last["looking"])] = {"state": "lookup killed the interpreter"}
        elif "trying" in last:
            dead.append(last["trying"])
        else:
            break
    return seen, dead, False


def scan(python, name, proof, work, out, folder):
    kind = "a" if proof else "b"
    target = out / f"{kind}-{name}.json"
    command = [python.parent / "pickleproof", name, "--json", target]
    started = time.monotonic()
    log = out / f"{kind}-{name}.txt"
    code = run(command if proof else [*command, "--no-proof"], log, 1500, folder)
    try:
        result = json.loads(target.read_text("utf-8"))
    except (OSError, ValueError):
        result = None
    return {"exit": code, "wall": round(time.monotonic() - started, 1), "result": result}


def cold(python, pool, classes, work, out, folder):
    """One class of each module, in a parent that has not imported it. Beside the marks."""
    came = {r["cls"]: r["how"] for r in reversed(pool) if not r["fix"] and r["pool"] in ("equal", "changed")}
    modules = {c["cls"] if c["listed"] else c.get("name"): c["module"] for c in classes}
    places = {c["cls"]: f"{c['module']}.{c['qualname']}" for c in classes if c["listed"]}
    first = {}
    for name in sorted(came):  # also classes that pickleproof did not list
        module = modules.get(name) or name.rpartition(".")[0]
        first.setdefault(module, {"module": module, "cls": name, "at": places.get(name, name), "how": came[name]})
    (work / "cold.json").write_text(json.dumps(list(first.values())), "utf-8")
    target = out / "cold.jsonl"
    run([python, work / "cold.py", work / "cold.json", target], out / "cold.log", 1200, folder)
    return {"asked": len(first), "rows": read_lines(target)}


def one(project, out, commit):
    out.mkdir(parents=True)
    facts = {**project, "install": None, "commit": commit}
    pool = "a1b_pool.py" if commit else "a1_pool.py"

    def keep():
        (out / "result.json").write_text(json.dumps(facts), "utf-8")

    keep()
    work = Path(tempfile.mkdtemp())
    try:
        facts["install"], python, wheel = install(project, work, out, commit)
        if facts["install"] != 0:
            return facts
        for script in ("probe.py", pool, "cold.py"):  # away from the other scripts and from the wheel
            shutil.copy(HERE / "pool" / script, work)
        folder = work / "empty"
        folder.mkdir()
        for kind in ("a", "b"):
            facts[kind] = {}
            for name in project["names"]:
                facts[kind][name] = scan(python, name, kind == "a", work, out, folder)
                keep()
        counted, facts["unread"] = exception_classes(wheel, project["names"])
        facts["by ast"] = counted

        rows = {}
        for kind in ("a", "b"):
            for scanned in facts[kind].values():
                for row in (scanned["result"] or {"classes": []})["classes"]:
                    if kind == "b" or row["cls"] not in rows:
                        rows[row["cls"]] = row
        ask = {}
        for row in rows.values():
            module = row.get("module") or row["cls"].rpartition(".")[0]
            qualname = row["cls"][len(module) + 1 :]
            if row.get("at"):  # its name leads to another class or to nothing
                module, qualname = row["at"]
            ask[module, qualname] = {"cls": row["cls"], "listed": True}
        for row in counted:
            if not row["skipped"] and "<locals>" not in row["qualname"]:
                key = row["module"], row["qualname"]
                ask.setdefault(key, {"cls": ".".join(key), "listed": False})
        classes = [{"module": m, "qualname": q, **v} for (m, q), v in ask.items()]
        seen, facts["dead"], facts["probe done"] = probe(python, classes, work, folder)
        facts["classes"] = [{**c, **seen.get((c["module"], c["qualname"]), {})} for c in classes]

        inside = tuple(f"{name}." for name in project["names"])
        for c in facts["classes"]:  # `try: from x import Error` gives a class of another package
            c["missed"] = (
                not c["listed"]
                and c.get("state") == "found"
                and not c["also_listed"]
                and c["name"].startswith(inside)
            )
        extra = {c["name"] for c in facts["classes"] if c["missed"]}
        todo = [*rows.values(), *({"cls": n, "outcome": "not listed"} for n in sorted(extra))]
        (work / "rows.json").write_text(json.dumps(todo), "utf-8")
        target = out / "pool.jsonl"
        command = [python, work / pool, work / "rows.json", target]
        facts["pool exit"] = run(command, out / "pool.log", 4500, folder)
        found = read_lines(target)
        facts["pool done"] = bool(found and found[-1].get("done"))
        facts["pool"] = [r for r in found if "cls" in r]
        facts["names"] = [r for r in found if "named" in r]  # classes whose name is not their own
        facts["parent"] = [r for r in found if "parent" in r]  # what the parent could not import
        keep()
        if commit:
            facts["cold"] = cold(python, facts["pool"], facts["classes"], work, out, folder)
    except Exception as err:
        facts["broken"] = f"{type(err).__name__}: {err}"[:300]
    finally:
        keep()
        shutil.rmtree(work, ignore_errors=True)
    return facts


def main():
    source, target, shard, shards = sys.argv[1], Path(sys.argv[2]), *map(int, sys.argv[3:5])
    commit = "".join(sys.argv[5:6])
    if commit and not re.fullmatch("[0-9a-f]{40}", commit):
        raise SystemExit("COMMIT has to be a full commit id")
    chosen = json.loads(Path(source).read_text("utf-8"))["chosen"]
    for project in chosen[shard::shards]:
        started = time.monotonic()
        facts = one(project, (target / project["project"]).resolve(), commit)
        kinds = Counter(r["pool"] for r in facts.get("pool", ()))
        print(
            project["project"],
            f"install {facts['install']}, pool done {facts.get('pool done')},",
            facts.get("broken", ""),
            dict(kinds),
            f"{time.monotonic() - started:.0f} s",
            flush=True,
        )


if __name__ == "__main__":
    main()
