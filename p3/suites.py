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
SEED = {"p3": 20261225, "p4": 20261226, "p5": 20261227, "p6": 20261228, "p7": 20261229, "p8": 20261230, "p9": 20261231, "p10": 20270101, "p11": 20270102, "p12": 20270103, "p13": 20270104, "p14": 20270105, "p15": 20270106, "p16": 20270107, "p11/seen": 0, "p14/seen": 0}[os.environ.get("ROUND", "p3")]
LIMIT = {"fit": 1500, "none": 3000, "off": 3000, "report": 3000, "fail": 6000}  # one run of a suite
AGAIN, MORE = 10, 20  # MORE only for a file with a test that is still open after AGAIN
SURE = 0.01  # one-sided Fisher test: odd outcomes with the plugin against without it
WHOLE = 3  # more runs of the whole suite, with and without, for a test that did not come back
AGAIN_BUDGET = 7200  # seconds for all repeats together
STOOD_BUDGET = 5400  # seconds for the repeats of files where a run stood still
WORKING = 19200  # seconds for the whole job, below the 340 minutes after which the runner takes the results with it
BEGUN = time.monotonic()


MODULES = {"peewee": {"peewee", "playhouse"}, "smoke": {"smokepkg"}, "smoke-x": {"smokepkg"}}
MODULES |= {"djangorestframework": {"rest_framework"}, "graphql-core": {"graphql"}, "poetry-core": {"poetry"}}


def own_names(name, facts):
    """The names under which a suite imports the package itself. `fit` prints it if it sees others."""
    return set(facts.get("names", ())) or MODULES.get(name) or {facts.get("import", name)}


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
        *self.least, self.least_repeat = self.facts.get("least", (900, 1800, 120))  # seconds; less only to try this script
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
        if "change" in self.facts:  # only in the suites that try this script
            file, old, new = self.facts["change"]
            text = (self.source / file).read_text("utf-8")
            assert text.count(old) == 1
            (self.source / file).write_text(text.replace(old, new), "utf-8")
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

    def path(self, file):
        """The file of a test id from the top of the source: some suites have their own top (doit), and the id starts there."""
        for top in (".", *self.facts["paths"], *(str(Path(p).parent) for p in self.facts["paths"])):
            if file and (self.clean / top / file).is_file():
                return str(Path(top) / file)
        return None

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
            # Only what the run that counts has seen is compared with the pool, and not its repeats.
            "A2_CROSS": str(self.out / ("cross" if label in ("fail", "once-more-fail") else f"other-{label}")),
            **self.facts.get("env", {}),
        }
        if label.startswith("fit-"):
            env |= {"A2_NAMES": str(self.out / "names.jsonl"), "A2_IMPORT": self.facts.get("import", self.name)}
        command = [self.python, "-m", "pytest", "-p", "a2_record", *self.facts["options"]]
        if arm == "fail":
            command += ["-p", "crosscheck"]
        if arm != "none":
            command.append(f"--pickleproof={arm}")
        log = self.out / f"{label}.log"
        limit, rest = limit or LIMIT[arm], WORKING - (time.monotonic() - BEGUN)
        code, seconds = run([*command, *(paths or self.facts["paths"])], log, max(1, min(limit, rest)), self.source, env)
        if code == "timeout" and rest < limit:  # cut by us: it did not stand still, and the suite stays incomplete
            raise RuntimeError(f"no time left for the job, in {label}")
        rows = record.read_text("utf-8").splitlines() if record.exists() else []
        record.unlink(missing_ok=True)
        with gzip.open(f"{record}.gz", "wt", encoding="utf-8") as file:
            file.write("\n".join(rows))
        tests, loaded, begun = defaultdict(list), None, {}
        for row in rows:
            nodeid, *phase = json.loads(row)
            if phase[0] == "loaded":
                loaded = phase[1:]
            elif phase[0] == "start":
                begun[nodeid] = True
            elif phase[0] == "finish":
                begun.pop(nodeid, None)
            else:
                tests[nodeid].append(tuple(phase))  # in the order they came
        kinds = Counter(kind(phases) for phases in tests.values())
        print(f"{self.name} {label}: exit {code}, {seconds:.1f} s, {dict(kinds)}", flush=True)
        done = {"label": label, "arm": arm, "exit": code, "seconds": seconds, "loaded": loaded}
        done["stood"] = list(begun) if code == "timeout" else []  # the tests that had begun and not ended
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


def ended(done, nodeid):
    """Whether a run that stood still has an outcome of this test."""
    return nodeid in done["tests"] and nodeid not in done["stood"]


