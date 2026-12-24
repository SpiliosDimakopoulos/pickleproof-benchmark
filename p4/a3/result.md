# A3 of round 3, a newcomer (24 Dec 2026): PASSED at the first try
One fresh agent (Claude, Windows) with the README of 5422f5a (`page.md`) and the sample of round 1. What it handed over is beside this file. Its steps, run again by me on copies:

| Case | pytest | pickleproof step |
|---|---|---|
| (1) project as it is | 0 | 0 |
| (2) a new exception with a keyword-only argument | 0 | 1 |
| (3) a new good exception | 0 | 0 |

(4) It says it did not read the source. 5422f5a was already installed for it.
Limits as before: an AI and not a person, one try, nothing run on Linux or on GitHub. Its CI pins `pickleproof==0.1.1`: 5422f5a still carries that number, but the 0.1.1 on PyPI is older.
So the CI file as written would install the older one. The next release needs a new number.

Its notes on page and tool, all for after the round:
- An exception that is given a lock by the caller, without an annotation (`raise Held(threading.Lock())`), came out "fine", not "depends". The page's "what the package's own code passes to it" made it expect a flag. To be looked at.
- The page does not say if `--strict` is needed both when the baseline is written and when it is read.
- On Windows the baseline is written with CRLF.
- The plugin sees only what tests raise (`ParseError` was found by the command alone). The page says so.
