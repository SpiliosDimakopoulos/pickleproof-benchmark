# Proof of pickleproof, round 11, on code it has never seen

Written before any run with pickleproof on the packages and suites named here. The date of this file is the date of its commit on GitHub. Changes after that go in a dated section at
the end, never in the text above it. Rounds 1 to 4 failed. Round 5 passed its gate and gave no release, because of a fault of the plugin. Round 6 gave no release, because pickleproof could take
the memory of a machine, and because S3 was not measured by a fault of this benchmark. Round 7 failed on P2, round 8 on P1(a), round 9 on S1 alone. Round 10 failed on P7 alone: in 7 of 10 classes the attribute that
pickleproof named held an object, and 8 were needed. Nothing of them is counted again and nothing here changes them.

Tool: one commit of the main branch of pickleproof, written in the notes at the end before the first run with it. The same commit in every part. A change of the tool after a first look
at results ends this round: what is run after it is development, and the next proof needs fresh packages and suites again.
Everything as in PROTOCOL11.md with its notes, and where that says so in the ones before it (runners, Python 3.12, words, how the scripts count, all numbers and marks), except what stands here.
The rule for a suite that stands still is the one of PROTOCOL11.md, as its scripts were mended before round 10 started.
Scripts are committed before the run whose data they read. They were tried on seen projects only. `ROUND=p12` tells them where the lists are.

## What changed in the tool since round 10
All of it is about the classes said to keep an object, the kind that failed P7. It was developed on seen code, the three misses of round 10 among it, so those prove nothing any more.
- A name that is imported only for the type checker is looked up in the source. Before, an unknown word in an annotation was taken for a class, also when it was a new name for text.
  What the program itself binds to the name comes first, but a None or a stand-in beside it says nothing about the type. A name that stands for a function, such as `Lock` before Python 3.13, still counts as an object.
- A class that pickle refuses is an object also when it has a method for pickle or the methods of a container: a socket, an open file, a queue or a shared value of multiprocessing, a row of sqlite3, an element of lxml, a class of Cython that cannot be pickled.
  Before, these were taken for plain when the class could be found.
- What goes into `*args` is followed to the attribute that keeps it, and that attribute is named.
- A function or a generator that the package passes where the annotation says text is named too. This is the fault of ibis under P5.
- **Not mended, on purpose:** when an annotation allows an object among other things, pickleproof still says "depends on what it carries", also when every call it can find passes text. That all calls were found cannot be known, and a lost warning is worse.
  One of the three misses (mini-racer) is of this kind and would be a miss again. So P7 can fail again, and nothing is bent for it.

## Packages (p12/choose12.py, a1/a1.py, p3/score3.py)
The next 60 of `top-pypi.json` by the rules of round 1, with the same cutoff. Left out: every project that shares an import name with the 51, with the 60 of round 1 to 10 or with the 240, and every one
whose suite was run in any part, or was run or tried for this round. "Related": a base class from any of the 891 of before.
A score is made only from a download that has all 12 shards and all 60 projects. Anything made from less is void and is said to be.

## By hand (p3/draw3.py, p3/hand3.py, p3/handscore3.py)
Seed 20270103. The same three groups, the same 20, 20 and 10, at most 2 of one project in each, and the rules of PROTOCOL6.md, with P7 counted as there.
After the cases are committed and built the pool runs once.

## Suites (p12/suites.json, p3/suites.py, p3/suite_score3.py)
Ten, none ever run with the plugin, none among the 891 packages:
websockets, kombu, magic-wormhole, chalice, caldav, starlette, PyGithub, click, jinja, jsonschema.
Reserve, in this order: parglare, django-storages, hy, rodi, petl, wireup, rope, textfsm, IMAPClient, doit, confuse, ofxtools.
The last nine were reserves of round 10 too. None of them was needed there, so none was ever run with pickleproof.
Tried and not taken, for reasons seen without pickleproof: paramiko (pytest ends with an error of use), py-trie (its test data is another repository).
Not all tests of three suites are run: of kombu only `t/unit` (not `t/integration`), of chalice only `tests/unit` and `tests/functional` (not `tests/aws`, `tests/integration` and `tests/plugins`), of caldav only the eight files named in p12/suites.json.
Most of what is left out needs a server or an account. Of caldav some of the files left out may not, and they were not looked at one by one. The choice was made before any run with pickleproof.
One test each of IMAPClient and doit is left out, because it fails without pickleproof too.
The suites were chosen by reading for the number of their own classes that their tests expect (p12/look12.py). That makes S3 easier to measure, not easier to pass.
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
- **`fit` (no pickleproof), three runs each: 51970635481 and 51972037914.** With the settings of p12/suites.json all twenty-two run, and no test was different in the three runs.
  Tests, with the skipped: websockets 3143, kombu 2507, magic-wormhole 492, chalice 1433, caldav 1058, starlette 1442, PyGithub 1294, click 2459, jinja 909, jsonschema 7815;
  reserve: parglare 271, django-storages 253, hy 640, rodi 196, petl 1889, wireup 455, rope 2196, textfsm 113, IMAPClient 296, doit 890, confuse 306, ofxtools 4053. The scorer wants these numbers within 2%.
