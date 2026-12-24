# A3 of round 5, a newcomer (24 Dec 2026): PASSED at the first try
One fresh agent (Claude, Windows) with the README of e289e5e (`page.md`) and the sample of round 1. What it handed over is beside this file. Its steps, run again by me on copies:

| Case | pytest | pickleproof step |
|---|---|---|
| (1) project as it is | 0 | 0 |
| (2) a new exception with a keyword-only argument | 0 | 1 |
| (3) a new good exception | 0 | 0 |

(4) It says it did not read the source. e289e5e was already installed for it.
Limits as before: an AI and not a person, one try, nothing run on Linux or on GitHub. Its CI pins `pickleproof==0.2.0`, which is not on PyPI yet.

Sentences of the page it had to read twice or found missing, for after the round:
- "With it on the first one": which command is meant.
- "If a class fails as well, it is 1": as well as what.
- "An exception of the package that fails or keeps an object itself counts as such an object".
- Of the two baseline commands, which one runs once and which one belongs in CI.
- What happens if the baseline file is missing.
