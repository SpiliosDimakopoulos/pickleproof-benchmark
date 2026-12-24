# Proof of pickleproof, round 5, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 4 (PROTOCOL2.md to PROTOCOL5.md) failed; nothing of them is counted again and nothing here changes them.

Tool: one commit of the main branch of pickleproof, written in the notes at the end before the first run with it. The same commit in every part. A change of the tool after a first look
at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL5.md, and where that says so in the ones before it (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p6` tells them where the lists are.

What was learned in round 4, and is different now. Each line was decided after its data was seen; that is why it counts only for code not seen yet.
- The tool checks a class whose own module loaded, also when the package around it failed to import afterwards (moto). Before, such a class was "not checked".
- The tool does not ask an object of the package for its `__class__`, which runs code of a lazy object (django), and an error in one module does not end the command.
- The pool scripts find a class the same way: if the import of its module fails, they look at what is loaded already. Without that they could not say whether such a class breaks the pool.
- "Not checked" still counts as missed when the class has a real fault.

## Packages (p6/choose6.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff. Left out: every project that shares an import name with the 51 or with the 60 of round 1, 2, 3 or 4, and every one
whose suite was run in any part or is run now. "Related": a base class from any of the 291 of before.
A score is made only from a download that has all 12 shards and all 60 projects. Anything made from less is void and is said to be.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20261228. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL5.md, with P7 counted as there.
After the cases are committed and built the pool runs once.

## Suites (p6/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, chosen for being different in kind and by the number of `raises` in their tests, none ever run with the plugin, none among the 291 packages:
mashumaro, python-box, cbor2, asyncssh, dynaconf, python-jose, textx, webargs, transitions, boltons.
Reserve, in this order: arrow, schema, dacite, itsdangerous.
transitions, boltons, arrow and schema were reserves of round 4: only `fit` was run, without pickleproof.

## A newcomer
As in round 4, with the README of the commit as the page and a fresh agent.

## Marks
P0 to P7, S0 to S3 and A3 with the numbers of the table in PROTOCOL3.md. Not one is moved.
Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)

## 24 Dec 2026, before any run with pickleproof on the packages or the ten suites
- `fit` (no pickleproof), 51665533441: eight of the ten and the reserves dacite and itsdangerous ran at once. Mended after that: python-jose had another tag (51665994342), dynaconf has one test file that wants a library which is
  not on PyPI, left out with `--ignore` (51665994342, then 51666288450), textx has two test files that import memory_profiler (51666545297). No reserve is needed: the ten stand as written above.
- Tests that fail without pickleproof, counted by their outcome like all others: asyncssh 8 (aiofiles and ifaddr are not installed), python-jose 1, webargs 1, textx 27 (among them those of commands that its own
  test projects would add). mashumaro, python-box, cbor2, dynaconf, transitions and boltons have none.
- p6/chosen.json is the untouched result of p6-choose (51665528468, no pickleproof in it): 60 projects, 913 classes. Checked: no project and no import name of it is in the lists of rounds 1 to 4 or among the suites of any round.
- **The tool of this round is e289e5ef781e82dcc90d40484c356db81ed88cf5** of main.
- Last development checks, on the 240 seen packages, all complete downloads, with f9b8968 (the same files in `src` as e289e5e): 51664152733, 51664167164, 51664181417, 51664195519. On the 60 of round 4: 0 of 650 false alarms, 0 of 650 missed, the classes
  of moto that round 4 missed are all found and django has a result. In rounds 1 to 3 four classes of sqlalchemy.ext.asyncio are checked now that were not before, and nothing else differs. These packages were seen, so this proves nothing about new code.
- A3 was done with e289e5e: it passes at the first try (p6/a3/result.md).
- **Started with e289e5e, before any result: packages 51666749621, suites 51666750265.**

## 24 Dec 2026, night: the packages are scored
- 51666749621, a download with all 12 shards and all 60 projects, all with e289e5e. Score in p6/score.md, the draw in p6/order.json, made at once and before anything was judged.
- P0, P1, P2, P4 and P6 pass: 0 of 108 false alarms, 1 of 109 real faults missed (0.9%, the mark is 2%), 18 of 881 not checked. **P3 fails in one half: a fix is offered for 95 of 107 crashes (88.8%).** P3 is not in the gate; it is reported as it falls.
- soundfile is counted as incomplete. The rest is read by hand in p6/disagreements.md.
- The draw is judged from the sources (p6/judged.tsv, p6/drawn.json): 20, 20 and 10 classes, 9 passed over, each with its reason. No case was written before this and no result of the suites was looked at.

## 24 Dec 2026, night: a fault of the plugin is known
- The suite tox of round 4 showed a fault that e289e5e still has: a test that replaces `os.path.realpath` can send the plugin into an endless loop that eats all memory (p5/disagreements.md). It was found while this round ran and before any result of its suites was looked at.
- **So there is no release from this round, whatever its marks say.** It is finished with the tool unchanged. The fix is made beside it, and round 6 proves the mended tool on fresh packages and suites.
- By hand: the 50 cases were built three times without a pool. Two did not reach their line at first (strands, mlflow); mlflow was corrected once more because it stopped at an earlier line with the same class. No pool has run yet.

## 24 Dec 2026, night: round 5 is over
- By hand: a fourth build was needed for mlflow (51670816371, read before the pool: all 50 stop at their own line). Then one pool run, 51671059594. **P5 passes (20 of 20, 0 of 20), P7 passes at its limit (8 of 10; 7 of 10 at the very first site).**
- Suites, 51666750265: S0, S1, S2 and S3 pass. 0 false alarms and 0 missed of 149 real faults, no outcome changed, 2.9% extra time in the median.
- The number of tests of each suite (`fit` in p6/suites.json) was filled in after the run: it had been forgotten, and the score script asks for it. The numbers are those of the `fit` runs named above, made before the first run with pickleproof.
- Every disagreement is read in p6/disagreements.md.
- **Every mark of the gate passes, and there is still no release from this round**, because of the fault of the plugin named above. The mended plugin ends the part of tox that ate all memory (51671017060). Round 6 proves it on fresh packages and suites.
