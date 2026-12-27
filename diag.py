"""Why does briefcase stand still in the `fail` arm of round 14? The whole suite, three ways, on a runner.

    ROUND=p15 python diag.py WAY COMMIT
"""

import subprocess
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "p3"))
import suites

way, commit = sys.argv[1:3]
LIMIT = 540
out = Path("results", way).resolve()
out.mkdir(parents=True)
suite = suites.Suite("briefcase", out, commit)
suite.prepare()
suite.facts["options"] += ["-o", "faulthandler_timeout=120", "-v"]
arm, paths = {
    "fail": ("report", ["--pickleproof=fail"]),
    "fail-cross": ("fail", []),
    "report-cross": ("report", ["-p", "crosscheck"]),
}[way]


def look():
    """After most of the limit: what every process of the suite is doing."""
    time.sleep(LIMIT - 120)
    with open(out / "stacks.txt", "a") as file:

        def note(*command):
            subprocess.run(command, stdout=file, stderr=file, timeout=60)

        pids = subprocess.run(["pgrep", "-f", "a2_record"], capture_output=True, text=True).stdout.split()
        note("ps", "-eo", "pid,ppid,pgid,stat,wchan:30,etimes,nlwp,args", "--forest")
        for pid in pids:
            print("\nPID", pid, file=file, flush=True)
            note("grep", "-E", "^(State|PPid|Threads|Sig|Shd)", f"/proc/{pid}/status")
            note("sudo", sys.executable, "-m", "py_spy", "dump", "--pid", pid)
            note("sudo", sys.executable, "-m", "py_spy", "dump", "--native", "--pid", pid)


suite.tool(True)
threading.Thread(target=look, daemon=True).start()
done = suite.pytest(arm, "it", [*paths, *suite.facts["paths"]], LIMIT)
print("DIAG", way, done["exit"], round(done["seconds"], 1), done["stood"])
if (out / "stacks.txt").exists():
    print((out / "stacks.txt").read_text("utf-8", "replace")[:30000])
