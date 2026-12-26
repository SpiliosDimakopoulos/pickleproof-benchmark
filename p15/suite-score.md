# Score of the suites, S0 to S3 (made by p3/suite_score3.py; unit of S3 = one checked exception)

| Mark | What | Number | Result |
|---|---|---|---|
| S0 | suites that ran in all arms | 11 of 12 (91.7%) | pass |
| S1 | suites with a fault of the plugin, or incomplete | 1 of 12 (8.3%) | FAIL |
| S1 | tests that did not come back or stayed open | 0 | pass |
| S2 | extra time of report, median suite | +2.3% | pass |
| S2 | extra time of report, worst suite over 20 s | +0.5% | pass |
| S3 | suites with at least 10 exceptions checked | 9 | pass |
| S3 | false crash or cannot-be-sent | 0 of 243 (0.0%) | pass |
| S3 | missed real faults | 0 of 243 (0.0%) | pass |
| S3 | `fail` breaks its promise | 1 | FAIL |

| Beside the marks | Number |
|---|---|
| exceptions checked | 894 |
| tests left out, not the same without the plugin | 0 |
| alarms the pool could not answer | 0 of 243 (0.0%) |
| all exceptions the pool could not answer | 0 of 894 (0.0%) |
| alarms hidden as a mock or a reload | 5 |
| of these, real in the pool | 5 |
| errors of the check itself | 0 |
| changed against equal, either way | 1 |
| not looked at: built in or of the tests | 19 |
| not looked at: more than 20 in one process | 1483 |

Commit of pickleproof: 0d54f33df1b5897c2583b7e70d5736e42a1e1862

Not run in all arms: briefcase: fail: exit timeout; fail: 4298 tests, not 4607; fail stood still: did not come back

Replaced, seen before any run with pickleproof: none

Runs that stood still. The repeats are of that file alone, with the plugin and without it.

| Suite | Run | Where | Stood still, with and without | Says |
|---|---|---|---|---|
| briefcase | repeats: whole fail | tests/platforms/web/static/test_dev.py::test_run_dev_app_raises_unsupported_command_error | 3 of 3, 0 of 3 | not repeated 10 times |
| briefcase | fail | tests/platforms/web/static/test_dev.py::test_run_dev_app_raises_unsupported_command_error | 0 of 30, 0 of 30 | did not come back |

Promise of `fail`: briefcase: 0 finish rows

Another number of classes than in `report`: briefcase: 41 in `report`, 37 compared

| Suite | Tests | Exit none | off | report | Seconds none | off | report | Extra report | Extra off | Left out | Differ, also without | quiet | fault | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| astroquery | 4903 | 0 | 0 | 0 | 44.7/41.5/43.9 | 41.0/40.9 | 42.7/40.9 | -4.8% | -6.6% | 0 | 0 | 0 | 0 | 101 |
| briefcase | 4607 | 0 | 0 | 0 | 33.3/31.5/32.0 | 30.5/30.5 | 31.3/31.0 |  |  | 0 | 0 | 0 | 310 | 207 |
| cinderclient | 742 | 0 | 0 | 0 | 9.7/9.2/9.1 | 9.3/9.0 | 9.5/9.4 | +3.3% | -0.3% | 0 | 0 | 0 | 0 | 24 |
| craft-store | 153 | 0 | 0 | 0 | 1.9/1.5/1.6 | 1.6/1.6 | 1.7/1.6 | +4.8% | +3.2% | 0 | 0 | 0 | 0 | 22 |
| fava | 624 | 0 | 0 | 0 | 8.6/7.1/7.0 | 7.1/7.1 | 7.5/7.3 | +4.2% | +0.0% | 0 | 0 | 0 | 0 | 104 |
| heatclient | 818 | 0 | 0 | 0 | 5.3/4.8/4.6 | 4.7/4.7 | 5.0/5.0 | +4.7% | -1.0% | 0 | 0 | 0 | 0 | 46 |
| ironic-python-agent | 1401 | 0 | 0 | 0 | 37.8/37.0/37.1 | 37.3/36.8 | 37.3/37.2 | +0.5% | -0.0% | 0 | 0 | 0 | 0 | 75 |
| junos-eznc | 932 | 0 | 0 | 0 | 10.5/10.1/9.9 | 9.9/9.8 | 10.0/10.0 | -0.8% | -2.0% | 0 | 0 | 0 | 0 | 69 |
| neutron-lib | 2358 | 0 | 0 | 0 | 17.2/15.7/16.8 | 16.1/15.9 | 16.2/15.9 | -4.5% | -4.9% | 0 | 0 | 0 | 0 | 76 |
| os-brick | 1215 | 0 | 0 | 0 | 5.1/4.7/4.7 | 4.7/4.7 | 4.8/4.7 | +1.1% | -0.5% | 0 | 0 | 0 | 0 | 3 |
| oslo.db | 571 | 0 | 0 | 0 | 4.5/4.4/4.3 | 4.4/4.3 | 4.6/4.4 | +2.3% | -0.6% | 0 | 0 | 0 | 0 | 7 |
| patroni | 883 | 0 | 0 | 0 | 16.2/15.7/15.1 | 15.9/15.4 | 16.6/16.5 | +5.6% | -0.0% | 0 | 0 | 0 | 0 | 160 |

