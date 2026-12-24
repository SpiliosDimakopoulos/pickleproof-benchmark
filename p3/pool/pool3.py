"""Raises the by-hand exceptions in real pools: python pool3.py build|pool drawn.json out.json

"build" only makes them, in a process of its own, to see that the case reaches its raise site.
CASES of cases3.py: class -> (raise site, function that reaches it or raises with what the site gives).
"""

import datetime
import decimal
import enum
import json
import os
import pathlib
import re
import sys
import uuid

import a1_pool
import cases3

BY_VALUE = (str, bytes, bytearray, int, float, complex, bool, type(None), type, range, slice)
BY_VALUE += (enum.Enum, pathlib.PurePath, datetime.date, datetime.time, datetime.timedelta)
BY_VALUE += (datetime.tzinfo, re.Pattern, decimal.Decimal, uuid.UUID)


def raised(name):
    """The live exception of a case. Another class than the drawn one is an error of the case."""
    wanted = a1_pool.locate(name)
    try:
        cases3.CASES[name][1]()
    except BaseException as error:
        seen = error
        while seen is not None and type(seen) is not wanted:  # the library may wrap or replace it
            seen = seen.__cause__ or seen.__context__
        if seen is None:
            raise
        return seen
    raise LookupError("nothing was raised")


def object_in(value, depth=0):
    """The type of the first thing in a value that is not plain, or None."""
    if isinstance(value, BY_VALUE):
        return None
    if type(value) in (dict, list, tuple, set, frozenset) and depth < 4:
        parts = [*value, *value.values()] if type(value) is dict else value
        return next((found for part in parts if (found := object_in(part, depth + 1))), None)
    return f"{type(value).__module__}.{type(value).__qualname__}"


def prepare(name, how, fix_on, fix_kind):
    """Takes the place of a1_pool.prepare, in the worker."""
    a1_pool.kept.clear()
    try:
        error = raised(name)
    except BaseException as problem:
        return "not built", f"{type(problem).__name__}: {problem}"[:200]
    a1_pool.kept.append(error)
    return "built", a1_pool.describe(error)


def holds(name, attributes):
    """{attribute named by the tool: the object it holds, None if it is plain, "absent"}"""
    error = raised(name)
    none = object()
    # "args (request)" is the argument `request`, found in args only
    values = {a: getattr(error, a.partition(" (")[0], none) for a in attributes}
    return {a: "absent" if v is none else object_in(v) for a, v in values.items()}


def says(name):
    """What the check of the tool says about the same live exception. Beside the marks."""
    from pickleproof._check import check

    result = check(raised(name))
    return result.outcome, f"{result.error_type}: {result.error}"[:200]


def main():
    mode, source, target = sys.argv[1:]
    with open(source, encoding="utf-8") as file:
        drawn = json.load(file)
    import pool3  # by this name in the worker too

    a1_pool.prepare = pool3.prepare
    rows = []
    for one in drawn:
        name = one["cls"]
        row = {"cls": name, "site": cases3.CASES[name][0]}
        pool = a1_pool.Pool()
        if mode == "build":
            row["pool"], row["detail"] = pool.submit(pool3.prepare, name, "", None, "").result(240)
        else:
            row["pool"], row["detail"] = a1_pool.sure_trip(pool, name, "")
            pool.drop()
            for key, ask in (("tool", (pool3.says, name)), ("holds", (pool3.holds, name, list(one["carries"])))):
                try:
                    row[key] = pool.submit(*ask).result(240)
                except BaseException as error:
                    row[key] = f"failed: {type(error).__name__}"
                    pool.drop()
        pool.drop()
        rows.append(row)
    with open(target, "w", encoding="utf-8") as file:
        json.dump(rows, file, indent=1)
    sys.stdout.flush()
    os._exit(0)


if __name__ == "__main__":
    main()
