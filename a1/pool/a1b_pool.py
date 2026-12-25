"""a1_pool.py for pickleproof 0.1.1, which builds a class in more ways. For the run after the fixes.

    python a1b_pool.py rows.json results.jsonl

Different from a1_pool.py: a class is also built the way the tool names in its row, if that is a call of
the package ("called (...)"), and with its required arguments by keyword. The last one is tried without
a fix only and is scored apart. The rest is a1_pool.py:

All classes are tried without a fix before any fix is applied; each way of building the
class is a row of its own; and what the pool could not answer is kept apart from what could not be
built; and the exception that is raised is the same object that was described. A hang counts only if
it happens again in a new pool. The comparison is that of run.py.
"""

import concurrent.futures as cf
import importlib
import json
import multiprocessing as mp
import os
import re
import sys
import threading

from pickleproof._fix import apply, instance

TIMEOUT = 60
CHUNK = 12
kept = []  # in the worker: the exception to raise next


def locate(name):
    """The class. If there is none, the LookupError says why: the longest module name and its error."""
    parts, why = name.split("."), ""
    for cut in range(len(parts) - 1, 0, -1):
        try:
            try:
                target = importlib.import_module(".".join(parts[:cut]))
            except Exception:
                target = sys.modules.get(".".join(parts[:cut]))
                if target is None:
                    raise
                # It loaded; only the package around it failed after that.
            for part in parts[cut:]:
                target = getattr(target, part)
            return target
        except (ImportError, AttributeError) as err:
            missing = isinstance(err, ModuleNotFoundError) and name.startswith(f"{err.name}.")
            if not why and not missing:
                why = f"{'.'.join(parts[:cut])}: {type(err).__name__}: {err}"
    raise LookupError(why or f"no module of {name}")


def plain(value, depth=0):
    """A comparable form of a value; objects without one count as their type."""
    if isinstance(value, (str, int, float, bytes, type(None))):
        return re.sub(r"0x[0-9a-fA-F]+", "0x", repr(value))
    if isinstance(value, (list, tuple)) and depth < 4:
        return [type(value).__name__, *(plain(v, depth + 1) for v in value)]
    if isinstance(value, dict) and depth < 4:
        return {str(k): plain(v, depth + 1) for k, v in value.items()}
    return f"<{type(value).__qualname__}>"


def describe(exc):
    fields = dict(getattr(exc, "__dict__", None) or {})
    for klass in type(exc).__mro__:
        for name, member in vars(klass).items():
            slot = type(member).__name__ in ("member_descriptor", "getset_descriptor")
            if slot and not name.startswith("__") and name != "characters_written":
                try:
                    fields.setdefault(name, getattr(exc, name))
                except Exception:
                    pass
    try:
        text = re.sub(r"0x[0-9a-fA-F]+", "0x", str(exc))
    except Exception as err:
        text = f"str failed: {type(err).__name__}"
    kind = f"{type(exc).__module__}.{type(exc).__qualname__}"
    return kind, text, {name: plain(value) for name, value in fields.items()}


def silence():
    null = os.open(os.devnull, os.O_WRONLY)
    os.dup2(null, 1)
    os.dup2(null, 2)


def prepare(name, how, fix_on, fix_kind):
    """In the worker: build the exception and keep it. ("built", description) or (why not, detail)"""
    kept.clear()
    try:
        cls = locate(name)
    except BaseException as err:
        return "worker failed", f"import: {type(err).__name__}: {err}"[:300]
    if fix_on:
        try:
            apply(locate(fix_on), fix_kind)
        except BaseException as err:
            return "fix failed", f"{type(err).__name__}: {err}"[:200]
    try:
        kept.append(instance(cls, how))
        return "built", describe(kept[0])
    except LookupError as err:
        if type(err) is LookupError and err.args == (how,):
            return "no such way", ""
        return "not built", f"{type(err).__name__}: {err}"[:200]
    except BaseException as err:
        return "not built", f"{type(err).__name__}: {err}"[:200]


def ways(row):
    how = row.get("how") or ""
    return ["required", "optional", *([how] if how.startswith("called ") else [])]


def throw():
    raise kept.pop()


class Pool:
    """A pool with one worker, replaced after it breaks."""

    def __init__(self):
        self.pool = None

    def submit(self, *args):
        if self.pool is None:
            context = mp.get_context("spawn")
            self.pool = cf.ProcessPoolExecutor(1, mp_context=context, initializer=silence)
        return self.pool.submit(*args)

    def drop(self):
        if self.pool is not None:
            for process in list((self.pool._processes or {}).values()):
                process.kill()
            self.pool.shutdown(wait=False, cancel_futures=True)
            self.pool = None


def at(row):
    """Where the class is. Its name may lead to another class (reductoai in round 8)."""
    return row.get("found_as") or row["cls"]


