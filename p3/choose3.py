"""Chooses the 60 fresh projects of PROTOCOL3.md: the rules of a1/choose.py, and none of the 60 of round 1.

    python p3/choose3.py p3/chosen.json [HOW_MANY]
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "a1"))
import choose  # noqa: E402

FIRST = [n for p in json.loads((ROOT / "chosen.json").read_text("utf-8"))["chosen"] for n in p["names"]]

if __name__ == "__main__":
    choose.KNOWN += FIRST  # the log calls all of them "among the 51"
    choose.main()
