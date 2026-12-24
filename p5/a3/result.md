# A3 of round 4, a newcomer (24 Dec 2026): PASSED at the first try
One fresh agent (Claude, Windows) with the README of e61402c (`page.md`) and the sample of round 1. What it handed over is beside this file. Its steps, run again by me on copies:

| Case | pytest | pickleproof step |
|---|---|---|
| (1) project as it is | 0 | 0 |
| (2) a new exception with a keyword-only argument | 0 | 1 |
| (3) a new good exception | 0 | 0 |

(4) It says it did not read the source. e61402c was already installed for it.
Limits as before: an AI and not a person, one try, nothing run on Linux or on GitHub. Its CI pins `pickleproof==0.2.0`, which is not on PyPI yet.

Its notes on the page, for after the round:
- The sentence on `--strict` and the baseline took a second reading.
- There is no example of a CI file; it had to assume that the package must be installed first.
- The page does not say how a line of the baseline is matched, for example after a class is renamed, or that a baseline written on Windows works on Linux.
If the tool or its README is changed before the first look at a result, this part is done again.
