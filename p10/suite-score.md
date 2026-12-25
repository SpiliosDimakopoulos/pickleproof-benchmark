# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 13 of 14 (92.9%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 2 of 14 (14.3%) | FAIL |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +2.4% | pass |
| S2 | extra time of report, worst suite over 20 s | +0.4% | pass |
| S3 | suites with at least 10 exceptions checked | 8 | pass |
| S3 | false crash or cannot-be-sent | 0 of 18 (0.0%) | pass |
| S3 | missed real faults | 0 of 18 (0.0%) | pass |
| S3 | `fail` breaks its promise | 0 | pass |

| Beside the marks | Number |
|---|---|
| exceptions checked | 246 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 18 (0.0%) |
| all exceptions the pool could not answer | 0 of 246 (0.0%) |
| alarms hidden as a mock | 6 |
| of these, real in the pool | 6 |
| errors of the check itself | 0 |
| changed against equal, either way | 0 |
| not looked at: more than 20 in one process | 220 |

Not run in all arms: pexpect: 3-off: exit timeout; 3-off: 221 tests, not 256

Promise of `fail`: kept everywhere

Another number of classes than in `report`: none

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| apispec | 642 | 0 | 0 | 0 | 2.2/1.2/1.2 | 1.2/1.2 | 1.5/1.2 | +10.3% | -0.0% | 0 | 0 | 0 | 0 | 31 |
| cloudpickle | 275 | 0 | 0 | 0 | 11.3/11.0/11.1 | 11.0/11.0 | 11.0/11.0 | -1.4% | -1.1% | 0 | 0 | 0 | 0 | 0 |
| cssselect2 | 455 | 0 | 0 | 0 | 1.1/1.0/1.0 | 1.0/1.0 | 1.1/1.0 | +10.4% | +2.6% | 0 | 0 | 0 | 0 | 20 |
| dacite | 211 | 0 | 0 | 0 | 6.5/6.2/6.3 | 6.4/6.2 | 6.2/6.2 | -1.6% | -0.4% | 0 | 0 | 0 | 0 | 18 |
| dogpile | 1150 | 0 | 0 | 0 | 301.9/298.5/303.0 | 302.6/301.5 | 303.1/303.0 | +0.4% | +0.1% | 0 | 0 | 0 | 0 | 24 |
| injector | 134 | 0 | 0 | 0 | 1.7/1.3/1.3 | 1.4/1.3 | 1.3/1.4 | +5.9% | +5.9% | 0 | 0 | 0 | 0 | 25 |
| itsdangerous | 297 | 0 | 0 | 0 | 1.5/0.7/0.7 | 0.7/0.7 | 0.8/0.8 | +7.0% | -0.0% | 0 | 0 | 0 | 0 | 59 |
| josepy | 190 | 0 | 0 | 0 | 1.4/0.9/0.9 | 1.0/0.9 | 0.9/0.9 | +5.8% | +11.6% | 0 | 0 | 0 | 0 | 32 |
| markdown-it-py | 1501 | 0 | 0 | 0 | 4.0/3.5/3.4 | 3.5/3.5 | 3.5/3.5 | +1.5% | +1.5% | 0 | 0 | 0 | 0 | 0 |
| pexpect | 256 | 0 | 0 timeout | 0 | 242.2/241.8/242.1 | 241.5/3000.0 | 241.8/241.7 |  |  | 0 | 0 | 0 | 35 | 23 |
| pykka | 152 | 0 | 0 | 0 | 1.3/0.6/0.6 | 0.6/0.6 | 0.8/0.6 | +12.2% | -0.0% | 0 | 0 | 0 | 0 | 11 |
| uncertainties | 748 | 0 | 0 | 0 | 5.8/5.4/5.3 | 5.3/5.3 | 5.6/5.4 | +2.3% | -0.9% | 0 | 0 | 0 | 0 | 1 |
| w3lib | 313 | 0 | 0 | 0 | 2.5/1.9/1.9 | 2.0/1.9 | 1.9/1.9 | +0.0% | +4.0% | 0 | 0 | 0 | 0 | 0 |
| webob | 2373 | 0 | 0 | 0 | 4.4/4.2/4.1 | 4.2/4.1 | 4.3/4.3 | +2.4% | -0.0% | 0 | 0 | 0 | 0 | 2 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| dacite | project | crash | 4 |
| dacite | project | unsendable | 3 |
| injector | project | unsendable | 1 |
| josepy | project | crash | 1 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| dacite | dacite.exceptions.ForwardReferenceError | project | crash/breaks 1 |
| dacite | dacite.exceptions.StrictUnionMatchError | project | unsendable/replaced 1 |
| dacite | dacite.exceptions.UnexpectedDataError | project | crash/breaks 2 |
| dacite | dacite.exceptions.UnionMatchError | project | crash/breaks 2, unsendable/replaced 1 |
| dacite | dacite.exceptions.WrongTypeError | project | crash/breaks 6, unsendable/replaced 1 |
| injector | injector.CallError | project | ok/equal 2, unsendable/replaced 3 |
| josepy | josepy.errors.UnrecognizedTypeError | project | crash/breaks 1 |
