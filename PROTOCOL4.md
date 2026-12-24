# Proof of pickleproof, round 3, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 (PROTOCOL2.md) and 2 (PROTOCOL3.md) are closed and failed; nothing of them is counted again and nothing here changes them.

Tool: one commit of the main branch of pickleproof, written in the notes at the end before the first run with it. The same commit in every part. A change of the tool after a first look
at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL3.md, and where that says so in PROTOCOL2.md (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p4` tells them where the lists are.

What was learned in round 2, and is different now. Each line was decided after its data was seen; that is why it counts only for code not seen yet.
- The tool has one more answer, `replaced`: an exception of another class arrives, so an `except` for it misses. It is an alarm like `crash` and `unsendable`, and counts in P1, P2 and S3.
- The pool script knows a broken pool by the exact class, because a package may have a subclass of BrokenProcessPool.
- `holds` of P7 finds a value that the tool names `args (name)` in `args`.

## Packages (p4/choose4.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff. Left out: every project that shares an import name with the 51, the 60 of round 1 or the 60 of round 2, and every one
whose suite was run in any part or is run now. "Related": a base class from any of the 171 of before.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20261226. The same three groups, the same 20, 20 and 10, at most 2 of one project in each.
- Passed over, as before: a class that the library itself never raises, decided from the source alone, before anything is built.
- Passed over, new: a class where every raise site ends in another error, because the library calls it with arguments it does not take. Nobody can ever meet such an exception.
  It must be seen in the source and shown by `build`, before the pool, and is listed with its place. The next class of the order takes its turn.
  A class that can be raised, but that I do not manage to raise, stays and is no success, as before.
- P7: the raise site is the first one by path and line that can be built and that FILLS an attribute the tool names: it passes the argument that ends there, or sets it. If the library has no such site, the class stays,
  is raised at its first site, and holds nothing. The tool says that the package keeps an object there, not that every site does. The number for the very first site, as round 2 counted, is reported beside it.
- After the cases are committed and built the pool runs once.

## Suites (p4/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, chosen for being different in kind and by the number of `raises` in their tests, none ever run with the plugin, none among the 171 packages:
pendulum, cerberus, djangorestframework (SQLite), pint, responses, graphql-core, poetry-core, glom, omegaconf, construct.
Reserve, in this order: arrow, schema, bottle, aiosqlite.
pendulum, cerberus, bottle and aiosqlite were reserves of round 2: only `fit` was run, without pickleproof.

## A newcomer
As in round 2, with the README of the commit as the page and a fresh agent.

## Marks
P0 to P7, S0 to S3 and A3 with the numbers of the table in PROTOCOL3.md. Not one is moved.
Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)

## 24 Dec 2026, before any run with pickleproof on the 60 packages or the ten suites
- The tool is **5422f5aea67beedd2eed2ed57b125a731a16e5bf** of main (merge of PR 4, same files as c4fd2fa).
- The 60 packages: run 51597909038, p4/chosen.json, 1600 classes, last rank 430.
- `fit`: eight of the ten needed no second try (pendulum and cerberus in round 2, six in 51597916201). construct wanted pytest-benchmark and omegaconf setuptools (second try, 51598832969). No reserve was needed.
  No test of the eight new ones fails without pickleproof.
- Last development checks, on seen projects: the 60 of round 2 with c01d19e (51597115055): 0 of 74 false alarms, 0 of 74 missed, 6 of 862 not checked, and every difference to round 2 was read and was meant.
  Two classes of googleapiclient were still not checked, because a real response of requests was made up for one of httplib2. Mended in c4fd2fa; their part was run again (51598003209), and only these two changed.
  pyramid (51598009622): the false "changed" warning is gone.

## 24 Dec 2026, both runs over or nearly, before any result was opened
- p3/suite_score3.py still read the list of round 2 (p3/suites.json), so it knew none of the ten suites. It now follows ROUND as the other scripts do, and it is told the import names of three projects
  (rest_framework, graphql, poetry), which it compares with the owner that the plugin names. Nothing else in it changed: the suites of round 2 give the same score with it.

## 24 Dec 2026, after the package run 51599069228, before any judging by hand
- **P2 FAILS: 29 of 389 real faults missed (7.5%). By the gate there is no release from this round.** All other marks of the packages pass. The remaining parts are run and reported all the same.
- A mistake of mine: the first score and order.json (the commit "score of the packages and the order of the by-hand draw") were made from an incomplete download, 35 of the 60 packages, and are void.
  gh had stopped at `a-Cython.json` and `a-cython.json`, one name on a Windows disk, and I had not checked that all were there. Nothing was lost on the runners. I saw that void draw, but judged no class of it.
  Score and order.json were made again from all 60, with the same scripts and the same seed, and only these count. P2 failed in the void score too.
- The suites (51599074581) pass S0 to S3, and A3 passes.

## 24 Dec 2026, corrections of cases after the first build, before the by-hand pool
- Build 51605799005: 44 of 50 built, each at its site. Six cases were wrong and are corrected; the answers and the draw stay.
- UntypedAttributeError: numba puts its text into a TypingError, so it never leaves the compiler. The case now calls the step that raises it (typeinfer.py:718).
- InvalidExpressionError and InvalidDefaultsMode: awscli loads its botocore a second time under the name `botocore`, and the sites raise the class of that copy, not the drawn `awscli.botocore...`.
  Same file and same code; the cases raise the drawn class with what the site passes ("constructor"). Read strictly, no code raises exactly the drawn class. I had not seen that when I judged; if either of the two decides P5, it must be said.
- CorruptedDataError and DecryptionError: the store of the case needs cachetools (needs.json). ConflictError: langsmith now uses httpx2, and the case takes it from the package.
- Build 51606397508: 48 of 50. CorruptedDataError and DecryptionError also need cryptography, which the folder of the wrapper imports (needs.json). Nothing else changed.

## 24 Dec 2026, after the by-hand pool 51607059006 (run once), the end of the round
- All 50 cases were built in 51606770728, from the same commit as the pool. **P5 passes (20 of 20, 1 of 20), P7 passes at the limit (8 of 10; 7 of 10 at the very first site).**
- **Round 3 is over and has failed, on P2 alone** (29 of 389 missed). No release. Every other mark of the gate passes. Every disagreement stands in p4/disagreements.md.