def leads(row):
    """What to write down about the name of a class that is not where its name leads, or None."""
    cls, named = locate(at(row)), row.get("calls_itself") or row["cls"]
    own = f"{cls.__module__}.{cls.__qualname__}"
    if known(named) is cls and own == named:
        return None
    there = known(named)
    where = "itself" if there is cls else "another class" if there else "nothing"
    return {"named": named, "at": at(row), "own name": own, "leads to": where}


def known(name):
    try:
        return locate(name)
    except BaseException:
        return None


def trip(pool, name, how, fix_on=None, fix_kind="reduce"):
    """(outcome, detail) of raising the class in the worker."""
    try:
        state, sent = pool.submit(prepare, name, how, fix_on, fix_kind).result(240)
    except BaseException as err:
        pool.drop()
        return "worker failed", type(err).__name__
    if state != "built":
        if fix_on:
            pool.drop()
        return state, sent
    detail = ""
    future = pool.submit(throw)
    try:
        future.result(TIMEOUT)
        outcome, detail = "unclear", "nothing was raised"
    except BaseException as err:
        # By the exact class: joblib has subclasses of it, and those were delivered (round 2 counted them as missed).
        if type(err) is cf.process.BrokenProcessPool and sent[0] != describe(err)[0]:
            outcome = "breaks"
        elif isinstance(err, cf.TimeoutError) and not future.done():
            outcome = "hangs"
        else:
            got = describe(err)
            # The class itself, not its name: beartype renames its classes in __init__, so one class can
            # have two names here and there (round 3 counted 9 of them as replaced), and two classes can
            # have the same name (round 8).
            there = known(name)
            same = type(err) is there if there else got[0] == sent[0]
            if same and got[1:] == sent[1:]:
                outcome = "equal"
            elif same:
                outcome = "changed"
                names = [n for n in {**sent[2], **got[2]} if sent[2].get(n) != got[2].get(n)]
                detail = ", ".join((["message"] if got[1] != sent[1] else []) + sorted(names))
            else:
                outcome, detail = "replaced", got[0]
    if outcome not in ("breaks", "hangs"):
        try:
            pool.submit(abs, -1).result(TIMEOUT)
        except cf.process.BrokenProcessPool:
            outcome, detail = "breaks", "at the next task"
        except cf.TimeoutError:
            outcome, detail = "hangs", "at the next task"
    if outcome in ("breaks", "hangs") or fix_on:
        pool.drop()
    return outcome, detail


def sure_trip(pool, *args):
    """One class must not stop the others, and a hang is tried again."""
    try:
        first = trip(pool, *args)
        if first[0] != "hangs":
            return first
        second = trip(pool, *args)
        return second if second[0] == "hangs" else ("unclear", f"hung once, then {second[0]}")
    except BaseException as err:
        pool.drop()
        return "unclear", f"{type(err).__name__}: {err}"[:200]


def main():
    source, target = sys.argv[1:]
    with open(source, encoding="utf-8") as file:
        rows = json.load(file)
    out = open(target, "w", encoding="utf-8")
    writing = threading.Lock()

    def save(**row):
        with writing:
            out.write(json.dumps(row) + "\n")
            out.flush()

    def plain_chunk(chunk):
        pool = Pool()
        for row in chunk:
            for how in [*ways(row), "by keyword"]:
                outcome, detail = sure_trip(pool, at(row), how)
                save(cls=row["cls"], how=how, fix=False, pool=outcome, detail=detail)
        pool.drop()

    def fix_chunk(chunk):
        pool = Pool()
        for row in chunk:
            fix = row["fix_on"], row.get("fix_kind") or "reduce"
            for how in ways(row):
                outcome, detail = sure_trip(pool, at(row), how, *fix)
                save(cls=row["cls"], how=how, fix=True, pool=outcome, detail=detail)
        pool.drop()

    def spread(work, todo):
        with cf.ThreadPoolExecutor(os.cpu_count() or 1) as threads:
            list(threads.map(work, [todo[i : i + CHUNK] for i in range(0, len(todo), CHUNK)]))

    # The pool unpickles in a thread. A module that is not here yet would be imported there, by two threads
    # at once or where it refuses to be (pex in round 7). This is the main thread and there is no other yet.
    for row in rows:
        try:
            other = leads(row)
            if other:
                save(**other)
        except BaseException as err:
            save(parent=row["cls"], why=f"{type(err).__name__}: {err}"[:200])
    fixable = [r for r in rows if r.get("fix_on") and r["outcome"] in ("crash", "unsendable", "replaced")]
    spread(plain_chunk, rows)
    spread(fix_chunk, [r for r in fixable if r.get("fix_kind") != "setattr"])
    # The parent assigns to the exception too, so it needs these fixes as well, one at a time.
    immutable = [r for r in fixable if r.get("fix_kind") == "setattr"]
    for target in sorted({r["fix_on"] for r in immutable}):
        undo = None
        try:
            undo = apply(locate(target), "setattr")
        except BaseException:
            pass  # the worker will say so
        spread(fix_chunk, [r for r in immutable if r["fix_on"] == target])
        if undo:
            undo()
    save(done=True)
    os._exit(0)  # some packages leave threads behind


if __name__ == "__main__":
    main()