def compare(runs, stood=()):
    """(tests that differ only with the plugin: {id: arms}, tests left out: {id: why}).

    A test counts by its outcome. What is not the same in the runs without the plugin is left out. An id
    that only runs with the plugin have is left out if the runs without it have such ids of the same function.
    Of a run that stood still only the tests that had ended before are compared.
    """
    plain = [r for r in runs if r["arm"] == "none"]
    ids = sorted(set().union(*(r["tests"] for r in runs)))
    left, differ, loose = {}, {}, set()
    for i in ids:
        without = {said(r, i) for r in plain} | {said(r, i) for r in stood if r["arm"] == "none" and ended(r, i)}
        if len(without) > 1:
            left[i] = "differs without the plugin: " + ", ".join(sorted(without))
            if "absent" in without:
                loose.add(function(i))
    for i in ids:
        if i in left:
            continue
        usual = said(plain[0], i)
        with_it = [*runs, *(r for r in stood if ended(r, i))]
        arms = [a for a in ("report", "off", "fail") if any(said(r, i) != usual for r in with_it if r["arm"] == a)]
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


def patience(runs, least=120):
    """The limit of one repeat. A run that stands still may not use up the time of the others, as pexpect did in round 9."""
    ended = [r["seconds"] for r in runs if r["exit"] != "timeout"]
    return min(LIMIT["none"], max(least, 1.5 * max(ended))) if ended else LIMIT["none"]


def hang_says(odd, runs, odd_plain, runs_plain, known=False):
    """The word for a place where repeats stood still: how often with the plugin, and how often without it.

    "Known" says that a whole run without the plugin stood still there too.
    """
    if min(runs, runs_plain) < AGAIN:
        return "not repeated 10 times"
    if odd + odd_plain == 0:
        return "did not come back"
    if odd_plain == runs_plain and not known:  # alone the file always does it, the whole suite never: another thing
        return "the repeats say nothing"
    if odd > odd_plain and chance(odd, runs, odd_plain, runs_plain) < SURE:
        return "fault of the plugin"
    if odd_plain == 0:
        return "only with it"
    return "open" if odd > odd_plain else "also without it"


def note_hang(row, side, done, but=()):
    """Writes down where a repeat stood still. "But" are the tests that are counted in another way."""
    if done["exit"] == "timeout":
        row["hung"][side].update([i for i in done["stood"] or ["not in a test"] if i not in but])


def hangs(row):
    """[(place, counts, word)] of the repeats of a row that stood still."""
    with_it, without = row["hung"]["with"], row["hung"]["without"]
    counts = {i: (with_it.get(i, 0), row["rounds"], without.get(i, 0), row["rounds"]) for i in {**with_it, **without}}
    return [(i, c, hang_says(*c, i in row.get("plain", ()))) for i, c in sorted(counts.items())]


def count(counts, side, done, ids):
    """The outcomes of a repeat. A test that it did not reach, because it stood still before, has none."""
    for i in ids:
        if done["exit"] != "timeout" or ended(done, i):
            counts[i][side][said(done, i)] += 1
        elif i in done["stood"]:
            counts[i][side]["stood still"] += 1


def fell(row, side, done):
    """Whether a repeat ended in a way that says nothing (a signal, no tests). Then the row has no rounds that count."""
    if done["exit"] in (0, 1, "timeout"):
        return False
    row["rounds"], row["broken"] = 0, f"{side}: exit {done['exit']}"
    return True


