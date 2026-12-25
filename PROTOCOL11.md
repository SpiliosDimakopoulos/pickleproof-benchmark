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
