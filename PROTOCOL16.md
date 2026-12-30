# Proof of pickleproof, round 15, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 4 failed. Round 5 passed its gate and gave no release, because of a fault of the plugin. Round 6 gave no release, because pickleproof could take
the memory of a machine, and because S3 was not measured by a fault of this benchmark. Round 7 failed on P2, round 8 on P1(a), round 9 on S1 alone, round 10 on P7 alone, round 11 on P4 alone.
Round 12 gave no release: P7 could not be measured, because the classes that keep an object were in four projects only, and S3 failed by a fault of this benchmark. Its P5 has no result.
Round 13 failed on P7 alone, with 6 of 10. Round 14 failed on S1 and S3, because the run of briefcase with `fail` never ended. The cause was found later in the comparison of this benchmark, and the round stays failed.
Nothing of them is counted again and nothing here changes them.

Tool: 2675a084e7f8c42ef2730878b150e7382685e76e, the main branch of pickleproof. It is not the commit of round 14: pull requests 18 and 19 of pickleproof came after it. The same commit in every part.
Pull request 18: time limits that hold when a child never stops talking, no false warning about the main thread, and a dependency that is linked into the project folder is not taken for the project's own code. Pull request 19 changes the README only.
None of it came from a result of round 14. It came from a reading of the code.
A change of the tool after a first look at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL15.md with its notes, and where that says so in the ones before it (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
What PROTOCOL15.md says that its round can not see is true of this round too: the pool of the packages uses the same made-up values as the check, and only the cases by hand can show a fault that they hide.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p16` tells them where the lists are.

## What changed in the benchmark since round 14
p3/help/crosscheck.py gives its pool the os module as it was before the tests, because a mock that a test left in `os.kill` made it wait without end (the last note of PROTOCOL15.md). With it the whole suite of briefcase ended in all five runs with the tool of this round, and in all five with the tool of round 14. That was development, and round 14 stays failed.
What is compared and what counts as a fault is the same as before. The scripts know the seed and the lists of this round, and nothing else of them is different.

## Packages (p16/choose16.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff (p16/chosen.json), and the 60 after them in three lots of 20 (p16/more1.json, more2.json, more3.json). All 120 were chosen in one walk down the list and are committed with this file.
Left out: every project that shares an import name with the 51, with the 60 of round 1 to 14 or with the 240, and every one whose suite was run in any part, or was run or tried for this round. "Related": a base class from any of the 1131 of before.
A score is made only from a download that has all 12 shards and all projects of its list. Anything made from less is void and is said to be.
If one project has more than half of the classes of the list, that is said openly. No mark changes for it.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20270107. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL6.md, with P7 counted as there.
After the cases are committed and built the pool runs once.

**When a group is not full.** If, when the whole list of a group has been gone through and judged, fewer classes than wanted stand in it (at most 2 of one project), the next lot runs with the same tool, only for the groups that are not full.
Its classes of that group are shuffled with the same seed and the name of the lot, and stand behind the ones of before. At most three lots, in the order of their numbers. If it is still not full, the mark fails as before.
A lot counts in no mark P0 to P4 and P6 of the 60. It is scored by itself with the same scorer, that score is published, and every disagreement is read. If P1(a) or P2 of a lot that ran fails by itself, there is no release either.
In a lot P1(a) and P2 have the numbers of the table, however few classes it has: with less than 50 real faults one miss is a failure. If there is no alarm or no real fault to count, that mark has no result there and is no failure, though the scorer prints FAIL.
P0 wants 30 complete projects, so the scorer prints FAIL for every lot of 20. That does not count.
A lot of which a shard or a project is missing is void and the same lot runs again, once the reason is named. It has to lie in the runner or the network. The next lot never stands in for it.
If a mark of the gate has failed on the 60, or P1(a) or P2 on a lot, no further lot runs: nothing can change the answer any more, and that is said.
Once p16/drawn.json is committed, no lot runs and no yes or no in p16/judged.tsv changes. A case that can not be built stays in the draw and is no success, as in PROTOCOL3.md.
Whether a lot runs hangs only on how many classes there are and on whether the library raises them itself, never on what the pool said. The yes or no is read from the source of the library, and `pick` does not show what the pool said.

## Suites (p16/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, none ever run with the plugin, none among the 1131 packages:
cloudformation-cli (v0.2.43), ironicclient (6.4.0), os-vif (5.3.0), matrix-nio (0.26.0), osc-lib (4.7.1), keystonemiddleware (14.0.0), pyro5 (v5.17), craft-archives (2.2.2), oslo.service (4.9.0), flit (4.2.0).
Reserve, in this order: tosca-parser, openstacksdk, cirq, luigi, llm, pinject, py-evm, pyinfra, betamax, parglare, django-storages, hy, rodi, petl, wireup, rope, textfsm, imapclient, doit, confuse, ofxtools.
The new ones stand in the order in which they were written down before the first try, and the first ten that run without pickleproof were taken.
Tried and not taken, for reasons seen without pickleproof: craft-providers (99 of its tests need lxd), piccolo (its tests need a PostgreSQL server) and tooz (106 of its 175 tests fail, 96 of them because they need the address of a running service).
certbot, sam-translator, msal and webauthn were on the list and were not tried. They, or a package of the same project, were among the packages of earlier rounds. The project certbot itself was never run in any part, so it could be chosen as a package, and it stands in the second lot.
Not all tests are run. Of most only the unit tests, of cirq only cirq-core without `contrib`, of luigi neither `contrib` nor `visualiser`.
Single tests are left out because they fail without pickleproof too: five of cloudformation-cli, six of ironicclient, and of the reserves four of tosca-parser, twelve of openstacksdk, nine of cirq, eight of luigi, three of llm, one of pinject, one of betamax, one of imapclient, one of doit. All of them stand by name in p16/suites.json. The choice was made before any run with pickleproof.
cloudformation-cli is imported as `rpdk`, matrix-nio as `nio` and os-vif as `os_vif` and `vif_plug_ovs`. Those names are in p16/suites.json too.
The suites were chosen by reading for the number of their own classes that their tests expect. That makes S3 easier to measure, not easier to pass.
A reserve runs, in the order of the list, only when a suite has fewer than 10 exceptions checked, or cannot be run on that day for a reason that is also there without pickleproof, as the notes of PROTOCOL11.md say it exactly.
`fit` was run three times for each, without pickleproof. A test that was not the same in the three runs is named in the notes.


## A newcomer
The README of the tool has changed since round 9, so A3 was measured again on 27 December 2026, before this round, with the README of the commit as the page and a fresh agent. The tool in that trial was the one of round 14. It passed at the first try (p16/a3/result.md). That result counts for this round.

## Marks
P0 to P7, S0 to S3 and A3 with the numbers of the table in PROTOCOL3.md. Not one is moved.
Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)

## 29 Dec 2026, before any run with pickleproof on the packages or the suites
- **`fit` (no pickleproof), three runs each: 52193433676 and 52530041871.** With the settings of p16/suites.json the ten run and no test fails. The reserves ran like that for round 14, and their settings are the same. The scorer wants their numbers within 2%.
  After the first `fit` the installs of keystonemiddleware, oslo.service and tooz were given the optional packages that their tests import, and the failing tests of cloudformation-cli and ironicclient were left out.
- **Packages** (chosen by run 52193438968): the 60 are places 3522 to 3749 of the list, 1168 classes that a reader of the source counts, at most 267 in one project (aws-sam-cli). The lots: places 3756 to 3840 (311 classes), 3841 to 3903 (320) and 3907 to 3978 (952, of them 413 in exchangelib).
  No list shares a name with another one, with anything seen before or with a suite that was run. The 60 are among the three lots of round 14, of which none was ever run.
  The first try of that run stopped before it wrote any list, because the download of one wheel of 684 MB (nvidia-nvshmem-cu12) had a wrong hash. The same commit was run again, and it went through.
- **What the seen packages showed**: the 60 of round 14 were run with the tool of this round (52530680304). All 958 classes that were checked have the same answers as in round 14, from the check and from the pool alike. briefcase, the suite on which round 14 failed, was run as a whole (52147380021), and its `fail` run ended.

## 29 Dec 2026: the round has started
Commit of the scripts and of this file: c0d4cb1. Tool: 2675a084e7f8c42ef2730878b150e7382685e76e. Packages: run 52533991917. Suites: run 52534053967, the ten.
From here on neither the tool, nor the scripts, nor the marks change.

## 29 Dec 2026: the packages are scored, every mark of them passes, and the 50 are drawn
- 52533991917, all 60 projects (p16/score.md, p16/disagreements.tsv). P0: 58 complete, 1 incomplete (pyreadline3, whose module only imports on Windows), 1 without a result (django-nested-admin wants django), passes. P1(a): 0 of 308 alarms false. P2: 0 of 308 real faults missed, with the limit said above.
  P3: a fix for 306 of 308 crashes, all 306 work. P4: 7 of 1187 not checked (0.6%), passes. P6: 1.9%, passes.
- 42 more classes break only when they are built by keyword; the tool warns of all 42. If each of them counted as missed, P2 would be 42 of 350 (12.0%).
- 21 of the 308 alarms rest on a call that the first run did not make. Counted without that call, P1(a) would be 21 of 308 (6.8%), over the mark, as in earlier rounds.
- The 8 disagreements are read, none is a wrong answer. Six are "not checked": the constructors refuse the made-up values (ct3 4, flask-restx 1, python-lsp-jsonrpc 1). One of rl-rock can not be sent by the tool nor built by the pool. One of inngest is not listed, because its module wants google, which is not installed.
- The draw (p16/order.json, p16/judged.tsv, p16/drawn.json): 20, 20 and 10. All three groups are full from the 60, so no lot runs. 12 classes were passed over because the library does not raise them itself; each stands with its reason in p16/judged.tsv.
  Among them are three of pysnmp of which the library makes one object at import and carries it inside another exception, and CodedError of inngest, which is only handed on as a value.
- For P7 the site is the first one that fills an attribute the tool names (the rule of PROTOCOL4.md). One class therefore does not take its very first site: XcodeProjectException of codemagic-cli-tools. Both places stand in p16/judged.tsv.
  The rule was read strictly for two others: InvalidIdToken of requests-oauth2client gets a text as `id_token` at its first site, and BodyInvalidError of inngest gets a text in `args`. Both are filled there, so they keep that site and are expected to hold nothing. Later sites pass an object.
- The suites 52534053967 are not opened before the 50 cases are committed.

## 30 Dec 2026: the 50 cases by hand, first build
- Commit 227a644, build 52675033285 (no pickling, only whether each case raises its class at the drawn place): 44 of 50 reach it. The other six ended earlier, for reasons that have nothing to do with the exception, and are corrected so that they reach it:
  three of fireworks-ai, one of rl-rock and one of pysnmp wanted packages that their projects list as extras (p16/needs.json), and the build class of aws-lambda-builders did not say where it builds. No class and no place is changed.
- Stand-ins: `security`, `xcodebuild` and `terraform` are shell scripts, because the machine does not have them. `prisma.client` is a module with an empty class, because the real one is generated by a program that is loaded from the net. The redirect for pagerduty comes from the mock transport of its own http library.
- Second build 52676669396, commit f5c3d3d: 50 of 50 reach the drawn place. From here on the cases do not change, and the pool runs once.
