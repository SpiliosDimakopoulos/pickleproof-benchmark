"""Runs the test suite of one project, without pickleproof (fit) or in all arms (run). From a2/a2.py.

    python p3/suites.py fit|dev|run SUITE OUT [COMMIT]

"dev" is for projects the tool has already seen: fewer runs, no repeats, its numbers are no result.

Prints counts and times only. OUT gets result.json, `pip freeze`, the logs and the outcomes of all tests.
"""

import gzip
import json
import math
import os
import random
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / os.environ.get("ROUND", "p3")  # the folder with the lists of the round
SOURCE = "git+https://github.com/SpiliosDimakopoulos/pickleproof@"
SEED = {"p3": 20261225, "p4": 20261226, "p5": 20261227, "p6": 20261228, "p7": 20261229, "p8": 20261230, "p9": 20261231, "p10": 20270101}[os.environ.get("ROUND", "p3")]
LIMIT = {"fit": 1500, "none": 3000, "off": 3000, "report": 3000, "fail": 6000}  # one run of a suite
AGAIN, MORE = 10, 20  # MORE only for a file with a test that is still open after AGAIN
SURE = 0.01  # one-sided Fisher test: odd outcomes with the plugin against without it
WHOLE = 3  # more runs of the whole suite, with and without, for a test that did not come back
AGAIN_BUDGET = 7200  # seconds for all repeats together


