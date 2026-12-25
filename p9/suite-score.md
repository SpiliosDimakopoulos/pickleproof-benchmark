# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 9 of 10 (90.0%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 1 of 10 (10.0%) | FAIL |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +1.8% | pass |
| S2 | extra time of report, worst suite over 20 s | +1.8% | pass |
| S3 | suites with at least 10 exceptions checked | 9 | pass |
| S3 | false crash or cannot-be-sent | 0 of 21 (0.0%) | pass |
| S3 | missed real faults | 0 of 21 (0.0%) | pass |
| S3 | `fail` breaks its promise | 1 | FAIL |

| Beside the marks | Number |
|---|---|
| exceptions checked | 617 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 21 (0.0%) |
| all exceptions the pool could not answer | 0 of 617 (0.0%) |
| alarms hidden as a mock | 0 |
| of these, real in the pool | 0 |
| errors of the check itself | 0 |
| changed against equal, either way | 0 |
| not looked at: built in or of the tests | 20 |
| not looked at: more than 20 in one process | 3558 |

Not run in all arms: litestar: fail: exit timeout; fail: 4880 tests, not 5563

Promise of `fail`: litestar: 0 finish rows

Another number of classes than in `report`: litestar: 29 in `report`, 25 compared

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aiortc | 734 | 0 | 0 | 0 | 151.7/151.4/151.0 | 151.2/151.7 | 151.5/151.1 | -0.1% | -0.0% | 0 | 0 | 0 | 0 | 51 |
| canopen | 172 | 0 | 0 | 0 | 4.3/3.7/3.7 | 3.8/3.7 | 3.6/3.7 | -0.0% | +2.7% | 0 | 0 | 0 | 0 | 10 |
| cmd2 | 4019 | 0 | 0 | 0 | 73.7/72.2/71.8 | 72.1/71.8 | 73.6/73.5 | +1.8% | -0.3% | 0 | 0 | 0 | 0 | 71 |
| docopt-ng | 520 | 0 | 0 | 0 | 0.9/0.6/0.6 | 0.7/0.6 | 0.8/0.7 | +16.4% | +4.1% | 0 | 0 | 0 | 0 | 36 |
| fido2 | 234 | 0 | 0 | 0 | 1.4/1.0/1.0 | 1.1/1.0 | 1.0/1.0 | -0.0% | +2.5% | 0 | 0 | 0 | 0 | 16 |
| genshi | 900 | 0 | 0 | 0 | 2.2/2.0/2.0 | 2.2/2.1 | 2.2/2.1 | +6.2% | +5.0% | 0 | 0 | 0 | 0 | 25 |
| litestar | 5563 | 0 | 0 | 0 | 130.7/102.1/105.4 | 103.1/105.0 | 105.0/105.2 |  |  | 0 | 0 | 0 | 0 | 172 |
| pyjwt | 475 | 0 | 0 | 0 | 7.3/6.2/6.3 | 6.3/6.3 | 6.7/6.3 | +3.6% | +0.0% | 0 | 0 | 0 | 0 | 134 |
| pykwalify | 48 | 0 | 0 | 0 | 0.7/0.6/0.6 | 0.6/0.6 | 0.6/0.6 | +4.5% | +4.4% | 0 | 0 | 0 | 0 | 60 |
| pymemcache | 471 | 0 | 0 | 0 | 4.2/3.5/3.6 | 3.6/3.6 | 3.5/3.7 | +1.4% | +0.7% | 0 | 0 | 0 | 0 | 42 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| cmd2 | project | unsendable | 1 |
| docopt-ng | project | changed | 1 |
| fido2 | project | changed | 1 |
| fido2 | project | crash | 1 |
| genshi | project | changed | 2 |
| genshi | project | crash | 1 |
| litestar | project | changed | 10 |
| litestar | project | crash | 2 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| cmd2 | cmd2.exceptions.ConsoleBrokenPipeError | project | unsendable/replaced 2 |
| docopt-ng | docopt.DocoptExit | project | changed/changed 20 |
| fido2 | fido2.attestation.base.UnsupportedType | project | changed/changed 1 |
| fido2 | fido2.client.ClientError | project | crash/breaks 1, ok/equal 1 |
| genshi | genshi.template.base.BadDirectiveError | project | changed/changed 1 |
| genshi | genshi.template.eval.UndefinedError | project | changed/changed 3 |
| genshi | genshi.template.loader.TemplateNotFound | project | crash/breaks 1 |
| litestar | litestar.exceptions.http_exceptions.ClientException | project | changed/changed 1 |
| litestar | litestar.exceptions.http_exceptions.HTTPException | project | changed/changed 2 |
| litestar | litestar.exceptions.http_exceptions.ImproperlyConfiguredException | project | changed/changed 20 |
| litestar | litestar.exceptions.http_exceptions.InternalServerException | project | changed/changed 6 |
| litestar | litestar.exceptions.http_exceptions.NotAuthorizedException | project | changed/changed 14 |
| litestar | litestar.exceptions.http_exceptions.NotFoundException | project | changed/changed 1 |
| litestar | litestar.exceptions.http_exceptions.PermissionDeniedException | project | changed/changed 10 |
| litestar | litestar.exceptions.http_exceptions.RequestEntityTooLarge | project | changed/changed 2 |
| litestar | litestar.exceptions.http_exceptions.TemplateNotFoundException | project | crash/breaks 1 |
| litestar | litestar.exceptions.http_exceptions.ValidationException | project | changed/changed 13 |
| litestar | litestar.exceptions.websocket_exceptions.WebSocketDisconnect | project | crash/breaks 16 |
| litestar | litestar.plugins.problem_details.ProblemDetailsException | project | changed/changed 5 |
