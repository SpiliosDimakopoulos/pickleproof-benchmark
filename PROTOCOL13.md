# Proof of pickleproof, round 12, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 4 failed. Round 5 passed its gate and gave no release, because of a fault of the plugin. Round 6 gave no release, because pickleproof could take
the memory of a machine, and because S3 was not measured by a fault of this benchmark. Round 7 failed on P2, round 8 on P1(a), round 9 on S1 alone, round 10 on P7 alone. Round 11 failed on P4 alone: 19.2% of the
classes were not checked, and 5% is the mark. 217 of the 229 were of one project, python-arango. Nothing of them is counted again and nothing here changes them.

Tool: one commit of the main branch of pickleproof, written in the notes at the end before the first run with it. The same commit in every part. A change of the tool after a first look
at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL12.md with its notes, and where that says so in the ones before it (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
The rule for a suite that stands still is the one of PROTOCOL11.md, as its scripts were mended before round 10 started.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p13` tells them where the lists are.

## What changed in the tool since round 11
All of it is about the values that pickleproof makes up to build an exception. It was developed on seen code, the misses of round 11 among it, so those prove nothing any more.
- A class that takes a part of an object, as in `super().__init__(capabilities.error_message)`, is made once more with a text in that place, or with a value of the type that the annotation gives. Before, every part of a made-up object was another made-up object,
  the rebuild worked with it, and pickleproof said "ok" where the class breaks a pool. This is the miss of langgraph-api that the cases by hand found in round 11.
- `Response` and `Request` of another library no longer get the object of httpx or requests. This is the fault of python-arango under P4.
- A made-up `requests.Response` has its request and a status. As a last try, a made-up object has the parts that its class names, as text and numbers.
- **What this round can not see, said before it starts:** the pool of the packages builds the exceptions with the same made-up values as the check. If such a value hides a fault, both miss it, and P2 does not count it. Only the cases by hand can show it, because there the library raises the exception itself.
- The new crash answers are true when that part of the object is a text in the program. If it is something else there, the answer can be a false alarm. The pool, with the same value, would not show that either.

## Packages (p13/choose13.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff. Left out: every project that shares an import name with the 51, with the 60 of round 1 to 11 or with the 240, and every one
whose suite was run in any part, or was run or tried for this round. "Related": a base class from any of the 951 of before.
A score is made only from a download that has all 12 shards and all 60 projects. Anything made from less is void and is said to be.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20270104. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL6.md, with P7 counted as there.
After the cases are committed and built the pool runs once.

## Suites (p13/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, none ever run with the plugin, none among the 951 packages:
python-tfe, vyper, operator, keystoneauth, prawcore, datasette, cryptography, oslo.config, planet, pdm.
Reserve, in this order: docker-py, streamlink, python-liquid, cattrs, marshmallow, parglare, django-storages, hy, rodi, petl, wireup, rope, textfsm, IMAPClient, doit, confuse, ofxtools.
The last twelve were the reserves of round 11. None of them was needed there, so none was ever run with pickleproof.
Tried and not taken, for reasons seen without pickleproof: dramatiq (14 of its tests fail, and 150 more want servers), craft-parts (512 of its tests fail, for want of the `apt` of the system).
Not all tests are run. Of docker-py and vyper only `tests/unit`, and of vyper not the ones marked "fuzzing". Of operator not `test/smoke`, `test/integration`, `test/benchmark` and `test/charms`. Of keystoneauth not the ones for kerberos.
Of planet not `tests/drift`. Of pdm not the ones marked "network" or "integration". Of python-liquid not one file whose data is another repository.
Single tests are left out because they fail without pickleproof too: two of keystoneauth, fourteen of oslo.config (pytest does not give them the scenarios that they are written for), one of planet, one of pdm with its four shells, one of docker-py, two of cattrs. One of marshmallow has the time of day in its name, so it is a new test in every run.
All of them stand by name in p13/suites.json. The choice was made before any run with pickleproof.
The suites were chosen by reading for the number of their own classes that their tests expect (p13/look13.py). That makes S3 easier to measure, not easier to pass.
A reserve runs, in the order of the list, only when a suite has fewer than 10 exceptions checked, or cannot be run on that day for a reason that is also there without pickleproof, as the notes of PROTOCOL11.md say it exactly.
`fit` was run three times for each, without pickleproof. A test that was not the same in the three runs is named in the notes.

## A newcomer
As in round 9, with the README of the commit as the page and a fresh agent. If the README and what it says of the tool are the same as in round 9, that result stands for this round and is said to be from there.

## Marks
P0 to P7, S0 to S3 and A3 with the numbers of the table in PROTOCOL3.md. Not one is moved.
Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)

## 26 Dec 2026, before any run with pickleproof on the packages or the suites
- **`fit` (no pickleproof), three runs each: 51992636995, 51993992004 and 51994902248**; the twelve old reserves have theirs from round 11 (51970635481, 51972037914). With the settings of p13/suites.json all twenty-seven run, no test fails, and none was different in the three runs.
  Tests, with the skipped: python-tfe 1181, vyper 3089, operator 2016, keystoneauth 784, prawcore 111, datasette 1184, cryptography 4824, oslo.config 800, planet 914, pdm 2094;
  reserve: docker-py 631, streamlink 7271, python-liquid 5698, cattrs 990, marshmallow 1181, and the old ones as in PROTOCOL12.md. The scorer wants these numbers within 2%.
- **Packages** (p13/chosen.json, chosen by run 51994032423): 60 projects, places 2883 to 3092 of the list, 2068 classes that a reader of the source counts, 1256 of them in one project, openmed. None shares a name with anything seen before or with a suite.
  They were chosen while craft-parts still stood in p13/suites.json. It was dropped after that and is left out by name in p13/choose13.py, so the choice is the same.
- **The tool of this round is 4f3e5afe91f235b612d3737b0f9e3858706a4e44**, the merge of 3789ce1 (PR 16 of pickleproof, 12 of 12 checks) into its main branch. Its `src` is the same as that of 3789ce1.
  The README is the same as in round 9, 10 and 11, so A3 of round 9 stands for this round. It is from there, not measured again.
- The change was read by fresh readers that had not written it (Claude). The findings that real code is likely to have were mended before the commit above.
  A known limit that stays: `result.get("error", result)`, where the value is a dict and not a text, is called a crash.
- **Checks on seen code with 3789ce1** (they prove nothing, they look for damage): the 60 of round 11 (51991935650), of round 10 (51991951159), of round 9 (51992068279) and of round 8 (51992016816). In round 11 all 217 classes of python-arango are now checked.
  The answers that became "crash" were read in the source and are true. One class, LoopDetectedError of pydantic-ai-harness in round 8, went from "not checked" to a crash. The project `expression` has no result there, because its download broke on that day.

## 26 Dec 2026: the round has started
Commit of the scripts and of this file: 93efd6d. Tool: 4f3e5afe91f235b612d3737b0f9e3858706a4e44. Packages: run 51995539678. Suites: run 51995551905, the ten.
From here on neither the tool, nor the scripts, nor the marks change.

## 26 Dec 2026: the packages are scored and every mark of them passes, but P7 can not be measured, so round 12 gives no release
- 51995539678, all 12 shards, all 60 projects (p13/score.md, p13/disagreements.tsv). P0: 59 complete, 1 without a result (pynput wants a screen), passes. P1(a): 0 of 276 alarms false. P2: 0 of 276 real faults missed, with the limit said above: the pool uses the same made-up values.
  P3: a fix for 261 of 277 crashes, 260 of the 261 work. P4: 47 of 2041 not checked (2.3%), passes. P6: 1.3%, passes. More than half of the classes are of one project, openmed.
- The 51 disagreements are read. None of them is a wrong answer that the pool shows. 32 are "not checked" of openmed, whose constructors refuse values that are not of their own kind. pyglet (8) wants a screen, and one more of its classes is not in the list of the tool.
  The other "not checked" are appier 2, coredis 2, airflow, cassandra and prefect-cloud 1 each. Two names of cassandra.cqlengine.models can not be found again by their module. AirflowRuntimeError is called a crash and the pool could not build it, so nobody has checked that answer.
- **P7 needs 10 classes that keep an object, at most 2 of one project. This list has 27 such classes, but in only four projects: openrouter 22, starlette-context 3, appier 1, prefect-cloud 1. So at most 6 can be drawn, and 8 good ones are needed.**
  The rule was written before the round and does not say what happens then. The scorer calls it a failure. We do not draw more than 2 of a project, do not add packages and do not count 6 as if they were 10. All of that would be a change after a result.
- **So P7 is not passed, the gate can not be passed, and round 12 gives no release, whatever the suites say.** This is no fault that was found in pickleproof, and it is no proof of it either: P7 has no result.
- The cases by hand are not written in this round, as it was in PROTOCOL7.md and PROTOCOL8.md: they would cost much and could not change the answer. So P5 has no result here either. This is decided before any result of the suites was looked at. The suites are opened and reported.
- What the next round has to say before it starts: where more classes come from when a group is not full.

## 26 Dec 2026: the suites are scored, and round 12 is closed without a release
- Suites 51995551905, the ten, and 51998889942, the first reserve docker-py. It ran by the rule, because keystoneauth has 8 exceptions checked and 10 are wanted. docker-py has 60. Eleven suites are scored (p13/suite-score.md, p13/suite-disagreements.tsv is empty).
- S0: 11 of 11. S1: no fault of the plugin, no test differs, nothing stood still. S2: +0.5% in the median, +0.9% in the worst. S3: 1495 exceptions checked, 0 of 181 alarms false, 0 of 181 real faults missed.
- **S3 fails on its last line, "`fail` breaks its promise", 10 times.** All ten are the same thing: classes of `src.pytfe.errors` in python-tfe, which pickleproof calls classes of the project. The scorer expected "not of the project", because it knows the package only as `pytfe`.
  Some tests of python-tfe import it as `src.pytfe`, from the source folder. These are classes of the project, so what pickleproof says is right and the list of the scorer is wrong. The mark is not moved and the scorer is not changed in this round: S3 stays failed.
- **Round 12 gives no release: P7 could not be measured, and S3 failed by a fault of this benchmark.** No fault of pickleproof was found in it. That is not a pass: P5 and P7 have no result.
- What changes before the next round: the scorer learns the second name, the names under which a suite imports its own package are looked at before the round starts, and the protocol says beforehand what happens when a group of the draw is not full.
