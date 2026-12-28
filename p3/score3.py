"""Scores the packages of PROTOCOL3.md: P0 to P4 as a1/score.py does, and P6.

    python p3/score3.py RESULTS p3/chosen.json score.md disagreements.tsv

`depends` is no alarm. It agrees with a pool that delivers the class as it was; a real fault on it is missed.
"""

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "a1"))
import facts  # noqa: E402
import score  # noqa: E402

SEEN = {
    "p3": ["chosen.json"],
    "p4": ["chosen.json", "p3/chosen.json"],
    "p5": ["chosen.json", "p3/chosen.json", "p4/chosen.json"],
    "p6": ["chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json"],
    "p7": ["chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json"],
    "p8": [
        "chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json",
        "p8/dev240.json",
    ],
    "p9": [
        "chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json",
        "p8/chosen.json", "p8/dev240.json",
    ],
    "p10": [
        "chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json",
        "p8/chosen.json", "p9/chosen.json", "p8/dev240.json",
    ],
    "p11": [
        "chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json",
        "p8/chosen.json", "p9/chosen.json", "p10/chosen.json", "p8/dev240.json",
    ],
    "p12": [
        "chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json",
        "p8/chosen.json", "p9/chosen.json", "p10/chosen.json", "p11/chosen.json", "p8/dev240.json",
    ],
    "p13": [
        "chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json",
        "p8/chosen.json", "p9/chosen.json", "p10/chosen.json", "p11/chosen.json", "p12/chosen.json", "p8/dev240.json",
    ],
    "p14": [
        "chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json",
        "p8/chosen.json", "p9/chosen.json", "p10/chosen.json", "p11/chosen.json", "p12/chosen.json", "p13/chosen.json",
        "p8/dev240.json",
    ],
    "p15": [
        "chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json",
        "p8/chosen.json", "p9/chosen.json", "p10/chosen.json", "p11/chosen.json", "p12/chosen.json", "p13/chosen.json",
        "p14/chosen.json", "p8/dev240.json",
    ],
    "p16": [
        "chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json",
        "p8/chosen.json", "p9/chosen.json", "p10/chosen.json", "p11/chosen.json", "p12/chosen.json", "p13/chosen.json",
        "p14/chosen.json", "p15/chosen.json", "p8/dev240.json",
    ],
}[os.environ.get("ROUND", "p3")]
FIRST = [n for f in SEEN for p in json.loads((ROOT / f).read_text("utf-8"))["chosen"] for n in p["names"]]
MOST = 0.15  # P6


def carries(row):
    return bool(row.get("a", {}).get("carries"))


def with_p6(marks):
    def scored(rows):
        kept = [r for r in rows if carries(r)]
        unsure = [r for r in rows if not carries(r) and r.get("a", {}).get("unsure")]
        return [
            *marks(rows),
            ("P6", "classes with something they carry", score.share(len(kept), len(rows)),
             score.mark(len(kept) <= MOST * len(rows), rows)),
            ("", "only `unsure`, not shown by the command", score.share(len(unsure), len(rows)), ""),
            ("", "`ok` and `unsure`, and a real fault",
             sum(r["says a"] == "ok" and r["pool"] in facts.FAULT for r in unsure), ""),
        ]  # fmt: skip

    return scored


if __name__ == "__main__":
    facts.KNOWN += FIRST  # "related" now means: a base class from one of the packages of the rounds before
    score.SAME["depends"] = "equal"
    score.score = with_p6(score.score)
    score.main()
