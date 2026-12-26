"""Chooses the 60 fresh projects of PROTOCOL13.md: the rules of a1/choose.py, and nothing this proof has seen.

    python p13/choose13.py p13/chosen.json [HOW_MANY]

Left out: the 51, the 60 each of rounds 1 to 11, the 240 of the development hunt, and every project whose suite was run or is run now.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "a1"))
import choose  # noqa: E402

SEEN = [
    name
    for file in ("chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json", "p8/chosen.json", "p9/chosen.json", "p10/chosen.json", "p11/chosen.json", "p12/chosen.json", "p8/dev240.json")
    for project in json.loads((ROOT / file).read_text("utf-8"))["chosen"]
    for name in project["names"]
]
SUITES = {
    facts.get("import", name)
    for file in ("a2/suites.json", "p3/suites.json", "p4/suites.json", "p5/suites.json", "p6/suites.json", "p7/suites.json", "p8/suites.json", "p9/suites.json", "p10/suites.json", "p11/suites.json", "p12/suites.json", "p13/suites.json")
    for name, facts in json.loads((ROOT / file).read_text("utf-8")).items()
}
SUITES |= {"tatsu", "quart", "ZODB", "paramiko", "trie", "dramatiq", "craft_parts"}  # tried for a round, without pickleproof, and not taken

if __name__ == "__main__":
    choose.KNOWN += [*SEEN, *sorted(SUITES)]  # the log calls all of them "among the 51"
    choose.main()
