# Proof of pickleproof, round 6, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 4 (PROTOCOL2.md to PROTOCOL5.md) failed. Round 5 (PROTOCOL6.md) passed its gate, but gave no release, because a fault of the plugin was found
while it ran. Nothing of them is counted again and nothing here changes them.

Tool: one commit of the main branch of pickleproof, written in the notes at the end before the first run with it. The same commit in every part. A change of the tool after a first look
at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL6.md, and where that says so in the ones before it (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p7` tells them where the lists are.

What is different in the tool since round 5. Outside the plugin nearly nothing changed (`git diff e289e5e 0e50c61 -- src`).
- The plugin asks the file system only at the end of the run, when no test is active. Before, it could call `os.path.realpath` while a test had replaced it, and that could loop without an end and eat all memory (tox, p5/disagreements.md).
- It does nothing at the end when it caught nothing, and a replaced `logging.disable` does it no harm.

## Packages (p7/choose7.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff. Left out: every project that shares an import name with the 51 or with the 60 of round 1, 2, 3, 4 or 5, and every one
whose suite was run in any part or is run now. "Related": a base class from any of the 351 of before.
A score is made only from a download that has all 12 shards and all 60 projects. Anything made from less is void and is said to be.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20261229. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL6.md, with P7 counted as there.
After the cases are committed and built the pool runs once.

## Suites (p7/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, none ever run with the plugin, none among the 351 packages:
pyfakefs, loguru, nox, cookiecutter, jsonargparse, platformdirs, more-itertools, yarl, plumbum, python-statemachine.
Chosen for being different in kind and by the number of `raises` in their tests. Six of them were also chosen because they are hard on the fault of round 5, by counting in their sources how often the tests replace
something in `os`, `sys`, `shutil` or `pathlib`: nox 90, platformdirs 81, jsonargparse 60, loguru 32, pyfakefs 24, plumbum 6. pyfakefs replaces the whole file system while a test runs.
Reserve, in this order: arrow, schema, dacite, itsdangerous. They were reserves before: only `fit` was run, without pickleproof.
A suite that ends in one arm by a signal, a time limit or a lost runner, and not without pickleproof, is a finding about pickleproof until something else is shown. No reserve takes its place then.

## A newcomer
As in round 5, with the README of the commit as the page and a fresh agent.

## Marks
P0 to P7, S0 to S3 and A3 with the numbers of the table in PROTOCOL3.md. Not one is moved.
Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)
