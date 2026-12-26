"""Scores the suites against the marks S0 to S3 of PROTOCOL3.md. From a2/score.py.

    python p3/suite_score3.py RESULTS score.md disagreements.tsv

RESULTS has one folder per suite, as suites.py writes it. Prints counts. Every checked exception where the
tool and the pool do not agree, and every test that differed, goes to the tsv to be read by hand.
"""

import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from statistics import median

from suites import AGAIN, EXPLAINED, SURE, chance, hangs, own_says, said_differs, stood_says

ALARM = ("crash", "unsendable", "replaced")
FAULT = ("breaks", "replaced")
SAME = {"ok": "equal", "changed": "changed"}
SAID = re.compile(r"(\d+) exception classes checked|Exception classes checked: (\d+)")
ENOUGH = 10  # checked exceptions that a suite needs for S3
QUIET = 5  # tests that differed and did not come back, or stayed open, over all suites
MODULES = {"peewee": {"peewee", "playhouse"}, "smoke": {"smokepkg"}, "smoke-x": {"smokepkg"}}
MODULES |= {"djangorestframework": {"rest_framework"}, "graphql-core": {"graphql"}, "poetry-core": {"poetry"}}
DATA = Path(__file__).resolve().parents[1] / os.environ.get("ROUND", "p3")  # the folder with the lists of the round
SUITES = json.loads((DATA / "suites.json").read_text("utf-8"))
LOADED = {"none": [False, False], "off": [True, False], "report": [True, True], "fail": [True, True]}


def share(part, whole):
    return f"{part} of {whole}" + (f" ({100 * part / whole:.1f}%)" if whole else "")


def problems(result):
    """Why the suite did not run in all arms; empty if it did."""
    runs, out = result.get("runs", []), []
    if len(runs) != 7 or "fail" not in result:
        return ["not all runs were made"]
    for run in [*runs, result["fail"]]:
        if run["exit"] not in (0, 1):
            out.append(f"{run['label']}: exit {run['exit']}")
        if run["loaded"] != LOADED[run["arm"]]:
            out.append(f"{run['label']}: plugin {run['loaded']}")
        if not run["tests"]:
            out.append(f"{run['label']}: no tests")
        fit = SUITES[result["suite"]]["fit"]  # what ran when pickleproof was not there yet
        if fit and abs(sum(run["tests"].values()) - fit) > 0.02 * fit:
            out.append(f"{run['label']}: {sum(run['tests'].values())} tests, not {fit}")
    for row in result.get("stood", []):
        first = row["first"]
        if stood_says(row) not in EXPLAINED:
            out.append(f"{row['label']} stood still: {stood_says(row)}")
        early = row["arm"] == "none" and first["loaded"] is None  # it stood still before the first test
        if first["loaded"] != LOADED[row["arm"]] and not early:
            out.append(f"{row['label']}, the run that stood still: plugin {first['loaded']}")
    if result.get("same_packages") is False:
        out.append("packages changed")
    return out


def verdict(test, arm, result):
    """One test that differed only with the plugin: what the repeats say about one arm.

    "Odd" is a run whose outcome is not the usual one of the runs without the plugin.
    """
    usual = next(v for k, v in result["differing"][test].items() if k == "warm")
    row = result.get("again", {}).get(f"{arm} {test.partition('::')[0]}")
    if row is None or row["rounds"] < AGAIN:
        return "not repeated 10 times"
    if usual != "absent" and set(row["tests"][test]["without"]) == {"absent"}:
        return "the repeats did not run it"
    if min(sum(side.values()) for side in row["tests"][test].values()) < AGAIN:  # others stood still before it
        return "not repeated 10 times"
    odd, runs, odd_plain, runs_plain = said_differs(row["tests"][test], usual)
    if odd_plain == runs_plain:  # alone the file always does it, the whole suite never: another thing
        return "the repeats say nothing"
    where = f"{odd} of {runs} with, {odd_plain} of {runs_plain} without"
    if odd + odd_plain == 0:
        whole = result.get("whole", {}).get(arm)
        if whole is None or test not in whole["tests"] or whole["rounds"] < 3:
            return "not repeated 3 times in the whole suite"
        odd, runs, odd_plain, runs_plain = said_differs(whole["tests"][test], usual)
        if min(runs, runs_plain) < 3:
            return "not repeated 3 times in the whole suite"
        where = f"whole suite: {odd} of {runs} with, {odd_plain} of {runs_plain} without"
        if odd == runs and not odd_plain:  # three of three cannot be surer
            return f"fault of the plugin ({where})"
    elif odd > odd_plain and chance(odd, runs, odd_plain, runs_plain) < SURE:
        return f"fault of the plugin ({where})"
    if odd_plain and odd_plain >= odd:
        return f"also without it ({where})"
    return f"open ({where})" if odd + odd_plain else f"did not come back ({where})"


