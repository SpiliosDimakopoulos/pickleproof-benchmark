# Proof of pickleproof, round 2, on code it has never seen

Written before any run on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Round 1 (PROTOCOL2.md) is closed and failed; nothing of it is counted again and nothing here changes it.

Tool: one commit of the main branch of pickleproof, written in the notes at the end before the first run with it. The same commit in every part. A change of the tool after a first look
at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL2.md (runners, Python 3.12, read-only token, words, how the scripts count) except what stands here. Scripts are committed before the run whose data they read. They
were tried on seen projects only. A run is repeated only when the runner or the network failed, and both are named.

What is new in the tool: a third answer, `depends`: fine with made-up arguments, but it keeps something (`carries` names the attribute) that made-up arguments cannot stand for.
It is a warning and never makes a CI red. `unsure` stands only in the JSON and is no answer: a real fault on a class that has only `unsure` is a miss.

## Packages (p3/choose3.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff, and none that shares an import name with the 51 or with the 60 of round 1. "Related" now means a base class from any of these 111.
P0 to P4 are counted as in round 1. `depends` agrees with a pool that delivers the class equal. It is no alarm: a real fault on it, with made-up arguments, is missed.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20261225. Three groups from the results of the command: `crash`; `fine` (`ok`, a constructor of its own in the package, nothing in `carries`, also if `unsure`); `carries` (something in `carries`,
whatever the outcome). Each is shuffled whole and written to order.json. I go down it, at most 2 of one project in each group, a class in one group only, until there are 20, 20 and 10.
- A class that the library itself never raises is passed over: no code of the wheel, outside tests and examples, raises, returns or hands on an instance of exactly this class. This is decided from the source
  alone, before any pool, and stands with its place or reason in judged.tsv, committed before the cases are run. A class is judged only when its turn comes.
- A class that is raised but that I cannot build is no success: no real crash, a fault for a fine one, holds nothing for a carrying one.
- The raise site is the first one by path and line that can be built; skipped ones are noted. The case reaches it, or raises with what the site passes ("constructor").
  `hand3.py build` only makes the exceptions; a case that does not reach its site may be corrected. After the cases are committed the pool runs once.

## Suites (p3/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, chosen for being different in kind and by the number of `raises` in their tests, none run with the plugin before, none in A2 or among the 51 or the 60 of round 1:
flask, httpie, trio, falcon, pyramid, peewee (the parts that need only SQLite), sanic (2 xdist workers), tortoise, voluptuous, lark.
Reserve, in this order: pendulum, cerberus, bottle, aiosqlite. (flask was a reserve of A2 and was never run.)
- How to run one is found out with `fit`, without pickleproof. What does not run after 3 tries, needs services, or takes over 25 minutes is replaced by the next reserve and named. Commands and number of tests are committed before the first run with the plugin.
- A warming run, then none, off, report in a drawn order and once more in the reverse order, then `fail` with every checked exception through a real pool: the one the test caught, not the copy the plugin keeps.
- A test counts by its outcome (passed, failed, skipped, rerun, absent). A test that is not the same in the runs without the plugin is left out and listed, also ids that change with each run.
- A test that differs only with the plugin is repeated with its whole file 10 times with and 10 without, alternating; if it is odd more often with the plugin but not surely, 20 and 20 more. If it never came back,
  the whole suite 3 and 3 times. "Fault of the plugin": odd more often with it, one-sided Fisher test below 0.01; or 3 of 3 whole suites with it and none without. "Also without": odd at least as often without it.
  All others (open, did not come back) are listed and read by hand; more than 5 over all suites fail S1. If reading shows that the plugin is the cause, it is a fault, whatever the numbers say.
- A suite with fewer than 10 exceptions checked is named, and the next reserve is run too. All that were run count in S1 and S3.

## A newcomer
As A3 in round 1, with the README of the commit as the page, a fresh agent and the same sample and task.

