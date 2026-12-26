"""Pytest plugin: writes each test id with the outcome of setup, call and teardown. In every arm.

The first row says which plugins of pickleproof are there: ["", "loaded", installed, watching].
"""

import json
import os
import re
import sys

TEST = re.compile(r"(^|/)(tests?|testing)/|(^|/)(test_[^/]*|[^/]*_test|conftest)\.py$")
target = None


def save(*row):
    # One write without a buffer: a test that forks cannot write it twice.
    os.write(target, (json.dumps(row) + "\n").encode())


def pytest_sessionstart(session):
    global target
    config = session.config
    if not hasattr(config, "workerinput"):  # with xdist only the controller
        target = os.open(os.environ["A2_RECORD"], os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        there = config.pluginmanager
        save("", "loaded", there.hasplugin("pickleproof"), there.hasplugin("pickleproof-watcher"))


def pytest_runtest_logreport(report):
    if target is not None:
        save(report.nodeid, report.when, report.outcome, hasattr(report, "wasxfail"))


def pytest_runtest_logstart(nodeid):
    if target is not None:
        save(nodeid, "start")


def pytest_runtest_logfinish(nodeid):
    if target is not None:
        save(nodeid, "finish")


def pytest_collectreport(report):
    if target is not None and report.outcome != "passed":
        save(report.nodeid, "collect", report.outcome, False)


def pytest_sessionfinish(session):
    """Only in fit: under which names the suite imports the package itself. The scorer must know all of them."""
    if "A2_NAMES" not in os.environ:
        return
    from importlib.metadata import packages_distributions

    mine, top = packages_distributions(), os.environ["A2_IMPORT"].partition(".")[0]
    here, found, todo, seen = os.path.realpath(os.getcwd()) + "/", {}, [BaseException], set()
    while todo:
        cls = todo.pop()
        if cls in seen:
            continue
        seen.add(cls)
        todo += type.__subclasses__(cls)
        name = str(cls.__module__)
        file = os.path.realpath(getattr(sys.modules.get(name), "__file__", None) or "/")
        inside = file[len(here) :] if file.startswith(here) and "site-packages" not in file else None
        first = name.partition(".")[0]
        same = set(mine.get(first, ())) & set(mine.get(top, ()))  # another package that the project installs
        if inside is not None and not TEST.search(inside) or inside is None and (same or first == top):
            found.setdefault(first, name)
    with open(os.environ["A2_NAMES"], "a", encoding="utf-8") as file:
        file.write(json.dumps(found) + "\n")
