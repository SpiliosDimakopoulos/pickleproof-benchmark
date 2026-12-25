"""Why did litestar not end in the `fail` arm of round 8? One file of its tests, four ways, on a runner.

    python p9/hang9.py WAY COMMIT [PATH]    (ROUND=p9)
"""

import subprocess
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "p3"))
import suites

way, commit = sys.argv[1:3]
path = "".join(sys.argv[3:4]) or "tests/unit/test_stores.py"
LIMIT = 300 if "::" in path or path.endswith(".py") else 1500
out = Path("results", way).resolve()
out.mkdir(parents=True)
suite = suites.Suite("litestar", out, commit)
suite.prepare()
suite.facts["options"] += ["-o", "faulthandler_timeout=60", "-v"]
arm, paths = {
    "none": ("none", [path]),
    "fail": ("report", ["--pickleproof=fail", path]),
    "fail-cross": ("fail", [path]),
    "report-cross": ("report", ["-p", "crosscheck", path]),
}[way]
suite.tool(arm != "none")


def look():
    """After most of the limit: what every python of the suite is doing."""
    time.sleep(LIMIT - 60)
    pids = subprocess.run(["pgrep", "-f", "a2_record"], capture_output=True, text=True).stdout.split()
    for pid in pids:
        with open(out / "stacks.txt", "a") as file:
            print("PID", pid, file=file, flush=True)
            subprocess.run(["sudo", sys.executable, "-m", "py_spy", "dump", "--pid", pid], stdout=file, stderr=file)


threading.Thread(target=look, daemon=True).start()
done = suite.pytest(arm, "it", paths, LIMIT)
print(way, done["exit"], round(done["seconds"], 1))
print("\n".join((out / "it.log").read_text("utf-8", "replace").splitlines()[-60:]))
if (out / "stacks.txt").exists():
    print((out / "stacks.txt").read_text("utf-8")[:12000])
