"""Reads the results of a1.py: one row per class, and how far each project got."""

import json
from pathlib import Path

ROOT = Path(__file__).parent.parent
KNOWN = [
    name
    for file in ("packages.txt", "packages-heldout.txt")
    for name in (ROOT / file).read_text("utf-8").split()
]
ALARM = ("crash", "unsendable", "replaced")
FAULT = ("breaks", "hangs", "replaced")
NO_ANSWER = ("worker failed", "unclear")


def under(module, names):
    return any(module == name or module.startswith(name + ".") for name in names)


def load(folder, chosen):
    """One entry for each chosen project, also when it left no result."""
    found = []
    for project in json.loads(Path(chosen).read_text("utf-8"))["chosen"]:
        path = Path(folder, project["project"], "result.json")
        facts = json.loads(path.read_text("utf-8")) if path.exists() else {"lost": True}
        if facts.get("sha256", project["sha256"]) != project["sha256"]:
            raise SystemExit(f"{path} is for another wheel")
        found.append({**project, **facts})
    if len({p.get("commit", "") for p in found if "lost" not in p}) > 1:
        raise SystemExit("results of more than one version of the tool")
    return found


def scans(project):
    return [
        s["result"] for kind in ("a", "b") for s in (project.get(kind) or {}).values() if s["result"]
    ]


def status(project):
    every = [s for kind in ("a", "b") for s in (project.get(kind) or {}).values()]
    if "lost" in project:
        return "lost"
    if not any(result["classes"] or not result["error"] for result in scans(project)):
        return "no result"
    whole = all(
        s["exit"] in (0, 1)
        and s["result"]
        and not s["result"]["error"]
        and not s["result"]["import_cut_at"]
        for s in every
    )
    done = project.get("pool done") and project.get("probe done") and "broken" not in project
    return "complete" if whole and done else "incomplete"


def verdict(ways):
    """What the real pool says about a class, over the ways of building it."""
    said = [way["pool"] for way in ways]
    if len(said) < 2:  # the pool run was cut off
        said.append("unclear")
    for outcome in (*FAULT, "fix failed", *NO_ANSWER, "changed", "equal"):
        if outcome in said:
            return "no answer" if outcome in NO_ANSWER else outcome
    return "not built"


def classes(project, calls=True):
    """One row per class: what the tool said in runs (a) and (b), and what the pool did.

    Without `calls`, the pool counts only with the two ways of building that the first run had.
    """
    if status(project) in ("lost", "no result"):
        return []
    rows = {}
    for kind in ("a", "b"):
        for scanned in (project.get(kind) or {}).values():
            for row in (scanned["result"] or {"classes": []})["classes"]:
                rows.setdefault(row["cls"], {"cls": row["cls"]})[kind] = row
    seen = {}
    for c in project.get("classes", ()):
        if c["listed"]:
            seen[c["cls"]] = c
        elif c.get("missed"):
            seen[c["name"]] = c
            rows.setdefault(c["name"], {"cls": c["name"]})
    ways = {}
    for row in project.get("pool", ()):
        ways.setdefault((row["cls"], row["fix"]), []).append(row)
    for name, row in rows.items():
        found = seen.get(name, {})
        row["project"] = project["project"]
        row["says a"] = row.get("a", {}).get("outcome", "not listed")
        row["says b"] = row.get("b", {}).get("outcome", "not listed")
        plain = ways.get((name, False), [])
        used = {w["how"] for w in plain if calls or not w["how"].startswith("called ")} - {"by keyword"}
        row["ways"] = [way for way in plain if way["how"] in used]
        row["pool"] = verdict(row["ways"])
        row["by keyword"] = [way for way in plain if way["how"] == "by keyword"]
        row["offered"] = bool(row.get("b", {}).get("fix_on")) and row["says b"] in ALARM
        row["fixed ways"] = [way for way in ways.get((name, True), []) if way["how"] in used]
        row["fixed"] = verdict(row["fixed ways"])
        built = {w["how"] for w in row["ways"] if w["pool"] not in ("no such way", "not built")}
        again = {w["how"] for w in row["fixed ways"] if w["pool"] != "no such way"}
        if row["fixed"] == "equal" and built - again:
            row["fixed"] = "fix failed"  # a way that failed before was not tried with the fix
        row["related"] = (
            any(under(module, KNOWN) for module in found["bases"]) if "bases" in found else None
        )
        row["own constructor"] = any(
            under(module, project["names"]) for module in found.get("constructor", ())
        )
    return list(rows.values())
