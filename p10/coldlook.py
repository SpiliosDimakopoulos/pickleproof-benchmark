"""Two modules hung in the cold parent of round 9 and pickleproof did not name them. Slow, or a real hang?

    python p10/coldlook.py PROJECT COMMIT      on a runner only; prints what happens, decides nothing

Each module is imported in the main thread, in another thread, and by a pool that has to bring back its
exception, with a limit of 200 seconds where cold.py had 25. After 25 seconds the stacks are printed.
"""

import json
import os
import subprocess
import sys
import tempfile
import time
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
    asked = {
        "inspect-ai": ["inspect_ai.util._sandbox.environment.SandboxTimeoutError"],
        "openhands-sdk": ["openhands.sdk.conversation.resource_lock_manager.ResourceLockTimeout"],
    }[sys.argv[1]]

    def go(*command):
        return subprocess.Popen([python, *command], cwd=work, stderr=subprocess.STDOUT)

    def wait(processes):
        for process in processes:
            try:
                process.wait(420)
            except subprocess.TimeoutExpired:
                print("killed after 420 s", flush=True)
                process.kill()

    for name in asked:
        module = name.rpartition(".")[0]
        for turn in range(2):
            print("==", module, "alone, turn", turn, flush=True)
            wait([go("import1.py", module, "main")])
            wait([go("import1.py", module, "thread")])
            wait([go("pool1.py", name, "required")])
        print("==", module, "four pools side by side, as in the run", flush=True)
        wait([go("pool1.py", name, "required") for _ in range(4)])
        print("== pickleproof", flush=True)
        start = time.time()
        subprocess.run([python, "-m", "pickleproof", module], cwd=work, timeout=300)
        print(round(time.time() - start, 1), "s", os.cpu_count(), "cores", flush=True)


if __name__ == "__main__":
    main()
