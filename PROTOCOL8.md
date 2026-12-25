# Proof of pickleproof, round 7, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 4 failed. Round 5 passed its gate and gave no release, because of a fault of the plugin. Round 6 gave no release, because pickleproof could take
the memory of a machine, and because S3 was not measured by a fault of this benchmark. Nothing of them is counted again and nothing here changes them.

Tool: one commit of the main branch of pickleproof, written in the notes at the end before the first run with it. The same commit in every part. A change of the tool after a first look
at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL7.md, and where that says so in the ones before it (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p8` tells them where the lists are.

What is different since round 6:
- A made-up argument has an end: after 20 parents there is none, and one that is asked without end stops the check of that class.
- The plugin says so when a check itself fails. Before, it was silent.
- On Linux the command stops a class or a module that takes 2 GB, not only one that takes a minute. The plugin also survives an exception whose text calls `pytest.fail`.
- The comparison of the plugin with the pool (p3/help/crosscheck.py) works again, and the score says so if it saw nothing.
- 240 more projects were run as development before this round (p8/dev240.json), to find faults that a round would else find one at a time. They are seen now, and left out here.

## Packages (p8/choose8.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff. Left out: every project that shares an import name with the 51, with the 60 of round 1, 2, 3, 4, 5 or 6 or with the 240, and every one
whose suite was run in any part or is run now. "Related": a base class from any of the 651 of before.
A score is made only from a download that has all 12 shards and all 60 projects. Anything made from less is void and is said to be.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20261230. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL6.md, with P7 counted as there.
After the cases are committed and built the pool runs once.

## Suites (p8/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, none ever run with the plugin, none among the 651 packages:
gidgethub, mimesis, cantools, python-can, pytest-httpx, environs, pycparser, colander, trafaret, arrow.
Chosen for being different in kind and by the number of `raises` in their tests, by reading only. pytest-httpx is a pytest plugin itself.
Reserve, in this order: injector, dacite, itsdangerous, apispec. For arrow, dacite and itsdangerous `fit` was run before, without pickleproof; nothing else.
A suite that ends in one arm by a signal, a time limit or a lost runner, and not without pickleproof, is a finding about pickleproof until something else is shown. No reserve takes its place then.

## A newcomer
As in round 6, with the README of the commit as the page and a fresh agent.

## Marks
P0 to P7, S0 to S3 and A3 with the numbers of the table in PROTOCOL3.md. Not one is moved.
Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)

## 25 Dec 2026, before any run with pickleproof on the packages or the ten suites
- `fit` (no pickleproof), 51698564616: all ten and the four of the reserve ran at once, and no test failed. No reserve is needed. The number of tests of each suite is in p8/suites.json.
