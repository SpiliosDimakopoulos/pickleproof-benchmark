# A3 of round 7, a newcomer (25 Dec 2026): PASSED at the first try, with one remark
One fresh agent (Claude, Windows) with the README of 34bd03a (`page.md`, the same text as in round 6) and the sample of round 1. What it handed over is beside this file. Its command, run again by me on copies, with 34bd03a:

| Case | pytest | pickleproof step |
|---|---|---|
| (1) project as it is | 0 | 0 |
| (2) a new exception with a keyword-only argument | 0 | 1 |
| (3) a new good exception | 0 | 0 |

(4) It says it did not read the source.

**The remark:** its CI file installs `pickleproof==0.2.0`, as the page says. That number is not on PyPI yet, so that line was not run by anyone. 34bd03a was installed for it.
Limits as before: an AI and not a person, one try, nothing run on Linux or on GitHub.

What it had to guess, for after the round:
- if `--strict` can fail a good class that the tool cannot create (it can: that is what it is for, and the page could say so);
- a class in the baseline that is renamed or moved counts as new;
- the pytest plugin saw one of the two known faults and the command both, so it left the plugin out of the CI.