- **Packages** (p12/chosen.json, chosen by run 51973328664): 60 projects, places 2609 to 2879 of the list, 1360 classes that a reader of the source counts. None shares a name with anything seen before or with a suite.
- **The tool of this round is 40f920d2e6340b74f2fea92674fdc7480b4dffdd**, the merge of 90acb63ecaf14e60a9ed7e153f5df6ff682d782c (PR 15 of pickleproof, 12 of 12 checks) into its main branch. Its `src` is the same as that of 90acb63.
  The README is the same as in round 10 and round 9, so A3 of round 9 stands for this round. It is from there, not measured again.
- The change was read by several readers that had not written it (Claude). They found true warnings that it had lost, and those that real code is likely to have were mended before the commit above.
  Known limits that stay: WeakSet and WeakKeyDictionary, and the proxies of wrapt and werkzeug, are taken for plain when they are named in an annotation, though pickle refuses them; so is an array of a package that is not installed, written `ndarray | None`, and a list of a class of its own that holds elements of lxml.
  A class with a parameter `Any`, as `Context[Any]`, is "unknown" also when one of its fields is an object. The tool of round 10 did not see it either.
  To be open about it: one of the lost warnings was found with the `Request` of starlette, and the suite of starlette is in this round. The suite was not run with pickleproof. The mend is general and brings back what the tool of round 10 said.
- **Checks on seen code with 90acb63** (they prove nothing, they look for damage): the 60 of round 10 (51984330488), of round 9 (51984334322) and of round 8 (51984337995). No answer of the pool differs from the run with the tool of round 10, in 1017, 1595 and 1483 classes.
  What differs is what is said to be kept, in a few classes, as meant above; each was read. Two classes of oci in the list of round 8 change from run to run by themselves.

## 26 Dec 2026: the round has started
Commit of the scripts and of this file: 6326ec9. Tool: 40f920d2e6340b74f2fea92674fdc7480b4dffdd. Packages: run 51985940192. Suites: run 51985944103, the ten.
From here on neither the tool, nor the scripts, nor the marks change.

## 26 Dec 2026: the packages are scored, P4 fails, and with it round 11
- 51985940192, all 12 shards, all 60 projects (p12/score.md, p12/disagreements.tsv). P0: 55 complete, 2 incomplete, 3 without a result, passes. P1(a): 0 of 183 alarms false. P2: 0 of 183 real faults missed. P3: a fix for 141 of 144 crashes, and all 179 offered fixes work. P6: 1.8%, passes.
- **P4 FAILS: 229 of 1195 classes were not checked (19.2%, the mark is 5%). So the gate of this round fails and there is no release from it, whatever the other parts say.** The mark is not moved and the packages are not run again.
- 217 of the 229 are of one project, python-arango. They share one constructor, that takes the `Response` of the library and reads `error_message` of it. pickleproof made a `Response` without that attribute, so none of the 217 could be built.
  It says "not checked" for them and gives no wrong answer, but for a user of that library it is of no use. Without that project it would be 12 of 978 (1.2%). That is said to explain the failure, it does not take it back.
- The other 12: ifcopenshell 4, python-jsonpath 3, acme 2, arpeggio, nibabel and taskipy 1 each. In all of them the constructor wants more of a value than the made-up one has. No answer that pickleproof gave disagrees with the pool.
- Not complete: redis-py-cluster and arsenic import `distutils`, which Python 3.12 does not have. qtpy wants a Qt binding. langgraph-api wants a setting in the environment for one of its packages, and flax brings a source folder that is no package of its own.
- The cases by hand and the suites are done and reported all the same.

