# Proof of pickleproof, round 13, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 4 failed. Round 5 passed its gate and gave no release, because of a fault of the plugin. Round 6 gave no release, because pickleproof could take
the memory of a machine, and because S3 was not measured by a fault of this benchmark. Round 7 failed on P2, round 8 on P1(a), round 9 on S1 alone, round 10 on P7 alone, round 11 on P4 alone.
Round 12 gave no release: P7 could not be measured, because the classes that keep an object were in four projects only, and S3 failed by a fault of this benchmark. Its P5 has no result.
Nothing of them is counted again and nothing here changes them.

Tool: 4f3e5afe91f235b612d3737b0f9e3858706a4e44, the main branch of pickleproof and the same commit as in round 12. No fault was found in it there, so nothing was changed. The same commit in every part.
A change of the tool after a first look at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL13.md with its notes, and where that says so in the ones before it (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
What PROTOCOL13.md says that its round can not see is true of this round too: the pool of the packages uses the same made-up values as the check, and only the cases by hand can show a fault that they hide.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p14` tells them where the lists are.

## What changed in the benchmark since round 12
- The names under which the tests of a suite import its own package are looked at by `fit`, before the round and without pickleproof. A suite that uses a second name has it in p14/suites.json, and the scorer reads it there. This is the fault of S3 in round 12.
- The draw asks for more packages when a group is not full, by the rule below. This is what P7 of round 12 lacked.

## Packages (p14/choose14.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff (p14/chosen.json), and the 60 after them in three lots of 20 (p14/more1.json, more2.json, more3.json). All 120 were chosen in one walk down the list and are committed with this file.
Left out: every project that shares an import name with the 51, with the 60 of round 1 to 12 or with the 240, and every one whose suite was run in any part, or was run or tried for this round. "Related": a base class from any of the 1011 of before.
A score is made only from a download that has all 12 shards and all projects of its list. Anything made from less is void and is said to be.
If one project has more than half of the classes of the list, that is said openly. No mark changes for it.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20270105. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL6.md, with P7 counted as there.
After the cases are committed and built the pool runs once.

**When a group is not full.** If, when the whole list of a group has been gone through and judged, fewer classes than wanted stand in it (at most 2 of one project), the next lot runs with the same tool, only for the groups that are not full.
Its classes of that group are shuffled with the same seed and the name of the lot, and stand behind the ones of before. At most three lots, in the order of their numbers. If it is still not full, the mark fails as before.
A lot counts in no mark P0 to P4 and P6 of the 60. It is scored by itself with the same scorer, that score is published, and every disagreement is read. If P1(a) or P2 of a lot that ran fails by itself, there is no release either.
In a lot P1(a) and P2 have the numbers of the table, however few classes it has: with less than 50 real faults one miss is a failure. If there is no alarm or no real fault to count, that mark has no result there and is no failure, though the scorer prints FAIL.
P0 wants 30 complete projects, so the scorer prints FAIL for every lot of 20. That does not count.
A lot of which a shard or a project is missing is void and the same lot runs again, once the reason is named. It has to lie in the runner or the network. The next lot never stands in for it.
If a mark of the gate has failed on the 60, or P1(a) or P2 on a lot, no further lot runs: nothing can change the answer any more, and that is said.
Once p14/drawn.json is committed, no lot runs and no yes or no in p14/judged.tsv changes. A case that can not be built stays in the draw and is no success, as in PROTOCOL3.md.
Whether a lot runs hangs only on how many classes there are and on whether the library raises them itself, never on what the pool said. The yes or no is read from the source of the library, and `pick` does not show what the pool said.

## Suites (p14/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, none ever run with the plugin, none among the 1011 packages:
taskflow (6.5.0), novaclient (18.13.1), oslo.policy (6.0.1), praw (v8.0.3), in-toto (v3.1.0), bravado-core (v6.4.1), streamlink (8.6.3), python-liquid (v3.0.0), cattrs (v26.2.1), marshmallow (4.4.0).
Reserve, in this order: llm, pinject, py-evm, pyinfra, betamax, parglare, django-storages, hy, rodi, petl, wireup, rope, textfsm, imapclient, doit, confuse, ofxtools.
streamlink, python-liquid, cattrs and marshmallow were reserves of round 12, the last twelve of the list were reserves of round 11 and 12. None of them was needed there, so none was ever run with pickleproof.
The new ones stand in the order of the number of their own exceptions, and the first six that run without pickleproof were taken.
Tried and not taken, for reasons seen without pickleproof: conda (pip can not install it, `menuinst` is not on PyPI), stem (80 of its 760 tests need its own runner), oslo.messaging (36 of its 215 tests need the runner of its project, pytest does not give them their scenarios), ape (134 of its 1912 tests fail, nearly all because they need a node of `geth`, and one run takes 7.6 to 9.4 minutes).
Not tried: poetry (it shares its import name with poetry-core, which was seen), sphinx (wants Python 3.13), luigi and aiobotocore (want many services).
Not all tests are run. Of taskflow and novaclient only the unit tests, of praw `tests/unit` and `tests/integration`, of py-evm `tests/core` and `tests/database`, of pyinfra not the ones marked "end_to_end", of bravado-core not `tests/profiling`. Of python-liquid not one file whose data is another repository.
Single tests are left out because they fail without pickleproof too: 27 of taskflow and 20 of novaclient (they need the scenarios as above), three of llm, one of pinject, one of betamax, one each of imapclient and doit, two of cattrs, and one of bravado-core that passes only sometimes. in-toto runs with a pytest under 8.2, because five of its files can not be read by a newer one.
One test of marshmallow is left out because it has the time of day in its name and is a new test in every run. All of them stand by name in p14/suites.json. The choice was made before any run with pickleproof.
Two suites import their own package under two names, streamlink with streamlink_cli and pyinfra with pyinfra_cli. Both names are in p14/suites.json. `fit` saw no other strange name.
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

## 26 Dec 2026, before any run with pickleproof on the packages or the suites
- **`fit` (no pickleproof), three runs each: 51999840664, 52000527506 and 52001813852.** With the settings of p14/suites.json all twenty-seven run, no test fails, and none was different in the three runs, with those left out that are named above. The scorer wants these numbers within 2%.
- **Packages** (chosen by run 52000036901): the 60 are places 3096 to 3319 of the list, 919 classes that a reader of the source counts, at most 126 in one project (skypilot). The lots: places 3323 to 3393 (254 classes), 3407 to 3456 (409) and 3462 to 3516 (343).
  No list shares a name with another one, with anything seen before or with a suite.
- **The tool is 4f3e5afe91f235b612d3737b0f9e3858706a4e44.** The README is the same as in round 9 to 12, so A3 of round 9 stands for this round. It is from there, not measured again.
- The rule for a group that is not full and p3/draw3.py were read by a fresh reader that had not written them (Claude). What it found was mended before this file was committed (f99dfda): the draw refuses a download that is not whole or is of another commit, an `order` after a lot, a lot after the draw, and one class twice in a group.
  The draws of rounds 11 and 12 come out the same as before. The points of wording it found are in the text above.

## 26 Dec 2026: the round has started
Commit of the scripts and of this file: 3c75fd2. Tool: 4f3e5afe91f235b612d3737b0f9e3858706a4e44. Packages: run 52003695615. Suites: run 52003699173, the ten.
From here on neither the tool, nor the scripts, nor the marks change.

## 26 Dec 2026: the packages are scored, every mark of them passes, and the 50 are drawn
- 52003695615, all 12 shards, all 60 projects (p14/score.md, p14/disagreements.tsv). P0: 57 complete, 1 incomplete (fugue), 2 without a result (skl2onnx, pinecone-plugin-assistant), passes. P1(a): 0 of 130 alarms false. P2: 0 of 130 real faults missed, with the limit said above.
  P3: a fix for 124 of 129 crashes, all 124 work. P4: 14 of 872 not checked (1.6%), passes. P6: 3.3%, passes. No project has more than half of the classes.
- The 14 disagreements are read. All are "not checked", none is a wrong answer. Their constructors refuse the made-up values: dataclass-wizard 6, posthoganalytics 2, eventlet 2, crewai-cli, nab-project, nebius and lit 1 each. The pool could not build them either.
- The draw (p14/order.json, p14/judged.tsv, p14/drawn.json): 20, 20 and 10. All three groups are full from the 60, so no lot runs. Four classes were passed over because the library does not raise them itself; each stands with its reason in p14/judged.tsv.
- The suites 52003699173 are not opened before the 50 cases are committed.

## 26 Dec 2026: the 50 cases by hand are built
- The 50 cases were committed in 13c4cbe, before any of them was run and before the suites were opened. No pool run was made before this note.
- **The first build (52005298173) ended at the drawn class in all 50 cases.** No case was changed. The message of each one was laid beside the line of the source it should come from, and they agree.
- Three places in p14/judged.tsv were corrected while the cases were written, before any run. Both classes of gribapi/errors.py: line 386, not 387. _InvokeResponseException: activity_handler.py:520, because the one at 502 is caught in the same function.
  SourceConfigError: nab/config/assignments.py:101, because nab/_run.py:352 only prints the error and exits. No yes or no was changed.
- The pool now runs once.

## 26 Dec 2026: the cases by hand are scored, P7 fails, and with it round 13
- 52005660297, one run, all 50 answered (p14/score-hand.md). **P5 passes:** 20 of 20 crashes are real, 0 of 20 "fine" classes have a fault.
- **P7 FAILS: 6 of 10** hold an object in the attribute that pickleproof names, 8 are needed. **So round 13 gives no release, whatever the suites say.** The mark is not moved, no other raise site is taken for a class, and the cases are not run again.
- In all ten pickleproof gave no wrong answer about the exception itself. One of the ten, nebius RequestError, does not get back: it holds a status with a lock in it, and pickleproof had named that status. The other nine arrive.
- The four misses:
  - SourceConfigError, UnsupportedSdistError and BuildBackendError of the nab packages. pickleproof says `args` may hold a `DiagnosticMessage`. The library does pass one at some of its raise sites, but at the first one it passes a text. A `DiagnosticMessage` holds a text and a tuple, so it would also arrive.
  - SandboxResponseError of vercel-sandbox. pickleproof says `data` is an object whose `.id` is used. At the raise site it is a dict of plain values.
- The suites are finished and reported all the same.

## 26 Dec 2026: the suites are scored, every mark of them passes, and round 13 is closed without a release
- 52003699173, the ten suites, and 52005743975, the reserve llm (p14/suite-score.md, p14/suite-disagreements.tsv). llm ran because oslo.policy had 1 exception checked and the rule asks for 10. It gave 75, so no other reserve runs.
- S0: 11 of 11 suites ran in all arms. S1: no fault of the plugin, no test that stayed open. S2: +1.4% in the median suite, +3.1% at worst. S3: 0 of 240 alarms false, 0 of 240 real faults missed, `fail` kept its promise everywhere.
- One line is a disagreement, and it is right about the pool: one StreamlinkCLIError of streamlink of twelve arrives with another `message`. Its text falls back on `__context__`, which pickle does not send. The check said ok. It is no crash and counts in no mark.
- **Round 13 fails on P7 alone (6 of 10), so there is no release.** Every other mark of the gate passes.
- The cause of the fourth miss, read in the source after the scores. SandboxResponseError gets `data=result.session` at api_client.py:1493 and service.py:649, and `.id` is read from the same expression just before. That is all pickleproof saw. The type of it can be read from the annotations, and pickleproof did not follow them.
- What is mended next, in the tool: a class that only stores its annotated arguments counts as plain when each of them is, and the type of such an expression is followed through the annotations before its use is taken as a sign.
