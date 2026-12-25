"""Chooses 240 more projects for development, before round 7: the rules of a1/choose.py.

    python dev/choose_dev.py dev/chosen.json 240

They are seen after this and never counted. Left out: the 51, the 60 each of rounds 1 to 6, and every project whose suite was run or is run now.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "a1"))
import choose  # noqa: E402

SEEN = [
    name
    for file in ("chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json")
    for project in json.loads((ROOT / file).read_text("utf-8"))["chosen"]
    for name in project["names"]
]
SUITES = {
    facts.get("import", name)
    for file in ("a2/suites.json", "p3/suites.json", "p4/suites.json", "p5/suites.json", "p6/suites.json", "p7/suites.json")
    for name, facts in json.loads((ROOT / file).read_text("utf-8")).items()
}

if __name__ == "__main__":
    choose.KNOWN += [*SEEN, *sorted(SUITES)]  # the log calls all of them "among the 51"
    choose.main()