def unexplained(result, before):
    """Runs with the plugin whose exit code no run without it has, and no test of that run explains it."""
    runs, seen = result.get("runs", []), result.get("differing", {}).values()
    usual, plain = {r["exit"] for r in runs if r["arm"] == "none"}, [r["label"] for r in runs if r["arm"] == "none"]
    codes = [(r["label"], r["exit"]) for r in runs if r["arm"] != "none"] + [("fail", code) for code in before]
    out = []
    for label, code in codes:
        if code in usual:
            continue
        if code == 1:
            why = any(test.get(label) == "failed" for test in seen)
        else:
            why = any(test.get(label) != "failed" and "failed" in [test.get(p) for p in plain] for test in seen)
        if not why:
            out.append(f"{label}: exit {code}, without the plugin {sorted(map(str, usual))}")
    return out


def ledger(folder):
    rows = [
        json.loads(line)
        for path in sorted(folder.glob("cross.*.jsonl"))
        for line in path.read_text("utf-8").splitlines()
    ]
    last = {r["cls"]: r["owner"] for r in rows if r.get("event") == "owner at the end"}
    checked = [{**r, "owner": last.get(r["cls"], r["owner"])} for r in rows if "check" in r]
    return (
        [r for r in checked if r["owner"]],
        Counter(r["event"] for r in rows if r.get("event", "").startswith("not looked")),
        [r for r in rows if r.get("event") == "finish"],
    )


def blind(folder, checked):
    """What the comparison with the pool did not see. In round 6 it saw nothing and nobody was told."""
    errors = Counter(
        f"{row['event']} ({row.get('error_type', '')})"
        for path in sorted(folder.glob("cross.*.jsonl"))
        for row in map(json.loads, path.read_text("utf-8").splitlines())
        if row.get("event", "").startswith("error")
    )
    said = [
        int(n)
        for path in sorted(folder.glob("*-report.log"))
        for pair in SAID.findall(path.read_text("utf-8", "replace"))
        for n in pair
        if n
    ]
    classes = len({r["cls"] for r in checked if not r["hidden"]})
    out = [f"{n} times {what}" for what, n in sorted(errors.items())]
    if any(said) and not classes:
        out.append(f"the plugin checked {max(said)} classes in `report`, the comparison saw none")
    return out, (f"{max(said)} in `report`, {classes} compared" if said and max(said) != classes else "")


def fail_run(name, result, checked, finish):
    """Problems with the promise of `fail`: 0 becomes 1 exactly when a class of the project has a fault."""
    if len(finish) != 1:
        return [f"{len(finish)} finish rows"]
    end, out = finish[0], []
    mine = MODULES.get(name, {SUITES.get(name, {}).get("import", name)})
    alarms = [r for r in checked if r["check"] in ALARM and not r["hidden"]]
    for r in checked:
        if (r["owner"] == "project") != (r["cls"].partition(".")[0] in mine):
            out.append(f"owner of {r['cls']}: {r['owner']}")
    due = any(r["owner"] == "project" for r in alarms)
    wanted = 1 if end["before"] == 0 and due else end["before"]
    if end["after"] != wanted:
        out.append(f"status {end['before']} became {end['after']}, not {wanted}")
    if result["fail"]["exit"] != end["after"]:
        out.append(f"process ended with {result['fail']['exit']}, not {end['after']}")
    if end["baseline"] or end["mode"] != "fail":
        out.append("baseline or mode")
    told = {f[3] for f in end["found"]}
    known = {r["key"] for r in checked if r["check"] not in ("ok", "error") and not r["hidden"]}
    if told != known:
        out.append(f"{len(told ^ known)} findings differ between the ledger and the plugin")
    return sorted(set(out))


def table(lines, heads):
    out = ["| " + " | ".join(heads) + " |", "|" + "---|" * len(heads)]
    return "\n".join([*out, *("| " + " | ".join(map(str, line)) + " |" for line in lines)])


