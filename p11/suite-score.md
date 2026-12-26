# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 11 of 11 (100.0%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 0 of 11 (0.0%) | pass |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +1.5% | pass |
| S2 | extra time of report, worst suite over 20 s | +0.6% | pass |
| S3 | suites with at least 10 exceptions checked | 10 | pass |
| S3 | false crash or cannot-be-sent | 0 of 278 (0.0%) | pass |
| S3 | missed real faults | 0 of 278 (0.0%) | pass |
| S3 | `fail` breaks its promise | 0 | pass |

| Beside the marks | Number |
|---|---|
| exceptions checked | 738 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 278 (0.0%) |
| all exceptions the pool could not answer | 0 of 738 (0.0%) |
| alarms hidden as a mock or a reload | 39 |
| of these, real in the pool | 39 |
| errors of the check itself | 0 |
| changed against equal, either way | 0 |
| not looked at: built in or of the tests | 10 |
| not looked at: more than 20 in one process | 5488 |

Commit of pickleproof: 83214b7f2ded723f2932c9feaae8340c2081aeb1

Not run in all arms: none

Replaced, seen before any run with pickleproof: none

Runs that stood still. The repeats are of that file alone, with the plugin and without it.

| Suite | Run | Where | Stood still, with and without | Says |
|---|---|---|---|---|

Promise of `fail`: kept everywhere