def repeat(suite, ids, usual, keep, limit, plain=()):
    """Each file with a differing test, for each arm that differed: 10 times with and 10 without, 30 if open.

    "Plain" are the places where whole runs without the plugin stood still.
    """
    again, started = {}, time.monotonic()
    todo = defaultdict(list)
    for i, arms in ids.items():
        for arm in arms:
            todo[arm, i.partition("::")[0]].append(i)
    for (arm, file), mine in sorted(todo.items()):
        counts = {i: {"with": Counter(), "without": Counter()} for i in mine}
        row = {"arm": arm, "file": file, "rounds": 0, "tests": counts, "plain": [*plain],
               "hung": {"with": Counter(), "without": Counter()}}  # fmt: skip
        again[f"{arm} {file}"] = row
        where = suite.path(file)
        for number in range(AGAIN + MORE if where else 0):
            unsure = any(still_open(counts[i], usual[i]) for i in mine) or any(h[2] in UNSURE for h in hangs(row))
            if number >= AGAIN and not unsure:
                break
            if time.monotonic() - started > AGAIN_BUDGET:
                break
            for side, which in (("with", arm), ("without", "none")):
                slug = f"{arm}-{file.replace('/', '_')}"
                done = suite.pytest(which, f"again-{slug}-{number}-{side}", [where], limit)
                count(counts, side, done, mine)
                note_hang(row, side, done)
                if fell(row, side, done):
                    break
            if "broken" in row:
                break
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
        whole[arm] = {"rounds": 0, "tests": counts, "plain": [*plain], "hung": {"with": Counter(), "without": Counter()}}
        for number in range(WHOLE):
            if time.monotonic() - started > AGAIN_BUDGET:
                break
            for side, which in (("with", arm), ("without", "none")):
                done = suite.pytest(which, f"whole-{arm}-{number}-{side}", limit=limit)
                count(counts, side, done, mine)
                note_hang(whole[arm], side, done)
                if fell(whole[arm], side, done):
                    break
            if "broken" in whole[arm]:
                break
            whole[arm]["rounds"] = number + 1
        keep(whole=whole)
    return all(r["rounds"] >= AGAIN for r in again.values()) and all(
        r["rounds"] == WHOLE for r in whole.values()
    )


def patient(arm, runs, least=(900, 1800)):
    """The limit of a whole run: far more than the longest one that ended, so that one that stands still is seen early."""
    longest = max((r["seconds"] for r in runs if r["exit"] != "timeout"), default=LIMIT[arm])
    return min(LIMIT[arm], max(least[1], 10 * longest) if arm == "fail" else max(least[0], 5 * longest))


def own_says(row):
    """The word for the very place where the whole run stood still."""
    return hang_says(*said_differs(row["repeats"], "ended"), row.get("known", False))


def stood_says(row):
    """What the repeats say about a run with the plugin that stood still. A run counts as "stood" or "ended"."""
    if row.get("second"):
        return "stood still again"
    if row["arm"] == "none":
        return "also without it"
    if not row["file"]:
        return "not known where"
    if row["rounds"] < AGAIN:
        return "not repeated 10 times"
    says = own_says(row)
    if says in EXPLAINED:  # and the other places of that file where a repeat stood still
        other = [word for *_, word in hangs(row)]
        bad = [word for word in other if word not in EXPLAINED]
        return f"elsewhere in the file: {bad[0]}" if bad else "open" if "open" in other else says
    return says


EXPLAINED = ("also without it", "open")  # seen without the plugin, and not surely more often with it
UNSURE = ("open", "only with it")  # more repeats can say more


def plain_places(runs):
    """The tests where whole runs without the plugin stood still."""
    return sorted({i for r in runs if r["arm"] == "none" for i in r["stood"]})


def stand_stills(suite, runs, keep):
    """A run that stood still: its file 10 times with that arm and 10 without the plugin, 30 if that says too little.

    If it stands still without the plugin too, the whole run is made once more and takes the place of the first.
    Gives (the runs, those that stood still).
    """
    rows, out, stood, samples = [], [], [], {}
    started, limit = time.monotonic(), patience(runs, suite.least_repeat)
    plain = plain_places(runs)
    for done in runs:
        if done["exit"] != "timeout":
            out.append(done)
            continue
        stood.append({**done, "label": f"{done['label']} (stood still)"})
        arm, files = done["arm"], sorted({i.partition("::")[0] for i in done["stood"]})
        file = files[0] if len(files) == 1 else ""
        key = arm, *sorted(done["stood"])
        row = samples.get(key)
        if row is None:
            row = {"arm": arm, "file": file, "rounds": 0, "repeats": {"with": Counter(), "without": Counter()},
                   "plain": plain, "known": bool({*plain} & {*done["stood"]}),
                   "hung": {"with": Counter(), "without": Counter()}}  # fmt: skip
            samples[key] = row
            where, broken = suite.path(file), False
            while arm != "none" and where and not broken and row["rounds"] < AGAIN + MORE:
                if row["rounds"] >= AGAIN and not stood_says(row).endswith((*UNSURE, "did not come back")):
                    break
                if time.monotonic() - started > STOOD_BUDGET:
                    break
                for side, which in (("with", arm), ("without", "none")):
                    slug = f"stood-{arm}-{file.replace('/', '_')}-{row['rounds']}-{side}"
                    tried = suite.pytest(which, slug, [where], limit)
                    broken |= tried["exit"] not in (0, 1, "timeout")  # such a repeat says nothing
                    # Only the same test counts. Where another one of the file stood is written down beside it.
                    row["repeats"][side]["stood" if set(done["stood"]) & set(tried["stood"]) else "ended"] += 1
                    note_hang(row, side, tried, done["stood"])
                row["rounds"] = 0 if broken else row["rounds"] + 1
        says = stood_says(row)
        rows.append({**row, "label": done["label"], "first": short(done), "says": says})
        print(f"{suite.name} {done['label']}: stood still at {done['stood'][:3]}: {says} {row['repeats']}", flush=True)
        if says in EXPLAINED:
            if arm == "fail":
                for path in suite.out.glob("cross.*.jsonl"):
                    path.rename(path.with_name(f"stood-{path.name}"))
            more = suite.pytest(arm, f"once-more-{done['label']}", limit=patient(arm, runs, suite.least))
            done = {**more, "label": done["label"], "once_more": True}
            if more["exit"] == "timeout":
                rows.append({**row, "label": done["label"], "first": short(done), "second": True, "says": "stood still again"})
        out.append(done)
        keep(stood=rows)
    return out, stood


