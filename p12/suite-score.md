# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 10 of 10 (100.0%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 0 of 10 (0.0%) | pass |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +1.1% | pass |
| S2 | extra time of report, worst suite over 20 s | +1.3% | pass |
| S3 | suites with at least 10 exceptions checked | 10 | pass |
| S3 | false crash or cannot-be-sent | 0 of 71 (0.0%) | pass |
| S3 | missed real faults | 0 of 71 (0.0%) | pass |
| S3 | `fail` breaks its promise | 0 | pass |

| Beside the marks | Number |
|---|---|
| exceptions checked | 1313 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 71 (0.0%) |
| all exceptions the pool could not answer | 0 of 1313 (0.0%) |
| alarms hidden as a mock or a reload | 0 |
| of these, real in the pool | 0 |
| errors of the check itself | 0 |
| changed against equal, either way | 0 |
| not looked at: built in or of the tests | 29 |
| not looked at: more than 20 in one process | 8367 |

Commit of pickleproof: 40f920d2e6340b74f2fea92674fdc7480b4dffdd

Not run in all arms: none

Replaced, seen before any run with pickleproof: none

Runs that stood still. The repeats are of that file alone, with the plugin and without it.

| Suite | Run | Where | Stood still, with and without | Says |
|---|---|---|---|---|

Promise of `fail`: kept everywhere

Another number of classes than in `report`: none

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| caldav | 1058 | 0 | 0 | 0 | 4.8/3.9/4.2 | 4.1/4.0 | 4.4/4.2 | +3.0% | -3.0% | 0 | 0 | 0 | 0 | 216 |
| chalice | 1433 | 0 | 0 | 0 | 70.7/68.6/69.7 | 69.4/69.0 | 69.9/70.5 | +0.7% | -0.8% | 0 | 0 | 0 | 0 | 81 |
| click | 2459 | 0 | 0 | 0 | 5.2/4.1/4.1 | 4.3/4.1 | 4.2/4.2 | +2.4% | +1.2% | 0 | 0 | 0 | 0 | 24 |
| jinja | 909 | 0 | 0 | 0 | 3.5/2.5/2.5 | 2.7/2.5 | 2.5/2.6 | +1.0% | +2.0% | 0 | 0 | 0 | 0 | 91 |
| jsonschema | 7815 | 0 | 0 | 0 | 9.4/8.6/8.9 | 8.8/8.8 | 9.2/9.1 | +3.1% | -0.9% | 0 | 0 | 0 | 0 | 55 |
| kombu | 2507 | 0 | 0 | 0 | 41.2/40.6/40.9 | 40.3/40.7 | 40.5/40.8 | -0.7% | -1.1% | 0 | 0 | 0 | 0 | 125 |
| magic-wormhole | 492 | 0 | 0 | 0 | 40.9/38.6/37.9 | 39.1/38.6 | 37.7/38.6 | -1.1% | +0.7% | 0 | 0 | 0 | 0 | 133 |
| pygithub | 1294 | 0 | 0 | 0 | 34.2/33.8/33.7 | 33.9/33.8 | 34.3/34.1 | +1.3% | +0.2% | 0 | 0 | 0 | 0 | 85 |
| starlette | 1442 | 0 | 0 | 0 | 15.4/14.6/14.5 | 14.5/14.5 | 15.1/14.9 | +2.9% | -0.3% | 0 | 0 | 0 | 0 | 144 |
| websockets | 3143 | 0 | 0 | 0 | 119.8/119.0/119.4 | 119.8/119.0 | 120.1/119.1 | +0.2% | +0.0% | 0 | 0 | 0 | 0 | 359 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| caldav | dependency | unsendable | 1 |
| chalice | dependency | replaced | 5 |
| chalice | project | changed | 6 |
| chalice | project | crash | 4 |
| jinja | project | changed | 3 |
| jsonschema | project | unsendable | 1 |
| kombu | dependency | changed | 3 |
| kombu | dependency | crash | 4 |
| kombu | project | changed | 1 |
| magic-wormhole | project | changed | 1 |
| pygithub | dependency | changed | 1 |
| starlette | project | crash | 4 |
| websockets | project | changed | 1 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| caldav | lxml.etree.XMLSyntaxError | dependency | unsendable/replaced 1 |
| chalice | botocore.errorfactory.BadRequestException | dependency | replaced/replaced 1 |
| chalice | botocore.errorfactory.InvalidParameterValueException | dependency | replaced/replaced 1 |
| chalice | botocore.errorfactory.NotFoundException | dependency | replaced/replaced 2 |
| chalice | botocore.errorfactory.ResourceInUseException | dependency | replaced/replaced 1 |
| chalice | botocore.errorfactory.TooManyRequestsException | dependency | replaced/replaced 5 |
| chalice | chalice.awsclient.DeploymentPackageTooLargeError | project | crash/breaks 6 |
| chalice | chalice.awsclient.LambdaClientError | project | crash/breaks 5 |
| chalice | chalice.cli.factory.NoSuchFunctionError | project | crash/breaks 2 |
| chalice | chalice.cli.factory.UnknownConfigFileVersion | project | changed/changed 1 |
| chalice | chalice.deploy.deployer.ChaliceDeploymentError | project | changed/changed 2 |
| chalice | chalice.deploy.executor.UnresolvedValueError | project | crash/breaks 2 |
| chalice | chalice.deploy.packager.NoSuchPackageError | project | changed/changed 1 |
| chalice | chalice.deploy.packager.UnsupportedPackageError | project | changed/changed 1 |
| chalice | chalice.deploy.validate.ExperimentalFeatureError | project | changed/changed 1 |
| chalice | chalice.pipeline.InvalidCodeBuildPythonVersion | project | changed/changed 4 |
| jinja | jinja2.exceptions.TemplateAssertionError | project | changed/changed 6 |
| jinja | jinja2.exceptions.TemplateSyntaxError | project | changed/changed 19, ok/equal 1 |
| jinja | jinja2.exceptions.TemplatesNotFound | project | changed/changed 5 |
| jsonschema | jsonschema.exceptions.SchemaError | project | ok/equal 17, unsendable/replaced 3 |
| kombu | amqp.exceptions.ChannelError | dependency | changed/changed 20 |
| kombu | amqp.exceptions.RecoverableConnectionError | dependency | changed/changed 2 |
| kombu | amqp.exceptions.ResourceError | dependency | changed/changed 1 |
| kombu | azure.servicebus.exceptions.OperationTimeoutError | dependency | crash/breaks 1 |
| kombu | azure.servicebus.exceptions.ServiceBusCommunicationError | dependency | crash/breaks 1 |
| kombu | azure.servicebus.exceptions.ServiceBusConnectionError | dependency | crash/breaks 1 |
| kombu | azure.servicebus.exceptions.ServiceBusServerBusyError | dependency | crash/breaks 1 |
| kombu | kombu.exceptions.InconsistencyError | project | changed/changed 1 |
| magic-wormhole | wormhole.errors.ServerConnectionError | project | changed/changed 5, ok/equal 1 |
| pygithub | requests.exceptions.RetryError | dependency | changed/changed 1 |
| starlette | starlette.exceptions.HTTPException | project | crash/breaks 20 |
| starlette | starlette.exceptions.WebSocketException | project | crash/breaks 2 |
| starlette | starlette.routing.NoMatchFound | project | crash/breaks 6 |
| starlette | starlette.testclient.WebSocketDenialResponse | project | crash/breaks 10 |
| websockets | websockets.exceptions.TooManyFragments | project | changed/changed 4 |
