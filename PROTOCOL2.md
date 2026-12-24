# Proof of pickleproof 0.1.0 on code it has never seen

Written before any run. The date of this file is the date of its commit on GitHub. Changes after the first run
go in a dated section at the end, never in the text above it.

Tool: `pickleproof==0.1.0` from PyPI, wheel sha256 d89e0410...b632e701 (checked by pip `--require-hashes`), unchanged.
Selection, scoring (`score.py`) and the by-hand draw (`draw.py`) are scripts, committed before the run whose data they read. The results hold for the projects
that can be chosen by the rules below, not for all of PyPI. Rates are pooled over classes, not averaged over projects. A mark with nothing to count, or whose
sample is not complete, is not passed. What the real pool could not answer (worker does not start, unexplained timeout) counts on neither side and is listed.
Everything runs on GitHub runners (ubuntu-24.04, Python 3.12), read-only token, no secrets.
The workflows are tried only on packages the tool was built on (groq, click). A run is repeated only when the runner
or the network failed, and both runs are named. Results after a fix of the tool go beside the first ones.

## A1. Fresh packages
Choice, by `a1/choose.py`, no hand in it: `top-pypi.json` (hugovk, 1 Dec 2026) from rank 1 down.
- Left out: a project with an import name equal to, a dotted parent of, or a dotted child of one of the 51 names in packages.txt and packages-heldout.txt.
- Needs a wheel for Linux x86-64 on 3.12, and at least 3 exception classes counted in its source with `ast` (a class whose base is
  named ...Error, ...Exception or ...Warning, outside tests, examples and vendored code). The count does not look at whether they would pickle.
- Version: the newest one that is not a pre-release or yanked and was uploaded before 24 Dec 2026 00:00 UTC. A pure wheel first, else the one pip picks.
- Import names: the outermost folders with an `__init__.py` and single modules in the wheel.
  Names of tests, examples and vendored code are left out, by the same pattern the tool uses for modules.
- Left out: a project whose import names all belong to ones already chosen (psycopg2 and psycopg2-binary are one package).
- The first 60 that qualify. Each gets its own environment with its normal dependencies, no extras.
- A project that does not install, or whose scan is cut or stops, stays in the list as "no result" or "incomplete". It is not replaced.

Runs, for each: (a) the command as a user runs it, `pickleproof NAME --json`; (b) `a1_pool.py`, made from `benchmark/run.py` of tag v0.1.0: every class
raised in a real ProcessPoolExecutor (spawn) and compared without the tool's own comparison. Two changes to it: all classes are tried without a fix before any fix is
applied, because an immutable-class fix stays in the parent process; and each way of building the class is a row of its own, with "could not be built" apart from "the worker failed".
"Equal" is run.py's description: type, text, args and attributes, where objects that are not plain values only need the same type.
(c) the exception classes that `ast` counts in the wheel and the tool does not list: number and reason (module not imported, not a real exception, skipped by name, missed).
Classes with a base class from one of the 51 packages are counted, and also shown apart as "related".

Words:
- real fault: the pool breaks or hangs, or another exception arrives.
- false alarm: the tool says crash or cannot be sent, the pool delivers the same exception (equal or changed). (b) counts the check alone,
  (a) counts what is left after the command's own pool. Only (a) can turn a CI red.
- missed: the pool has a real fault and the tool did not say crash or cannot be sent, "not checked" included. Out of all real faults the pool found.
- fixes that work: arrives equal with the fix, out of all classes where a fix is offered; and offered out of all crashes.
- not checked: the tool could not create it, or it is a real exception class of (c) in a module that does import. Classes in modules that do not import are listed apart.

How the scripts count (written with them, before any run):
- The worst result over the ways of building a class is its result. A hang counts only if it happens again in a new pool, otherwise it is "no answer".
- "Missed" looks at both (a) and (b): a real fault that either of them does not report is missed. The missed classes of (c) are raised in the pool too.
- A project is complete when every scan of (a) and (b) ended by itself with exit code 0 or 1 and without a cut, and the pool run reached its end. The classes of
  incomplete projects count in all rates; projects without any result only in P0.
- A false alarm rate is taken over the alarms the pool could answer; the others are counted beside it. A class whose pool run was cut off has "no answer".
- The exception that is raised is the object that was described before. Every offered fix is tried alone.
- The limit of 2 per package holds for the 40 classes of the draw together.
- A project whose result the runner lost is named, and P0 fails until it is run again.
- A constructor "of their own in the package" is the first `__init__` or `__new__` in the MRO that is not built in, if it is defined in the project.

Shared weakness: (b) uses the tool's made-up arguments. So by hand, from a fixed random draw (seed 20261224, at most 2 per package): 20 classes
reported as crash and 20 reported fine that have an `__init__` or `__new__` of their own in the package. `draw.py` draws from the sorted names of (a). For each I take the first raise site in the library, by path and
line, that can be built; skipped sites are noted. The arguments are committed before the pool runs. A drawn class is never replaced. One that the library never raises, or that I
cannot build, is no success.