| Mark | Pass |
|---|---|
| P0 | at least 30 packages give a complete result, none lost |
| P1 | false alarms: (a) the command: 0; (b) the check alone: at most 1% of the alarms |
| P2 | missed: at most 2% of the real faults |
| P3 | fix offered for at least 90% of the crashes; at least 95% of the offered ones work |
| P4 | not checked: at most 5% of the classes |
| P5 | by hand: at least 18 of 20 crashes real; at most 2 of 20 fine ones with a real fault |
| P6 | at most 15% of the classes have something in `carries` |
| P7 | in at least 8 of the 10 carrying classes a named attribute holds an object that is not a plain value, with the library's own arguments. How many of the 10 have a fault is reported |
| S0 | at least 8 suites run in all arms |
| S1 | no outcome and no exit code changed by the plugin, as counted above |
| S2 | extra time at most 10% in the median suite, at most 25% in every one that takes over 20 s |
| S3 | at least 8 suites with 10 exceptions checked; no false crash or cannot-be-sent; missed at most 2% of the real faults; `fail` keeps its promise |
| A3 | the four points of round 1 |

Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)

## 24 Dec 2026, before any run with pickleproof on the 60 packages or the new suites
- 51587529375 was a first start of `fit` on the old main, because the push had failed: KeyError for all 14 names, nothing ran.
- The 60 packages (run 51587762688, p3/chosen.json) follow the rules as written. One of them is not wholly unseen: the suite of tornado was run in A2 and again in development.
  The rule names only the 51 and the 60, so it stays and counts. P0 to P4 and P6 are also given without tornado, beside the marks. flask is both a package and a suite of this round.
- `fit`: 11 of 14 ran at the first try (51587791738). flask and falcon at the second (51588644883), with pytest 9.0.2, because pytest 9.2 broke their tests. tortoise at the third (51589288900), with its
  other groups and database drivers, without its tests marked benchmark. No reserve was needed. Tests that fail without pickleproof: httpie 3, sanic 8, flask 1, pendulum 1; they stay in.
- The by-hand scripts were tried on groq and click (51588813613, 51588841836) on a branch since deleted; they did what they should and were not changed.

## 24 Dec 2026, the commit, before the first run with it on anything named above
- The tool is **2b71f8f069355208dc46875da99a9463d1d1b06d** of main (merge of PR 3, same files as c0b8f3a).
- The last development check, sqlalchemy: in 51585507663 the run without the plugin stopped after 70 s (the SQLite driver crashed two workers and xdist gave up), so it compared nothing. Run again whole, in eight
  parts side by side (51592476786, two runs without and two with `report`): 29218 tests, no test fails only with the plugin; the crashes come with and without it (5 and 6). Time with it 0.97 to 1.07 times.

## 24 Dec 2026, after the package run 51593578389, before any judging by hand
- **P2 FAILS: 4 of 76 real faults missed (5.3%). By the gate there is no release from this round.** All other marks of the packages pass. The remaining parts are run and reported all the same.
- order.json was written from this run before any class was judged.

## 24 Dec 2026, the by-hand draw, before any case is run
- p3/judged.tsv: 57 classes judged from the source in the wheels, 50 raised, 7 passed over. Nothing was built or run before it was committed. kiwisolver raises from compiled code; read from the names in its binary.
- Seen while judging, before the pool, and left as it is: `carries` of DebugFilesKeyError names `args (request)`, and `holds` in pool3.py looks for an attribute with that whole name. It will say "absent", which counts
  against P7, although `args` holds the request. The mark is counted as the script does it; the number read by hand stands beside it.
- The case of LogoutTokenError was corrected after its first commit and before any pool: the client model stood inside a function, where pickle can never find it, so it would have failed by my doing.
- Build 51595061331: 47 of 50 built. ChunkMissingTerminator: I had judged the wrong place, gunicorn/asgi/parser.py has a class of its own with that name; the first site of gunicorn.http.errors is http/body.py:89.
  The answer (yes) and the draw stay. The two of httplib2 cannot be built: every site gives one argument where the constructor needs three, and a TypeError comes out. By the protocol they are no real crash.

## 24 Dec 2026, after the by-hand pool 51595613694 (run once)
- P5 passes: 18 of 20 and 2 of 20. **P7 FAILS: 5 of 10** (6 with the request of DebugFilesKeyError, see the note before the run). Nothing is counted differently.
