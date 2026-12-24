"""Scores part A1 against the marks P0 to P4 of PROTOCOL2.md.

    python a1/score.py RESULTS chosen.json score.md disagreements.tsv

Prints counts. Every class where the tool and the pool do not agree goes to the tsv, to be read by hand.
"""

import sys
from collections import Counter
from pathlib import Path

from facts import ALARM, FAULT, classes, load, status

SAME = {"ok": "equal", "changed": "changed"}


def share(part, whole):
    return f"{part} of {whole}" + (f" ({100 * part / whole:.1f}%)" if whole else "")


def mark(good, whole):
    return "pass" if whole and good else "FAIL"


def score(rows):
    """[(mark, what, number, result)]"""
    alarm_a = [r for r in rows if r["says a"] in ALARM]
    alarm_b = [r for r in rows if r["says b"] in ALARM]
    # An alarm that the pool could not answer counts on neither side.
    sure_a, sure_b = (
        [r for r in alarms if r["pool"] not in ("no answer", "not built")]
        for alarms in (alarm_a, alarm_b)
    )
    false_a = [r for r in sure_a if r["pool"] in ("equal", "changed")]
    false_b = [r for r in sure_b if r["pool"] in ("equal", "changed")]
    faults = [r for r in rows if r["pool"] in FAULT]
    missed = [r for r in faults if r["says a"] not in ALARM or r["says b"] not in ALARM]
    crashes = [r for r in rows if r["says b"] == "crash"]
    offered_crash = [r for r in crashes if r["offered"]]
    offered = [r for r in rows if r["offered"] and r["fixed"] != "no answer"]
    works = [r for r in offered if r["fixed"] == "equal"]
    unchecked = [r for r in rows if r["says a"] in ("not checked", "not listed")]
    return [
        ("P1a", "false alarms of the command", share(len(false_a), len(sure_a)),
         mark(not false_a, sure_a)),
        ("P1b", "false alarms of the check alone", share(len(false_b), len(sure_b)),
         mark(len(false_b) <= 0.01 * len(sure_b), sure_b)),
        ("", "alarms of the command the pool could answer", share(len(sure_a), len(alarm_a)), ""),
        ("", "alarms of the check the pool could answer", share(len(sure_b), len(alarm_b)), ""),
        ("P2", "missed real faults", share(len(missed), len(faults)),
         mark(len(missed) <= 0.02 * len(faults), faults)),
        ("P3", "crashes with a fix offered", share(len(offered_crash), len(crashes)),
         mark(len(offered_crash) >= 0.9 * len(crashes), crashes)),
        ("P3", "offered fixes that work", share(len(works), len(offered)),
         mark(len(works) >= 0.95 * len(offered), offered)),
        ("P4", "classes not checked", share(len(unchecked), len(rows)),
         mark(len(unchecked) <= 0.05 * len(rows), rows)),
    ]  # fmt: skip


def agrees(row):
    says = row["says b"]
    if row["by keyword"] and row["pool"] not in FAULT:
        warned = bool(row.get("b", {}).get("by_keyword"))
        if warned != (row["by keyword"][0]["pool"] in FAULT):
            return False
    if row["says a"] != says and row["says a"] != "not confirmed":
        return False
    if says in ALARM:
        return row["says a"] in ALARM and row["pool"] in FAULT and (not row["offered"] or row["fixed"] == "equal")
    return SAME.get(says) == row["pool"]


def by_keyword(rows):
    """The classes that are fine in the other ways and have a real fault when built by keyword."""
    apart = [
        r for r in rows
        if r["pool"] in SAME.values() and r["by keyword"] and r["says b"] not in ALARM
    ]  # fmt: skip
    real = [r for r in apart if r["by keyword"][0]["pool"] in FAULT]
    warned = [r for r in apart if r.get("b", {}).get("by_keyword")]
    told = [r for r in real if r in warned]
    faults = sum(r["pool"] in FAULT for r in rows)
    missed = sum(
        r["pool"] in FAULT and (r["says a"] not in ALARM or r["says b"] not in ALARM) for r in rows
    )
    return [
        ("real fault only by keyword", len(real)),
        ("of these, with a warning", len(told)),
        ("of these, without a word", len(real) - len(told)),
        ("warned, and the pool delivers it",
         sum(r["by keyword"][0]["pool"] in SAME.values() for r in warned)),
        ("broken by keyword, and the other ways gave no answer or could not be built",
         sum(r["pool"] not in (*FAULT, *SAME.values()) and r["by keyword"][0]["pool"] in FAULT
             for r in rows if r["by keyword"])),
        ("P2 if every one of them counts as missed, warned or not",
         share(missed + len(real), faults + len(real))),
    ]  # fmt: skip