| Mark | Pass |
|---|---|
| P0 | at least 30 packages give a complete result |
| P1 | false alarms in (a): 0. In (b): at most 1% of the alarms |
| P2 | missed: at most 2% of the real faults |
| P3 | fix offered for at least 90% of the crashes; at least 95% of the offered ones work |
| P4 | not checked: at most 5% of the classes |
| P5 | by hand: at least 18 of 20 crashes are real with the library's own arguments; at most 2 of 20 fine ones have a real fault |

Every disagreement is read by hand and explained, whatever the marks say.

## A2. Real test suites
Ten projects, chosen now from general knowledge of them, for being different in kind, before any was run with the plugin:
urllib3, werkzeug, sqlalchemy (pytest-xdist), scrapy, networkx, attrs, tornado (unittest style), dask (pytest-xdist),
celery and pydantic (these two are among the 51). Reserve, in this order: flask, marshmallow, packaging, rich.
Version: the newest release on PyPI on the day, from its tag. Finding out how to run a suite is done WITHOUT pickleproof and may take several tries;
a suite that does not run after 3 tries, needs services, or takes over 25 minutes on a runner is replaced by the next reserve and named. A few failing tests are not
a reason to replace. Large suites may be cut to a part, by folder, before pickleproof is ever installed; the part is named.
Commands and parts are committed before the first run with the plugin.

On one runner, two rounds of three: the first in an order drawn for each suite with seed 20261224, the second in the reverse order. Same environment except for the
installed plugin, fresh copy of the source, caches cleared, same arguments, seeds and worker count; one run before them warms the machine and is thrown away. "none" = pickleproof not installed. Then one run with `fail`, in which
`crosscheck.py` also sends every exception the plugin checks, the live object from the test, through a real pool (fork, so that nothing is pickled on the way in)
and writes down what arrived. That run gives the findings with real data; its time does not count.
The worker is forked after the exception is stored and gets only its number. A plain ValueError must get through the same way first. A timeout is 30 s and is listed as unclear, not as a fault.
S3 is about the exceptions that reach the plugin's `check`, each one judged before anything is grouped or hidden; errors of the check and hidden findings are counted. It says nothing about
exceptions the plugin does not look at (more than 20 of a class, built in, defined in tests); their number is reported.

- Same result: "report" and "off" each against "none": the same test ids, outcomes (setup, call, teardown) and exit code. Every test that differs anywhere, flaky or not, is run
  again 10 times with and 10 without, alternating, with its whole file. It is the plugin's fault if it fails only with it, or at least 4 times more often. Not explained = S1 not passed.
- Extra time: median of report / median of none, with the range.
- Findings: crash, cannot be sent, changed; by project and dependency. False and missed as in A1, with real data.
- `fail`: exit code 0 becomes 1 exactly when a class of the project crashes or cannot be sent (no baseline). Any other exit code stays.

| Mark | Pass |
|---|---|
| S0 | at least 8 suites run in all arms |
| S1 | no test outcome and no exit code changed by the plugin, in report or off |
| S2 | extra time at most 10% in the median suite, at most 25% in every one that takes over 20 s |
| S3 | every crash or cannot-be-sent finding is a real fault in the real pool; missed: at most 2% of the real faults |

## A3. A newcomer
One fresh agent that has not seen this project gets the text of the PyPI page and a sample project: a small package with a pytest suite, a GitHub Actions file, and two
exceptions that break a pool, one of them already known to the team. Task, in one sentence: "Make our CI fail when someone adds an exception that cannot get back
from a worker process, without failing on what we already have." It is told to write down each place where it stopped, guessed or had to try twice.
Pass: with its CI steps, (1) the project as it is passes, (2) a new bad exception makes it fail, (3) a new good one does not, and (4) it did not need to
read the source of pickleproof. If it fails, README or messages are changed and a second fresh agent tries; both are reported.

## Gate for going public
P0, P1(a), P2, P4, P5, S0, S1, all of S3, and A3. P1(b), P3 and S2 are reported as they fall. Related and already known projects are also shown apart. If a gate fails and cannot be fixed, we say so and stop.

# Notes after the first run (nothing above is changed)
## 24 Dec 2026, after the A1 run 51487839116, before the by-hand pool run
- The draw contains three crash classes that their library never raises (aiohttp HTTPBadGateway and HTTPGatewayTimeout, which are for users to raise, and mcp AuthorizeError, which
  mcp only catches). By the rule above they are no success, so P5 can reach at most 17 of 20 and does not pass, whatever the pool says. The rule was badly thought out:
  it did not foresee classes made for users. It stays as it is and P5 counts as failed.
- `hand.py build` only makes the exceptions, without a pool, to see that a case reaches its raise site. A case that does not may be corrected before the pool run. The pool run happens once.
- The check of the tool on the same live exceptions is written down beside, and is in no mark.

