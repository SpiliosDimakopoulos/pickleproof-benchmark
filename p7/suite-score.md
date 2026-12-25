# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 10 of 10 (100.0%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 0 of 10 (0.0%) | pass |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +1.2% | pass |
| S2 | extra time of report, worst suite over 20 s | +7.6% | pass |
| S3 | suites with at least 10 exceptions checked | 0 | FAIL |
| S3 | false crash or cannot-be-sent | 0 of 0 | FAIL |
| S3 | missed real faults | 0 of 0 | FAIL |
| S3 | `fail` breaks its promise | 0 | pass |

| Beside the marks | Number |
|---|---|
| exceptions checked | 0 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 0 |
| all exceptions the pool could not answer | 0 of 0 |
| alarms hidden as a mock | 0 |
| of these, real in the pool | 0 |
| errors of the check itself | 0 |
| changed against equal, either way | 0 |
| not looked at: more than 20 in one process | 419 |

Not run in all arms: none

Promise of `fail`: kept everywhere

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cookiecutter | 383 | 0 | 0 | 0 | 6.2/5.6/5.6 | 5.6/5.6 | 5.7/5.7 | +1.8% | +0.4% | 0 | 0 | 0 | 0 | 0 |
| jsonargparse | 2472 | 0 | 0 | 0 | 14.2/13.5/13.6 | 13.4/13.6 | 13.8/13.6 | +0.7% | -0.6% | 0 | 0 | 0 | 0 | 0 |
| loguru | 1739 | 0 | 0 | 0 | 94.2/93.7/93.4 | 94.3/93.9 | 93.9/93.1 | -0.2% | +0.5% | 0 | 0 | 0 | 0 | 0 |
| more-itertools | 765 | 0 | 0 | 0 | 25.8/25.4/25.0 | 24.9/25.3 | 25.6/24.0 | -2.2% | -1.2% | 0 | 0 | 0 | 0 | 0 |
| nox | 1009 | 1 | 1 | 1 | 114.9/93.4/94.3 | 92.6/91.5 | 92.6/92.3 | -2.0% | -2.4% | 0 | 0 | 0 | 0 | 0 |
| platformdirs | 2991 | 0 | 0 | 0 | 8.0/7.7/7.7 | 7.7/7.8 | 8.0/7.9 | +2.9% | +0.3% | 0 | 0 | 0 | 0 | 0 |
| plumbum | 589 | 1 | 1 | 1 | 27.6/26.5/26.4 | 26.4/26.5 | 26.5/26.6 | +0.3% | -0.1% | 0 | 0 | 0 | 0 | 0 |
| pyfakefs | 2493 | 0 | 0 | 0 | 4.5/3.7/3.7 | 3.7/3.7 | 3.8/3.8 | +2.7% | -0.0% | 0 | 0 | 0 | 0 | 0 |
| python-statemachine | 2801 | 0 | 0 | 0 | 107.4/106.3/119.0 | 106.3/105.9 | 106.4/124.8 | +7.6% | -1.3% | 0 | 0 | 0 | 0 | 0 |
| yarl | 2021 | 0 | 0 | 0 | 14.2/12.5/12.4 | 12.5/12.5 | 12.7/12.6 | +1.8% | +0.5% | 0 | 0 | 0 | 0 | 0 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
