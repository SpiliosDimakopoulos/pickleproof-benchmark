"""Two modules hung in the cold parent of round 9 and pickleproof did not name them. Slow, or a real hang?

    python p10/coldlook.py PROJECT COMMIT      on a runner only; prints what happens, decides nothing

The first form of this file (67038b8) asked these two alone: both came back in 1 to 6 seconds, every time.
This one asks every module of the two projects as the run did, many times. After 25 seconds the stacks are printed.
"""

import json
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "a1"))

IMPORT = """
import faulthandler, importlib, sys, threading, time
faulthandler.dump_traceback_later(25)
start = time.time()
if sys.argv[2] == "main":
    importlib.import_module(sys.argv[1])
else:
    thread = threading.Thread(target=importlib.import_module, args=sys.argv[1:2], daemon=True)
    thread.start()
    thread.join(200)
    if thread.is_alive():
        print("NOT DONE", end=" ")
print(sys.argv[2], round(time.time() - start, 1), "s", flush=True)
import os; os._exit(0)
"""
POOL = """
import concurrent.futures as cf, faulthandler, multiprocessing as mp, os, sys, time
import cold
if __name__ == "__main__":
    pool = cf.ProcessPoolExecutor(1, mp_context=mp.get_context("spawn"), initializer=cold.silence)
    start = time.time()
    pool.submit(cold.load, sys.argv[1]).result(200)
    loaded = time.time()
    faulthandler.dump_traceback_later(25)
    try:
        pool.submit(cold.throw, *sys.argv[1:3]).result(200)
        got = "nothing raised"
    except BaseException as error:
        got = type(error).__name__
    print("pool: worker", round(loaded - start, 1), "s, parent", round(time.time() - loaded, 1), "s,", got, flush=True)
    os._exit(0)
"""


def main():
    from a1 import install

    project = next(p for p in json.loads((HERE / "chosen.json").read_text("utf-8"))["chosen"] if p["project"] == sys.argv[1])
    work = Path(tempfile.mkdtemp())
    out = work / "out"
    out.mkdir()
    code, python, _ = install(project, work, out, sys.argv[2])
    print("install", code, flush=True)
    for name in ("cold.py", "a1b_pool.py", "a1_pool.py"):
        (work / name).write_bytes((HERE.parent / "a1/pool" / name).read_bytes())
    (work / "import1.py").write_text(IMPORT, "utf-8")
    (work / "pool1.py").write_text(POOL, "utf-8")
    asked = json.loads((HERE / "cold-asked.json").read_text("utf-8"))[sys.argv[1]]

    def once(row):
        said = tempfile.TemporaryFile("w+")  # not a pipe: a worker that lives on would keep it open
        process = subprocess.Popen([python, "pool1.py", *row], cwd=work, stdout=said, stderr=subprocess.STDOUT, start_new_session=True)
        start = time.time()
        try:
            process.wait(300)
        except subprocess.TimeoutExpired:
            pass
        try:
            os.killpg(process.pid, 9)
        except ProcessLookupError:
            pass
        process.wait()
        said.seek(0)
        return row[0], time.time() - start, said.read()

    # Every module of the run, four side by side as there, again and again for 15 minutes.
    end, count, slow, longest = time.time() + 900, 0, 0, 0
    with ThreadPoolExecutor(4) as threads:
        while time.time() < end:
            for name, took, said in threads.map(once, asked):
                count += 1
                longest = max(longest, took if took < 25 else 0)
                if took >= 25:
                    slow += 1
                    print("== SLOW", name, round(took, 1), "s", said[-6000:], flush=True)
            print("so far", count, "slow", slow, "longest of the others", round(longest, 1), flush=True)


if __name__ == "__main__":
    main()