def main():
    found = {p.parent.name: json.loads(p.read_text("utf-8")) for p in Path(sys.argv[1]).glob("*/result.json")}
    # Before any run with pickleproof it was seen that these cannot be run on this day. A reserve takes their place.
    replaced = {n: r.get("replace", "not installed") for n, r in found.items()
                if r["mode"] == "run" and ("replace" in r or "order" not in r)}  # fmt: skip
    # A suite of the round that left nothing behind is incomplete, and not forgotten.
    # So is a reserve that had to run: one for each suite that was replaced or has too few exceptions, in their order.
    few = [n for n in found if n not in replaced and len(ledger(Path(sys.argv[1]) / n)[0]) < ENOUGH]
    reserves = [n for n, facts in SUITES.items() if facts["reserve"]][: len(replaced) + len(few)]
    names = sorted({*found, *(n for n, facts in SUITES.items() if not facts["reserve"]), *reserves} - {*replaced})
    commits = {found[n]["commit"] for n in names if n in found}
    suites, tests, checks, lost, per_class = [], [], [], [], {}
    ran = s1_bad = quiet = left = enough = 0
    ratios, slow = [], []
    skipped, promises, uneven, stood = Counter(), [], [], []
    for name in names:
        folder = Path(sys.argv[1]) / name
        result = found.get(name, {})
        wrong = problems(result) if result else ["it left no result"]
        if result and result["mode"] != "run":
            wrong.append(f"mode {result['mode']}")
        if len(commits) > 1:
            wrong.append("the suites did not run with one commit")
        if wrong:
            lost.append((name, "; ".join(wrong)))
        ran += not wrong
        runs = result.get("runs", [])
        bad = Counter()
        for test, arms in result.get("arms", {}).items():
            for arm in arms:
                says = verdict(test, arm, result)
                bad[{"also": "explained", "open": "quiet", "did ": "quiet"}.get(says[:4], "not")] += 1
                tests.append((name, test, arm, says))
        for part in ("again", "whole"):
            for key, row in result.get(part, {}).items():
                for place, counts, says in hangs(row) if "hung" in row else ():  # rounds 3 to 9 did not write it down
                    bad["explained" if says == "also without it" else "quiet" if says == "open" else "not"] += 1
                    said = "{} of {}, {} of {}".format(*counts)
                    stood.append((name, f"repeats: {part} {key}", place, said, says))
                    tests.append((name, "a repeat stood still", place, says))
        for row in result.get("stood", []):
            says, sides = stood_says(row), row["repeats"]
            others = hangs(row) if "hung" in row and not row.get("second") else []
            opened = sum(word == "open" for *_, word in others) + (says == "open" and own_says(row) == "open")
            bad["quiet"] += max(opened, says == "open")
            for place, numbers, word in others:
                stood.append((name, f"repeats of {row['label']}", place, "{} of {}, {} of {}".format(*numbers), word))
                tests.append((name, "a repeat stood still", place, word))
            counts = "{} of {}, {} of {}".format(*said_differs(sides, "ended"))
            stood.append((name, row["label"], ", ".join(row["first"]["stood"]) or "not known", counts, says))
            tests.append((name, "stood still", row["label"], says))
        exits = {arm: sorted({str(r["exit"]) for r in runs if r["arm"] == arm}) for arm in LOADED}
        checked, events, finish = ledger(folder)
        # Another exit code needs a test of that run that differs, or nothing explains it.
        for why in unexplained(result, [row["before"] for row in finish]):
            bad["not"] += 1
            tests.append((name, "exit code", "", why))
        if result and not result.get("done"):
            bad["not"] += 1
            tests.append((name, "repeats", "", "not all were made, or the script stopped before its end"))
        s1_bad += bool(wrong or bad["not"])  # a mark with an incomplete sample is not passed
        quiet += bad["quiet"]
        left += len(result.get("left_out", {}))
        times = {arm: [r["seconds"] for r in runs if r["arm"] == arm] for arm in LOADED}
        ratio = "", ""
        if not wrong:
            base = median(times["none"])
            ratio = tuple(median(times[a]) / base - 1 for a in ("report", "off"))
            ratios.append(ratio[0])
            if base > 20:
                slow.append(ratio[0])
        enough += not wrong and len(checked) >= ENOUGH
        skipped.update(events)
        if "fail" in result:
            promises += [(name, p) for p in fail_run(name, result, checked, finish)]
            unseen, other = blind(folder, checked)
            promises += [(name, p) for p in unseen]
            uneven += [(name, other)] if other else []
        checks += [{**r, "suite": name} for r in checked]
        suites.append((
            name,
            sum(runs[0]["tests"].values()) if runs else 0,
            *(" ".join(exits[a]) for a in ("none", "off", "report")),
            *("/".join(f"{t:.1f}" for t in times[a]) for a in ("none", "off", "report")),
            *(f"{100 * r:+.1f}%" if r != "" else "" for r in ratio),
            len(result.get("left_out", {})),
            bad["explained"],
            bad["quiet"],
            bad["not"],
            len(checked),
        ))  # fmt: skip

    alarms = [r for r in checks if r["check"] in ALARM]
    sure = [r for r in alarms if r["pool"] != "unclear"]
    false = [r for r in sure if r["pool"] not in FAULT]
    faults = [r for r in checks if r["pool"] in FAULT]
    missed = [r for r in faults if r["check"] not in ALARM]
    wrong_changed = [r for r in checks if r["check"] in SAME and r["pool"] in SAME.values()
                     and SAME[r["check"]] != r["pool"]]  # fmt: skip
    ok = {True: "pass", False: "FAIL"}
    marks = [
        ("S0", "suites that ran in all arms", share(ran, len(names)), ok[ran >= 8]),
        ("S1", "suites with a fault of the plugin, or incomplete",
         share(s1_bad, len(names)), ok[bool(names) and not s1_bad]),
        ("S1", "tests that did not come back or stayed open", quiet, ok[bool(names) and quiet <= QUIET]),
        ("S2", "extra time of report, median suite",
         f"{100 * median(ratios):+.1f}%" if ratios else "", ok[bool(ratios) and median(ratios) <= 0.10]),
        ("S2", "extra time of report, worst suite over 20 s",
         f"{100 * max(slow):+.1f}%" if slow else "", ok[bool(slow) and max(slow) <= 0.25]),
        ("S3", f"suites with at least {ENOUGH} exceptions checked", enough, ok[enough >= 8]),
        ("S3", "false crash or cannot-be-sent", share(len(false), len(sure)), ok[bool(sure) and not false]),
        ("S3", "missed real faults", share(len(missed), len(faults)),
         ok[bool(faults) and len(missed) <= 0.02 * len(faults)]),
        ("S3", "`fail` breaks its promise", len(promises), ok[bool(names) and not promises]),
    ]  # fmt: skip
    beside = [
        ("exceptions checked", len(checks)),
        ("tests left out, not the same without the plugin", left),
        ("alarms the pool could not answer", share(len(alarms) - len(sure), len(alarms))),
        ("all exceptions the pool could not answer",
         share(sum(r["pool"] == "unclear" for r in checks), len(checks))),
        ("alarms hidden as a mock or a reload", sum(bool(r.get("hidden")) for r in checks)),
        ("of these, real in the pool", sum(bool(r.get("hidden")) and r["pool"] in FAULT for r in checks)),
        ("errors of the check itself", sum(r["check"] == "error" for r in checks)),
        ("changed against equal, either way", len(wrong_changed)),
        *sorted(skipped.items()),
    ]  # fmt: skip
    for r in checks:
        key = r["suite"], r["cls"], r["owner"]
        per_class.setdefault(key, Counter())[f"{r['check']}/{r['pool']}"] += 1
    findings = [
        (*key, ", ".join(f"{k} {n}" for k, n in sorted(count.items())))
        for key, count in sorted(per_class.items())
        if any(not k.startswith("ok/equal") for k in count)
    ]
    by_owner = Counter(
        (suite, owner, what)
        for (suite, _, owner), count in per_class.items()
        for what in {k.partition("/")[0] for k in count} - {"ok"}
    )
    text = "\n\n".join([
        "# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)",
        table(marks, ["Mark", "What", "Number", "Result"]),
        table(beside, ["Beside the marks", "Number"]),
        "Commit of pickleproof: " + ", ".join(sorted(commits)),
        "Not run in all arms: " + ("; ".join(f"{n}: {w}" for n, w in lost) or "none"),
        "Replaced, seen before any run with pickleproof: " + ("; ".join(f"{n}: {w}" for n, w in replaced.items()) or "none"),
        "Runs that stood still. The repeats are of that file alone, with the plugin and without it.",
        table(stood, ["Suite", "Run", "Where", "Stood still, with and without", "Says"]),
        "Promise of `fail`: " + ("; ".join(f"{n}: {w}" for n, w in promises) or "kept everywhere"),
        "Another number of classes than in `report`: " + ("; ".join(f"{n}: {w}" for n, w in uneven) or "none"),
        table(suites, ["Suite", "Tests", "Exit none", "off", "report", "Seconds none", "off", "report",
                       "Extra report", "Extra off", "Left out", "Differ, also without", "quiet", "fault", "Checked"]),
        "Classes with a finding, by suite and owner",
        table([(*k, n) for k, n in sorted(by_owner.items())], ["Suite", "Owner", "Finding", "Classes"]),
        "By class: check/pool and number of exceptions, without the classes that are fine everywhere",
        table(findings, ["Suite", "Class", "Owner", "Check/pool"]),
    ])  # fmt: skip
    Path(sys.argv[2]).write_text(text + "\n", "utf-8")
    bad_rows = {id(r): r for r in [*false, *missed, *wrong_changed]}
    bad_rows.update({id(r): r for r in checks if r["pool"] == "unclear" or r["check"] == "error"})
    lines = [
        "\t".join(map(str, (r["suite"], r["cls"], r["check"], r["pool"], r["detail"], r["test"])))
        for r in bad_rows.values()
    ]
    lines += ["\t".join(("test", *row)) for row in tests]
    Path(sys.argv[3]).write_text("\n".join(lines) + "\n", "utf-8")
    for row in marks:
        print(*row, sep=" | ")
    for row in beside:
        print(*row, sep=": ")
    print(f"{len(lost)} incomplete, {len(tests)} test/arm rows differ, {len(lines)} rows to read")


if __name__ == "__main__":
    main()
