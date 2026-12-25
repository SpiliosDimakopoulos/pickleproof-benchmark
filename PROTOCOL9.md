# Proof of pickleproof, round 8, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 4 failed. Round 5 passed its gate and gave no release, because of a fault of the plugin. Round 6 gave no release, because pickleproof could take
the memory of a machine, and because S3 was not measured by a fault of this benchmark. Round 7 failed on P2: 21 of 106 real faults were missed, all of one project (pex) and one cause.
Nothing of them is counted again and nothing here changes them.

Tool: one commit of the main branch of pickleproof, written in the notes at the end before the first run with it. The same commit in every part. A change of the tool after a first look
at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL8.md, and where that says so in the ones before it (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p9` tells them where the lists are.

What is different since round 7, in the tool:
- Some modules can only be imported in the main thread. A pool unpickles in a thread of its own, so a parent that has not imported such a module loses the pool, also for an exception that is fine.
  The command now lists these modules (`main_thread_only`) as a warning. It is not a fault of a class: it changes no class and no exit code.

What is different since round 7, in this benchmark:
- **The parent of the pool imports the packages in its main thread** (a1/pool/a1b_pool.py). In round 7 it did that in a thread of its own, which failed for pex, told nobody, and does not end for a project like locust.
  **This makes P2 easier than it was: the 21 misses of round 7 would not be counted as misses now.** We say it here, before the run, because it is a change in our favour. The reason for it: P1 to P4 ask if a class can come back,
  and a parent that has the module is the case in which only the class decides. The other case is not dropped, it is measured apart:
- **A cold parent** (a1/pool/cold.py): for one class of each module, among those that came back, a parent that has never imported the module. It uses nothing but the standard library.
  p9/cold9.py sets its answer beside `main_thread_only`. The table is reported in full, with every module that broke and was not named.
  **It has no mark and is not in the gate**, because there is no earlier number to take a mark from. What it shows is reported whatever it is.
- If the parent cannot import a module in its main thread, that is written down (`parent` in result.json) and named in the notes.

## Packages (p9/choose9.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff. Left out: every project that shares an import name with the 51, with the 60 of round 1, 2, 3, 4, 5, 6 or 7 or with the 240, and every one
whose suite was run in any part or is run now. "Related": a base class from any of the 711 of before.
A score is made only from a download that has all 12 shards and all 60 projects. Anything made from less is void and is said to be.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20261231. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL6.md, with P7 counted as there.
After the cases are committed and built the pool runs once.

## Suites (p9/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, none ever run with the plugin, none among the 711 packages:
litestar, pyjwt, fido2, cmd2, pymemcache, pykwalify, aiortc, docopt-ng, canopen, genshi.
Chosen by reading only, for being different in kind.
Reserve, in this order: injector, dacite, itsdangerous, apispec. For them `fit` was run before, without pickleproof; nothing else.
Left out before the start, for reasons seen without pickleproof: two tests of litestar about the text of its command line, which fail by themselves, and of fido2 the tests that need a security key or the smart card library of the system.
A suite that ends in one arm by a signal, a time limit or a lost runner, and not without pickleproof, is a finding about pickleproof until something else is shown. No reserve takes its place then.

## A newcomer
As in round 7, with the README of the commit as the page and a fresh agent.

## Marks
P0 to P7, S0 to S3 and A3 with the numbers of the table in PROTOCOL3.md. Not one is moved.
Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)

## 25 Dec 2026, before any run with pickleproof on the packages or the ten suites
- **Packages** (p9/chosen.json, chosen by run 51711975701): 60 projects, places 1912 to 2122 of the list, 2143 classes that a reader of the source counts. None shares a name with anything seen before.
- **`fit` (no pickleproof), 51709533534, 51710507879 and 51711384206:** all ten run and no test fails. Six needed another install line than the first one. fs and cement stood on the first list and were dropped, because they do not
  run or build on these machines; genshi came in. No reserve is needed. The number of tests of each suite is in p9/suites.json.
- **The tool of this round is 3104f420f9806828175001a31c94b5b034809332** of main. Its files are the same as those of 9c8967a, with which the two package checks below were made.
- Last development checks, all on seen code, so they prove nothing about new code. The 60 packages of round 7 (51709063734): of 1483 classes only the 21 of pex have another answer than in round 7, all from "breaks" to "equal", because the parent now imports in its main thread.
  pex and locust (51709009130): both end. The suites cookiecutter and platformdirs in all arms, with 3104f42 (51711449060): no fault, nothing changed by the plugin, 64 exceptions compared with the pool, as in the last check before it.
- The cold parent on the 60 packages of round 7: 292 modules were asked. 272 came back and none of them was named. 19 broke: 17 are named, all of pex, and 2 lie behind a package whose optional library is missing (oci, pydantic-ai-harness). One is unclear.
- The changes since round 7 were read by a fresh agent (Claude) that had not written them. The second opinion, Codex, has no quota until 27 December. If it finds a fault after the start, that is for after this round.
- A3 was done with 3104f42: it passes at the first try, with the same remark about the version number (p9/a3/result.md).
- **Started with 3104f42, before any result: packages 51713155528, suites 51713224932.**

## 25 Dec 2026: the packages are scored, and P1(a) fails by one alarm
- 51713155528, all 12 shards, all 60 projects (p9/score.md, p9/disagreements.tsv). P0 passes with 57 complete; wasmtime, nvidia-cutlass-dsl-libs-core and boto cannot be imported as they are installed.
  **P1(a) fails: 1 of 86 alarms is counted as false (1.2%, the mark is 0).** P2, P3, P4 and P6 pass: 0 of 85 real faults missed. So the gate of this round fails and there is no release from it, whatever the other parts say.
- The one alarm is `reducto.UnsupportedOnProviderError`, "cannot be sent". It is a private class of reductoai (`_UnsupportedAttribute` in reducto/lib/_page_parse/client.py) that is given the name and the module of a public class.
  pickle looks for the class by that name, finds the public one and refuses. pickleproof says so. This benchmark looks for the class by the same name (`locate` in a1/pool/a1b_pool.py), so it raised the public class, which is fine, and called the alarm false.
- The same pattern, written again with nothing but the standard library: the public class comes back, the private one arrives as "PicklingError: Can't pickle ... it's not the same object". So by reading the alarm is right and the benchmark tested another class.
  The class of reductoai itself was not raised in a pool. **The mark is not moved and the number stands.**
- pickleproof has a fault here too: its own proof in a real pool also took the public class ("arrives as UnsupportedOnProviderError"), so its report contradicts its own alarm, and the name that it prints is not where the class is.
- The cold parent: 306 modules asked, 306 came back, none was named. Nothing in these 60 projects needs the main thread, so this round says nothing about how well the new warning finds such modules, only that it raised none that is wrong.

## 25 Dec 2026: the suites are scored, and S1 and one line of S3 fail by litestar. The round is closed
- 51713224932, all ten suites (p9/suite-score.md). Nine ran in all arms and pass everything. 617 exceptions were compared with the pool: 21 real faults, all found, no false alarm. No test changed its outcome in `report` or `off`.
- **litestar did not end in the `fail` arm.** It stood still at tests/unit/test_stores.py::test_expires_in[memory_store], test 4880 of 5563, until the limit of 6000 s. In the other seven runs, two of them with `report`, the whole suite took 102 to 131 s.
  So S1 fails (1 of 10), and so does the promise of `fail`, of which nothing could be seen. By the rule above this counts as a finding about pickleproof until something else is shown.
- What we know of the cause, by reading only: this arm also loads a plugin of this benchmark (p3/help/crosscheck.py), which starts a process pool for each exception, and that test freezes the clock. In pickleproof `fail` differs from `report` only at the end of the session.
  That points to the benchmark. It has not been shown by a run, so the marks stand.
- By hand was left out, as in round 7: it cannot change the answer.
- The other 49 lines of p9/disagreements.tsv are classes that pickleproof could not build and says so ("not checked"), mostly of astropy and python-xlib.
- Since then the tool tells two classes of the same name apart, and the benchmark raises the class at the place where it was found. Both belong to round 9 and change nothing here.

## 25 Dec 2026, later: the cause of litestar is shown
- It was the pool of this benchmark (p3/help/crosscheck.py), not pickleproof. The runs and the cause are in the notes of PROTOCOL10.md. The marks of this round stay as they are.