Another number of classes than in `report`: none

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| chess | 289 | 0 | 0 | 0 | 3.1/2.4/2.4 | 2.6/2.4 | 2.5/2.4 | +1.0% | +4.1% | 0 | 0 | 0 | 0 | 30 |
| dishka | 519 | 0 | 0 | 0 | 4.3/3.2/3.2 | 3.2/3.2 | 3.3/3.3 | +2.3% | +0.0% | 0 | 0 | 0 | 0 | 94 |
| eliot | 445 | 0 | 0 | 0 | 37.6/36.2/36.7 | 35.6/36.4 | 36.8/37.1 | +0.6% | -2.0% | 0 | 0 | 0 | 0 | 155 |
| jsons | 238 | 0 | 0 | 0 | 5.2/4.9/4.8 | 4.8/4.8 | 5.0/4.9 | +1.6% | -1.0% | 0 | 0 | 0 | 0 | 50 |
| lagom | 241 | 0 | 0 | 0 | 4.2/3.0/2.6 | 3.1/3.0 | 2.9/2.9 | -2.5% | +1.7% | 0 | 0 | 0 | 0 | 41 |
| ncclient | 316 | 0 | 0 | 0 | 4.5/4.2/4.2 | 4.2/4.2 | 4.2/4.2 | +1.2% | +0.6% | 0 | 0 | 0 | 0 | 37 |
| nornir | 130 | 0 | 0 | 0 | 7.3/6.6/6.6 | 6.7/6.6 | 6.7/6.7 | +0.7% | +0.7% | 0 | 0 | 0 | 0 | 7 |
| schematics | 503 | 0 | 0 | 0 | 1.8/1.1/1.1 | 1.3/1.1 | 1.2/1.2 | +4.5% | +9.0% | 0 | 0 | 0 | 0 | 70 |
| schwifty | 1516 | 0 | 0 | 0 | 4.2/3.6/3.5 | 3.5/3.5 | 3.8/3.6 | +3.5% | -1.4% | 0 | 0 | 0 | 0 | 114 |
| sismic | 350 | 0 | 0 | 0 | 7.2/6.6/6.6 | 6.8/6.6 | 6.8/6.7 | +2.7% | +2.3% | 0 | 0 | 0 | 0 | 40 |
| sqlite-utils | 1905 | 0 | 0 | 0 | 9.3/8.2/8.3 | 8.3/8.3 | 8.4/8.4 | +1.5% | +0.3% | 0 | 0 | 0 | 0 | 100 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| dishka | project | changed | 3 |
| dishka | project | unsendable | 12 |
| eliot | dependency | changed | 1 |
| eliot | project | crash | 6 |
| jsons | project | crash | 3 |
| jsons | project | unsendable | 3 |
| lagom | project | changed | 3 |
| lagom | project | crash | 5 |
| ncclient | dependency | unsendable | 1 |
| ncclient | project | unsendable | 1 |
| nornir | project | crash | 1 |
| schematics | project | crash | 6 |
| schematics | project | unsendable | 1 |
| schwifty | dependency | changed | 1 |
| sismic | project | unsendable | 4 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| dishka | dishka.exceptions.ActivatorOverrideError | project | unsendable/replaced 1 |
| dishka | dishka.exceptions.CycleDependenciesError | project | ok/equal 1, unsendable/replaced 2 |
| dishka | dishka.exceptions.GraphMissingFactoryError | project | changed/changed 3, ok/equal 6, unsendable/replaced 7 |
| dishka | dishka.exceptions.ImplicitOverrideDetectedError | project | ok/equal 4, unsendable/replaced 2 |
| dishka | dishka.exceptions.InvalidSubfactoryScopeError | project | unsendable/replaced 1 |
| dishka | dishka.exceptions.NoActivatorError | project | unsendable/replaced 3 |
| dishka | dishka.exceptions.NoActiveFactoryError | project | unsendable/replaced 4 |
| dishka | dishka.exceptions.NoFactoryError | project | changed/changed 2, ok/equal 13 |
| dishka | dishka.exceptions.UnknownScopeError | project | unsendable/replaced 1 |
| dishka | dishka.exceptions.UnsupportedFactoryError | project | changed/changed 1 |
| dishka | dishka.provider.exceptions.IndependentDecoratorError | project | unsendable/replaced 1 |
| dishka | dishka.provider.exceptions.MissingHintsError | project | unsendable/replaced 3 |
| dishka | dishka.provider.exceptions.MissingReturnHintError | project | unsendable/replaced 2 |
| dishka | dishka.provider.exceptions.UndefinedTypeAnalysisError | project | unsendable/replaced 3 |
| eliot | eliot._action.DuplicateChild | project | crash/breaks 20 |
| eliot | eliot._action.InvalidStartMessage | project | crash/breaks 20 |
| eliot | eliot._action.InvalidStatus | project | crash/breaks 20 |
| eliot | eliot._action.WrongActionType | project | crash/breaks 20 |
| eliot | eliot._action.WrongTask | project | crash/breaks 20 |
| eliot | eliot._action.WrongTaskLevel | project | crash/breaks 20 |
| eliot | hypothesis.errors.StopTest | dependency | changed/changed 11 |
| jsons | jsons.exceptions.DecodeError | project | crash/breaks 2 |
| jsons | jsons.exceptions.DeserializationError | project | crash/breaks 11, unsendable/replaced 7 |
| jsons | jsons.exceptions.SignatureMismatchError | project | unsendable/replaced 2 |
| jsons | jsons.exceptions.UnfulfilledArgumentError | project | unsendable/replaced 8 |
| jsons | jsons.exceptions.UnknownClassError | project | crash/breaks 2 |
| lagom | lagom.exceptions.CircularDefinitionError | project | crash/breaks 1 |
| lagom | lagom.exceptions.ClassesCannotBeDecorated | project | crash/breaks 2 |
| lagom | lagom.exceptions.DependencyNotDefined | project | changed/changed 1 |
| lagom | lagom.exceptions.InvalidEnvironmentVariables | project | crash/breaks 1 |
| lagom | lagom.exceptions.MissingEnvVariable | project | changed/changed 2 |
| lagom | lagom.exceptions.TypeResolutionBlocked | project | crash/breaks 1 |
| lagom | lagom.exceptions.UnableToInvokeBoundFunction | project | crash/breaks 3 |
| lagom | lagom.exceptions.UnresolvableType | project | changed/changed 20 |
| ncclient | lxml.etree.XMLSyntaxError | dependency | unsendable/replaced 2 |
| ncclient | ncclient.operations.rpc.RPCError | project | unsendable/replaced 4 |
| nornir | nornir.core.exceptions.NornirSubTaskError | project | crash/breaks 1 |
| schematics | schematics.exceptions.ConversionError | project | crash/breaks 20 |
| schematics | schematics.exceptions.DataError | project | crash/breaks 1, unsendable/replaced 19 |
| schematics | schematics.exceptions.UndefinedValueError | project | crash/breaks 3 |
| schematics | schematics.exceptions.UnknownFieldError | project | crash/breaks 4 |
| schematics | schematics.exceptions.ValidationError | project | crash/breaks 20 |
| schematics | schematics.util.ImportStringError | project | crash/breaks 2 |
| schwifty | pydantic_core._pydantic_core.ValidationError | dependency | changed/changed 14 |
| sismic | sismic.exceptions.InvariantError | project | unsendable/replaced 2 |
| sismic | sismic.exceptions.PostconditionError | project | unsendable/replaced 4 |
| sismic | sismic.exceptions.PreconditionError | project | unsendable/replaced 4 |
| sismic | sismic.exceptions.PropertyStatechartError | project | unsendable/replaced 2 |
