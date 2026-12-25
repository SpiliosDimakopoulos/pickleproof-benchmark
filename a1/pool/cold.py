"""Raises one class of each module in a pool whose parent has not imported the module.

    python cold.py ask.json results.jsonl          all, each in a parent of its own
    python cold.py one CLASS HOW                   one, prints what the parent got

The parent uses nothing but the standard library. Every class asked for has come back to a parent that
had its module (a1b_pool.py). It breaks here if the module does not load in the thread where the pool
unpickles.
"""

import concurrent.futures as cf
import json
import multiprocessing as mp
import os
import signal
import subprocess
import sys
import tempfile

LIMIT = 100


def silence():
    null = os.open(os.devnull, os.O_WRONLY)
    os.dup2(null, 1)
    os.dup2(null, 2)


def load(name):
    from a1b_pool import locate

    locate(name)


def throw(name, how):
    from a1b_pool import instance, locate

    raise instance(locate(name), how)


def one(name, how):
    pool = cf.ProcessPoolExecutor(1, mp_context=mp.get_context("spawn"), initializer=silence)
    try:
        pool.submit(load, name).result(LIMIT / 2)
    except BaseException as err:
        return "unclear", f"the worker: {type(err).__name__}"
    try:
        pool.submit(throw, name, how).result(LIMIT / 4)
        return "unclear", "nothing was raised"
    except cf.TimeoutError:
        return "hangs", ""
    except BaseException as err:
        if type(err) is cf.process.BrokenProcessPool:
            return "breaks", ""
        return "comes back", f"{type(err).__module__}.{type(err).__qualname__}"


def child(row):
    command = [sys.executable, __file__, "one", row["cls"], row["how"]]
    # Not a pipe: a worker that lives longer than its parent keeps it open, and we would wait for that.
    said = tempfile.TemporaryFile("w+")
    process = subprocess.Popen(
        command, stdin=subprocess.DEVNULL, stdout=said, stderr=subprocess.DEVNULL, start_new_session=True
    )
    try:
        process.wait(LIMIT)
        said.seek(0)
        got = json.loads(said.read().strip().splitlines()[-1])
    except subprocess.TimeoutExpired:
        got = "hangs", "the whole process"
    except (ValueError, IndexError):
        got = "unclear", "no answer"
    finally:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        process.wait()
        said.close()
    return {**row, "cold": got[0], "detail": got[1]}


def main():
    if sys.argv[1] == "one":
        print(json.dumps(one(*sys.argv[2:])), flush=True)
        os._exit(0)
    with open(sys.argv[1], encoding="utf-8") as file:
        asked = json.load(file)
    with open(sys.argv[2], "w", encoding="utf-8") as out, cf.ThreadPoolExecutor(os.cpu_count() or 1) as threads:
        for row in threads.map(child, asked):
            out.write(json.dumps(row) + "\n")
            out.flush()


if __name__ == "__main__":
    main()
