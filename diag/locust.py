"""One project, each step alone with a short limit, and the stacks of what is still alive."""
import json, subprocess, sys, tempfile, threading, time
from pathlib import Path
sys.path.insert(0, "a1")
import a1

spy = sys.argv[1]
def stacks():
    while True:
        time.sleep(45)
        ps = subprocess.run(["ps", "-eo", "pid,ppid,etimes,time,rss,stat,args"], capture_output=True, text=True).stdout
        rows = [r for r in ps.splitlines() if "/tmp/tmp" in r and "ps -eo" not in r]
        print("--", time.strftime("%X"), *(r[:220] for r in rows), sep="\n", flush=True)
        for r in rows:
            pid = r.split()[0]
            print(subprocess.run(["sudo", "timeout", "20", spy, "dump", "--pid", pid], capture_output=True, text=True).stdout[:3500], flush=True)
threading.Thread(target=stacks, daemon=True).start()
real = a1.run
def short(command, log, limit, cwd):
    start = time.monotonic()
    print("START", " ".join(str(c) for c in command)[-160:], flush=True)
    code = real(command, log, min(limit, 200), cwd)
    print("END", code, round(time.monotonic() - start, 1), flush=True)
    if Path(log).exists(): print(Path(log).read_text("utf-8", "replace")[-1500:], flush=True)
    return code
a1.run = short
out = Path("results/locust").resolve()
a1.one(json.loads(Path("dev/locust.json").read_text()), out, sys.argv[2])
