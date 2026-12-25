"""Pytest plugin: writes each test id with the outcome of setup, call and teardown. In every arm.

The first row says which plugins of pickleproof are there: ["", "loaded", installed, watching].
"""

import json
import os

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
