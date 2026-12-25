# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 10 of 10 (100.0%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 0 of 10 (0.0%) | pass |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +1.9% | pass |
| S2 | extra time of report, worst suite over 20 s | +0.7% | pass |
| S3 | suites with at least 10 exceptions checked | 10 | pass |
| S3 | false crash or cannot-be-sent | 0 of 80 (0.0%) | pass |
| S3 | missed real faults | 0 of 80 (0.0%) | pass |
| S3 | `fail` breaks its promise | 0 | pass |

| Beside the marks | Number |
|---|---|
| exceptions checked | 471 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 80 (0.0%) |
| all exceptions the pool could not answer | 0 of 471 (0.0%) |
| alarms hidden as a mock | 2 |
| of these, real in the pool | 2 |
| errors of the check itself | 0 |
| changed against equal, either way | 0 |
| not looked at: built in or of the tests | 2 |
| not looked at: more than 20 in one process | 15167 |

Not run in all arms: none

Promise of `fail`: kept everywhere

Another number of classes than in `report`: none

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| arrow | 1865 | 0 | 0 | 0 | 20.9/19.9/19.8 | 20.2/19.9 | 20.2/20.0 | +1.1% | +0.9% | 0 | 0 | 0 | 0 | 40 |
| cantools | 684 | 0 | 0 | 0 | 26.1/25.5/25.3 | 25.9/25.5 | 25.7/25.7 | +0.7% | +0.6% | 0 | 0 | 0 | 0 | 106 |
| colander | 519 | 0 | 0 | 0 | 1.0/0.5/0.6 | 0.6/0.6 | 0.8/0.6 | +22.2% | +0.0% | 0 | 0 | 0 | 0 | 22 |
| environs | 151 | 0 | 0 | 0 | 0.9/0.6/0.6 | 0.6/0.6 | 0.8/0.6 | +22.2% | -0.0% | 0 | 0 | 0 | 0 | 36 |
| gidgethub | 193 | 0 | 0 | 0 | 5.0/4.1/4.1 | 4.2/4.2 | 4.2/4.2 | +1.2% | +1.8% | 0 | 0 | 0 | 0 | 37 |
| mimesis | 9208 | 0 | 0 | 0 | 17.2/15.9/15.7 | 16.0/15.7 | 16.6/16.4 | +3.9% | -0.0% | 0 | 0 | 0 | 0 | 70 |
| pycparser | 451 | 0 | 0 | 0 | 2.5/2.4/2.3 | 2.4/2.4 | 2.5/2.4 | +4.2% | -0.0% | 0 | 0 | 0 | 0 | 20 |
| pytest-httpx | 298 | 0 | 0 | 0 | 7.6/6.6/6.6 | 6.6/6.7 | 6.9/6.7 | +2.6% | +0.7% | 0 | 0 | 0 | 0 | 46 |
| python-can | 1043 | 0 | 0 | 0 | 56.5/55.1/54.5 | 54.6/54.6 | 54.9/54.7 | -0.4% | -0.8% | 0 | 0 | 0 | 0 | 73 |
| trafaret | 203 | 0 | 0 | 0 | 0.7/0.5/0.5 | 0.6/0.5 | 0.5/0.5 | -0.0% | +16.1% | 0 | 0 | 0 | 0 | 21 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| colander | project | changed | 1 |
| colander | project | unsendable | 1 |
| environs | project | crash | 1 |
| gidgethub | project | changed | 3 |
| gidgethub | project | crash | 9 |
| pytest-httpx | dependency | crash | 1 |
| trafaret | project | changed | 1 |
| trafaret | project | crash | 2 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| colander | colander.Invalid | project | ok/equal 18, unsendable/replaced 2 |
| colander | colander.UnsupportedFields | project | changed/changed 1 |
| environs | environs.exceptions.EnvValidationError | project | crash/breaks 20 |
| gidgethub | gidgethub.BadGraphQLRequest | project | crash/breaks 1 |
| gidgethub | gidgethub.BadRequest | project | crash/breaks 10 |
| gidgethub | gidgethub.GitHubBroken | project | crash/breaks 2 |
| gidgethub | gidgethub.GraphQLAuthorizationFailure | project | crash/breaks 1 |
| gidgethub | gidgethub.GraphQLException | project | crash/breaks 3 |
| gidgethub | gidgethub.GraphQLResponseTypeError | project | crash/breaks 3 |
| gidgethub | gidgethub.HTTPException | project | crash/breaks 1 |
| gidgethub | gidgethub.InvalidField | project | changed/changed 2 |
| gidgethub | gidgethub.QueryError | project | crash/breaks 2 |
| gidgethub | gidgethub.RateLimitExceeded | project | changed/changed 1 |
| gidgethub | gidgethub.RedirectionException | project | crash/breaks 2 |
| gidgethub | gidgethub.ValidationError | project | changed/changed 3 |
| pytest-httpx | httpx.StreamConsumed | dependency | crash/breaks 16 |
| trafaret | trafaret.base.GuardError | project | crash/breaks 1 |
| trafaret | trafaret.dataerror.DataError | project | changed/changed 4, crash/breaks 16 |
