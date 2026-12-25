"""A test that stands still on purpose, in one of three ways, to try the rule of PROTOCOL11.md for such a suite.

both    in the third and the eighth run, and then as often with the plugin as without it
plugin  in every run where pickleproof watches
once    in the first run where pickleproof watches, and never again
"""

import os
import time
from pathlib import Path

COUNT = Path("/tmp/stand-count")  # not in the folder of the suite, which is new for every run


def test_in_the_same_file():
    pass


def test_stand(request):
    number = int(COUNT.read_text()) + 1 if COUNT.exists() else 1
    COUNT.write_text(str(number))
    watched, way = request.config.pluginmanager.hasplugin("pickleproof-watcher"), os.environ["STAND"]
    once = Path("/tmp/stand-once")
    stand = {
        "both": number in (3, 8) or (number > 8 and (number - 8) % 4 in (3, 0)),
        "plugin": watched,
        "once": watched and not once.exists(),
    }[way]
    if stand:
        once.touch()
        time.sleep(3600)


def test_after():
    pass
