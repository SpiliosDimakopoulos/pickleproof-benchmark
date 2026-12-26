# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 11 of 11 (100.0%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 0 of 11 (0.0%) | pass |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +1.4% | pass |
| S2 | extra time of report, worst suite over 20 s | +3.1% | pass |
| S3 | suites with at least 10 exceptions checked | 10 | pass |
| S3 | false crash or cannot-be-sent | 0 of 240 (0.0%) | pass |
| S3 | missed real faults | 0 of 240 (0.0%) | pass |
| S3 | `fail` breaks its promise | 0 | pass |

| Beside the marks | Number |
|---|---|
| exceptions checked | 847 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 240 (0.0%) |
| all exceptions the pool could not answer | 0 of 847 (0.0%) |
| alarms hidden as a mock or a reload | 20 |
| of these, real in the pool | 20 |
| errors of the check itself | 0 |
| changed against equal, either way | 1 |
| not looked at: more than 20 in one process | 3700 |

Commit of pickleproof: 4f3e5afe91f235b612d3737b0f9e3858706a4e44

Not run in all arms: none

Replaced, seen before any run with pickleproof: none

Runs that stood still. The repeats are of that file alone, with the plugin and without it.

| Suite | Run | Where | Stood still, with and without | Says |
|---|---|---|---|---|

Promise of `fail`: kept everywhere

Another number of classes than in `report`: none

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bravado-core | 875 | 0 | 0 | 0 | 5.5/5.3/5.1 | 5.1/5.2 | 5.6/5.2 | +1.4% | -3.3% | 0 | 0 | 0 | 0 | 61 |
| cattrs | 990 | 0 | 0 | 0 | 169.2/164.2/168.6 | 164.2/164.6 | 169.3/171.6 | +1.1% | -2.5% | 0 | 0 | 0 | 0 | 102 |
| in-toto | 250 | 0 | 0 | 0 | 6.3/5.5/5.5 | 5.7/5.5 | 5.6/5.6 | +0.9% | +1.4% | 0 | 0 | 0 | 0 | 60 |
| llm | 1595 | 0 | 0 | 0 | 96.1/91.2/91.3 | 91.1/91.1 | 92.6/91.7 | +0.9% | -0.2% | 0 | 0 | 0 | 0 | 75 |
| marshmallow | 1181 | 0 | 0 | 0 | 2.7/1.8/1.8 | 1.8/1.8 | 2.1/1.8 | +6.9% | +0.0% | 0 | 0 | 0 | 0 | 28 |
| novaclient | 3619 | 0 | 0 | 0 | 29.2/28.5/29.6 | 29.4/29.4 | 30.2/30.1 | +3.1% | +0.6% | 0 | 0 | 0 | 0 | 26 |
| oslo.policy | 330 | 0 | 0 | 0 | 2.1/1.5/1.5 | 1.6/1.5 | 1.5/1.5 | +1.7% | +3.4% | 0 | 0 | 0 | 0 | 1 |
| praw | 1037 | 0 | 0 | 0 | 18.1/18.2/18.2 | 18.0/18.5 | 18.4/18.1 | +0.6% | +0.4% | 0 | 0 | 0 | 0 | 117 |
| python-liquid | 5698 | 0 | 0 | 0 | 6.8/5.8/5.8 | 5.8/5.8 | 6.1/6.0 | +4.3% | +0.4% | 0 | 0 | 0 | 0 | 138 |
| streamlink | 7271 | 0 | 0 | 0 | 15.4/14.1/14.2 | 14.0/14.6 | 14.5/14.7 | +2.8% | +0.5% | 0 | 0 | 0 | 0 | 172 |
| taskflow | 1441 | 0 | 0 | 0 | 265.2/264.2/265.6 | 265.2/265.4 | 265.5/265.3 | +0.1% | +0.1% | 0 | 0 | 0 | 0 | 67 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| cattrs | dependency | changed | 1 |
| cattrs | project | unsendable | 3 |
| llm | dependency | changed | 1 |
| oslo.policy | project | crash | 1 |
| praw | dependency | crash | 5 |
| praw | dependency | unsendable | 3 |
| praw | project | changed | 2 |
| praw | project | crash | 5 |
| python-liquid | dependency | changed | 1 |
| python-liquid | project | crash | 9 |
| streamlink | project | changed | 1 |
| streamlink | project | crash | 1 |
| taskflow | project | crash | 2 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| cattrs | cattrs.errors.ClassValidationError | project | ok/equal 7, unsendable/replaced 13 |
| cattrs | cattrs.errors.ForbiddenExtraKeysError | project | unsendable/replaced 20 |
| cattrs | cattrs.errors.StructureHandlerNotFoundError | project | ok/equal 4, unsendable/replaced 16 |
| cattrs | hypothesis.errors.StopTest | dependency | changed/changed 2 |
| llm | pydantic_core._pydantic_core.ValidationError | dependency | changed/changed 2 |
| oslo.policy | oslo_policy.policy.PolicyNotAuthorized | project | crash/breaks 1 |
| praw | praw.exceptions.DuplicateReplaceException | project | crash/breaks 1 |
| praw | praw.exceptions.InvalidFlairTemplateID | project | changed/changed 1 |
| praw | praw.exceptions.InvalidImplicitAuth | project | crash/breaks 4 |
| praw | praw.exceptions.InvalidURL | project | changed/changed 20 |
| praw | praw.exceptions.MediaPostFailed | project | crash/breaks 1 |
| praw | praw.exceptions.RedditAPIException | project | crash/breaks 20 |
| praw | praw.exceptions.TooLargeMediaException | project | crash/breaks 1 |
| praw | prawcore.exceptions.BadRequest | dependency | crash/breaks 3, unsendable/replaced 1 |
| praw | prawcore.exceptions.Forbidden | dependency | crash/breaks 12 |
| praw | prawcore.exceptions.InvalidToken | dependency | crash/breaks 1 |
| praw | prawcore.exceptions.NotFound | dependency | crash/breaks 5 |
| praw | prawcore.exceptions.RequestException | dependency | unsendable/replaced 1 |
| praw | prawcore.exceptions.ServerError | dependency | unsendable/replaced 1 |
| praw | prawcore.exceptions.TooLarge | dependency | crash/breaks 4 |
| python-liquid | babel.core.UnknownLocaleError | dependency | changed/changed 4 |
| python-liquid | liquid.exceptions.DisabledTagError | project | crash/breaks 4 |
| python-liquid | liquid.exceptions.LiquidFilterError | project | crash/breaks 3 |
| python-liquid | liquid.exceptions.LiquidNameError | project | crash/breaks 6 |
| python-liquid | liquid.exceptions.LiquidSyntaxError | project | crash/breaks 20 |
| python-liquid | liquid.exceptions.LiquidTypeError | project | crash/breaks 4 |
| python-liquid | liquid.exceptions.NoSuchTemplateError | project | crash/breaks 20 |
| python-liquid | liquid.exceptions.RequiredBlockError | project | crash/breaks 8 |
| python-liquid | liquid.exceptions.TemplateInheritanceError | project | crash/breaks 9 |
| python-liquid | liquid.exceptions.UndefinedVariableError | project | crash/breaks 20 |
| streamlink | streamlink.validate._exception.ValidationError | project | changed/changed 3, crash/breaks 17 |
| streamlink | streamlink_cli.exceptions.StreamlinkCLIError | project | ok/changed 1, ok/equal 11 |
| taskflow | taskflow.exceptions.MissingDependencies | project | crash/breaks 4 |
| taskflow | taskflow.exceptions.WrappedFailure | project | crash/breaks 20 |
