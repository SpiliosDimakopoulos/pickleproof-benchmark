"""Chooses the 60 fresh projects of PROTOCOL16.md and its three lots of 20: the rules of a1/choose.py, and nothing this proof has seen.

    python p16/choose16.py p16

One walk down the list, 120 projects. The first 60 are chosen.json, the next 20 more1.json, then more2.json and more3.json.

Left out: the 51, the 60 each of rounds 1 to 14, the 240 of the development hunt, and every project whose suite was run or is run now.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "a1"))
import choose  # noqa: E402

SEEN = [
    name
    for file in ("chosen.json", "p3/chosen.json", "p4/chosen.json", "p5/chosen.json", "p6/chosen.json", "p7/chosen.json", "p8/chosen.json", "p9/chosen.json", "p10/chosen.json", "p11/chosen.json", "p12/chosen.json", "p13/chosen.json", "p14/chosen.json", "p15/chosen.json", "p8/dev240.json")
    for project in json.loads((ROOT / file).read_text("utf-8"))["chosen"]
    for name in project["names"]
]
SUITES = {
    facts.get("import", name)
    for file in ("a2/suites.json", "p3/suites.json", "p4/suites.json", "p5/suites.json", "p6/suites.json", "p7/suites.json", "p8/suites.json", "p9/suites.json", "p10/suites.json", "p11/suites.json", "p12/suites.json", "p13/suites.json", "p14/suites.json", "p15/suites.json", "p16/suites.json")
    for name, facts in json.loads((ROOT / file).read_text("utf-8")).items()
}
SUITES |= {"tatsu", "quart", "ZODB", "paramiko", "trie", "dramatiq", "craft_parts", "blacksheep", "ape", "conda", "stem", "oslo_messaging", "keystoneclient", "oslo_versionedobjects", "craft_application", "zope.schema", "web3", "aws_encryption_sdk", "beets", "acme", "craft_providers", "piccolo", "tooz"}  # tried for a round, without pickleproof, and not taken

if __name__ == "__main__":
    choose.KNOWN += [*SEEN, *sorted(SUITES)]  # the log calls all of them "among the 51"
    folder = Path(sys.argv[1])
    sys.argv[1:] = [str(folder / "all.json"), "120"]
    choose.main()
    chosen = json.loads((folder / "all.json").read_text("utf-8"))["chosen"]
    assert len(chosen) == 120
    for name, start, end in (("chosen", 0, 60), ("more1", 60, 80), ("more2", 80, 100), ("more3", 100, 120)):
        text = json.dumps({"chosen": chosen[start:end]}, indent=1)
        (folder / f"{name}.json").write_text(text + "\n", "utf-8")
