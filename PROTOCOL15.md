# Proof of pickleproof, round 14, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 4 failed. Round 5 passed its gate and gave no release, because of a fault of the plugin. Round 6 gave no release, because pickleproof could take
the memory of a machine, and because S3 was not measured by a fault of this benchmark. Round 7 failed on P2, round 8 on P1(a), round 9 on S1 alone, round 10 on P7 alone, round 11 on P4 alone.
Round 12 gave no release: P7 could not be measured, because the classes that keep an object were in four projects only, and S3 failed by a fault of this benchmark. Its P5 has no result.
Round 13 failed on P7 alone, with 6 of 10.
Nothing of them is counted again and nothing here changes them.

Tool: 0d54f33df1b5897c2583b7e70d5736e42a1e1862, the main branch of pickleproof. It is not the commit of round 13: what its notes say is mended next was mended in pull request 17 of pickleproof. The same commit in every part.
A class that only stores its annotated arguments counts as plain when each of them is plain, and the type of an expression is followed through the annotations before its use is taken as a sign of an object.
The change was tried on the packages of rounds 8, 10, 11, 12 and 13 only, which were seen before. No answer of the pool differs there.
A change of the tool after a first look at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL14.md with its notes, and where that says so in the ones before it (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
What PROTOCOL14.md says that its round can not see is true of this round too: the pool of the packages uses the same made-up values as the check, and only the cases by hand can show a fault that they hide.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p15` tells them where the lists are.

## What changed in the benchmark since round 13
Nothing in how it runs or counts. The scripts know the seed and the lists of this round, and nothing else of them is different.

## Packages (p15/choose15.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff (p15/chosen.json), and the 60 after them in three lots of 20 (p15/more1.json, more2.json, more3.json). All 120 were chosen in one walk down the list and are committed with this file.
Left out: every project that shares an import name with the 51, with the 60 of round 1 to 13 or with the 240, and every one whose suite was run in any part, or was run or tried for this round. "Related": a base class from any of the 1071 of before.
A score is made only from a download that has all 12 shards and all projects of its list. Anything made from less is void and is said to be.
If one project has more than half of the classes of the list, that is said openly. No mark changes for it.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20270106. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL6.md, with P7 counted as there.
After the cases are committed and built the pool runs once.

**When a group is not full.** If, when the whole list of a group has been gone through and judged, fewer classes than wanted stand in it (at most 2 of one project), the next lot runs with the same tool, only for the groups that are not full.
Its classes of that group are shuffled with the same seed and the name of the lot, and stand behind the ones of before. At most three lots, in the order of their numbers. If it is still not full, the mark fails as before.
A lot counts in no mark P0 to P4 and P6 of the 60. It is scored by itself with the same scorer, that score is published, and every disagreement is read. If P1(a) or P2 of a lot that ran fails by itself, there is no release either.
In a lot P1(a) and P2 have the numbers of the table, however few classes it has: with less than 50 real faults one miss is a failure. If there is no alarm or no real fault to count, that mark has no result there and is no failure, though the scorer prints FAIL.
P0 wants 30 complete projects, so the scorer prints FAIL for every lot of 20. That does not count.
A lot of which a shard or a project is missing is void and the same lot runs again, once the reason is named. It has to lie in the runner or the network. The next lot never stands in for it.
If a mark of the gate has failed on the 60, or P1(a) or P2 on a lot, no further lot runs: nothing can change the answer any more, and that is said.
Once p15/drawn.json is committed, no lot runs and no yes or no in p15/judged.tsv changes. A case that can not be built stays in the draw and is no success, as in PROTOCOL3.md.
Whether a lot runs hangs only on how many classes there are and on whether the library raises them itself, never on what the pool said. The yes or no is read from the source of the library, and `pick` does not show what the pool said.

## Suites (p15/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, none ever run with the plugin, none among the 1071 packages:
ironic-python-agent (14.0.0), patroni (v5.0.0), briefcase (v0.4.8), neutron-lib (5.2.0), fava (v1.31), astroquery (v0.4.12), os-brick (7.3.0), junos-eznc (2.8.3), oslo.db (18.2.0), craft-store (v2.4.0).
Reserve, in this order: cinderclient, heatclient, tosca-parser, openstacksdk, cirq, luigi, llm, pinject, py-evm, pyinfra, betamax, parglare, django-storages, hy, rodi, petl, wireup, rope, textfsm, imapclient, doit, confuse, ofxtools.
The new ones stand in the order in which they were written down before the first try, and the first ten that run without pickleproof were taken.
Tried and not taken, for reasons seen without pickleproof: craft-application (101 of its tests need apt and lxd), keystoneclient (half of its tests need the runner of its project), oslo.versionedobjects (654 errors, its tests need the scenarios of that runner), zope.schema (it shares its top name `zope` with other packages, and the scorer can not tell them apart), beets (77 of its 3057 tests fail, most of them because programs and modules are missing on the runner).
web3 and aws-encryption-sdk were tried too and are out because both were among the 60 packages of round 7. dvc was not tried, it was seen as well.
Not all tests are run. Of most only the unit tests, of astroquery not `astrometry_net`, of cirq only cirq-core without `contrib`, of luigi neither `contrib` nor `visualiser`.
Single tests are left out because they fail without pickleproof too: three of ironic-python-agent, three of patroni, two of briefcase, five of neutron-lib, one of junos-eznc, two of oslo.db, five of craft-store, and of the reserves 15 of heatclient, four of tosca-parser, 12 of openstacksdk, nine of cirq and eight of luigi. All of them stand by name in p15/suites.json. The choice was made before any run with pickleproof.
junos-eznc is imported as `jnpr`, and that name is in p15/suites.json. `fit` saw no other strange name in the ten.
The suites were chosen by reading for the number of their own classes that their tests expect. That makes S3 easier to measure, not easier to pass.
A reserve runs, in the order of the list, only when a suite has fewer than 10 exceptions checked, or cannot be run on that day for a reason that is also there without pickleproof, as the notes of PROTOCOL11.md say it exactly.
`fit` was run three times for each, without pickleproof. A test that was not the same in the three runs is named in the notes.


## A newcomer
As in round 9, with the README of the commit as the page and a fresh agent. If the README and what it says of the tool are the same as in round 9, that result stands for this round and is said to be from there.

## Marks
P0 to P7, S0 to S3 and A3 with the numbers of the table in PROTOCOL3.md. Not one is moved.
Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)

## 27 Dec 2026, before any run with pickleproof on the packages or the suites
- **`fit` (no pickleproof), three runs each: 52011369479, 52013432945, 52013738582 and 52015344862.** With the settings of p15/suites.json the ten and the reserves run and no test fails. The scorer wants their numbers within 2%.
- **Packages** (chosen by run 52011988060): the 60 are places 3323 to 3516 of the list, 1006 classes that a reader of the source counts, at most 125 in one project (ytsaurus-client). The lots: places 3522 to 3625 (562 classes), 3628 to 3679 (282) and 3680 to 3748 (289).
  No list shares a name with another one, with anything seen before or with a suite.
- **The tool is 0d54f33df1b5897c2583b7e70d5736e42a1e1862**, the merge of pull request 17, the same source as 7cf2564, on which the seen packages were run. The README is the same as in round 9 to 13, so A3 of round 9 stands for this round. It is from there, not measured again.
- **What the seen packages showed**: one project does not come out the same every time, pyqt5 of round 13. In 8 runs with 7cf2564 the tool stopped while importing it in 4, and then no class of it was checked. In the five of them that were started for this question it was 2 of 10 passes. In 7 runs with 4f3e5af it never stopped, but one import crashed in each of the ten passes of the five that were started for this question.
  The cause was looked for (branch diag-pyqt, run 52016690090). `PyQt5.QtSensors` crashes the interpreter with a segmentation fault while it is imported, **also without pickleproof**: with the same imports and nothing else than some memory taken before them, it crashed in 20 of 20 at some sizes and in 0 of 20 at others.
  Functions that nobody calls, added to 4f3e5af, change how often it happens too. So it is a fault of that library that depends on where things lie in memory. pickleproof tries again without the module that crashed, at most five times, and then says that it stopped. The rule was not changed.
  In that run 4f3e5af itself never came to five crashes, so that the full stop was seen with 7cf2564 only.
- The last change of the tool was read by a second reader (Codex) before the round. It found constructed cases in which a warning is lost, for example a subclass with more attributes that is only loaded after the first check. They are limits of the tool and were not mended.

## 27 Dec 2026: the round has started
Commit of the scripts and of this file: f3c8693. Tool: 0d54f33df1b5897c2583b7e70d5736e42a1e1862. Packages: run 52017675889. Suites: run 52017682671, the ten.
From here on neither the tool, nor the scripts, nor the marks change.

## 27 Dec 2026: the packages are scored, every mark of them passes, and the 50 are drawn
- 52017675889, all 60 projects (p15/score.md, p15/disagreements.tsv). P0: 56 complete, 4 without a result (chispa wants pyspark, dvc-render flatten_dict, aioredis distutils, botframework-connector aiohttp), passes. P1(a): 0 of 105 alarms false. P2: 0 of 105 real faults missed, with the limit said above.
  P3: a fix for 102 of 105 crashes, all 102 work. P4: 8 of 958 not checked (0.8%), passes. P6: 5.7%, passes.
- The 8 disagreements are read. All are "not checked", none is a wrong answer. Their constructors refuse the made-up values: plum-dispatch 2, dashscope 2, awkward 2, sagemaker-studio and kgb 1 each. The pool could not build them either.
- The draw (p15/order.json, p15/judged.tsv, p15/drawn.json): 20, 20 and 10. All three groups are full from the 60, so no lot runs. Five classes were passed over because the library does not raise them itself; each stands with its reason in p15/judged.tsv.
- For P7 the site is the first one that fills an attribute the tool names (the rule of PROTOCOL4.md, set before this round, and it helps us). Three classes therefore do not take their very first site: YtError, StreamClosedError of jh2 and SSLError of niquests.
  Both places stand in p15/judged.tsv, and the number for the very first sites is reported beside the mark. No site of YsonError passes the `code` that the tool names, so it takes its first site and is expected to hold nothing.
- The suites 52017682671 are not opened before the 50 cases are committed.

## 27 Dec 2026: the 50 cases by hand are built
- The 50 cases were committed in 47fdc15, before any of them was run and before the suites were opened. No pool run was made before this note.
- The first build (52019898566) ended at the drawn class in 48 of 50 cases. Two were corrected in 9da677c, only so that they reach their sites, and the second build (52020695963) ended at the drawn class in all 50.
  - ParserError of ruyaml: two documents on one line gave a ComposerError. A `%YAML` line without `---` reaches parser.py:230.
  - MqttConnectError of asyncio-mqtt: with paho-mqtt 2 its Client cannot be made at all, because it calls a method that paho-mqtt 2 removed. The case installs paho-mqtt below 2 (p15/needs.json), which the library also allows.
- The message of each one was laid beside the line of the source it should come from, and they agree.
- Where a case does not go the whole way of a user:
  - VisitError of awkward is raised by the library's transformer on the parsed tree, not through from_datashape.
  - NotImplementedInGTO: one version is tagged at two commits, so the shortcut finds two.
  - StreamClosedError of jh2: a data frame arrives on a stream that is still idle.
  - The two of sagemaker-studio use boto3's own client against a server on the same machine.
  - YtBatchRequestFailedError has stand-ins for execute_batch and get_api_version, and the Microsoft translator one for its list of languages, which it asks from the network.
- The pool now runs once.

## 27 Dec 2026: the cases by hand are scored, P5 and P7 pass
- 52021024447, the only pool run, all 50 answered (p15/score-hand.md). **P5 passes:** 20 of 20 crashes are real, 1 of 20 "fine" classes has a fault (at most 2). **P7 passes: 9 of 10** hold an object in the attribute that pickleproof names, 8 are needed.
- **P7 is weaker than that number says. At the very first sites it is 6 of 10, under the mark.** YtError, StreamClosedError of jh2 and SSLError of niquests hold their object only at a later site.
  Counting where the attribute is filled is the rule of PROTOCOL4.md, which this protocol points to through PROTOCOL6.md. It was set before this round. Round 13 was counted at the first site for three of its misses. That is not reopened.
- The miss is YsonError, as was said before the run: no site passes the `code` that pickleproof names.
- The one fault among the "fine" classes is ChunkedEncodingError of niquests. Its `args` hold urllib3's IncompleteRead, which can not be made again from its own `args`. pickleproof does not say so.
- In three cases the pool stopped at something that belongs to the case, not to the library: BadViewMap of pytensor holds an Op, and the two of strawberry-django a resolver, that the case defines inside a function. Pickle refuses those.
  For P5 this touches only BadViewMap. Without it 19 of 20 crashes are real, and 18 are needed. For P7 it changes nothing, because P7 asks only what the attribute holds.
- Of the ten classes of P7, three have a fault in the pool: MqttConnectError, and the two of strawberry-django for the reason above. The message of SSLError arrives changed. The other six arrive as they were.
- The suites are opened now.

## 27 Dec 2026: two reserves run
- Nine of the ten suites of 52017682671 have ended, briefcase still runs. os-brick has 3 exceptions checked and oslo.db 7, fewer than 10. So the first two reserves run, as the rule above says: cinderclient and heatclient, with the same commit of pickleproof and unchanged scripts. All twelve will count.

## 27 Dec 2026: the suites are scored, S1 and S3 fail on briefcase, and round 14 is closed without a release
- 52017682671, the ten suites, and 52021725775, the reserves cinderclient (24 exceptions checked) and heatclient (46), so no other reserve runs (p15/suite-score.md, p15/suite-disagreements.tsv).
- **briefcase stood still in its `fail` run**, at tests/platforms/web/static/test_dev.py::test_run_dev_app_raises_unsupported_command_error, after 30 minutes; without pickleproof the suite needs about 32 seconds. The whole suite was repeated: it stood still at the same test in 3 of 3 runs with the plugin and in 0 of 3 without. That file alone stood still in 0 of 30 and 0 of 30. The word of the rule is "did not come back".
- So S0: 11 of 12 ran in all arms. **S1 fails** (1 of 12). S2: +2.3% in the median suite, +0.5% at worst. S3: 0 of 243 alarms false, 0 of 243 real faults missed, but **`fail` did not keep its promise** in briefcase, because that run never ended.
- The other eleven suites have no fault of the plugin and no open test, and `fail` kept its promise in them. No reserve takes the place of briefcase.
- The cause is not known. The two `report` runs of briefcase ended as usual. In a `fail` run the comparison of this benchmark (p3/help/crosscheck.py) is loaded too, and in a `report` run it is not, so either of the two can be the cause. Until something else is shown it counts as a fault of pickleproof, and the mark does not move, whatever is found.
- 311 rows of suite-disagreements.tsv come from the tests of briefcase that this run did not finish or did not reach. The row of junos-eznc: `column`, `found` and `lineno` of ParseException of pyparsing are worked out when its message is read, and sent on they arrive equal. That is no loss, and it counts in no mark.
- **Round 14 fails on S1 and S3, so there is no release.** P0, P1(a), P2, P4, P5, P6, P7 and S0 pass. P7 is 9 of 10, and 6 of 10 at the very first sites.

## 27 Dec 2026, after the round: the cause of briefcase
- 52049979997 (branch diag-briefcase), the whole suite, three runs each. With `--pickleproof=fail` and without the comparison of this benchmark it ended in 3 of 3 (44 to 48 seconds). With the comparison it stood still in 6 of 6, at the same test, with `fail` and with `report` alike.
- Two test files of briefcase (tests/platforms/macOS/app/test_run.py and xcode/test_run.py) set `command.tools.os.kill` to a mock. `tools.os` is the os module itself, and nothing puts `os.kill` back. The next exception that breaks the pool of the comparison comes after them: the pool cannot stop its worker, and waits for it without end. The stacks show that wait.
- So the comparison stood still, and not pickleproof. p3/help/crosscheck.py now gives the pool the os module as it was before the tests. With a mocked `os.kill` the old one stands still in a small trial, and the new one ends.
- **Round 14 stays failed**, as written above.
