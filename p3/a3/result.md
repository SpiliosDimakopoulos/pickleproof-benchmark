# A3 of round 2, a newcomer (24 Dec 2026): PASSED at the first try
One fresh agent (Claude, Windows) with the README of 2b71f8f (`page.md`) and the sample of round 1. What it handed over is beside this file. Its steps, run again by me on copies:

| Case | pytest | pickleproof step |
|---|---|---|
| (1) project as it is | 0 | 0 |
| (2) a new exception with a keyword-only argument | 0 | 1 |
| (3) a new good exception | 0 | 0 |

(4) It says it did not read the source. 2b71f8f was already installed for it, as the page's `pip install pickleproof` would give 0.1.1 from PyPI.
Limits as in round 1: an AI and not a person, one try, nothing run on Linux or on GitHub.

What it missed in the page: a way to fail on "not checked" classes; if the plugin and the command can share one baseline file; if a new version of pickleproof can change the result (pin it or not).
It used `--strict` by itself, which was the first complaint of round 1.
