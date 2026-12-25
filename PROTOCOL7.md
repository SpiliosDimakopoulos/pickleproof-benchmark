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

## 24 Dec 2026, before any run with pickleproof on the packages or the ten suites
- `fit` (no pickleproof), 51672357769: nine of the ten ran at once. plumbum stopped at a warning of the newest pytest, which its own settings turn into an error; with `pytest<9` it runs (51672958205). No reserve is needed: the ten stand as written above.
- Tests that fail without pickleproof, counted by their outcome like all others: nox 6 (five of them about version specifiers), plumbum 1 (it wants to lie in a folder named plumbum). The other eight have none.
  The number of tests of each suite is in p7/suites.json, this time before the run.
- p7/chosen.json is the untouched result of p7-choose (51672351080, no pickleproof in it): 60 projects. Checked: no project and no import name of it is in the lists of rounds 1 to 5 or among the suites of any round.
- **The tool of this round is 0e50c61009c6bc69558ceb6025fcba1e3081e71a** of main.
- Last development checks with 0e50c61: the 60 seen packages of round 5 (51672364110, all 12 shards): the same answer for all 881 classes as with e289e5e. The seen suite tox, all in one job and in eight parts (51671017060, with 4c69916, which has the same files in `src`):
  5882 passed, 148 failed, 133 skipped, as without the plugin in round 4, and the memory stays level. The seen lists of rounds 1 to 4 were not run again. All this was seen, so it proves nothing about new code.
- The last part of the fix was judged by nobody but its author (the second opinion, Codex, has no quota until 27 December). If it finds a fault after the start, that is for after this round.
- A3 was done with 0e50c61: it passes at the first try, with a remark about the version number (p7/a3/result.md).
- **Started with 0e50c61, before any result: packages 51673388130, suites 51673395002.**

## 24 Dec 2026, 22:55 UTC: one of the 12 shards of the packages was lost
- Packages 51673388130: 11 shards ended well. Shard 1 (mysql-connector-python, markitdown, fastcore, great-expectations, tensorboard) ended after 58 minutes with "The hosted runner lost communication with the server", without a log and without a result.
  GitHub names lack of memory or CPU as a possible cause. So it may be bad luck, the package, the scripts of this benchmark, or pickleproof. It is not known yet.
- The shard runs again, with the same commit and list (second attempt of the same run). Beside it a diagnostic run on a branch of its own does the five projects one by one and writes down the memory. The diagnostic run gives no number of the round, only the cause.
  If pickleproof ate the machine, that is a finding about pickleproof, whatever the marks say.
- I ran the score script on the 55 projects before I saw that a shard was missing. That score is void and was not kept. I saw it: no false alarm and no missed fault in it. Nothing was drawn from it.
- Suites 51673395002: all ten jobs ended. No result of them was looked at.
- **The cause (diagnosis 51681464926, one project per job): a fault of pickleproof.** Four of the five projects end in seconds. tensorboard eats the memory of the machine.
  For an argument it does not have, pickleproof makes up an object that has any attribute. `OpError.__str__` of tensorboard walks from an operation to the one it came from until there is none, and the made-up one never ends.
  The command itself gives each such class up after a minute and says so, but uses up to 3 GB for it; it stopped after 240 seconds with 4 classes listed, 3 of them "not checked", and called itself incomplete. The pool script of this benchmark uses the same part of pickleproof with a longer limit, and there the machine died.
  The mend is a branch of pickleproof (pull request 9). It is not in the tool of this round.

## 25 Dec 2026: the packages are complete, and there is no release from this round
- The second attempt of shard 1 ended well: all 12 shards, 60 projects. p7/score.md is made from them, and only it counts. Every mark of the gate that comes from the packages passes: P0 59 complete and tensorboard incomplete, P1 0 of 271, P2 1 of 272 missed. P3, not in the gate, fails: a fix was offered for 219 of 267 crashes.
- **No release all the same**, as in round 5 and for the same reason: a fault of pickleproof was found while the round ran, and it can take the memory of a machine. The next round proves the mended command on fresh packages and suites.
- The part by hand is not done in this round: nothing was drawn or judged. It would cost much and could not change the answer. So P5 and P7 have no result here, and this round cannot be called passed. This is decided before any result of the suites was looked at.

## 25 Dec 2026: the suites, and the end of the round
- Suites 51673395002: S0, S1 and S2 pass. **S3 was not measured, by a fault of this benchmark:** the comparison with the pool still used a function of the plugin as it was before pull request 8, and saw nothing (p7/disagreements.md). S3 counts as failed.
  Even without the fault of the packages, this round would have given no release.
- The ten suites run again as development, with the mended comparison and the mended tool. That is not a result of this round.
- **Round 6 is closed.** Its answer: no release.