## 24 Dec 2026, A2, before any run with the plugin (after the fit runs without it, and after Codex read the scripts)
- The real check runs first and the pool after it, on the same object. A timeout is what `cf.wait` reports. The order of the phases of a test counts; a memory address
  in a test id is cut only if the two runs without the plugin differ by it.
- A test that differs is repeated for each arm that showed something the runs without the plugin did not; if only those runs differ, for `report`. "Fails" is counted as: its record
  is not the usual one of the runs without the plugin. No difference in the repeats and none among the runs without it = not explained, S1 not passed.
- The limit for one run is 25 minutes only when finding out how to run a suite; 50 for the arms, 100 for `fail`. A run that is cut makes the suite incomplete.
- `fail`: the exit status is written before and after the plugin's own hook, and compared with the ledger of all checked exceptions. S3 counts exceptions; a table by class stands beside it.
  More than 20 of a class means 20 in one process, so with 2 xdist workers up to 40.
- tornado: its own test runner sets the log level of `tornado.access`; `quiet_tornado.py` does the same in every arm. Without it 570 tests fail under pytest.
- The A2 scripts are tried on `a2/smoke`, a made-up package with known answers, before the real suites.
- Smoke run 51491049933: all known answers right in `smoke`. In `smoke-x` xdist refused the suite (a test name with a memory address) and the score took one test for a suite that ran.
  So a run also has to have the number of tests of the fit run, within 2% (`fit` in suites.json), and the smoke suite was corrected.
- Smoke run 51491271883 (`smoke-x`, corrected): all known answers right. Fit runs: 51489847290 (try 1), 51491055405 (try 2 of urllib3, tornado, pydantic).
  Tests that fail without the plugin stay in: pydantic 9 of 18169. No suite was cut to a part beyond the folders in suites.json.
- Fit of sqlalchemy (51489847290): 21 minutes, 74 of 29218 tests fail without the plugin; it stays whole. Fit of urllib3, try 3 (51491354195): 3051 tests, none fails.
- scrapy in the arms run 51491454035 stopped after the warming run, before any arm: `a2.py` could not remove the temporary folder that the suite had left. A fault of my script, not of the
  runner or the plugin; no data was seen. `a2.py` now gives itself the rights back and tries again. scrapy is run again with it; the other suites of that run had the old script.

## 24 Dec 2026, A1 again after the fixes, before that run
- Same 60 wheels, same marks and same counting. Tool: the commit of branch fix-0.1.1 named in the title of the new score, with `a1/pool/a1b_pool.py`. Its numbers go in `a1/score-b.md`, beside
  `a1/score.md`, and do not replace anything. These classes are not unseen any more: the fixes were made after reading the first results. So the run shows what the fixes do on these classes;
  it is no new proof, and the gate stays with the first run. The other packages in each environment are what pip picks on the day.
- A class is built in the ways of the first run and, when the tool names a call of the package as the one that shows the result ("called ..."), also in that way. All of these count in the marks.
  The tool chooses that call, and a call it finds harmless is not tried by the pool. So the marks are also given with only the two ways of the first run. An alarm that rests on a call then counts as false there.
- Then once more with everything required passed by keyword. A class that has a real fault only like that, where the tool gives a warning and no alarm, is in no mark. It has a table of its own:
  only classes that arrive in the other ways: how many, how many with a warning, how many without a word, how many warnings the pool contradicts, and what P2 would be if all of them counted as missed.
- A fix works only if every way that could be built before it was tried with it and arrived equal.
- Codex read these scripts before the run (six points, all taken; the first one only by the second table).
- An exception that is lost because it is false stays "no answer", as in the first run.
- P5 is not drawn again. For its 20 fine classes I only list what the new version says about them.

## 24 Dec 2026, after the A1 run of commit dd1ac2c (51494647548), before the next one
- It gave one new false alarm of the check alone: referencing `Unresolvable`. attrs replaces a class to give it slots; the first one stays listed until the garbage collection runs, and the tool took it
  for the real one. 0.1.0 has the same fault, only the timing hid it in the first run. Fixed on the branch with a test. The 60 are run once more with the new commit, the score goes in `a1/score-c.md`.
  `a1/score-b.md` stays as it is. Nothing in the counting is changed.

## 24 Dec 2026, after all ten suites of A2 (run 51493753681 for scrapy and sqlalchemy)
- S1 fails on three suites as counted: pydantic, scrapy, sqlalchemy. On scrapy it is a real fault of the plugin, in 0.1.0 and in the merged 0.1.1. Nothing in the counting is changed.
- Fixed on the branch fix-kept-exceptions of pickleproof. `a2-fix.yml` runs the scrapy suite once and the file that failed 10 times, with that commit in `report`. It shows what the fix does on a
  case we already know. It is no new A2, replaces no mark, and the gate stays with the first count.