def unfit(warm, fit):
    """Why a suite cannot be run on this day, seen without pickleproof. One that stands still is no such case."""
    if warm["exit"] not in (0, 1, "timeout"):
        return f"exit {warm['exit']}"
    tests = len(warm["tests"])
    return f"{tests} tests, not {fit}" if fit and warm["exit"] != "timeout" and abs(tests - fit) > 0.02 * fit else ""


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
        runs = [suite.pytest("none", f"fit-{number}", limit=LIMIT["fit"]) for number in range(3)]
        _, left = compare([{**r, "arm": "none"} for r in runs])
        file, own = out / "names.jsonl", {}
        for line in file.read_text("utf-8").splitlines() if file.exists() else ():
            own.update(json.loads(line))
        strange = sorted(set(own) ^ own_names(name, suite.facts))
        keep(runs=[short(r) for r in runs], left_out=left, own_names=own, strange_names=strange, done=True)
        print(f"{name}: imports itself as {own}, the scorer does not agree on {strange}", flush=True)
        print(f"{name}: {len(left)} tests are not the same in the three runs", *[*left.items()][:10], flush=True)
        for done in runs[:1]:
            print("FAILED", *[i[:150] for i in done["tests"] if said(done, i) == "failed"][:30], sep="\n  ", flush=True)
        return
    order = ["none", "off", "report"]
    random.Random(f"{SEED}-{name}").shuffle(order)
    order += order[::-1]
    if mode == "dev":
        order = suite.facts.get("dev", ["none", "report", "report", "none"])
    keep(order=order)
    # The first run warms the machine: its time does not count, its outcomes do.
    runs = [suite.pytest("none", "warm")] if mode == "run" else []
    if runs and (why := unfit(runs[0], suite.facts["fit"])):  # no run with pickleproof was made, so a reserve may take its place
        print(f"{name} cannot be run today: {why}", flush=True)
        return keep(runs=[short(runs[0])], replace=why)
    for number, arm in enumerate(result["order"]):
        runs.append(suite.pytest(arm, f"{number}-{arm}", limit=patient(arm, runs, suite.least)))
        keep(runs=[short(r) for r in runs])
    runs.append(suite.pytest("fail", "fail", limit=patient("fail", runs, suite.least)))
    keep(fail=short(runs[-1]))
    (*runs, fail), stood = stand_stills(suite, runs, keep)
    keep(runs=[short(r) for r in runs], fail=short(fail))
    every = [*runs, fail]
    differ, left = compare(every, stood)
    seen = {i: {r["label"]: said(r, i) for r in [*every, *stood]} for i in [*differ, *left]}
    keep(differing=seen, arms=differ, left_out=left)
    print(f"{name}: {len(differ)} tests differ only with the plugin, {len(left)} left out", flush=True)
    for i, arms in [*differ.items()][:20]:
        print(f"  {i[:200]} {arms} {seen[i]}", flush=True)
    first = next(r for r in runs if r["arm"] == "none")
    complete = mode == "dev" or repeat(suite, differ, {i: said(first, i) for i in differ}, keep, patience(every, suite.least_repeat),
                                        plain_places([*every, *stood]))  # fmt: skip
    same = suite.freeze("freeze-after.txt") == (out / "freeze.txt").read_text("utf-8")
    keep(done=complete, repeats_complete=complete, same_packages=same)
    for path in out.glob("cross.*.jsonl"):
        rows = [json.loads(line) for line in path.read_text("utf-8").splitlines()]
        print(path.name, Counter((r["check"], r["pool"]) for r in rows if "check" in r))


if __name__ == "__main__":
    main()