Classes with a finding, by suite and owner

| Suite | Owner | Finding | Classes |
|---|---|---|---|
| astroquery | dependency | changed | 1 |
| briefcase | dependency | unsendable | 1 |
| briefcase | project | crash | 8 |
| cinderclient | project | crash | 2 |
| craft-store | project | changed | 4 |
| craft-store | project | crash | 5 |
| craft-store | project | unsendable | 1 |
| fava | project | changed | 5 |
| fava | project | crash | 24 |
| ironic-python-agent | project | changed | 1 |
| ironic-python-agent | project | crash | 12 |
| junos-eznc | dependency | unsendable | 1 |
| junos-eznc | project | crash | 5 |
| junos-eznc | project | unsendable | 15 |
| neutron-lib | dependency | changed | 3 |
| neutron-lib | dependency | crash | 1 |
| neutron-lib | project | changed | 1 |
| neutron-lib | project | crash | 3 |
| oslo.db | project | changed | 1 |
| patroni | dependency | changed | 1 |
| patroni | project | unsendable | 1 |

By class: check/pool and number of exceptions, without the classes that are fine everywhere

| Suite | Class | Owner | Check/pool |
|---|---|---|---|
| astroquery | pyvo.dal.exceptions.DALFormatError | dependency | changed/changed 2 |
| briefcase | briefcase.exceptions.BadNetworkResourceError | project | crash/breaks 1 |
| briefcase | briefcase.exceptions.BriefcaseError | project | crash/breaks 2 |
| briefcase | briefcase.exceptions.CorruptContentError | project | crash/breaks 6 |
| briefcase | briefcase.exceptions.IncompatibleToolError | project | crash/breaks 2 |
| briefcase | briefcase.exceptions.MissingNetworkResourceError | project | crash/breaks 1, ok/equal 2 |
| briefcase | briefcase.exceptions.MissingStubBinary | project | crash/breaks 1 |
| briefcase | briefcase.exceptions.MissingSupportPackage | project | crash/breaks 2 |
| briefcase | briefcase.exceptions.UnsupportedPythonVersion | project | crash/breaks 7 |
| briefcase | tenacity.RetryError | dependency | unsendable/replaced 1 |
| cinderclient | cinderclient.exceptions.ClientException | project | crash/breaks 2 |
| cinderclient | cinderclient.exceptions.UnsupportedAttribute | project | crash/breaks 6, ok/equal 9 |
| craft-store | craft_store.errors.CandidTokenKindError | project | changed/changed 2 |
| craft-store | craft_store.errors.CandidTokenTimeoutError | project | changed/changed 2 |
| craft-store | craft_store.errors.CandidTokenValueError | project | changed/changed 2 |
| craft-store | craft_store.errors.CredentialsAlreadyAvailable | project | crash/breaks 1 |
| craft-store | craft_store.errors.CredentialsNotParseable | project | changed/changed 4 |
| craft-store | craft_store.errors.CredentialsUnavailable | project | crash/breaks 2 |
| craft-store | craft_store.errors.KeyringUnlockError | project | crash/breaks 1 |
| craft-store | craft_store.errors.NetworkError | project | crash/breaks 2 |
| craft-store | craft_store.errors.NoKeyringError | project | crash/breaks 1 |
| craft-store | craft_store.errors.StoreServerError | project | unsendable/replaced 3 |
| fava | fava.cli.NonAbsolutePathError | project | changed/changed 1 |
| fava | fava.core.EntryNotFoundForHashError | project | crash/breaks 1 |
| fava | fava.core.StatementMetadataInvalidError | project | crash/breaks 2 |
| fava | fava.core.documents.NotADocumentsFolderError | project | crash/breaks 1 |
| fava | fava.core.documents.NotAValidAccountError | project | crash/breaks 1 |
| fava | fava.core.fava_options.NotARegularExpressionError | project | changed/changed 1 |
| fava | fava.core.fava_options.UnknownLocaleOptionError | project | changed/changed 2 |
| fava | fava.core.fava_options.UnsupportedLanguageOptionError | project | changed/changed 1 |
| fava | fava.core.file.ExternallyChangedError | project | crash/breaks 3 |
| fava | fava.core.file.InvalidUnicodeError | project | crash/breaks 1 |
| fava | fava.core.file.NonSourceFileError | project | crash/breaks 1 |
| fava | fava.core.filters.AdvancedFilterParseError | project | crash/breaks 1 |
| fava | fava.core.filters.TimeFilterParseError | project | crash/breaks 1 |
| fava | fava.core.ingest.ImportConfigDuplicateImporterError | project | crash/breaks 1 |
| fava | fava.core.ingest.ImportConfigInvalidError | project | crash/breaks 7 |
| fava | fava.core.ingest.ImporterHookError | project | crash/breaks 6 |
| fava | fava.core.ingest.ImporterInvalidTypeError | project | crash/breaks 1 |
| fava | fava.core.query_shell.QueryCompilationError | project | crash/breaks 2 |
| fava | fava.core.query_shell.QueryNotFoundError | project | crash/breaks 2 |
| fava | fava.core.query_shell.QueryParseError | project | crash/breaks 2 |
| fava | fava.core.query_shell.TooManyRunArgsError | project | crash/breaks 2 |
| fava | fava.ext.ExtensionConfigError | project | crash/breaks 1 |
| fava | fava.json_api.ValidationError | project | crash/breaks 2 |
| fava | fava.serialisation.InvalidAmountError | project | crash/breaks 1 |
| fava | fava.util.date.FyeHasNoQuartersError | project | crash/breaks 1 |
| fava | fava.util.date.InvalidDateRangeError | project | crash/breaks 5 |
| fava | fava.util.date_parser.NoSuchPeriodError | project | crash/breaks 7 |
| fava | fava.util.parsing.UnexpectedEndError | project | crash/breaks 11 |
| fava | fava.util.parsing.UnexpectedTokenError | project | changed/changed 20 |
| ironic-python-agent | ironic_python_agent.errors.BlockDeviceEraseError | project | crash/breaks 1 |
| ironic-python-agent | ironic_python_agent.errors.BlockDeviceError | project | crash/breaks 1 |
| ironic-python-agent | ironic_python_agent.errors.CommandExecutionError | project | crash/breaks 12 |
| ironic-python-agent | ironic_python_agent.errors.DeviceNotFound | project | crash/breaks 3 |
| ironic-python-agent | ironic_python_agent.errors.HeartbeatConnectionError | project | crash/breaks 1 |
| ironic-python-agent | ironic_python_agent.errors.HeartbeatError | project | crash/breaks 4 |
| ironic-python-agent | ironic_python_agent.errors.ImageDownloadError | project | crash/breaks 9 |
| ironic-python-agent | ironic_python_agent.errors.ImageDownloadFatalError | project | crash/breaks 3 |
| ironic-python-agent | ironic_python_agent.errors.ImageDownloadTimeoutError | project | crash/breaks 1 |
| ironic-python-agent | ironic_python_agent.errors.ImageWriteError | project | crash/breaks 1 |
| ironic-python-agent | ironic_python_agent.errors.InvalidCommandParamsError | project | crash/breaks 10 |
| ironic-python-agent | ironic_python_agent.errors.ServiceLookupFailure | project | changed/changed 2 |
| ironic-python-agent | ironic_python_agent.errors.SoftwareRAIDError | project | crash/breaks 13 |
| junos-eznc | jnpr.junos.exception.CommitError | project | crash/breaks 2, unsendable/replaced 1 |
| junos-eznc | jnpr.junos.exception.ConfigLoadError | project | unsendable/replaced 4 |
| junos-eznc | jnpr.junos.exception.ConnectAuthError | project | unsendable/replaced 2 |
| junos-eznc | jnpr.junos.exception.ConnectClosedError | project | unsendable/replaced 5 |
| junos-eznc | jnpr.junos.exception.ConnectError | project | crash/breaks 1, unsendable/replaced 2 |
| junos-eznc | jnpr.junos.exception.ConnectNotMasterError | project | unsendable/replaced 1 |
| junos-eznc | jnpr.junos.exception.ConnectRefusedError | project | unsendable/replaced 1 |
| junos-eznc | jnpr.junos.exception.ConnectTimeoutError | project | unsendable/replaced 1 |
| junos-eznc | jnpr.junos.exception.ConnectUnknownHostError | project | unsendable/replaced 1 |
| junos-eznc | jnpr.junos.exception.LockError | project | crash/breaks 1, unsendable/replaced 1 |
| junos-eznc | jnpr.junos.exception.PermissionError | project | unsendable/replaced 1 |
| junos-eznc | jnpr.junos.exception.ProbeError | project | unsendable/replaced 1 |
| junos-eznc | jnpr.junos.exception.RpcError | project | ok/equal 5, unsendable/replaced 15 |
| junos-eznc | jnpr.junos.exception.RpcTimeoutError | project | unsendable/replaced 9 |
| junos-eznc | jnpr.junos.exception.SwRollbackError | project | crash/breaks 3 |
| junos-eznc | jnpr.junos.exception.UnlockError | project | crash/breaks 1, unsendable/replaced 1 |
| junos-eznc | ncclient.operations.rpc.RPCError | dependency | unsendable/replaced 5 |
| junos-eznc | pyparsing.exceptions.ParseException | dependency | ok/changed 1 |
| neutron-lib | neutron_lib.exceptions.BadRequest | project | changed/changed 2 |
| neutron-lib | neutron_lib.exceptions.InvalidInput | project | crash/breaks 16 |
| neutron-lib | neutron_lib.exceptions.InvalidServiceType | project | crash/breaks 1 |
| neutron-lib | neutron_lib.exceptions.MultipleExceptions | project | crash/breaks 2 |
| neutron-lib | oslo_db.exception.DBConnectionError | dependency | changed/changed 2 |
| neutron-lib | oslo_db.exception.DBDeadlock | dependency | changed/changed 2 |
| neutron-lib | oslo_db.exception.DBError | dependency | changed/changed 15 |
| neutron-lib | oslo_db.exception.RetryRequest | dependency | crash/breaks 1, ok/equal 4 |
| oslo.db | oslo_db.exception.DBConnectionError | project | changed/changed 1 |
| patroni | patroni.dcs.kubernetes.K8sClient.rest.ApiException | project | ok/equal 2, unsendable/replaced 1 |
| patroni | urllib3.exceptions.ReadTimeoutError | dependency | changed/changed 2 |
