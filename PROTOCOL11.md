# Proof of pickleproof, round 10, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 4 failed. Round 5 passed its gate and gave no release, because of a fault of the plugin. Round 6 gave no release, because pickleproof could take
the memory of a machine, and because S3 was not measured by a fault of this benchmark. Round 7 failed on P2, round 8 on P1(a). Round 9 failed on S1 alone: one run of the suite of pexpect stood still, by a race in a test of pexpect
that also stands still without pickleproof. Nothing of them is counted again and nothing here changes them.

Tool: one commit of the main branch of pickleproof, written in the notes at the end before the first run with it. The same commit in every part. A change of the tool after a first look
at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL10.md, and where that says so in the ones before it (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p11` tells them where the lists are.

## What is new: a run of a suite that stands still
**This rule comes from round 9, and it is in our favour:** with it, round 9 might have passed S1. It is written before any run of this round, and it does not change round 9.
Until now every run that reached its limit made the suite incomplete, and S1 failed, also when the suite does the same without pickleproof.

A run of a whole suite stands still when it reaches its limit. That limit is 5 times the longest run of that suite that ended, and at least 15 minutes (10 times and 30 minutes for `fail`), and never more than in the rounds before.
1. The test where it stood is written down: the one that had begun and not ended.
2. If it was a run without pickleproof, it is "also without it". If it was a run with pickleproof, the file of that test is run alone, 10 times in that arm and 10 times without pickleproof, in turn.
   If that shows too little, up to 30 and 30. A repeat has a limit of 1.5 times the longest whole run that ended, at least 2 minutes.
3. What the repeats say:

| Stood still in the repeats | Word | What follows |
|---|---|---|
| without pickleproof at least as often as with it | also without it | the whole run is made once more |
| without it too, but more often with it, and that can be chance (Fisher's test, as for tests that differ) | open | the whole run is made once more, and it counts as one open test of the 5 that S1 allows |
| more often with it, and that is not chance (below 0.01) | fault of the plugin | S1 fails |
| only with it, but not often enough to be sure | only with it | S1 fails |
| never | did not come back | S1 fails |
| fewer than 10 times each, or the file is not known | not repeated 10 times, not known where | S1 fails |

4. The new run takes the place of the first in all counts. If it stands still too, S1 fails. The tests that had ended in the first run are still compared.
5. Every run that stood still is in the score with its place, its counts and its word, whatever the word is.

What this rule cannot see: a plugin that makes a race of a suite only a little more likely. 30 and 30 runs show a difference like 1 against 9, not 1 against 4. Such a case is called open and is listed.

A suite that ends in one arm by a signal or a lost runner, and not without pickleproof, is a finding about pickleproof until something else is shown, as before. No reserve takes its place then.

## Packages (p11/choose11.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff. Left out: every project that shares an import name with the 51, with the 60 of round 1 to 9 or with the 240, and every one
whose suite was run in any part, or was run or tried for this round. "Related": a base class from any of the 831 of before.
A score is made only from a download that has all 12 shards and all 60 projects. Anything made from less is void and is said to be.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20270102. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL6.md, with P7 counted as there.
After the cases are committed and built the pool runs once.

## Suites (p11/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, none ever run with the plugin, none among the 831 packages:
dishka, sqlite-utils, nornir, python-chess, schwifty, sismic, jsons, eliot, lagom, ncclient.
Reserve, in this order: schematics, rodi, petl, wireup, rope, textfsm, IMAPClient, doit, confuse, ofxtools.
Tried and not taken, for reasons seen without pickleproof: TatSu (does not start from its tag), quart (needs Python 3.13), ZODB (pytest finds only a small part of its tests).
Left out before the start: one test each of lagom, jsons, IMAPClient and doit and two of nornir, which fail without pickleproof too.
Round 9 needed all of its reserve and got just the 8 suites with 10 exceptions that S3 needs. So this time there are ten in reserve, and the suites were chosen by reading
for the number of their own classes that their tests expect (p11/look11.py). That makes S3 easier to measure, not easier to pass.
A reserve runs, in the order of the list, only when a suite has fewer than 10 exceptions checked, or cannot be run on that day for a reason that is also there without pickleproof.
`fit` was run three times for each, without pickleproof, so that a suite that fails or stands still by itself is seen before the start. A test that was not the same in the three runs is named in the notes.

## A newcomer
As in round 9, with the README of the commit as the page and a fresh agent. If the README and what it says of the tool are the same as in round 9, that result stands for this round and is said to be from there.

## Marks
P0 to P7, S0 to S3 and A3 with the numbers of the table in PROTOCOL3.md. Not one is moved.
Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)

## 25 Dec 2026, before any run with pickleproof on the packages or the twenty suites
- **`fit` (no pickleproof), three runs each: 51767231009, 51767603842, 51767952655 and 51768101672.** With the settings of p11/suites.json all twenty run, no test fails, and no test was different in the three runs.
  Tests, with the skipped: dishka 519, sqlite-utils 1905, nornir 130, python-chess 289, schwifty 1516, sismic 350, jsons 238, eliot 445, lagom 241, ncclient 316;
  reserve: schematics 503, rodi 196, petl 1889, wireup 455, rope 2196, textfsm 113, IMAPClient 296, doit 890, confuse 306, ofxtools 4053. The scorer wants these numbers within 2%.
- **Packages** (p11/chosen.json, chosen by run 51767255360): 60 projects, places 2344 to 2606 of the list, 947 classes that a reader of the source counts. None shares a name with anything seen before or with a suite.
- **The tool of this round is 03d3dba8b4f31d7bcd6cd3bfcdf9bad0a6910da1**, the same as in round 9, unless a last reading of it finds a fault before the start. Then the new commit is written here first.
- **Three faults of the new rule's script were found by a second reading and mended before the start (a5204e3).** Each could have hidden a suite that stands still because of pickleproof:
  - Tests that differ are repeated too. When such a repeat stood still, the test in it was counted as "passed", and nothing was said. Now it counts as "stood still", and a test that the repeat did not reach has no outcome.
    The place is judged with the words of the table above, and only "also without it" and "open" do not fail S1. "Open" counts among the 5.
  - When a repeat stood still at another test of the same file, it counted as the same place. Now only the same test counts. The other places of the file are judged on their own, by the same table.
  - A second run that stood still at another test of the same file got the word of the first. Now it has its own repeats.
- Two smaller ones: a run without pickleproof that stands still before the first test no longer fails for the reason that no plugin was seen in it, and the second run that stands still is in the score with its place too.
- **A fault of the repeats, found while the rule was tried:** the ids of a suite with its own top folder (doit) do not say the whole path, so its repeats would not have found the file. "Not there" on both sides would then have read as "also without it", in our favour.
  Now the file is found, and "the repeats did not run it" fails S1. In rounds 3 to 9 it did no harm: repeats were made in round 9 only, 3 times with and 3 without for one file of pexpect, and that file was found.

## 25 Dec 2026, later: a fault of the tool is mended before the start, and the rule is tried
- **The tool of this round is now e419d6637b51dd0b4b290b27aff977b3402a7845**, in place of 03d3dba. No package and no suite of this round has been run with either.
- **The fault:** with a `tests/pytest.ini` or a `tests/pyproject.toml` pytest takes `tests/` as its root. The plugin then called the project's own classes a dependency's, and `fail` did not fail for them.
  It was seen on the made-up suite of p11/seen. doit, a reserve of this round, is laid out in the same way; dropping it would only have hidden the fault. Now the plugin looks for the project above such a root.
  A reader that had not written the change (Claude) found one layout that it made worse, a repository that is itself named `test`. That was mended too, before the commit above. The README is the same, so A3 of round 9 stands.
- **The rule for a suite that stands still, tried on p11/seen, came out as planned in all six.** The first four with 03d3dba (51769162416), the last two with e419d66 (51810748935):
  - stand-plugin (10 of 10 with the plugin, 0 of 10 without), stand-repeat (the same) and stand-once (0 of 30, 0 of 30) fail S1. pexpect as it is passes.
  - stand-both passes S1 as "also without it" (5 of 10, 5 of 10), and with e419d66 its class is the project's and the promise of `fail` is kept. With 03d3dba it was not.
  - pexpect-race, with the race of round 9 made more likely, passes as "also without it" (2 of 10, 2 of 10). Two runs of it before said nothing: in one it stood still every time, in the other (51809309485) never.
- Last development checks with e419d66, all on seen code, so they prove nothing about new code. The 60 packages of round 7 (51810769874, 1483 classes) and of round 8 (51810839260, 1595 classes): no answer of the pool differs from before.
  The words of pickleproof differ for two classes of oci: the one that goes between "fine" and "depends on what it carries" from run to run, and one where another argument is listed as open. The suites cookiecutter and platformdirs (51810752834): no fault, nothing changed by the plugin, 64 exceptions compared, as before.

## 26 Dec 2026, before any run with pickleproof on the packages or the suites of this round: the last reading, and what was mended
- **The last reading was made by Claude, not by Codex.** Two fresh Claude agents that had not seen the work read it, one the tool (`e289e5e..e419d66` of `src`), one the rule (p3/suites.py, p3/suite_score3.py and this file).
  Claude also wrote the tool and the rule, so this is not the reading by an AI of another family that was meant. Codex had no quota left, and the owner decided not to wait for it.
- **The rule: eight holes in the scripts, nearly all in our favour, mended before the start.** Every change makes S1 harder to pass. No mark is moved.
  - A suite of the round that left no result was not noticed. Now it is incomplete and fails S1. So do results that are not of one commit, and a script that stopped before its end.
  - A test that changes only in the `fail` run was not seen. Now `fail` counts like `report` and `off`: the test is repeated in that arm, and the same words and the same limit of 5 apply.
    In 28 seen suites (rounds 8 and 9 and the trials) there was no such test, except in litestar, whose `fail` run stood still.
  - A repeat that ended by a signal or without tests was read as "absent" or as nothing. Now that file has no repeats that count, and S1 fails.
  - **A repeat that proves nothing:** when the file alone shows the difference, or stands still, in every repeat without pickleproof, while no whole run without it ever did, the word is "the repeats say nothing", and S1 fails.
    By the table above it would have been "also without it".
  - A place that stood still in the 3 and 3 runs of the whole suite was judged by them. The table asks for 10, so now S1 fails.
  - Several open places in one file counted as one of the 5. Now each counts.
  - Another exit code was accepted when any test of the suite was left out. Now a test of that very run has to explain it. The exit code of pytest before `fail` changes it is looked at too.
  - The whole job has a limit of 320 minutes of its own, so that the results are kept. A run cut by it did not stand still; the suite is incomplete.
  - A reserve that had to run and did not, or left no result, was not noticed. Now it is incomplete and fails S1. (Found when the same reader read the mended scripts.)
- **Said more exactly, where the text above can be read in two ways:** a reserve takes the place of a suite only when the suite cannot be installed, or its first run, without pickleproof, ends with another exit code than 0 or 1 or with
  a number of tests that is more than 2% off. The script then stops before any run with pickleproof, and the suite is named. A suite that stands still twice fails S1 by rule 4, also without pickleproof. All other suites that were run count.
- **The tool: four faults, mended before the start.** None came with the last changes.
  - A test that loads a module again leaves old copies of its classes behind. Pickle cannot find them, and `fail` blamed the project. Now the plugin does not show them, unless the file itself has two classes of that name.
    The comparison with the pool lists them as hidden, like the mocks.
  - Classes in the installed tests of the project were called the project's, and other packages of a shared namespace such as `google` too.
  - The command searched all installed distributions even when no import had failed.
  - Left for after the round, because they give at most a wrong warning or need rare conditions: the list of modules that only the main thread can import when time runs out; projects named only in setup.cfg or setup.py and tested as an installed copy;
    helpers in folders such as `integration_tests`; the end of the child after Ctrl-C.
- The README of the tool is the same, so A3 of round 9 stands. The new commit of the tool and the checks on seen code follow below.

## 26 Dec 2026, later: the tool of the round, and the last checks on seen code
- **The tool of this round is 83214b7f2ded723f2932c9feaae8340c2081aeb1**, the merge of ac4fb7f (PR 14 of pickleproof, 12 of 12 checks) into its main branch. It replaces e419d66. Its `src` and its README are the same as those of ac4fb7f, and the README is the same as in round 9, so A3 stands.
- The checks below ran with ac4fb7f, all on seen code, so they prove nothing about new code.
  - The 60 packages of round 7 (51880150235, 1483 classes) and of round 8 (51880156554, 1595 classes): no answer of the pool differs. The words of pickleproof differ for two classes of oci in round 7, the same project as in the check before: one goes from "fine" to
    "depends on what it carries", and one argument is no longer listed as open in the other. In round 8 nothing differs.
  - The suites cookiecutter and platformdirs (51880144394): no fault, nothing changed by the plugin, 64 exceptions compared, as before.
  - The rule for a suite that stands still (51880138408) came out as planned in all six. stand-plugin, stand-once and stand-repeat fail S1. pexpect (256 tests, 23 exceptions) and stand-both pass.
    pexpect-race stood still in three runs, with the words "also without it" and one time "open" (5 of 30 with, 1 of 30 without), and passes with 1 of the 5 open places.
- The round starts with the commit of this note. From here neither the tool, nor the scripts, nor the marks change.

## 26 Dec 2026: the round has started
Both with 83214b7 and the scripts of 6a3cbac: packages 51890062933, the ten suites 51890079593. The suites are not opened before the 50 cases by hand are committed.

## 26 Dec 2026: the packages are scored, and every mark passes
- 51890062933, all 12 shards, all 60 projects (p11/score.md, p11/disagreements.tsv). P0: 58 complete. P1(a): 0 of 180 alarms false. P2: 0 of 180 real faults missed. P3: a fix for 164 of 178 crashes, and all 165 offered fixes work (the 165th is of a class that cannot be sent). P4: 5 of 1017 not checked. P6: 2.5%.
- Not complete: comfy-kitchen cannot be imported without torch, which its wheel does not ask for. ibm-db has a module `testfunctions` that wants a module `config` it does not bring; the 10 classes of its other modules were checked.
- The 6 lines of p11/disagreements.tsv: five classes that pickleproof could not build and says so, and one of vllm that the pool could not answer, because the module can only be imported after vllm has changed the import path. No answer of pickleproof disagrees with the pool.

## 26 Dec 2026: the cases are written, then the suites are opened
- The 50 cases by hand were committed in 9fd4892, before any of them was run and before the suites were opened. A first start of the build (51893641891) went out on the commit before it, without cases, and failed at once; it built nothing. The build is 51893725544.
- The ten suites (51890079593) all ran. No test differs in any arm, none stood still, 0 of 209 alarms are false and no fault was missed.
- nornir has 7 exceptions checked, fewer than 10. So the first reserve runs, as the rule above says: schematics, 51893841817, with the same commit of pickleproof and unchanged scripts. All eleven will count.

## 26 Dec 2026: the cases are built, and what has to be said about them before the pool runs
- No pool run was made before this note. The first build (51893725544) ended at the drawn class in 46 of 50 cases, the second (51894470271) in 49. The others were faults of the cases, mended so that they reach their line, and for nothing else:
  - lark AccessTokenException, twice: a wrong way to the class Config, then the address of the server given in the wrong field.
  - lark EventException: at line 139 of dispatcher_handler.py, the site first drawn, the library keeps the exception to itself. The case takes the same raise at line 199, the way of its websocket client.
  - mini-racer: the engine was closed before the answer came. ibis DuplicateUDFError: a package was missing in p11/needs.json.
- The class APIError of modelscope-hub is raised by raise_for_status, because `response`, the attribute P7 looks at, is filled one step later at _legacy_api.py:328. At the site first drawn (_legacy_api.py:1050) it is never filled, so there it would not count. This is the rule of round 6, and it helps us in this one case.
- Parts of the library were replaced by stand-ins in the cases of: ibis DuplicateUDFError (the list of functions of a server), mss (an object made without a screen), marimo MarimoRescheduleError (the value that could not be stored). The reply of the server in the case of pysmb is made by hand.
  The class is still raised by the library's own line.
- bibtexparser ParserStateException: the library calls the site an internal error, and no input is known that leads there. The case calls the inner method by itself.
- For P7 we expect misses, and bend nothing for them: `reason` of JSPromiseError is always text, `cells_to_rerun` of MarimoRescheduleError is a set of texts, and MatchFailureError probably keeps only text in `args`. With three misses P7 fails, for 8 of 10 are needed.

- The third build (51895202349) ended at the drawn class in all 50 cases. **The one pool run is 51895819035**, with 83214b7 and the cases of 5074ec2.

## 26 Dec 2026: the cases by hand are scored, P7 fails, and with it round 10
- 51895819035, all 50 answered (p11/score-hand.md). **P5 passes:** 20 of 20 crashes are real, 1 of 20 "fine" classes has a fault (at most 2). **P7 FAILS: 7 of 10** hold an object in the attribute that pickleproof names, 8 are needed.
- **The gate: P0, P1(a), P2, P4, P5, P6, S0, S1, S3 and A3 pass, P7 fails. Round 10 has failed and gives no release.** The mark is not moved and the cases are not run again.
- The three misses of P7. In all three the exception itself arrives, but the attribute that pickleproof names holds no object:
  - marimo MarimoRescheduleError: `cells_to_rerun` is a set of CellId_t, and that is `NewType("CellId_t", str)`. pickleproof took the new name for a class. A plain fault of the tool.
  - mini-racer JSPromiseError: `reason` may be many things by its annotation, objects too, but the only call in the package passes text. pickleproof did not follow the variable.
  - onnxscript MatchFailureError: it does hold the Value, in `failure_sources`, but pickleproof named `args`, which holds only the reason. The warning is right and the name is wrong. Counted by any attribute it would be 8 of 10; the mark asks for the named one, so it counts as a miss.
- The one of modelscope-hub counts only where `response` is filled, as said above. At the very first site P7 would be 6 of 10.
- The "fine" class with a fault: ibis MissingReturnAnnotationError says `func_name: str`, but the library passes the function itself. Pickle cannot send that function, because its name is not bound yet, so an AttributeError arrives. pickleproof believed the annotation.
- Two "fine" classes of pynamodb arrive changed, in `cause`. That is no fault by the rule of P5, and the check of the tool says "changed" too. blosc2 HDF5GroupError fails already in the worker, as it holds a lock; pickleproof lists it as a failure.
