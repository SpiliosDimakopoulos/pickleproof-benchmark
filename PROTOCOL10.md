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
