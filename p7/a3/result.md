# A3 of round 6, a newcomer (24 Dec 2026): PASSED at the first try, with one remark
One fresh agent (Claude, Windows) with the README of 0e50c61 (`page.md`, the same text as in round 5) and the sample of round 1. What it handed over is beside this file. Its command, run again by me on copies, with 0e50c61:

| Case | pytest | pickleproof step |
|---|---|---|
| (1) project as it is | 0 | 0 |
| (2) a new exception with a keyword-only argument | 0 | 1 |
| (3) a new good exception | 0 | 0 |

(4) It says it did not read the source.

**The remark:** 0e50c61 was installed for it, but the page says `pip install pickleproof==0.2.0` and that is not on PyPI yet. So it pinned 0.1.0 in the CI file, and made its own trials and the baseline with 0.1.0. The table above is with 0e50c61
and the baseline as it was handed over; the `pip install` line of its CI file was not run by me. When 0.2.0 is on PyPI the page is right.
Limits as before: an AI and not a person, one try, nothing run on Linux or on GitHub.

What it had to guess or read twice, for after the round:
- `--strict` is not known to 0.1.0, so a class that cannot be checked and a module that cannot be imported pass its CI.
- "A failure is known only if all three are the same": it reads this as: a listed class can change and stay allowed.
- "changed" ends with 0: lost data does not make the CI fail.
