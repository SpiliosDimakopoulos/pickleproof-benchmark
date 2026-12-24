# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 10 of 10 (100.0%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 0 of 10 (0.0%) | pass |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +2.9% | pass |
| S2 | extra time of report, worst suite over 20 s | +3.9% | pass |
| S3 | suites with at least 10 exceptions checked | 10 | pass |
| S3 | false crash or cannot-be-sent | 0 of 149 (0.0%) | pass |
| S3 | missed real faults | 0 of 149 (0.0%) | pass |
| S3 | `fail` breaks its promise | 0 | pass |

| Beside the marks | Number |
|---|---|
| exceptions checked | 1086 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 149 (0.0%) |
| all exceptions the pool could not answer | 0 of 1086 (0.0%) |
| alarms hidden as a mock | 65 |
| of these, real in the pool | 65 |
| errors of the check itself | 0 |
| changed against equal, either way | 0 |
| not looked at: built in or of the tests | 1 |
| not looked at: more than 20 in one process | 6249 |

Not run in all arms: none

Promise of `fail`: kept everywhere

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| asyncssh | 1935 | 1 | 1 | 1 | 56.0/56.5/55.5 | 56.9/55.5 | 57.6/56.5 | +1.9% | +0.4% | 0 | 0 | 0 | 0 | 523 |
| boltons | 519 | 0 | 0 | 0 | 3.9/2.5/2.5 | 2.5/2.5 | 2.6/2.5 | +2.1% | -0.0% | 0 | 0 | 0 | 0 | 27 |
| cbor2 | 605 | 0 | 0 | 0 | 4.4/3.3/3.3 | 3.5/3.3 | 3.4/3.4 | +3.0% | +3.0% | 0 | 0 | 0 | 0 | 43 |
| dynaconf | 734 | 0 | 0 | 0 | 9.3/8.6/8.6 | 8.5/8.6 | 9.0/8.9 | +3.8% | -1.1% | 0 | 0 | 0 | 0 | 68 |
| mashumaro | 32822 | 0 | 0 | 0 | 70.3/69.9/69.9 | 70.8/70.4 | 72.4/72.8 | +3.9% | +1.0% | 0 | 0 | 0 | 0 | 124 |
| python-box | 1533 | 0 | 0 | 0 | 3.7/3.6/3.7 | 3.6/3.6 | 3.8/3.8 | +2.7% | -2.7% | 0 | 0 | 0 | 0 | 80 |
| python-jose | 470 | 1 | 1 | 1 | 19.3/18.7/18.7 | 18.8/18.7 | 19.1/18.8 | +1.1% | +0.2% | 0 | 0 | 0 | 0 | 94 |
| textx | 340 | 1 | 1 | 1 | 3.7/2.9/2.9 | 3.0/2.9 | 3.1/3.1 | +8.7% | +3.5% | 0 | 0 | 0 | 0 | 61 |
| transitions | 3143 | 0 | 0 | 0 | 20.8/20.6/20.7 | 20.8/20.7 | 20.8/20.9 | +1.0% | +0.3% | 0 | 0 | 0 | 0 | 20 |
| webargs | 507 | 1 | 1 | 1 | 3.2/2.3/2.3 | 2.4/2.3 | 2.4/2.4 | +6.6% | +4.4% | 0 | 0 | 0 | 0 | 46 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| asyncssh | project | changed | 3 |
| asyncssh | project | crash | 4 |
| asyncssh | project | unsendable | 2 |
| boltons | project | changed | 2 |
| boltons | project | crash | 1 |
| boltons | project | unsendable | 1 |
| dynaconf | project | changed | 1 |
| dynaconf | project | unsendable | 1 |
| mashumaro | project | unsendable | 7 |
| python-box | project | changed | 1 |
| textx | dependency | unsendable | 1 |
| textx | project | unsendable | 2 |
| webargs | dependency | crash | 2 |
| webargs | dependency | unsendable | 1 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| asyncssh | asyncssh.misc.BreakReceived | project | changed/changed 4 |
| asyncssh | asyncssh.misc.ChannelOpenError | project | crash/breaks 20 |
| asyncssh | asyncssh.misc.DisconnectError | project | crash/breaks 2 |
| asyncssh | asyncssh.misc.PasswordChangeRequired | project | changed/changed 7 |
| asyncssh | asyncssh.misc.SignalReceived | project | changed/changed 20 |
| asyncssh | asyncssh.misc.TerminalSizeChanged | project | crash/breaks 9 |
| asyncssh | asyncssh.process.ProcessError | project | unsendable/replaced 2 |
| asyncssh | asyncssh.process.TimeoutError | project | unsendable/replaced 1 |
| asyncssh | asyncssh.sftp.SFTPError | project | crash/breaks 2 |
| boltons | boltons.debugutils.TracedTestException | project | unsendable/replaced 1 |
| boltons | boltons.socketutils.MessageTooLong | project | changed/changed 7 |
| boltons | boltons.socketutils.NetstringMessageTooLong | project | crash/breaks 1 |
| boltons | boltons.socketutils.Timeout | project | changed/changed 4 |
| dynaconf | dynaconf.nodes.AccessError | project | changed/changed 10 |
| dynaconf | dynaconf.validator.ValidationError | project | unsendable/replaced 20 |
| mashumaro | mashumaro.exceptions.ExtraKeysError | project | ok/equal 1, unsendable/replaced 6 |
| mashumaro | mashumaro.exceptions.InvalidFieldValue | project | ok/equal 6, unsendable/replaced 14 |
| mashumaro | mashumaro.exceptions.MissingField | project | ok/equal 3, unsendable/replaced 9 |
| mashumaro | mashumaro.exceptions.UnresolvedTypeReferenceError | project | ok/equal 4, unsendable/replaced 6 |
| mashumaro | mashumaro.exceptions.UnserializableField | project | unsendable/replaced 20 |
| mashumaro | mashumaro.exceptions.UnsupportedDeserializationEngine | project | unsendable/replaced 5 |
| mashumaro | mashumaro.exceptions.UnsupportedSerializationEngine | project | unsendable/replaced 4 |
| python-box | box.exceptions.BoxKeyError | project | changed/changed 6, ok/equal 14 |
| textx | arpeggio.NoMatch | dependency | unsendable/replaced 2 |
| textx | textx.exceptions.TextXSemanticError | project | ok/equal 8, unsendable/replaced 12 |
| textx | textx.exceptions.TextXSyntaxError | project | ok/equal 18, unsendable/replaced 2 |
| webargs | aiohttp.web_exceptions.HTTPBadRequest | dependency | crash/breaks 2 |
| webargs | aiohttp.web_exceptions.HTTPUnprocessableEntity | dependency | crash/breaks 7 |
| webargs | werkzeug.exceptions.UnprocessableEntity | dependency | unsendable/replaced 2 |