def run(command, log, limit, cwd, env=None):
    """(exit code or "timeout", seconds). Kills everything the command started."""
    started = time.perf_counter()
    with open(log, "ab") as out:
        child = subprocess.Popen(
            [str(part) for part in command],
            stdin=subprocess.DEVNULL,
            stdout=out,
            stderr=subprocess.STDOUT,
            cwd=cwd,
            env=env,
            start_new_session=True,
        )
        try:
            code = child.wait(limit)
        except subprocess.TimeoutExpired:
            code = "timeout"
        seconds = time.perf_counter() - started
        try:
            os.killpg(child.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        child.wait()
    return code, seconds


def clear(folder):
    """Remove a folder, also if a test took away its own rights or a process still writes to it."""
    for _ in range(20):
        for inside, _, _ in os.walk(folder):  # from the top, so that each level can be read
            os.chmod(inside, 0o700)
            for name in os.listdir(inside):
                path = os.path.join(inside, name)
                if os.path.isdir(path) and not os.path.islink(path):
                    os.chmod(path, 0o700)
        shutil.rmtree(folder, ignore_errors=True)
        if not os.path.lexists(folder):
            return
        time.sleep(0.5)
    raise RuntimeError(f"cannot remove {folder}")


class Suite:
    def __init__(self, name, out, commit):
        self.name, self.out, self.commit = name, out, commit
        self.facts = json.loads((DATA / "suites.json").read_text("utf-8"))[name]
        self.work = Path(tempfile.mkdtemp(prefix="a2-"))
        self.source, self.clean = self.work / "src", self.work / "clean"
        self.python = self.work / "env/bin/python"
        self.has_tool = False
        self.pip = [self.python, "-m", "pip", "--disable-pip-version-check"]

    def must(self, command, cwd, limit=1800):
        code, _ = run(command, self.out / "install.log", limit, cwd)
        if code != 0:
            raise RuntimeError(f"exit {code}: {' '.join(map(str, command))[:200]}")

    def prepare(self):
        if "local" in self.facts:  # the smoke suite
            shutil.copytree(HERE / self.facts["local"], self.source)
        else:
            url = f"https://github.com/{self.facts['repo']}"
            tag = ["--depth", "1", "--branch", self.facts["tag"]]
            self.must(["git", "clone", "--quiet", *tag, url, self.source], self.work)
        self.must([sys.executable, "-m", "venv", self.work / "env"], self.work)
        self.must([*self.pip, "install", "--quiet", "--upgrade", "pip"], self.work)
        for arguments in self.facts["install"]:
            self.must([*self.pip, "install", "--quiet", *arguments], self.source)
        self.freeze("freeze.txt")
        help_ = self.work / "help"
        shutil.copytree(HERE / "help", help_)
        shutil.copy(HERE.parent / "a1/pool/a1b_pool.py", help_ / "a1_pool.py")
        shutil.copytree(self.source, self.clean, symlinks=True)

    def freeze(self, name):
        run([*self.pip, "freeze", "--exclude", "pickleproof"], self.out / name, 120, self.work)
        return (self.out / name).read_text("utf-8")

    def tool(self, wanted):
        if wanted and not self.has_tool:
            again = ["--no-deps", SOURCE + self.commit]
            self.must([*self.pip, "install", "--quiet", *again], self.work)
        elif self.has_tool and not wanted:
            self.must([*self.pip, "uninstall", "--quiet", "-y", "pickleproof"], self.work)
        self.has_tool = wanted

    def pytest(self, arm, label, paths=None, limit=None):
        """One run on a fresh copy of the source with empty caches."""
        self.tool(arm != "none")
        clear(self.source)
        shutil.copytree(self.clean, self.source, symlinks=True)
        for folder in ("tmp", "cache"):
            clear(self.work / folder)
            (self.work / folder).mkdir()
        record = self.out / f"{label}.jsonl"
        env = {
            **{k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")},
            "PATH": f"{self.python.parent}:{os.environ['PATH']}",
            "PYTHONPATH": str(self.work / "help"),
            "PYTHONHASHSEED": "0",
            "TMPDIR": str(self.work / "tmp"),
            "XDG_CACHE_HOME": str(self.work / "cache"),
            "A2_RECORD": str(record),
            "A2_CROSS": str(self.out / "cross"),
            **self.facts.get("env", {}),
        }
        command = [self.python, "-m", "pytest", "-p", "a2_record", *self.facts["options"]]
        if arm == "fail":
            command += ["-p", "crosscheck"]
        if arm != "none":
            command.append(f"--pickleproof={arm}")
        log = self.out / f"{label}.log"
        code, seconds = run([*command, *(paths or self.facts["paths"])], log, limit or LIMIT[arm], self.source, env)
        rows = record.read_text("utf-8").splitlines() if record.exists() else []
        record.unlink(missing_ok=True)
        with gzip.open(f"{record}.gz", "wt", encoding="utf-8") as file:
            file.write("\n".join(rows))
        tests, loaded = defaultdict(list), None
        for row in rows:
            nodeid, *phase = json.loads(row)
            if phase[0] == "loaded":
                loaded = phase[1:]
            else:
                tests[nodeid].append(tuple(phase))  # in the order they came
        kinds = Counter(kind(phases) for phases in tests.values())
        print(f"{self.name} {label}: exit {code}, {seconds:.1f} s, {dict(kinds)}", flush=True)
        done = {"label": label, "arm": arm, "exit": code, "seconds": seconds, "loaded": loaded}
        return {**done, "tests": dict(tests)}


def kind(phases):
    outcomes = [outcome for _, outcome, _ in phases]
    return next((o for o in ("failed", "rerun", "skipped") if o in outcomes), "passed")


def short(done):
    kinds = Counter(kind(phases) for phases in done["tests"].values())
    return {**{k: v for k, v in done.items() if k != "tests"}, "tests": dict(kinds)}


def said(done, nodeid):
    """The outcome of a test in a run, or "absent"."""
    phases = done["tests"].get(nodeid)
    return "absent" if phases is None else kind(phases)


def function(nodeid):
    return nodeid.partition("[")[0]


def compare(runs):
    """(tests that differ only with the plugin: {id: arms}, tests left out: {id: why}).

    A test counts by its outcome. What is not the same in the runs without the plugin is left out. An id
    that only runs with the plugin have is left out if the runs without it have such ids of the same function.
    """
    plain = [r for r in runs if r["arm"] == "none"]
    ids = sorted(set().union(*(r["tests"] for r in runs)))
    left, differ, loose = {}, {}, set()
    for i in ids:
        without = {said(r, i) for r in plain}
        if len(without) > 1:
            left[i] = "differs without the plugin: " + ", ".join(sorted(without))
            if "absent" in without:
                loose.add(function(i))
    for i in ids:
        if i in left:
            continue
        usual = said(plain[0], i)
        arms = [a for a in ("report", "off") if any(said(r, i) != usual for r in runs if r["arm"] == a)]
        if arms and usual == "absent" and function(i) in loose:
            left[i] = "its function has other ids in each run without the plugin"
        elif arms:
            differ[i] = arms
    return differ, left


def chance(odd, runs, odd_plain, runs_plain):
    """Fisher's exact test, one-sided: how likely so many odd runs with the plugin are if it does nothing."""
    odds, every = odd + odd_plain, runs + runs_plain
    ways = sum(
        math.comb(runs, k) * math.comb(runs_plain, odds - k) for k in range(odd, min(odds, runs) + 1)
    )
    return ways / math.comb(every, odds)


def said_differs(sides, usual):
    """(odd runs with the plugin, runs with it, odd runs without it, runs without it)"""
    return tuple(
        number
        for side in ("with", "without")
        for number in (sum(n for o, n in sides[side].items() if o != usual), sum(sides[side].values()))
    )


def still_open(sides, usual):
    """More odd runs with the plugin than without it, but not enough to be sure."""
    counts = said_differs(sides, usual)
    return counts[0] > counts[2] and chance(*counts) >= SURE


def patience(runs):
    """The limit of one repeat. A run that stands still may not use up the time of the others, as pexpect did in round 9."""
    ended = [r["seconds"] for r in runs if r["exit"] != "timeout"]
    return min(LIMIT["none"], max(120, 1.5 * max(ended))) if ended else LIMIT["none"]


def repeat(suite, ids, usual, keep, limit):
    """Each file with a differing test, for each arm that differed: 10 times with and 10 without, 30 if open."""
    again, started = {}, time.monotonic()
    todo = defaultdict(list)
    for i, arms in ids.items():
        for arm in arms:
            todo[arm, i.partition("::")[0]].append(i)
    for (arm, file), mine in sorted(todo.items()):
        counts = {i: {"with": Counter(), "without": Counter()} for i in mine}
        row = {"arm": arm, "file": file, "rounds": 0, "tests": counts}
        again[f"{arm} {file}"] = row
        for number in range(AGAIN + MORE):
            if number >= AGAIN and not any(still_open(counts[i], usual[i]) for i in mine):
                break
            if time.monotonic() - started > AGAIN_BUDGET:
                break
            for side, which in (("with", arm), ("without", "none")):
                slug = f"{arm}-{file.replace('/', '_')}"
                done = suite.pytest(which, f"again-{slug}-{number}-{side}", [file], limit)
                for i in mine:
                    counts[i][side][said(done, i)] += 1
            row["rounds"] = number + 1
        keep(again=again)
    # What did not come back in its file alone may need the whole suite before it.
    quiet = defaultdict(list)
    for row in again.values():
        for i, sides in row["tests"].items():
            if all(set(count) <= {usual[i]} for count in sides.values()):
                quiet[row["arm"]].append(i)
    whole = {}
    for arm, mine in sorted(quiet.items()):
        counts = {i: {"with": Counter(), "without": Counter()} for i in mine}
        whole[arm] = {"rounds": 0, "tests": counts}
        for number in range(WHOLE):
            if time.monotonic() - started > AGAIN_BUDGET:
                break
            for side, which in (("with", arm), ("without", "none")):
                done = suite.pytest(which, f"whole-{arm}-{number}-{side}", limit=limit)
                for i in mine:
                    counts[i][side][said(done, i)] += 1
            whole[arm]["rounds"] = number + 1
        keep(whole=whole)
    return all(r["rounds"] >= AGAIN for r in again.values()) and all(
        r["rounds"] == WHOLE for r in whole.values()
    )


def main():
    mode, name, out = sys.argv[1], sys.argv[2], Path(sys.argv[3]).resolve() / sys.argv[2]
    commit = "".join(sys.argv[4:5])
    if mode != "fit" and not re.fullmatch("[0-9a-f]{40}", commit):
        raise SystemExit("COMMIT has to be a full commit id")
    out.mkdir(parents=True)
    result = {"suite": name, "mode": mode, "commit": commit, "done": False}

    def keep(**more):
        result.update(more)
        (out / "result.json").write_text(json.dumps(result, indent=1), "utf-8")

    keep()
    suite = Suite(name, out, commit)
    suite.prepare()
    if mode == "fit":
        keep(runs=[short(suite.pytest("none", "fit", limit=LIMIT["fit"]))], done=True)
        return
    order = ["none", "off", "report"]
    random.Random(f"{SEED}-{name}").shuffle(order)
    order += order[::-1]
    if mode == "dev":
        order = suite.facts.get("dev", ["none", "report", "report", "none"])
    keep(order=order)
    # The first run warms the machine: its time does not count, its outcomes do.
    runs = [suite.pytest("none", "warm")] if mode == "run" else []
    for number, arm in enumerate(result["order"]):
        runs.append(suite.pytest(arm, f"{number}-{arm}"))
        keep(runs=[short(r) for r in runs])
    differ, left = compare(runs)
    seen = {i: {r["label"]: said(r, i) for r in runs} for i in [*differ, *left]}
    keep(differing=seen, arms=differ, left_out=left)
    print(f"{name}: {len(differ)} tests differ only with the plugin, {len(left)} left out", flush=True)
    for i, arms in [*differ.items()][:20]:
        print(f"  {i[:200]} {arms} {seen[i]}", flush=True)
    keep(fail=short(suite.pytest("fail", "fail")))
    first = next(r for r in runs if r["arm"] == "none")
    complete = mode == "dev" or repeat(suite, differ, {i: said(first, i) for i in differ}, keep, patience(runs))
    same = suite.freeze("freeze-after.txt") == (out / "freeze.txt").read_text("utf-8")
    keep(done=complete, repeats_complete=complete, same_packages=same)
    for path in out.glob("cross.*.jsonl"):
        rows = [json.loads(line) for line in path.read_text("utf-8").splitlines()]
        print(path.name, Counter((r["check"], r["pool"]) for r in rows if "check" in r))


if __name__ == "__main__":
    main()
