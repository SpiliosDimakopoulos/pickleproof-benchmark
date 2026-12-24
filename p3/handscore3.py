"""Scores P5 and P7 of PROTOCOL3.md: python p3/handscore3.py FOLDER score-hand.md   (hand-pool-*.json)"""

import json
import sys
from pathlib import Path

FAULT = ("breaks", "hangs", "replaced")
ANSWER = (*FAULT, "equal", "changed")


def main():
    rows = [r for p in sorted(Path(sys.argv[1]).rglob("hand-pool-*.json")) for r in json.loads(p.read_text("utf-8"))]
    group = {k: [r for r in rows if r["kind"] == k] for k in ("crash", "fine", "carries")}
    real = sum(r["pool"] in FAULT for r in group["crash"])
    # A fine class that gave no answer is no success: it counts as a fault.
    bad = sum(r["pool"] not in ("equal", "changed") for r in group["fine"])
    held = sum(isinstance(r.get("holds"), dict) and any(v not in (None, "absent") for v in r["holds"].values())
               for r in group["carries"])  # fmt: skip
    full = {k: len(group[k]) == n for k, n in (("crash", 20), ("fine", 20), ("carries", 10))}
    lines = [
        "# By hand, scored by p3/handscore3.py",
        f"P5 crash: {real} of {len(group['crash'])} real, 18 of 20 needed: " + ("pass" if full["crash"] and real >= 18 else "FAIL"),
        f"P5 fine: {bad} of {len(group['fine'])} with a fault or no answer, at most 2: " + ("pass" if full["fine"] and bad <= 2 else "FAIL"),
        f"P7: {held} of {len(group['carries'])} hold an object in a named attribute, 8 of 10 needed: " + ("pass" if full["carries"] and held >= 8 else "FAIL"),
        f"Of the classes of P7, with a real fault: {sum(r['pool'] in FAULT for r in group['carries'])}; changed: {sum(r['pool'] == 'changed' for r in group['carries'])}",
        "| group | class | site | pool | detail | check of the tool | holds |\n|---|---|---|---|---|---|---|\n"
        + "\n".join(f"| {r['kind']} | {r['cls']} | {r.get('site')} | {r['pool']} | {str(r.get('detail'))[:120] if r['pool'] not in ('equal',) else ''} | {r.get('tool')} | {r.get('holds') or ''} |" for r in rows),
    ]
    Path(sys.argv[2]).write_text("\n\n".join(lines) + "\n", "utf-8")
    print("\n".join(lines[1:5]), sum(r["pool"] not in ANSWER for r in rows), "without an answer")


if __name__ == "__main__":
    main()
