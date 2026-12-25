# A3 of round 8, a newcomer (25 Dec 2026): PASSED at the first try, with the same remark as in round 7
One fresh agent (Claude, Windows) with the README of 3104f42 (`page.md`; new since round 7 is the part about the main thread) and the sample of round 1. What it handed over is beside this file. Its command, run again by me on copies, with 3104f42:

| Case | pytest | pickleproof step |
|---|---|---|
| (1) project as it is | 0 | 0 |
| (2) a new exception with a keyword-only argument | 0 | 1 |
| (3) a new good exception | 0 | 0 |

(4) It says it did not read the source.

**The remark:** its CI file installs `pickleproof==0.2.0`, as the page says. That number is not on PyPI yet, so that line was not run by anyone. 3104f42 was installed for it.
Limits as before: an AI and not a person, one try, nothing run on Linux or on GitHub.

What it had to guess, for after the round:
- if `--strict` is recommended in CI: the page says what it does and not when to use it;
- if the steps can go into the job that is there, with its editable install: the example is a workflow of its own;
- from which folder the path of the baseline counts.
