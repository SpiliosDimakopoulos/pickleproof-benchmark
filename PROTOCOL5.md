# Proof of pickleproof, round 4, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 3 (PROTOCOL2.md to PROTOCOL4.md) are closed and failed; nothing of them is counted again and nothing here changes them.

Tool: one commit of the main branch of pickleproof, written in the notes at the end before the first run with it. The same commit in every part. A change of the tool after a first look
at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL4.md, and where that says so in PROTOCOL3.md and PROTOCOL2.md (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p5` tells them where the lists are.

What was learned in round 3, and is different now. Each line was decided after its data was seen; that is why it counts only for code not seen yet.
- The tool reads folders without `__init__.py`, and names an exception of the package that is kept in another one and cannot travel itself, also when the constructor says `msg: str` and a call passes an exception.
- The pool script takes an exception as the same class if it has the same name or is the very same class. Before, it looked at names only, and called it "replaced" when a class had been renamed (beartype).
- The pool script says which import failed when a class cannot be looked up in the worker.

## Packages (p5/choose5.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff. Left out: every project that shares an import name with the 51 or with the 60 of round 1, 2 or 3, and every one
whose suite was run in any part or is run now. "Related": a base class from any of the 231 of before.
A score is made only from a download that has all 12 shards and all 60 projects. Anything made from less is void and is said to be.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20261227. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL4.md for what is passed over.
- "Raised by the library itself" means exactly the drawn class, by identity. If a package holds a second copy of a module and only the class of the copy is raised, the drawn one is passed over, with its place.
- "constructor" stays allowed: the case raises the class with what the site passes. Every such case is marked in the score, with the reason why the site itself could not be reached.
- An exception that the library always turns into another one inside, so that no caller can meet it, still counts as raised. The case calls the step that raises it.
- P7 is counted as in PROTOCOL4.md: the first site that can be built and that fills a named attribute. The number for the very first site is reported beside it.
- After the cases are committed and built the pool runs once.

## Suites (p5/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, chosen for being different in kind and by the number of `raises` in their tests, none ever run with the plugin, none among the 231 packages:
wtforms, bitstring, xmlschema, eth-abi, zeep, pymodbus, icalendar, tox, pyrsistent, mongomock.
Reserve, in this order: arrow, schema, transitions, boltons.
arrow and schema were reserves of round 3: only `fit` was run, without pickleproof.

## A newcomer
As in round 3, with the README of the commit as the page and a fresh agent.

## Marks
P0 to P7, S0 to S3 and A3 with the numbers of the table in PROTOCOL3.md. Not one is moved.
Gate: P0, P1(a), P2, P4, P5, P6, P7, S0, S1, S3, A3. P1(b), P3 and S2 are reported as they fall. Every disagreement is read by hand and explained, whatever the marks say.
If a mark of the gate fails: no release, we say so, fix, and prove again on fresh packages and suites.

# Notes (nothing above is changed)

## 24 Dec 2026, before any run with pickleproof on the packages or the ten suites
- `fit` (51609634062, second try 51610793574; no pickleproof): six of the ten and boltons ran at once. bitstring wanted pytest-benchmark, pyrsistent typing_extensions, tox argcomplete, mongomock the variable
  NO_LOCAL_MONGO (`env` in suites.json, new in p3/suites.py), and of the reserves transitions wanted pycodestyle. tox was still running its second try when this was committed.
- Tests that fail without pickleproof, counted by their outcome like all others: wtforms 2 and bitstring 2 (newer versions of babel and gfloat), mongomock 5 (its pymongo),
  pymodbus 38 (its examples look for certificates in a folder named pymodbus, ours is `src`).
- p5/chosen.json is the untouched result of p5-choose (51611806131, no pickleproof in it): 60 projects. Checked: no project and no import name of it is in the lists of rounds 1 to 3 or among the suites of any round.
- tox runs at its second try (51610793574): 6163 tests, 148 of them fail without pickleproof (looked at a sample: tox sees that it runs on CI and adds a `freeze` step, which its own tests do not expect). They are counted by their
  outcome like all others. No reserve is needed: the ten stand as written above.
- **The tool of this round is e61402c0f04d14e66f5561bd0476e0c08411411e** of main (merge of PR 5, same files as c970a1e).
- Last development checks with c970a1e, on the 180 seen packages, all complete downloads (51610873404, 51610890896, 51610911908 with shard 10 from 51611681493): 0 of 634 false alarms, 0 of 634 missed, 51 of 3771 not checked, P6 11.6%, 4.3% and 2.8%.
  The faults of litellm that round 3 missed are all found now. These packages were seen, so this proves nothing about new code; that is what this round is for.

## 24 Dec 2026, the runs could not start
- 51616219987 (packages) and 51616226686 (suites) were refused by GitHub before any job began: the free Actions minutes of the month are used up, and the budget for more is 0. The same for 51616219987's repeat with one shard, a test of the starter.
  Nothing ran, so no result exists and none was seen. They are started again, with the same lists, when the minutes come back (1 January 2027) or the budget is opened.
- A3 does not need GitHub and was done now: it passes (p5/a3/result.md).
- Until the first look at a result the tool may still be changed by what the second opinion (Codex, 27 December) finds. Then the new commit is written here before the run, the seen packages are run again first, and A3 is repeated.

## 24 Dec 2026, evening: round 4 runs in the public repository
- With the owner's yes, the protocols, scripts, lists and scores are public in github.com/SpiliosDimakopoulos/pickleproof-benchmark, where Actions minutes are free. Scripts and lists are the same files as in the private repository.
- **Started there with e61402c, before any result: packages 51652991520, suites 51653052567.** The refused runs above stay void. The Codex review (27 December) now comes after the first look, so what it finds is for after this round.

## 24 Dec 2026, night: both runs are void, the public copy lacked a1/pool
- When the scripts were copied to the public repository, the folder a1/pool was left out. Every one of the 60 packages and of the ten suites stopped at the missing file (`a1/pool/probe.py`, `a1/pool/a1b_pool.py`),
  before pickleproof was called: read in the logs of all 22 jobs of 51652991520 and 51653052567. So no result exists and none was seen. The folder is added, unchanged, and both are started again with the same lists and the same commit e61402c.
- **Started again, before any result: packages 51653899963, suites 51653905788.**

## 24 Dec 2026, night: the packages are scored
- 51653899963, a download with all 12 shards and all 60 projects, all with e61402c. Score in p5/score.md, the draw in p5/order.json, made at once and before anything was judged.
- **P2 FAILS: 15 of 625 real faults missed (2.4%, the mark is 2%). By the gate there is no release from this round.** P0, P1, P3, P4 and P6 pass (0 of 610 false alarms). The remaining parts are run and reported all the same.
- All 15 are classes of moto that the tool calls "not checked": 14 in moto.glue, 1 in moto.cloudformation. These two do not import, because the optional pyparsing and openapi_spec_validator are not installed. The mark counts "not checked" as missed, and that stays.
- django has no result: the command stopped at one of its modules and ended with exit code 2.

## 24 Dec 2026, night: by hand, and the suites
- By hand: P5 and P7 pass, one pool run, 51661791606 (p5/score-hand.md).
- Suites 51653905788: nine of the ten ended well. The job of tox was ended by its runner ("The runner has received a shutdown signal", exit code 143) in the first arm with pickleproof on, after two arms without it.
  It is run again once, alone, with the same commit and lists (second attempt of the same run). If it ends at the same place again, that is a finding about pickleproof. No result of the suites was looked at before this was written.

## 24 Dec 2026, night: the suites, and round 4 is closed
- **tox died again at the same place in its second attempt. It is a fault of pickleproof**, found and explained in p5/disagreements.md: a test that replaces `os.path.realpath` can send the plugin into an endless loop that eats all memory.
- The other nine: p5/suite-score.md, made from the nine that ended. 0 false alarms and 0 missed of 107 real faults, no outcome changed. The script counts only what came back, so its "pass" for S1 is not the result of the round:
  **S1 FAILS, 1 of 10 suites was ended by the plugin.** S0 (9 of 10), S2 and S3 pass.
- **Round 4 failed on P2 and on S1.** The tool of round 5 has the same fault of the plugin; it was found after round 5 had started, and that round is finished with the tool as it is.
