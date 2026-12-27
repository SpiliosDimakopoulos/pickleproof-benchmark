"""Pytest plugin for the `fail` run: sends every exception that pickleproof checks through a real pool.

The real check runs first and its result is what the plugin gets; the pool comes after it. The worker
is forked after the exception is stored and gets only its number, so nothing is pickled on the way in.
The plugin checks a copy without the traceback; the pool gets the exception that the test caught.
Class names, verdicts and outcomes go to $A2_CROSS.<pid>.jsonl, never values.
"""

import concurrent.futures as cf
import json
import multiprocessing as mp
import multiprocessing.connection
import multiprocessing.popen_fork
import os
import time
import types
import warnings

import pytest

TIMEOUT = 30
stored = {}  # inherited by the worker
now = {"owner": None, "test": "", "when": ""}
# The os module for multiprocessing.popen_fork, as it was before any test. A test of briefcase puts a mock in
# the place of os.kill and leaves it there. Then the pool cannot stop its worker, and waits for it without end.
real_os = types.SimpleNamespace(**vars(os))
originals = {}  # id of what the plugin keeps -> (what it keeps, the caught exception)


def save(**row):
    path = f"{os.environ['A2_CROSS']}.{os.getpid()}.jsonl"
    target = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    os.write(target, (json.dumps(row) + "\n").encode())
    os.close(target)


class RealClock:
    """The time module for multiprocessing.connection, with a clock that no test can stop.

    Tests freeze time.monotonic (time-machine, freezegun). connection.wait(timeout=0) then never ends,
    because it goes round until some time has passed, and the pool stands still when it is closed.
    """

    def __getattr__(self, name):
        return getattr(time, name)

    @staticmethod
    def monotonic():
        return os.times().elapsed


def silence():
    null = os.open(os.devnull, os.O_WRONLY)
    os.dup2(null, 1)
    os.dup2(null, 2)


def throw(number):
    raise stored[number]


def outcome_of(pool, number, sent):
    from a1_pool import describe

    future = pool.submit(throw, number)
    if not cf.wait([future], TIMEOUT).done:
        return "unclear", "timeout"
    err = future.exception()
    if err is None:
        return "unclear", "nothing was raised"
    if type(err) is cf.process.BrokenProcessPool:  # a subclass was delivered
        return "breaks", ""
    got = describe(err)
    if got == sent:
        return "equal", ""
    if got[0] != sent[0]:
        return "replaced", got[0]
    none = object()
    names = [n for n in {**sent[2], **got[2]} if sent[2].get(n, none) != got[2].get(n, none)]
    return "changed", ", ".join((["message"] if got[1] != sent[1] else []) + sorted(names))


def trip(exc):
    """(outcome, detail) of raising this very object in a forked worker."""
    from a1_pool import describe

    plain = ValueError("plain")
    stored.update({0: plain, 1: exc})
    sent = describe(plain), describe(exc)
    usual, multiprocessing.connection.time = multiprocessing.connection.time, RealClock()
    usual_os, multiprocessing.popen_fork.os = multiprocessing.popen_fork.os, real_os
    pool = cf.ProcessPoolExecutor(1, mp_context=mp.get_context("fork"), initializer=silence)
    try:
        first = outcome_of(pool, 0, sent[0])
        if first[0] != "equal":
            return "unclear", f"a plain ValueError: {first[0]} {first[1]}"
        found = outcome_of(pool, 1, sent[1])
        if found[0] in ("equal", "changed", "replaced"):
            try:
                after = pool.submit(abs, -1)
            except cf.process.BrokenProcessPool:
                return "breaks", "at the next task"
            if not cf.wait([after], TIMEOUT).done:
                return "unclear", "timeout at the next task"
            if after.exception() is not None:
                return "breaks", "at the next task"
        return found
    finally:
        stored.clear()
        for process in list((pool._processes or {}).values()):
            process.kill()
        pool.shutdown(wait=True, cancel_futures=True)
        multiprocessing.connection.time = usual
        multiprocessing.popen_fork.os = usual_os


def safe_trip(exc):
    with warnings.catch_warnings():  # a fork beside threads warns
        warnings.simplefilter("ignore")
        try:
            return trip(exc)
        except BaseException as err:
            return "unclear", f"crosscheck: {type(err).__name__}"


def patch(plugin):
    """Imported late: before the entry points are read, pytest warns that it is imported already."""
    check, cls_name = plugin.check, plugin.class_name
    owner_of, note, finding = plugin.Watcher._owner, plugin.Watcher.note, plugin.Watcher._finding
    finish = plugin.Watcher.pytest_sessionfinish
    to_keep = plugin._to_keep

    def kept(exc):
        copy = to_keep(exc)
        originals[id(copy)] = copy, exc
        return copy

    def checked(exc):
        row = {"cls": cls_name(type(exc)), **now}
        kept_one, caught = originals.get(id(exc), (None, exc))
        if kept_one is not exc:
            save(event="error: the plugin checks an exception it did not keep", cls=row["cls"])
            caught = exc
        try:
            result = check(exc)
        except BaseException as err:
            pool, detail = safe_trip(caught)
            save(**row, check="error", error_type=type(err).__name__, pool=pool, detail=detail)
            raise
        # What the plugin does not show, on purpose: a mock, or a class of a module that a test loaded again.
        ours = plugin._MOCK.search(result.error) or plugin._reloaded(type(exc))
        hidden = result.outcome == plugin.UNSENDABLE and bool(ours)
        row.update(check=result.outcome, error_type=result.error_type, key=result.key)
        row.update(changes=[str(c) for c in result.changes], hidden=hidden)
        pool, detail = safe_trip(caught)
        save(**row, pool=pool, detail=detail, copied=caught is not exc)
        return result

    def owned(self, name, path):
        owner = owner_of(self, name, path)
        if now["when"] == "finish":  # the plugin looks again behind the links
            save(event="owner at the end", cls=name, owner=owner)
        elif owner is None:
            save(event="not looked at: built in or of the tests", cls=name)
        now["owner"] = owner
        return owner

    def found(self, exc):
        """The plugin keeps its own errors from the test, so without this nobody would hear of them."""
        try:
            return finding(self, exc)
        except (Exception, SystemExit) as err:
            save(event="error: a check ended early", cls=cls_name(type(exc)), error_type=type(err).__name__)
            raise

    def noted(self, exc):
        if self.seen[cls_name(type(exc))] >= plugin._PER_CLASS:
            save(event="not looked at: more than 20 in one process", cls=cls_name(type(exc)))
        return note(self, exc)

    @pytest.hookimpl(trylast=True)
    def pytest_sessionfinish(self, session):
        before = int(session.exitstatus)
        now["when"] = "finish"
        finish(self, session)
        if not hasattr(self.config, "workerinput"):
            save(
                event="finish",
                before=before,
                after=int(session.exitstatus),
                mode=self.mode,
                baseline=bool(
                    self.config.getini("pickleproof_baseline")
                    or self.config.getoption("--pickleproof-write-baseline")
                ),
                found=[[f["cls"], f["owner"], f["outcome"], f["key"]] for f in self.found.values()],
            )

    plugin.check = checked
    plugin._to_keep = kept
    plugin.Watcher._owner = owned
    plugin.Watcher._finding = found
    plugin.Watcher.note = noted
    plugin.Watcher.pytest_sessionfinish = pytest_sessionfinish


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    import pickleproof.pytest_plugin as plugin

    patch(plugin)


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    now.update(test=item.nodeid, when=call.when)
    yield
    originals.clear()
