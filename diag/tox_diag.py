"""Why does the job of tox die with the plugin on? Development only, tox was seen in round 4.

    python diag/tox_diag.py COMMIT ARM PART OF

Runs one part of the test files as p3/suites.py does and prints, live, the last test and the memory.
"""

import os
import subprocess
import sys
import threading
import time
from pathlib import Path

os.environ["ROUND"] = "p5"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "p3"))
import suites  # noqa: E402

commit, arm, part, of = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
out = Path("results").resolve()
out.mkdir()
suite = suites.Suite("tox", out, commit)
suite.prepare()
files = sorted(str(p.relative_to(suite.clean)) for p in (suite.clean / "tests").rglob("test_*.py"))
mine = files if of == 1 else files[part::of]
label = f"{part}-{arm}"
record = out / f"{label}.jsonl"
over = threading.Event()


def shell(command):
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout


def free():
    for line in open("/proc/meminfo"):
        if line.startswith("MemAvailable"):
            return int(line.split()[1]) // 1024


def watch():
    started, spoke, dumped = time.monotonic(), 0, 0
    while not over.wait(1):
        now, left = time.monotonic() - started, free()
        if now - spoke < 15 and left > 6000:
            continue
        spoke = now
        last = b""
        if record.exists():
            last = record.read_bytes().splitlines()[-1:] or [b""]
            last = last[0][:200]
        top = shell("ps -eo rss,pid,ppid,nlwp,args --sort=-rss | sed -n '2,4p' | cut -c1-150")
        count = shell("ps -e --no-headers | wc -l").strip()
        print(f"[{now:.0f}s] free {left} MB, {count} processes, last {last}\n{top}", flush=True)
        if left < 9000 and dumped < 4:
            dumped += 1
            pid = shell("ps -eo pid --sort=-rss --no-headers | head -1").strip()
            print(shell(f"sudo $(command -v py-spy) dump --pid {pid} 2>&1 | cut -c1-200 | head -70"), flush=True)


thread = threading.Thread(target=watch, daemon=True)
thread.start()
done = suite.pytest(arm, label, mine)
over.set()
print(f"loaded {done['loaded']}, files {len(mine)} of {len(files)}")
print(shell(f"tail -25 {out / label}.log | cut -c1-200"))
