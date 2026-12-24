# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 10 of 10 (100.0%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 0 of 10 (0.0%) | pass |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +3.5% | pass |
| S2 | extra time of report, worst suite over 20 s | +9.1% | pass |
| S3 | suites with at least 10 exceptions checked | 10 | pass |
| S3 | false crash or cannot-be-sent | 0 of 160 (0.0%) | pass |
| S3 | missed real faults | 0 of 160 (0.0%) | pass |
| S3 | `fail` breaks its promise | 0 | pass |

| Beside the marks | Number |
|---|---|
| exceptions checked | 914 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 160 (0.0%) |
| all exceptions the pool could not answer | 0 of 914 (0.0%) |
| alarms hidden as a mock | 14 |
| of these, real in the pool | 14 |
| errors of the check itself | 0 |
| changed against equal, either way | 7 |
| not looked at: more than 20 in one process | 11942 |

Not run in all arms: none

Promise of `fail`: kept everywhere

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cerberus | 247 | 0 | 0 | 0 | 1.3/1.1/1.1 | 1.3/1.1 | 1.1/1.2 | +2.2% | +6.7% | 0 | 0 | 0 | 0 | 13 |
| construct | 484 | 0 | 0 | 0 | 4.5/4.0/4.0 | 4.1/4.0 | 4.1/4.1 | +3.1% | +1.8% | 0 | 0 | 0 | 0 | 107 |
| djangorestframework | 1664 | 0 | 0 | 0 | 10.5/9.7/10.0 | 9.8/10.0 | 10.2/10.2 | +2.3% | -1.0% | 0 | 0 | 0 | 0 | 93 |
| glom | 200 | 0 | 0 | 0 | 0.8/0.7/0.7 | 0.7/0.7 | 0.9/0.8 | +17.6% | -3.5% | 0 | 0 | 0 | 0 | 116 |
| graphql-core | 3839 | 0 | 0 | 0 | 33.4/32.5/37.4 | 37.0/36.8 | 35.4/37.5 | +9.1% | +10.5% | 0 | 0 | 0 | 0 | 82 |
| omegaconf | 9415 | 0 | 0 | 0 | 29.4/28.8/28.8 | 29.0/29.3 | 30.2/30.2 | +4.7% | +1.2% | 0 | 0 | 0 | 0 | 300 |
| pendulum | 1874 | 1 | 1 | 1 | 3.3/3.0/2.9 | 3.0/2.7 | 3.0/2.9 | -1.6% | -5.8% | 0 | 0 | 0 | 0 | 35 |
| pint | 3216 | 0 | 0 | 0 | 207.1/207.8/223.3 | 214.1/204.1 | 206.4/225.3 | +3.9% | +0.6% | 0 | 0 | 0 | 0 | 117 |
| poetry-core | 2957 | 0 | 0 | 0 | 16.7/15.7/16.0 | 16.0/15.9 | 16.2/16.4 | +2.0% | -0.1% | 0 | 0 | 0 | 0 | 25 |
| responses | 233 | 0 | 0 | 0 | 3.8/3.4/3.4 | 3.6/3.7 | 3.6/3.6 | +5.1% | +5.9% | 0 | 0 | 0 | 0 | 26 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| djangorestframework | dependency | unsendable | 1 |
| djangorestframework | project | changed | 3 |
| glom | project | unsendable | 19 |
| graphql-core | project | changed | 1 |
| graphql-core | project | crash | 2 |
| graphql-core | project | unsendable | 1 |
| omegaconf | project | changed | 1 |
| omegaconf | project | unsendable | 3 |
| pendulum | project | changed | 2 |
| pint | project | changed | 3 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| djangorestframework | django.urls.exceptions.Resolver404 | dependency | ok/equal 1, unsendable/replaced 3 |
| djangorestframework | rest_framework.exceptions.AuthenticationFailed | project | changed/equal 2 |
| djangorestframework | rest_framework.exceptions.NotFound | project | changed/equal 2, ok/equal 2 |
| djangorestframework | rest_framework.exceptions.ValidationError | project | changed/equal 3, ok/equal 17 |
| glom | glom.core.BadSpec | project | ok/equal 1, unsendable/replaced 5 |
| glom | glom.core.CoalesceError | project | unsendable/replaced 2 |
| glom | glom.core.GlomError.wrap(AttributeError) | project | unsendable/replaced 3 |
| glom | glom.core.GlomError.wrap(Exception) | project | unsendable/replaced 1 |
| glom | glom.core.GlomError.wrap(ImportError) | project | unsendable/replaced 1 |
| glom | glom.core.GlomError.wrap(IndexError) | project | unsendable/replaced 1 |
| glom | glom.core.GlomError.wrap(NameError) | project | unsendable/replaced 1 |
| glom | glom.core.GlomError.wrap(SyntaxError) | project | unsendable/replaced 1 |
| glom | glom.core.GlomError.wrap(TypeError) | project | unsendable/replaced 4 |
| glom | glom.core.GlomError.wrap(ValueError) | project | unsendable/replaced 1 |
| glom | glom.core.GlomError.wrap(ZeroDivisionError) | project | unsendable/replaced 1 |
| glom | glom.core.PathAccessError | project | ok/equal 1, unsendable/replaced 19 |
| glom | glom.core.PathAssignError | project | unsendable/replaced 6 |
| glom | glom.core.UnregisteredTarget | project | unsendable/replaced 12 |
| glom | glom.matching.CheckError | project | unsendable/replaced 12 |
| glom | glom.matching.MatchError | project | unsendable/replaced 20 |
| glom | glom.matching.TypeMatchError | project | unsendable/replaced 14 |
| glom | glom.mutation.PathDeleteError | project | unsendable/replaced 6 |
| glom | glom.reduction.FoldError | project | unsendable/replaced 2 |
| graphql-core | graphql.error.graphql_error.GraphQLError | project | changed/changed 4, ok/equal 16 |
| graphql-core | graphql.error.syntax_error.GraphQLSyntaxError | project | crash/breaks 20 |
| graphql-core | graphql.execution.aborted_graphql_execution_error.AbortedGraphQLExecutionError | project | crash/breaks 1, unsendable/replaced 19 |
| omegaconf | omegaconf.errors.ConfigAttributeError | project | changed/changed 9, ok/equal 11 |
| omegaconf | omegaconf.errors.ConfigKeyError | project | ok/equal 19, unsendable/replaced 1 |
| omegaconf | omegaconf.errors.ConfigValueError | project | ok/equal 11, unsendable/replaced 1 |
| omegaconf | omegaconf.errors.ValidationError | project | ok/equal 17, unsendable/replaced 3 |
| pendulum | pendulum.tz.exceptions.AmbiguousTime | project | changed/changed 2 |
| pendulum | pendulum.tz.exceptions.NonExistingTime | project | changed/changed 2 |
| pint | pint.delegates.txt_defparser.common.DefinitionSyntaxError | project | changed/changed 20 |
| pint | pint.errors.DimensionalityError | project | changed/changed 20 |
| pint | pint.errors.UndefinedUnitError | project | changed/changed 20 |
