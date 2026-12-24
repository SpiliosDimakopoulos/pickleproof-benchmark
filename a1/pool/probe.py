"""Looks up classes in the installed package.

    python probe.py request.json results.jsonl

For a class that pickleproof lists: the modules of its bases, and where its constructor is defined.
For a class that only `ast` counted: whether it exists at run time and is an exception.
Each step is announced first, so that the caller can go on after a hang or a dead interpreter.
"""

import importlib
import json
import os
import sys


def constructor_home(cls):
    """The modules of the first __init__ and __new__ that are not built in."""
    homes = []
    for name in ("__init__", "__new__"):
        for klass in cls.__mro__:
            if name in vars(klass):
                if klass.__module__ != "builtins":
                    homes.append(klass.__module__)
                break
    return homes


def main():
    with open(sys.argv[1], encoding="utf-8") as file:
        request = json.load(file)
    out = open(sys.argv[2], "a", encoding="utf-8")

    def say(**row):
        out.write(json.dumps(row) + "\n")
        out.flush()

    listed = {row["cls"] for row in request["classes"] if row["listed"]}
    skip = {tuple(key) for key in request["skip"]}
    for row in request["classes"]:
        key = [row["module"], row["qualname"]]
        if tuple(key) in skip:
            continue
        if row["module"] in request["dead"]:
            say(key=key, state="module not imported", why="hung or killed the interpreter")
            continue
        say(trying=row["module"])
        try:
            target = importlib.import_module(row["module"])
        except BaseException as err:
            say(key=key, state="module not imported", why=f"{type(err).__name__}: {err}"[:200])
            continue
        say(looking=key)
        try:
            for part in row["qualname"].split("."):
                target = getattr(target, part)
        except Exception:
            say(key=key, state="not there at run time")
            continue
        if not (isinstance(target, type) and issubclass(target, BaseException)):
            say(key=key, state="not a real exception")
            continue
        name = f"{target.__module__}.{target.__qualname__}"
        say(
            key=key,
            state="found",
            name=name,
            also_listed=name in listed,
            bases=[k.__module__ for k in target.__mro__[1:]],
            constructor=constructor_home(target),
        )
    say(done=True)
    out.flush()
    os._exit(0)


if __name__ == "__main__":
    main()
