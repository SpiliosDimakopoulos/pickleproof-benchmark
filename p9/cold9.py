"""What a cold parent got, beside what pickleproof says of the module. For the notes of PROTOCOL9.md; no mark reads it.

    python p9/cold9.py DIR        DIR holds <project>/result.json of a1/a1.py

"named" is what the command lists under main_thread_only. "behind" is a module inside a package that could
not be imported at all; the command says that of the package and goes no further, so it is counted apart.
"""

import json
import sys
from collections import Counter
from pathlib import Path


def behind(module, failed):
    parts = module.split(".")
    return any(".".join(parts[:n]) in failed for n in range(1, len(parts) + 1))


def main(folder):
    total, lines, short, projects = Counter(), [], [], 0
    for file in sorted(Path(folder).glob("*/result.json")):
        facts = json.loads(file.read_text("utf-8"))
        if "cold" not in facts:
            short.append(f"{facts['project']}: no cold parent was run")
            continue
        projects += 1
        named, failed, cut = {}, {}, []
        for step in (facts.get("a") or {}).values():
            result = step["result"] or {}
            named.update(result.get("main_thread_only") or {})
            failed.update(result.get("failed_imports") or {})
            if result.get("threads_cut_at"):
                cut.append(result["threads_cut_at"])
        rows = facts["cold"]["rows"]
        if len(rows) != facts["cold"]["asked"]:
            short.append(f"{facts['project']}: {len(rows)} answers of {facts['cold']['asked']}")
        if cut:
            short.append(f"{facts['project']}: the command stopped at {', '.join(cut)}")
        total["named in all"] += len(named)
        for row in rows:
            module, got = row["module"], row["cold"]
            if got == "unclear":
                what = "unclear"
            elif got == "comes back":
                what = "named and came back" if module in named else "not named and came back"
            elif module in named:
                what = "named and broke"
            elif module in cut:
                what = "broke, and is the place where the command stopped"
            elif behind(module, failed):
                what = "broke behind a package that cannot be imported"
            else:
                what = "BROKE AND NOT NAMED"
            total[what] += 1
            if what != "not named and came back":
                lines.append(f"{facts['project']}\t{module}\t{got}\t{what}\t{row['detail']}")
    print(f"{projects} projects, one class of each module: {sum(total.values()) - total['named in all']} asked")
    for what, count in sorted(total.items()):
        print(f"  {count:5} {what}")
    print("\n".join(["", *short, "", *lines]))


if __name__ == "__main__":
    main(sys.argv[1])
