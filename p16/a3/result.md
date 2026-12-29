# A3 for the README of 3753d03, a newcomer (27 Dec 2026): PASSED at the first try
One fresh agent (Claude, Windows) with that README (`page.md`) and the sample of round 1. The tool is 0d54f33; only the README differs. What it handed over is beside this file. Its command, run by me on copies:

| Case | pytest | pickleproof step |
|---|---|---|
| (1) project as it is | 0 | 0 |
| (2) a new exception with a keyword-only argument | 0 | 1 |
| (3) a new good exception | 0 | 0 |

(4) It says it did not read the source.

The agent itself did not try a new bad exception: the guard of this session refused its last command. Cases 1 to 3 are my runs, as in the rounds before.
Limits as before: an AI and not a person, one try, nothing run on Linux or on GitHub. In my runs the package was found by its path. Its CI pins `pickleproof==0.2.0`, which is not on PyPI yet.

Questions of the rounds before that did not come back: which baseline command runs once, a missing file, the folder of the path, whether the steps can go into the job that is there.
What it still had to guess or read twice:
- two sentences of the CI part each replace lines of the example and have to be put together;
- an editable install is not mentioned;
- whether to use `--strict` stays a judgement, and "put it on both commands" comes after both commands;
- "changed" has exit code 0, so an exception that loses data passes.
