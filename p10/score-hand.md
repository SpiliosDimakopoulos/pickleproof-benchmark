# By hand, scored by p3/handscore3.py

P5 crash: 20 of 20 real, 18 of 20 needed: pass

P5 fine: 0 of 20 with a fault or no answer, at most 2: pass

P7: 9 of 10 hold an object in a named attribute, 8 of 10 needed: pass

Of the classes of P7, with a real fault: 0; changed: 1

| group | class | site | pool | detail | check of the tool | holds |
|---|---|---|---|---|---|---|
| fine | keycloak.exceptions.KeycloakPostError | keycloak/keycloak_admin.py:322, by raise_error_from_response | equal |  | ['ok', ': '] |  |
| fine | openapi_core.templating.paths.exceptions.ServerNotFound | openapi_core/templating/paths/finders.py:60 | equal |  | ['ok', ': '] |  |
| carries | pyairtable.exceptions.CircularFormulaError | pyairtable/formulas.py:244 | equal |  | ['ok', ': '] | {'args': 'pyairtable.formulas.Compound'} |
| carries | conan.internal.errors.InternalErrorException | conan/internal/rest/file_uploader.py:44; remote is filled at conan/internal/rest/remote_manager.py:340 | equal |  | ['ok', ': '] | {'remote': 'conan.api.model.remote.Remote'} |
| carries | conan.internal.errors.AuthenticationException | conan/internal/rest/auth_manager.py:102; remote is filled at conan/internal/rest/remote_manager.py:340 | equal |  | ['ok', ': '] | {'remote': 'conan.api.model.remote.Remote'} |
| fine | clerk_backend_api.models.createadminportallinktokenop.CreateAdminPortalLinkTokenAdminPortalLinkTokensResponseBody | clerk_backend_api/admin_portal_link_tokens.py:113 | equal |  | ['ok', ': '] |  |
| fine | clerk_backend_api.models.getapikeyop.GetAPIKeyAPIKeysResponseResponseBody | clerk_backend_api/api_keys.py:571 | equal |  | ['ok', ': '] |  |
| crash | prime_sandboxes.exceptions.VolumeSyncFailedError | prime_sandboxes/volumes.py:292 | breaks |  | ['crash', "TypeError: VolumeSyncFailedError.__init__() missing 1 required positional argument: 'name'"] |  |
| crash | prime_sandboxes.exceptions.VolumeSyncSupersededError | prime_sandboxes/volumes.py:77 | breaks |  | ['crash', "TypeError: VolumeSyncSupersededError.__init__() missing 3 required positional arguments: 'name', 'sync_id', and 'current_sync_id'"] |  |
| carries | prime_sandboxes.core.client.PaymentRequiredError | prime_sandboxes/core/client.py:481, returned | equal |  | ['ok', ': '] | {'__cause__': 'httpx.HTTPStatusError'} |
| carries | prime_sandboxes.exceptions.SandboxFileNotFoundError | prime_sandboxes/sandbox.py:5428 | equal |  | ['ok', ': '] | {'__cause__': 'httpx.HTTPStatusError'} |
| fine | apache_beam.io.azure.blobstorageio.BlobStorageError | apache_beam/io/azure/blobstorageio.py:186 | equal |  | ['ok', ': '] |  |
| crash | pytest_bdd.exceptions.BackgroundError | pytest_bdd/gherkin_parser.py:339, by its table of patterns | breaks |  | ['crash', "TypeError: GherkinParseError.__init__() missing 3 required positional arguments: 'line', 'line_content', and 'filename'"] |  |
| crash | pytest_bdd.exceptions.StepError | pytest_bdd/parser.py:391 | breaks |  | ['crash', "TypeError: GherkinParseError.__init__() missing 3 required positional arguments: 'line', 'line_content', and 'filename'"] |  |
| carries | tableauserverclient.server.endpoint.exceptions.FlowRunCancelledException | tableauserverclient/server/endpoint/flow_runs_endpoint.py:81 | equal |  | ['ok', ': '] | {'flow_run': 'tableauserverclient.models.flow_run_item.FlowRunItem'} |
| carries | tableauserverclient.server.endpoint.exceptions.JobFailedException | tableauserverclient/server/endpoint/jobs_endpoint.py:193 | equal |  | ['ok', ': '] | {'job': 'tableauserverclient.models.job_item.JobItem'} |
| crash | gcovr.formats.gcov.parser.common.NegativeHitsError | gcovr/formats/gcov/parser/common.py, end of raise_if_not_ignored | breaks |  | ['crash', "TypeError: NegativeHitsError.__init__() missing 1 required positional argument: 'persistent_states'"] |  |
| crash | openhands.sdk.llm.exceptions.types.LLMContextWindowTooSmallError | openhands/sdk/llm/llm.py:3260 | breaks |  | ['crash', "ValueError: Cannot specify ',' with 's'."] |  |
| crash | openhands.sdk.marketplace.registry.AmbiguousPluginError | openhands/sdk/marketplace/registry.py:260 | breaks |  | ['crash', "TypeError: AmbiguousPluginError.__init__() missing 1 required positional argument: 'matching_marketplaces'"] |  |
| fine | openhands.sdk.llm.exceptions.types.LLMRateLimitError | openhands/sdk/llm/exceptions/mapping.py:50, returned | equal |  | ['ok', ': '] |  |
| crash | sagemaker.core.exceptions.UnexpectedStatusException | sagemaker/core/remote_function/job.py:2074; the site first drawn, common_utils.py:2600, always ends in an AttributeError of its own | breaks |  | ['crash', "TypeError: UnexpectedStatusException.__init__() missing 2 required positional arguments: 'allowed_statuses' and 'actual_status'"] |  |
| crash | mssql_python._native_fetch._InstallRollbackError | mssql_python/_native_fetch.py:424 | breaks |  | ['crash', 'TypeError: _InstallRollbackError.__init__() takes 3 positional arguments but 4 were given'] |  |
| fine | mssql_python.exceptions.InterfaceError | mssql_python/async_query/_connection_context.py:15 | equal |  | ['ok', ': '] |  |
| fine | pygls.exceptions.JsonRpcInvalidParams | pygls/protocol/json_rpc.py:480 | equal |  | ['ok', ': '] |  |
| fine | scapy.layers.inet.BadFragments | scapy/layers/inet.py:1465; it is caught there, the one that leaves is made at 1496 | equal |  | ['ok', ': '] |  |
| fine | scapy.automaton.Automaton.ErrorState | scapy/automaton.py:1406 | equal |  | ['ok', ': '] |  |
| crash | xhtml2pdf.w3c.cssParser.CSSParseError | xhtml2pdf/w3c/css.py:608 | breaks |  | ['crash', "TypeError: CSSParseError.__init__() missing 1 required positional argument: 'src'"] |  |
| crash | python_on_whales.exceptions.DockerException | python_on_whales/utils.py:198, chosen by get_docker_exception_type; the site first drawn, components/image/cli_wrapper.py:451, always ends in a TypeError of its own | breaks |  | ['crash', "TypeError: DockerException.__init__() missing 1 required positional argument: 'return_code'"] |  |
| crash | python_on_whales.exceptions.NoSuchContainer | python_on_whales/utils.py:198, chosen by get_docker_exception_type | breaks |  | ['crash', "TypeError: DockerException.__init__() missing 1 required positional argument: 'return_code'"] |  |
| crash | robot.errors.ContinueLoop | robot/libraries/BuiltIn.py:3673 | breaks |  | ['crash', 'TypeError: ContinueLoop.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | robot.running.bodyrunner.LimitExceeded | robot/running/bodyrunner.py:887 | breaks |  | ['crash', "TypeError: LimitExceeded.__init__() missing 1 required positional argument: 'message'"] |  |
| crash | inspect_ai._util.compression.DecompressedSizeError | inspect_ai/_util/async_zip.py:537 | breaks |  | ['crash', "ValueError: Cannot specify ',' with 's'."] |  |
| crash | inspect_ai._control.log_dir.samples.SampleUnsupportedError | inspect_ai/_control/log_dir/samples.py:169 | breaks |  | ['crash', "TypeError: SampleUnsupportedError.__init__() missing 1 required positional argument: 'summary'"] |  |
| fine | inspect_ai._eval.evalset.PrunedTaskMissing | inspect_ai/_eval/evalset.py:1911 | equal |  | ['ok', ': '] |  |
| carries | inspect_ai.log._file.LogExcludeDirsError | inspect_ai/log/_file.py:145 | equal |  | ['ok', ': '] | {'message': None} |
| carries | pystache.parser.ParsingError | pystache/parser.py:342 | equal |  | ['ok', ': '] | {'_info': 'pystache.parser.ParsingErrorDetails'} |
| fine | airflow.providers.amazon.aws.exceptions.EcsOperatorError | airflow/providers/amazon/aws/operators/ecs.py:715 | equal |  | ['ok', ': '] |  |
| fine | intelhex.EmptyIntelHexError | intelhex/__init__.py:295 | equal |  | ['ok', ': '] |  |
| fine | intelhex.EOFRecordError | intelhex/__init__.py:154 | equal |  | ['ok', ': '] |  |
| carries | anymail.exceptions.AnymailRequestsAPIError | anymail/backends/base_requests.py:120 | changed | message | ['changed', ': '] | {'email_message': 'anymail.message.AnymailMessage', 'payload': 'anymail.backends.postmark.PostmarkPayload', 'backend': 'anymail.backends.postmark.EmailBackend'} |
| crash | plaid.errors.client_request_error.ClientRequestError | plaid/accounts/raw_client.py:133 | breaks |  | ['crash', "TypeError: ClientRequestError.__init__() missing 1 required positional argument: 'body'"] |  |
| crash | plaid.errors.too_many_requests_error.TooManyRequestsError | plaid/accounts/raw_client.py:111 | breaks |  | ['crash', "TypeError: TooManyRequestsError.__init__() missing 1 required positional argument: 'body'"] |  |
| fine | plaid.legacy.exceptions.ApiTypeError | plaid/legacy/api_client.py:836 | equal |  | ['ok', ': '] |  |
| fine | commitizen.exceptions.BumpCommitFailedError | commitizen/commands/bump.py:417 | equal |  | ['ok', ': '] |  |
| fine | commitizen.exceptions.ConfigFileIsEmpty | commitizen/config/__init__.py:41 | equal |  | ['ok', ': '] |  |
| fine | safety.errors.RequestTimeoutError | safety/platform/http_utils.py:118 | equal |  | ['ok', ': '] |  |
| crash | parallel.NotFoundError | parallel/_client.py:571 | breaks |  | ['crash', "TypeError: APIStatusError.__init__() missing 2 required keyword-only arguments: 'response' and 'body'"] |  |
| crash | parallel.InternalServerError | parallel/_client.py:583 | breaks |  | ['crash', "TypeError: APIStatusError.__init__() missing 2 required keyword-only arguments: 'response' and 'body'"] |  |
| fine | fiona._err.CPLE_AWSSignatureDoesNotMatchError | fiona/_err.pyx:224 by its table of numbers; the wheel has it compiled only, read in the tag 1.10.1 | equal |  | ['ok', ': '] |  |
| fine | fiona._err.CPLE_HttpResponseError | fiona/_err.pyx:224 by its table of numbers; the wheel has it compiled only, read in the tag 1.10.1 | equal |  | ['ok', ': '] |  |
