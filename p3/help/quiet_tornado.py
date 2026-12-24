"""Pytest plugin for tornado, in every arm: the one log setting of tornado/test/runtests.py."""

import logging

logging.getLogger("tornado.access").setLevel(logging.CRITICAL)
