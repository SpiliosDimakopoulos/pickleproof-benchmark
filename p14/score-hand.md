# By hand, scored by p3/handscore3.py

P5 crash: 20 of 20 real, 18 of 20 needed: pass

P5 fine: 0 of 20 with a fault or no answer, at most 2: pass

P7: 6 of 10 hold an object in a named attribute, 8 of 10 needed: FAIL

Of the classes of P7, with a real fault: 1; changed: 0

| group | class | site | pool | detail | check of the tool | holds |
|---|---|---|---|---|---|---|
| fine | triad.exceptions.NoneArgumentError | triad/utils/assertion.py:61 | equal |  | ['ok', ': '] |  |
| carries | zenpy.lib.exception.RecordNotFoundException | zenpy/lib/api.py:392 | equal |  | ['ok', ': '] | {'response': 'requests.models.Response'} |
| crash | perplexity._response.MissingStreamClassError | perplexity/_response.py:173 | breaks |  | ['crash', 'TypeError: MissingStreamClassError.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | perplexity.APIConnectionError | perplexity/_base_client.py:1046 | breaks |  | ['crash', 'TypeError: APIConnectionError.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | hogland._errors.ValidationError | hogland/_errors.py:77 | breaks |  | ['crash', "TypeError: APIError.__init__() missing 1 required keyword-only argument: 'status_code'"] |  |
| crash | hogland._errors.ServerError | hogland/_errors.py:77 | breaks |  | ['crash', "TypeError: APIError.__init__() missing 1 required keyword-only argument: 'status_code'"] |  |
| carries | nab.config.errors.SourceConfigError | nab/config/assignments.py:101 | equal |  | ['ok', ': '] | {'args': None} |
| crash | chargebee.api_error.OperationFailedError | chargebee/http_request.py:367 | breaks |  | ['crash', "TypeError: OperationFailedError.__init__() missing 1 required positional argument: 'json_obj'"] |  |
| crash | together._response.MissingStreamClassError | together/_response.py:172 | breaks |  | ['crash', 'TypeError: MissingStreamClassError.__init__() takes 1 positional argument but 2 were given'] |  |
| fine | together.APITimeoutError | together/_base_client.py:1030 | equal |  | ['ok', ': '] |  |
| crash | posthoganalytics.emails.EmailError | posthoganalytics/emails.py:953 | breaks |  | ['crash', 'TypeError: EmailError.__init__() takes 1 positional argument but 2 were given'] |  |
| fine | posthoganalytics.feature_flags.InconclusiveMatchError | posthoganalytics/_feature_flags_v2.py:1622 | equal |  | ['ok', ': '] |  |
| fine | posthoganalytics.feature_flags._DeferredRegex | posthoganalytics/feature_flags.py:1699 | equal |  | ['ok', ': '] |  |
| crash | microsoft_agents.hosting.core.activity_handler._InvokeResponseException | microsoft_agents/hosting/core/activity_handler.py:520 | breaks |  | ['crash', "TypeError: _InvokeResponseException.__init__() missing 1 required positional argument: 'status_code'"] |  |
| crash | vercel.sandbox._internal.errors.SandboxFilesystemCommandError | vercel/sandbox/_internal/service.py:1038 | breaks |  | ['crash', "TypeError: SandboxFilesystemCommandError.__init__() missing 4 required keyword-only arguments: 'paths', 'exit_code', 'stdout', and 'stderr'"] |  |
| carries | vercel.sandbox._internal.errors.SandboxResponseError | vercel/sandbox/_internal/api_client.py:614 | equal |  | ['ok', ': '] | {'data': None} |
| crash | soda_core.common.exceptions.ContractNotFoundException | soda_core/common/soda_cloud.py:1657 | breaks |  | ['crash', "AttributeError: 'str' object has no attribute 'to_string'"] |  |
| fine | soda_core.common.exceptions.ContractParserException | soda_core/contracts/impl/contract_yaml.py:252 | equal |  | ['ok', ': '] |  |
| fine | kagglehub.exceptions.UnauthenticatedError | kagglehub/auth.py:163 | equal |  | ['ok', ': '] |  |
| crash | whoosh.index.IndexVersionError | whoosh/index.py:648 | breaks |  | ['crash', "TypeError: IndexVersionError.__init__() missing 1 required positional argument: 'version'"] |  |
| crash | dvc_objects.fs.errors.RemoteMissingDepsError | dvc_objects/fs/base.py:280 | breaks |  | ['crash', "TypeError: RemoteMissingDepsError.__init__() missing 2 required positional arguments: 'protocol' and 'url'"] |  |
| fine | eventlet.green.http.client.RemoteDisconnected | eventlet/green/http/client.py:320 | equal |  | ['ok', ': '] |  |
| fine | eventlet.green.http.client.BadStatusLine | eventlet/green/http/client.py:333 | equal |  | ['ok', ': '] |  |
| fine | gribapi.errors.InvalidGribError | gribapi/errors.py:386 | equal |  | ['ok', ': '] |  |
| fine | gribapi.errors.ConceptNoMatchError | gribapi/errors.py:386 | equal |  | ['ok', ': '] |  |
| carries | nab_resolver.errors.ResolutionError | nab_resolver/_search/report.py:67 | equal |  | ['ok', ': '] | {'args (message)': None, 'incompatibility': 'nab_resolver.types.Incompatibility', 'unavailable_ranges': None} |
| crash | nab_provider.yanked.search._AdmissionRequiredError | nab_provider/yanked/search.py:220 | breaks |  | ['crash', "TypeError: _AdmissionRequiredError.__init__() missing 1 required positional argument: 'candidate'"] |  |
| carries | nab_provider.errors.OverrideConflictError | nab_provider/provider.py:1394 | equal |  | ['ok', ': '] | {'args': 'nab_resolver.diagnostics.DiagnosticMessage'} |
| carries | nab_provider.errors.UnsupportedSdistError | nab_provider/_provider/build_remote.py:70 | equal |  | ['ok', ': '] | {'args': None} |
| crash | nebius.aio.request.RequestIsCancelledError | nebius/aio/request.py:664 | breaks |  | ['crash', 'TypeError: RequestIsCancelledError.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | nebius.aio.request.RequestIsSentError | nebius/aio/request.py:591 | breaks |  | ['crash', 'TypeError: RequestIsSentError.__init__() takes 1 positional argument but 2 were given'] |  |
| fine | nebius.aio.service_descriptor.NoMethodsInServiceError | nebius/aio/service_descriptor.py:144 | equal |  | ['ok', ': '] |  |
| carries | nebius.aio.service_error.RequestError | nebius/aio/request.py:781 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle '_thread.RLock' object"] | {'status': 'nebius.aio.service_error.RequestStatusExtended'} |
| crash | crewai_tools.tools.brightdata_tool.brightdata_dataset.BrightDataDatasetToolException | crewai_tools/tools/brightdata_tool/brightdata_dataset.py:508 | breaks |  | ['crash', "TypeError: BrightDataDatasetToolException.__init__() missing 1 required positional argument: 'error_code'"] |  |
| crash | sky.exceptions.ProvisionPrechecksError | sky/jobs/controller.py:1153 | breaks |  | ['crash', "TypeError: ProvisionPrechecksError.__init__() missing 1 required positional argument: 'reasons'"] |  |
| crash | sky.exceptions.AWSAzFetchingError | sky/catalog/data_fetchers/fetch_aws.py:169 | breaks |  | ['crash', "TypeError: AWSAzFetchingError.__init__() missing 1 required positional argument: 'reason'"] |  |
| fine | sky.exceptions.ExecutionRetryableError | sky/backends/cloud_vm_ray_backend.py:3717 | equal |  | ['ok', ': '] | failed: AttributeError |
| fine | sky.exceptions.ServerTemporarilyUnavailableError | sky/server/rest.py:276 | equal |  | ['ok', ': '] |  |
| carries | sky.exceptions.ClusterNotUpError | sky/backends/backend_utils.py:4407 | equal |  | ['ok', ': '] | {'handle': 'sky.backends.cloud_vm_ray_backend.CloudVmRayResourceHandle'} |
| fine | pymarkdown.api.PyMarkdownApiArgumentException | pymarkdown/api.py:762 | equal |  | ['ok', ': '] |  |
| fine | pymarkdown.general.bad_tokenization_error.BadTokenizationError | pymarkdown/file_scan_helper.py:302 | equal |  | ['ok', ': '] |  |
| crash | opensandbox.api.lifecycle.errors.UnexpectedStatus | opensandbox/api/lifecycle/api/credential_vault/get_egress_signing_jwk.py:67 | breaks |  | ['crash', "TypeError: UnexpectedStatus.__init__() missing 1 required positional argument: 'content'"] |  |
| fine | opensandbox.exceptions.sandbox.SandboxConnectionException | opensandbox/adapters/converter/exception_converter.py:111 | equal |  | ['ok', ': '] |  |
| fine | opensandbox.exceptions.sandbox.PoolDestroyIncompleteException | opensandbox/pool_manager.py:114 | equal |  | ['ok', ': '] |  |
| fine | simple_parsing.conflicts.ConflictResolutionError | simple_parsing/conflicts.py:95 | equal |  | ['ok', ': '] |  |
| carries | nab_project._build.errors.BuildBackendError | nab_project/_build/metadata.py:31 | equal |  | ['ok', ': '] | {'args': None} |
| crash | agent_framework._harness._loop_budget.AgentLoopBudgetTimeoutError | agent_framework/_harness/_loop.py:833 | breaks |  | ['crash', 'TypeError: AgentLoopBudgetTimeoutError.__init__() takes 1 positional argument but 2 were given'] |  |
| fine | agent_framework.exceptions.SettingNotFoundError | agent_framework/_settings.py:393 | equal |  | ['ok', ': '] |  |
| carries | lit.ShellEnvironment.InternalShellError | lit/InprocBuiltins.py:24 | equal |  | ['ok', ': '] | {'command': 'lit.ShCommands.Command'} |
| fine | bumpversion.exceptions.MercurialDoesNotSupportSignedTagsException | bumpversion/vcs.py:173 | equal |  | ['ok', ': '] |  |