def table(lines, heads):
    out = ["| " + " | ".join(heads) + " |", "|" + "---|" * len(heads)]
    return "\n".join([*out, *("| " + " | ".join(map(str, line)) + " |" for line in lines)])


def main():
    projects = load(sys.argv[1], sys.argv[2])
    states = {p["project"]: status(p) for p in projects}
    count = Counter(states.values())
    every = [row for p in projects for row in classes(p)]
    lone = Counter(
        c["state"] if not c.get("missed") else "missed"
        for p in projects
        for c in p.get("classes", ())
        if not c["listed"] and "state" in c
    )
    lone["listed under another name or of another package"] = lone.pop("found", 0)
    lone["skipped by name"] = sum(c["skipped"] for p in projects for c in p.get("by ast", ()))
    lone["made inside a function"] = sum(
        not c["skipped"] and "<locals>" in c["qualname"]
        for p in projects
        for c in p.get("by ast", ())
    )
    failed = sum(len(s["result"]["failed_imports"]) for p in projects
                 for s in (p.get("a") or {}).values() if s["result"])  # fmt: skip
    parts = [
        "# Part A1, scored by a1/score.py",
        f"P0: {len(projects)} projects, {count['complete']} complete, {count['incomplete']} "
        f"incomplete, {count['no result']} without a result, {count['lost']} lost by the runner: "
        + ("pass" if count["complete"] >= 30 and not count["lost"] else "FAIL"),
        "Not complete: "
        + (", ".join(f"{n} ({s})" for n, s in states.items() if s != "complete") or "none"),
        f"Modules that the command could not import: {failed}",
        f"Source files that ast could not read: {sum(len(p.get('unread', ())) for p in projects)}",
        f"Classes whose bases are unknown: {sum(r['related'] is None for r in every)}",
    ]
    for title, rows in (
        ("All classes", every),
        ("Without the related ones", [r for r in every if not r["related"]]),
        ("Related: a base class from one of the 51 packages", [r for r in every if r["related"]]),
    ):
        pairs = Counter((r["says b"], r["pool"]) for r in rows)
        parts += [
            f"## {title} ({len(rows)})",
            table(score(rows), ["mark", "what", "number", "result"]),
            table([(a, b, n) for (a, b), n in sorted(pairs.items())], ["tool", "pool", "classes"]),
        ]
    parts += [
        "## Classes that ast counts and the tool does not list",
        table(sorted(lone.items()), ["reason", "classes"]),
    ]
    if any(p.get("commit") for p in projects):
        plain = [row for p in projects for row in classes(p, calls=False)]
        commit = next(p["commit"] for p in projects if p.get("commit"))
        parts[0] += f", for commit {commit}"
        parts += [
            "## Broken only by keyword",
            table(by_keyword(every), ["what", "classes"]),
            "## All classes, the pool only with the two ways of the first run",
            table(score(plain), ["mark", "what", "number", "result"]),
        ]
    text = "\n\n".join(parts) + "\n"
    Path(sys.argv[3]).write_text(text, "utf-8")
    lines = ["project\tcls\tcommand\tcheck\tpool\toffered\tfixed\trelated\tdetail"]
    for r in every:
        if not agrees(r):
            detail = "; ".join(
                f"{w['how']}{' fixed' if w['fix'] else ''}: {w['pool']} {w['detail']}"
                for w in [*r["ways"], *r["by keyword"], *r["fixed ways"]]
                if w["pool"] != "no such way"
            )
            detail += " | " + str(r.get("b", {}).get("error") or r.get("b", {}).get("changes"))
            cells = [r["project"], r["cls"], r["says a"], r["says b"], r["pool"], r["offered"],
                     r["fixed"], r["related"], " ".join(detail.split())]  # fmt: skip
            lines.append("\t".join(map(str, cells)))
    Path(sys.argv[4]).write_text("\n".join(lines) + "\n", "utf-8")
    print(text)
    print(f"{len(lines) - 1} classes to read by hand")


if __name__ == "__main__":
    main()
