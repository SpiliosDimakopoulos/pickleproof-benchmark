# A3 of round 9, a newcomer (25 Dec 2026): PASSED at the first try, with the same remark as in rounds 7 and 8
One fresh agent (Claude, Windows) with the README of 03d3dba (`page.md`) and the sample of round 1. What it handed over is beside this file. Its command, run again by me on copies, with 03d3dba:

| Case | pytest | pickleproof step |
|---|---|---|
| (1) project as it is | 0 | 0 |
| (2) a new exception with a keyword-only argument | 0 | 1 |
| (3) a new good exception | 0 | 0 |

(4) It says it did not read the source.

**The remark:** its CI file installs `pickleproof==0.2.0`, as the page says. That number is not on PyPI yet, so that line was not run by anyone. 03d3dba was installed for it.
Limits as before: an AI and not a person, one try, nothing run on Linux or on GitHub. In my three runs the package was found by its path and not installed.

What it had to guess, the first two as in round 8:
- if `--strict` belongs in CI;
- if the steps can go into the job that is there, or need a workflow of their own.
It also found that the sample has a second bad class which its README does not name, and saved both in the baseline.
