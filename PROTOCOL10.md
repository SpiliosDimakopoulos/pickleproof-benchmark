# Proof of pickleproof, round 9, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 4 failed. Round 5 passed its gate and gave no release, because of a fault of the plugin. Round 6 gave no release, because pickleproof could take
the memory of a machine, and because S3 was not measured by a fault of this benchmark. Round 7 failed on P2: 21 of 106 real faults were missed, all of one project (pex) and one cause.
Round 8 failed on P1(a): 1 of 86 alarms was counted as false. Nothing of them is counted again and nothing here changes them.

Tool: one commit of the main branch of pickleproof, written in the notes at the end before the first run with it. The same commit in every part. A change of the tool after a first look
at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL9.md, and where that says so in the ones before it (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p10` tells them where the lists are.

What is different since round 8, in the tool:
- Two classes can say that they have the same name (reductoai in round 8). pickleproof checked one of them. It now checks both, names the second by the place where it is, and raises the class itself in its own proof.
- Before that proof it imports the module once, in one thread, and stops waiting after a minute if the module hangs.

What is different since round 8, in this benchmark:
- **The pool raises the class at the place where pickleproof found it** (`found_as`, in a1/pool/a1b_pool.py and cold.py). In round 8 it looked for the class by its name, and tested another class when two had the same one.
- **What came back is "the same" by the class and not by the name.** If the name leads to a class, what arrives must be of that very class. In round 8 two classes with one name counted as the same.
  **The first change is in our favour:** the one alarm that failed round 8 would not be counted as false now. The second is not: it can only turn an answer from "equal" to "replaced", which makes a miss of a class that pickleproof calls fine.
  Both are said here before the run. The benchmark takes the place from pickleproof, so if pickleproof gives a wrong place, the benchmark raises the wrong class too. To see that, every class whose name is not its own is
  written down with what its name leads to (`other names` in result.json), and all of them are read by hand and listed in the notes.
- The classes of rounds 7 and 8 were run again with both changes. What came out is in the notes.

The parent of the pool imports in its main thread, as in round 8, and the cold parent is measured beside the marks with p9/cold9.py, as there.

## Packages (p10/choose10.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff. Left out: every project that shares an import name with the 51, with the 60 of round 1, 2, 3, 4, 5, 6, 7 or 8 or with the 240, and every one
whose suite was run in any part or is run now. "Related": a base class from any of the 771 of before.
A score is made only from a download that has all 12 shards and all 60 projects. Anything made from less is void and is said to be.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20270101. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL6.md, with P7 counted as there.
After the cases are committed and built the pool runs once.

## Suites (p10/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, none ever run with the plugin, none among the 771 packages:
aiosmtpd, dogpile.cache, webob, josepy, markdown-it-py, pexpect, injector, dacite, itsdangerous, apispec.
Chosen by reading only, for being different in kind. injector, dacite, itsdangerous and apispec were reserves of round 8 and did not run there.
Reserve, in this order: pykka, cloudpickle, w3lib, uncertainties, cssselect2. For them `fit` was run before, without pickleproof; nothing else.
Left out before the start, for reasons seen without pickleproof: the test of pexpect that needs zsh, and two files of webob that call a method of threads that Python no longer has. aiosmtpd and josepy turn warnings into errors; one of setuptools and one of cryptography, both newer than these versions, are let through.
A suite that ends in one arm by a signal, a time limit or a lost runner, and not without pickleproof, is a finding about pickleproof until something else is shown. No reserve takes its place then.

## A newcomer
As in round 8, with the README of the commit as the page and a fresh agent.

## Marks
P0 to P7, S0 to S3 and A3 with the numbers of the table in PROTOCOL3.md. Not one is moved.
Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)

## 25 Dec 2026, before any run with pickleproof on the packages or the ten suites
- **`fit` (no pickleproof), 51720867972, 51725527156 and 51727905337:** aiosmtpd does not start on these machines, because it needs a part of setuptools that is being removed, and three tries did not mend it.
  **pykka, the first of the reserve, takes its place.** The other nine run and no test fails.
- **Packages** (p10/chosen.json, chosen by run 51727910769): 60 projects, places 2124 to 2342 of the list, 1150 classes that a reader of the source counts. None shares a name with anything seen before or with the ten suites.
- **The tool of this round is 03d3dba8b4f31d7bcd6cd3bfcdf9bad0a6910da1** of main. Its files are the same as those of 85c6dc2, with which the two package checks below were made.
- Last development checks, all on seen code, so they prove nothing about new code. The 60 packages of round 7 (51725732093, 1483 classes) and of round 8 (51725774281, 1595 classes), with both changes of the benchmark:
  one answer of the pool differs from before, reductoai, from "equal" to "replaced", as it should. One word of pickleproof about oci (ResumableDownloadException) goes between "fine" and "depends on what it carries" from run to run.
  The likely cause is the limit of 20 seconds for reading a package's own calls; that is not shown. Both words mean "no alarm". The suites cookiecutter and platformdirs with 03d3dba (51731006579): no fault, nothing changed by the plugin, 64 exceptions compared, as before.
- **Why litestar did not end in round 8: the fault was in this benchmark, not in pickleproof.** That file of its tests was run alone in four ways, with the tool of round 8 (51729767101): without pickleproof and with `--pickleproof=fail` it ends in 16 s;
  with p3/help/crosscheck.py it stands still, with `fail` and with `report` alike. The test stops the clock (time-machine), and Python's `multiprocessing.connection.wait` with a limit of 0 goes round until the clock has moved, so the pool of the cross-check could not be closed.
  The cross-check now has a clock that a test cannot stop. With a stopped clock and nothing else the old way hangs and the new way ends (51731329741, branch litestar-hang). The marks of round 8 stay as they are.
- A3 was done with 03d3dba: it passes at the first try, with the same remark about the version number (p10/a3/result.md).
- The changes since round 8 were read by a fresh agent (Claude) that had not written them. The second opinion, Codex, has no quota until 27 December. If it finds a fault after the start, that is for after this round.
- **Started with 03d3dba, before any result: packages 51731945458.** The suites were started later, after the check of litestar below: 51734072570. The packages were scored by then; nothing in the tool, the marks or the scripts was changed in between.

## 25 Dec 2026: the packages are scored, and every mark passes
- 51731945458, all 12 shards, all 60 projects (p10/score.md, p10/disagreements.tsv). P0: 60 complete. P1(a): 0 of 112 alarms false. P2: 0 of 112 real faults missed. P3: a fix for 110 of 112, all 110 work. P4: 8 of 1138 not checked. P6: 4.5%.
- The 8 lines of p10/disagreements.tsv are classes that pickleproof could not build and says so ("not checked"). No answer of pickleproof disagrees with the pool.
- `other names` is empty in all 60 projects: here no class has a name that leads elsewhere. So this round says nothing new about the two changes for such classes, and they did not help it either.
- The cold parent (no mark): 322 modules asked, 320 came back, none was named. **Two hang and are not named:** inspect_ai.util._sandbox.environment and openhands.sdk.conversation.resource_lock_manager. The cause has not been looked at yet.

## 25 Dec 2026: the whole of litestar, before the suites were started
- With 03d3dba and the mended cross-check it ends in every arm (51730999002): 107 s with `fail`. 200 exceptions compared with the pool, 17 real faults, all found, no false alarm.
- One test fails in the `fail` arm only: test_routing_cache_does_not_prevent_garbage_collection. The file was run alone (51733830434): it passes without pickleproof and with `--pickleproof=fail`; it fails with `report` and the cross-check of this benchmark.
  The fourth way, `fail` with the cross-check, was lost when the clone of litestar failed. The cross-check keeps the caught exception until the end of the test, and with its traceback the objects of the test. pickleproof keeps a copy without it. The cross-check is left as it is.

## 25 Dec 2026: the draw is judged
- From the sources alone (p10/judged.tsv, p10/drawn.json): 20, 20 and 10 classes, 3 passed over, each with its reason: only base classes. No case was written before this and no result of the suites was looked at.
- The two modules that hung in the cold parent: asked alone, both come back in 1 to 6 seconds, also four at a time (51735099773, branch cold-hangs). So the import is not slow and does not hang each time. All modules of the two projects are asked many times now, as in the run (51735822259).
- They were asked 5,209 times in 8 jobs (51735822259). None hung. The longest took 19.8 seconds, and cold.py stops waiting after 25. So a busy runner may have been enough, but that is not shown: the cause was not found.

## 25 Dec 2026: the cases are built
- Two sites of judged.tsv were changed after the first build (51737296047) and before any pool run. At both, the library fails with an error of its own before it can raise the drawn class:
  python-on-whales joins a path as if it were text, and sagemaker-core takes `exceptions` from botocore. Each class is now raised at another place of the same library that does raise it. The classes stay the drawn ones.
- The two cases of fiona hung in the first build: GDAL holds the lock of Python while it waits, so a server in the same process cannot answer. It runs in a process of its own now.
- All 50 are built and stop at their own line with the message of that line (51739092432). The pool runs once, with the same files (51739556061).
- The suites were opened after that. Nine of ten had ended. webob (2 exceptions checked) and markdown-it-py (0) have fewer than 10, so by the rule of PROTOCOL3.md the next two reserves run too: cloudpickle and w3lib (51739837048), started before pexpect had ended.

## 25 Dec 2026: the cases by hand are scored
- 51739556061, the only pool run (p10/score-hand.md). **P5 passes:** 20 of 20 of the crash classes break, 0 of 20 of the fine ones do. **P7 passes: 9 of 10** hold an object in the named attribute, 8 needed.
- P7 is weaker than that number says. The two classes of conan get their `remote` one step after the first raise, in remote_manager.py:340. At the very first site it is 7 of 10, under the mark. Counting where it is filled is the rule of round 6, set before this round.
- The one that holds nothing is LogExcludeDirsError of inspect-ai: its message is plain text there. None of the ten has a real fault: nine come back equal and one, of anymail, changed, as pickleproof says.
- Parts of the library were replaced by stand-ins in the cases of: inspect-ai (SampleUnsupportedError, PrunedTaskMissing), prime-sandboxes (VolumeSyncSupersededError and the two of a download), airflow, conan, tableauserverclient, robotframework (ContinueLoop) and mssql-python (_InstallRollbackError).
  The class is still raised by the library's own line. The commit of commitizen fails because git does not know the author, not by the hook that the case sets up; the line is the same.
- cloudpickle and w3lib (51739837048) ran in all arms, no test differs, and 0 exceptions were checked in each. So the last two reserves run: uncertainties and cssselect2 (51740949037). **7 suites have 10 exceptions checked now and S3 needs 8.** There is no other reserve.

## 25 Dec 2026: the suites are scored, and S1 fails by pexpect. The round is closed
- 14 suites ran: the ten of the list (51734072570) and the four reserves cloudpickle, w3lib (51739837048), uncertainties and cssselect2 (51740949037). The score is in p10/suite-score.md.
- **S1 FAILS.** The second `off` run of pexpect (the plugin installed, but switched off) stood still at tests/test_socket_fd.py::test_multiple_interrupts until the limit of 3000 s. The other seven runs of that suite, `report` and `fail` among them, end in about 242 s with no test changed.
  The repeats of that file stood still too, 1 of 3 with the plugin and 2 of 3 without it. Each took 3000 s, so the time for repeats was used up after 3 of 10 rounds. An incomplete sample does not pass: that rule was in the script before the round.
  The score says "2 of 14". It is one suite, counted once as incomplete and once for its 35 tests that did not run. These are the 35 lines of p10/suite-disagreements.tsv; all come from this one run.
- **The cause was shown afterwards, and it is a race in that test of pexpect, not pickleproof** (51764191871, branch pexpect-hang, p10/hang10.py). The server of the test sends two messages one after the other. If the first read gets only the first of them, the second read does not time out, and the test waits without end for a time-out.
  Two tests, each run alone with a limit of 40 s, with the plugin off and without the plugin:

  | Server of the test | stood still, plugin off | stood still, without the plugin |
  |---|---|---|
  | as it is | 2 of 120 | 1 of 120 |
  | waits 0.3 s between the two messages | 8 of 8 | 8 of 8 |
  | sends both as one message | 0 of 60 | 0 of 60 |

  The mark stays as it is, as with litestar in round 8.
- S0, S2 and S3 pass: 13 of 14 suites ran in all arms; +2.4% in the median suite; 246 exceptions compared with the pool, 18 real faults, all found, no false alarm; `fail` keeps its promise.
- S3 passes with exactly the 8 suites it needs, without pexpect (23 exceptions), which is not counted as it is incomplete. The eighth is cssselect2, the last reserve: 20 exceptions, all of one class, all fine. The 18 real faults come from three suites: dacite, injector and josepy.
- 6 of those 18 are found by the check but not shown by the plugin, on purpose: 3 of dacite and 3 of injector hold a class that was made inside a test function, and the fault is that class. S3 counts what the check says, not what the user is shown.
- **Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S3 and A3 pass, S1 fails. Round 9 has failed and gives no release.**
