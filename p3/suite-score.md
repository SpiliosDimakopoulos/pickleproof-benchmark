# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 10 of 10 (100.0%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 0 of 10 (0.0%) | pass |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +2.1% | pass |
| S2 | extra time of report, worst suite over 20 s | +2.2% | pass |
| S3 | suites with at least 10 exceptions checked | 10 | pass |
| S3 | false crash or cannot-be-sent | 0 of 143 (0.0%) | pass |
| S3 | missed real faults | 0 of 143 (0.0%) | pass |
| S3 | `fail` breaks its promise | 0 | pass |

| Beside the marks | Number |
|---|---|
| exceptions checked | 1574 |
| tests left out, not the same without the plugin | 1 |
| alarms the pool could not answer | 0 of 143 (0.0%) |
| all exceptions the pool could not answer | 0 of 1574 (0.0%) |
| alarms hidden as a mock | 0 |
| of these, real in the pool | 0 |
| errors of the check itself | 0 |
| changed against equal, either way | 2 |
| not looked at: built in or of the tests | 50 |
| not looked at: more than 20 in one process | 7649 |

Not run in all arms: none

Promise of `fail`: kept everywhere

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| falcon | 4650 | 0 | 0 | 0 | 80.5/80.6/79.4 | 80.4/79.8 | 81.5/80.3 | +0.5% | -0.5% | 0 | 0 | 0 | 0 | 494 |
| flask | 490 | 1 | 1 | 1 | 2.2/1.9/2.0 | 2.0/1.9 | 2.1/2.0 | +3.8% | -1.2% | 0 | 0 | 0 | 0 | 33 |
| httpie | 1028 | 1 | 1 | 1 | 79.1/73.3/74.3 | 75.7/75.8 | 75.0/74.6 | +0.6% | +1.9% | 0 | 0 | 0 | 0 | 46 |
| lark | 1251 | 0 | 0 | 0 | 7.0/6.9/6.6 | 6.8/6.4 | 7.1/6.6 | -0.4% | -4.4% | 0 | 0 | 0 | 0 | 125 |
| peewee | 1510 | 0 | 0 | 0 | 24.2/20.4/20.5 | 26.2/23.6 | 17.7/16.1 | -17.1% | +21.7% | 0 | 0 | 0 | 0 | 66 |
| pyramid | 2648 | 0 | 0 | 0 | 5.6/5.2/5.2 | 5.3/5.3 | 5.5/5.5 | +5.3% | +1.4% | 0 | 0 | 0 | 0 | 124 |
| sanic | 1935 | 1 | 1 | 1 | 101.6/99.0/98.1 | 100.0/102.3 | 100.6/101.7 | +2.2% | +2.2% | 1 | 0 | 0 | 0 | 221 |
| tortoise | 2437 | 0 | 0 | 0 | 22.4/22.2/22.2 | 22.2/22.3 | 22.8/22.6 | +2.2% | +0.2% | 0 | 0 | 0 | 0 | 254 |
| trio | 901 | 0 | 0 | 0 | 11.4/10.9/11.4 | 11.2/11.0 | 11.6/11.6 | +2.0% | -2.4% | 0 | 0 | 0 | 0 | 186 |
| voluptuous | 168 | 0 | 0 | 0 | 0.7/0.6/0.6 | 0.6/0.6 | 0.7/0.6 | +13.3% | -0.0% | 0 | 0 | 0 | 0 | 25 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| falcon | dependency | changed | 1 |
| falcon | project | changed | 34 |
| flask | dependency | unsendable | 2 |
| flask | project | crash | 1 |
| flask | project | unsendable | 1 |
| httpie | dependency | changed | 1 |
| httpie | project | crash | 1 |
| lark | dependency | unsendable | 2 |
| lark | project | crash | 2 |
| lark | project | unsendable | 2 |
| pyramid | project | changed | 1 |
| pyramid | project | crash | 1 |
| sanic | project | changed | 1 |
| tortoise | dependency | changed | 1 |
| tortoise | project | changed | 1 |
| tortoise | project | crash | 4 |
| trio | project | unsendable | 1 |
| voluptuous | project | unsendable | 1 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| falcon | falcon.errors.HTTPBadGateway | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPBadRequest | project | changed/changed 1, ok/equal 8 |
| falcon | falcon.errors.HTTPConflict | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPContentTooLarge | project | changed/changed 3, ok/equal 1 |
| falcon | falcon.errors.HTTPFailedDependency | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPForbidden | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPGatewayTimeout | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPGone | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPInsufficientStorage | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPInternalServerError | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPInvalidHeader | project | changed/changed 7, ok/equal 13 |
| falcon | falcon.errors.HTTPLengthRequired | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPLocked | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPLoopDetected | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPMethodNotAllowed | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPNetworkAuthenticationRequired | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPNotAcceptable | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPNotFound | project | changed/changed 1, ok/equal 19 |
| falcon | falcon.errors.HTTPNotImplemented | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPPreconditionFailed | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPPreconditionRequired | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPRangeNotSatisfiable | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPRequestHeaderFieldsTooLarge | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPRouteNotFound | project | changed/changed 1, ok/equal 2 |
| falcon | falcon.errors.HTTPServiceUnavailable | project | changed/changed 3, ok/equal 1 |
| falcon | falcon.errors.HTTPTooManyRequests | project | changed/changed 3, ok/equal 1 |
| falcon | falcon.errors.HTTPUnauthorized | project | changed/changed 1, ok/equal 3 |
| falcon | falcon.errors.HTTPUnavailableForLegalReasons | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPUnprocessableEntity | project | changed/changed 4, ok/equal 5 |
| falcon | falcon.errors.HTTPUnsupportedMediaType | project | changed/changed 10, ok/equal 1 |
| falcon | falcon.errors.HTTPUriTooLong | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.HTTPVersionNotSupported | project | changed/changed 1, ok/equal 1 |
| falcon | falcon.errors.MediaMalformedError | project | changed/changed 17 |
| falcon | falcon.util.deprecation.AttributeRemovedError | project | changed/changed 3, ok/equal 9 |
| falcon | requests.exceptions.ConnectionError | dependency | changed/changed 20 |
| flask | click.exceptions.BadParameter | dependency | unsendable/replaced 8 |
| flask | flask.debughelpers.DebugFilesKeyError | project | unsendable/replaced 1 |
| flask | flask.debughelpers.FormDataRoutingRedirect | project | crash/breaks 1 |
| flask | werkzeug.routing.exceptions.BuildError | dependency | unsendable/replaced 3 |
| httpie | httpie.cli.nested_json.errors.NestedJSONSyntaxError | project | crash/breaks 6, ok/equal 14 |
| httpie | requests.exceptions.SSLError | dependency | changed/changed 8 |
| lark | lark.exceptions.UnexpectedCharacters | project | crash/breaks 13, unsendable/replaced 7 |
| lark | lark.exceptions.UnexpectedEOF | project | crash/breaks 19 |
| lark | lark.exceptions.UnexpectedToken | project | unsendable/replaced 20 |
| lark | test_standalone.UnexpectedCharacters | dependency | unsendable/replaced 1 |
| lark | test_standalone.UnexpectedToken | dependency | unsendable/replaced 5 |
| pyramid | pyramid.exceptions.CyclicDependencyError | project | changed/equal 2, ok/equal 2 |
| pyramid | pyramid.httpexceptions.HTTPMovedPermanently | project | crash/breaks 2 |
| sanic | sanic.exceptions.PyFileError | project | changed/changed 1 |
| tortoise | pydantic_core._pydantic_core.ValidationError | dependency | changed/changed 20 |
| tortoise | tortoise.exceptions.DoesNotExist | project | crash/breaks 11 |
| tortoise | tortoise.exceptions.MultipleObjectsReturned | project | crash/breaks 15 |
| tortoise | tortoise.validators.InvalidDomainName | project | crash/breaks 9 |
| tortoise | tortoise.validators.InvalidEmailAddress | project | crash/breaks 20 |
| tortoise | tortoise.validators.InvalidScheme | project | changed/changed 4 |
| trio | trio._util.MultipleExceptionError | project | unsendable/replaced 1 |
| voluptuous | voluptuous.error.MultipleInvalid | project | ok/equal 19, unsendable/replaced 1 |