## 26 Dec 2026: the suites are opened and scored, every mark of them passes
- The 50 cases by hand were committed in 671dcaa, before any of them was run and before the suites were opened.
- 51985944103, the ten suites, all in all arms (p12/suite-score.md). S0: 10 of 10. S1: no fault of the plugin, no test differs in any arm, none stood still. S2: +1.1% in the median suite.
  S3: 1313 exceptions checked, 0 of 71 alarms false, 0 of 71 real faults missed, `fail` keeps its promise everywhere. Every suite has more than 10 exceptions checked (click has the fewest, 24), so no reserve runs.
- p12/suite-disagreements.tsv is empty: the check and the pool agree on every exception. The suite of starlette, named above, has 144 of them.

## 26 Dec 2026: the cases are built, and what has to be said about them before the pool runs
- The 50 cases by hand were committed in 671dcaa, before any of them was run and before the suites were opened. No pool run was made before this note.
- The first build (51987500178) and the second (51987895414) ended at the drawn class in 49 of 50 cases. The other, agno SearchUnavailable, lacked two packages that agno names only as extras: greenlet, then pgvector. They were added to p12/needs.json (a9933b5, 32261a1). No case was changed.
- **The third build (51988268774) ended at the drawn class in all 50 cases.**
- Parts were replaced by stand-ins in the cases of: bleak BleakDeviceNotFoundError (the scanner), dbus-fast DBusError (the bus), crewai ToolUsageError (the converter) and ToolExecutionFailedError (a tool, only its policy), airflow DagIsPaused (the task instance), pycognito (the client of boto3), agno SearchUnavailable (a search that is too slow).
  The class is still raised by the library's own line.
- For P7 two cases do not take the very first site of the class, because the attribute that P7 looks at is filled elsewhere (the rule of round 6, and it helps us):
  - crewai LegacyHookBlocked: raised at llm_hooks.py:214, but through `run_hooks`, which sets `source`. Called by itself, that line leaves it empty.
  - azure-cli-core AAZShowHelp: through the action of an argument, _arg_action.py:131, which sets `schema`. Where it is first raised, `schema` is None.
- azure-cli-core InvalidArgumentValueError is raised at validators.py:109, where the library hands over a CLIError as the message. In most other places the message is text.

## 26 Dec 2026: the cases by hand are scored, and round 11 is closed: failed on P4 alone
- The one pool run is 51988565505, with 40f920d and the cases of 32ce6e1. All 50 answered (p12/score-hand.md).
- **P5 passes, at its limit for the crashes:** 18 of 20 are real (18 are needed), 1 of 20 "fine" classes has a fault (at most 2). **P7 passes:** 10 of 10 hold an object in the attribute that pickleproof names.
  Two of the 10 have a real fault: crewai ToolExecutionFailedError breaks the pool, copier CopierAnswersInterrupt arrives as an AttributeError. At the very first sites of LegacyHookBlocked and AAZShowHelp, named above, it would be 8 of 10.
- **The gate: P0, P1(a), P2, P5, P6, P7, S0, S1, S3 and A3 pass, P4 fails (19.2% not checked, the mark is 5%). Round 11 has failed and gives no release.** No mark is moved and nothing is run again.
- The two crashes that are not, both of bleak. In both the class can break the pool, but at the library's own line it arrives changed, not broken:
  - BleakDeviceNotFoundError(identifier, *args) keeps only `args`. With the identifier alone it cannot be rebuilt, and that is what pickleproof tried. The library always gives a text too, so it is rebuilt from that: the text ends in `identifier` and the message is lost.
  - BleakDBusError(dbus_error, error_body) spreads the list into `args`. The library hands over what the bus answered. With one text in it, as in the case, the text is taken for the list and spread into its letters. With none or with two, as pickleproof tried, it breaks.
- The "fine" class with a fault: langgraph-api ProtocolV2UnsupportedError passes `capabilities.error_message`, a text, to `args`, and is rebuilt from that text, that has no `error_message`. The value that pickleproof made up answers to every name, and so does what is found in it. So the exception could be rebuilt there, and pickleproof said "ok". A real miss of the tool.
  The pool of the packages did not see it, because it uses the same made-up values. So 0 of 183 under P2 does not count faults of this kind; the cases by hand are there to find them.
