# By hand, scored by p3/handscore3.py

P5 crash: 20 of 20 real, 18 of 20 needed: pass

P5 fine: 0 of 20 with a fault or no answer, at most 2: pass

P7: 8 of 10 hold an object in a named attribute, 8 of 10 needed: pass

Of the classes of P7, with a real fault: 3; changed: 1

| group | class | site | pool | detail | check of the tool | holds |
|---|---|---|---|---|---|---|
| crash | pylint.utils.pragma_parser.InvalidPragmaError | pylint/utils/pragma_parser.py:63 | breaks |  | ['crash', "TypeError: PragmaParserError.__init__() missing 1 required positional argument: 'token'"] |  |
| crash | pylint.config.exceptions._UnrecognizedOptionError | pylint/config/arguments_manager.py:217 | breaks |  | ['crash', "TypeError: _UnrecognizedOptionError.__init__() missing 1 required positional argument: 'options'"] |  |
| fine | storage3.exceptions.VectorBucketException | storage3/_async/vectors.py:169 | equal |  | ['ok', ': '] |  |
| crash | supabase_auth.errors.AuthApiError | supabase_auth/helpers.py:174 | breaks |  | ['crash', "TypeError: AuthApiError.__init__() missing 2 required positional arguments: 'status' and 'code'"] |  |
| crash | supabase_auth.errors.UserDoesntExist | supabase_auth/_async/gotrue_client.py:756, with a server that knows no user | breaks |  | ['crash', 'TypeError: UserDoesntExist.__init__() takes 1 positional argument but 2 were given'] |  |
| fine | strictyaml.ruamel.scanner.ScannerError | strictyaml/ruamel/scanner.py:324 | equal |  | ['ok', ': '] |  |
| carries | strictyaml.ruamel.constructor.ConstructorError | strictyaml/parser.py:40 | equal |  | ['ok', ': '] | {'context_mark': None, 'problem_mark': 'strictyaml.ruamel.error.StringMark'} |
| crash | awscrt.exceptions.AwsCrtError | awscrt/exceptions.py:26 | breaks |  | ['crash', "TypeError: AwsCrtError.__init__() missing 3 required positional arguments: 'code', 'name', and 'message'"] |  |
| carries | openapi_spec_validator.schemas.backend.jsonschema_rs.JsonschemaRsValidatorError | openapi_spec_validator/schemas/backend/jsonschema_rs.py:92 | changed | message | ['changed', ': '] | {'instance': None, 'schema': None} |
| fine | strands.sandbox.errors.SandboxAbortError | strands/sandbox/stream_process.py:88 | equal |  | ['ok', ': '] |  |
| fine | strands.bidi.models.model.ConnectionTimeoutError | strands/bidi/models/bedrock.py:463 | equal |  | ['ok', ': '] |  |
| fine | curl_cffi.requests.websockets.WebSocketError | curl_cffi/requests/websockets.py:259 | equal |  | ['ok', ': '] |  |
| fine | curl_cffi.requests.exceptions.ImpersonateError | curl_cffi/requests/utils.py:255 | equal |  | ['ok', ': '] |  |
| carries | curl_cffi.requests.exceptions.HTTPError | curl_cffi/requests/models.py:226 | equal |  | ['ok', ': '] | {'response': 'curl_cffi.requests.models.Response'} |
| crash | langfuse.api.organization_models.errors.organization_models_access_denied_error.OrganizationModelsAccessDeniedError | langfuse/api/organization_models/raw_client.py:123 | breaks |  | ['crash', "TypeError: OrganizationModelsAccessDeniedError.__init__() missing 1 required positional argument: 'body'"] |  |
| crash | langfuse.api.organization_models.errors.organization_models_unauthorized_error.OrganizationModelsUnauthorizedError | langfuse/api/organization_models/raw_client.py:112 | breaks |  | ['crash', "TypeError: OrganizationModelsUnauthorizedError.__init__() missing 1 required positional argument: 'body'"] |  |
| fine | langfuse.api.feedback.errors.feedback_not_configured_error.FeedbackNotConfiguredError | langfuse/api/feedback/raw_client.py:91 | equal |  | ['ok', ': '] |  |
| fine | langfuse.api.health.errors.service_unavailable_error.ServiceUnavailableError | langfuse/api/health/raw_client.py:55 | equal |  | ['ok', ': '] |  |
| crash | pytesseract.pytesseract.TesseractNotFoundError | pytesseract/pytesseract.py:280 | breaks |  | ['crash', 'TypeError: TesseractNotFoundError.__init__() takes 1 positional argument but 2 were given'] |  |
| carries | face.errors.DuplicateFlag | face/parser.py:36 | replaced | builtins.AttributeError | ['unsendable', "AttributeError: Can't get local object 'make_sentinel.<locals>.Sentinel'"] | {'prs_res': 'face.parser.CommandParseResult'} |
| carries | face.errors.UnknownFlag | face/parser.py:816 | replaced | builtins.AttributeError | ['unsendable', "AttributeError: Can't get local object 'make_sentinel.<locals>.Sentinel'"] | {'prs_res': 'face.parser.CommandParseResult'} |
| fine | dbt.adapters.exceptions.cache.NewNameAlreadyInCacheError | dbt/adapters/cache.py:143 | equal |  | ['ok', ': '] |  |
| fine | dbt.adapters.exceptions.compilation.SnapshotTargetNotSnapshotTableError | dbt/adapters/base/impl.py:1002 | equal |  | ['ok', ': '] |  |
| carries | dbt.adapters.exceptions.compilation.ApproximateMatchError | dbt/adapters/base/relation.py:193 | equal |  | ['ok', ': '] | {'relation': 'dbt.adapters.base.relation.BaseRelation'} |
| crash | pydantic_ai.tool_manager._ToolUnavailable | pydantic_ai/tool_manager.py:1093 | breaks |  | ['crash', "TypeError: _ToolUnavailable.__init__() missing 1 required positional argument: 'tool'"] |  |
| crash | pydantic_ai.tool_manager._ToolWithdrawn | pydantic_ai/tool_manager.py:1136 | breaks |  | ['crash', "TypeError: _ToolUnavailable.__init__() missing 1 required positional argument: 'tool'"] |  |
| fine | pydantic_ai.exceptions.ConcurrencyLimitExceeded | pydantic_ai/concurrency.py:224 | equal |  | ['ok', ': '] |  |
| fine | pydantic_ai.toolsets._deferred_capability_loader._GatedInSession | pydantic_ai/toolsets/_deferred_capability_loader.py:281 | equal |  | ['ok', ': '] |  |
| carries | pydantic_ai.exceptions.ToolRetryError | pydantic_ai/_agent_graph.py:7685, with a stub of the run | equal |  | ['ok', ': '] | {'tool_retry': 'pydantic_ai.messages.RetryFeedbackPart'} |
| carries | pydantic_ai.exceptions.ContentFilterError | pydantic_ai/images/cloudflare.py:133 (7622 of _agent_graph.py fills no __cause__) | equal |  | ['ok', ': '] | {'__cause__': 'pydantic_ai.exceptions.ModelRequestRejectedError'} |
| crash | acp.contrib.permissions.MissingPermissionOptionsError | acp/contrib/permissions.py:92 | breaks |  | ['crash', 'TypeError: MissingPermissionOptionsError.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | acp.exceptions.RequestError | acp/_jsonrpc.py:14 | breaks |  | ['crash', "TypeError: RequestError.__init__() missing 1 required positional argument: 'message'"] |  |
| carries | inflect.BadUserDefinedPatternError | inflect/__init__.py:2216 | equal |  | ['ok', ': '] | {'args': None} |
| crash | mlflow.tracking.registry.UnsupportedModelRegistryStoreURIException | mlflow/tracking/registry.py:84 | breaks |  | ['crash', "TypeError: UnsupportedModelRegistryStoreURIException.__init__() missing 1 required positional argument: 'supported_uri_schemes'"] |  |
| crash | mlflow.genai.judges.adapters.utils.ChatCompletionError | mlflow/genai/judges/adapters/utils.py:282 | breaks |  | ['crash', "TypeError: ChatCompletionError.__init__() missing 1 required positional argument: 'message'"] |  |
| fine | mlflow.exceptions.ExecutionException | mlflow/projects/__init__.py:204 | equal |  | ['ok', ': '] |  |
| fine | mlflow.models.evaluation.validation.ModelValidationFailedException | mlflow/models/evaluation/validation.py:440 | equal |  | ['ok', ': '] |  |
| crash | gevent._socketcommon.cancel_wait_ex | gevent/_socketcommon.py:514 | breaks |  | ['crash', 'TypeError: cancel_wait_ex.__init__() takes 1 positional argument but 3 were given'] |  |
| carries | gevent.exceptions.LoopExit | gevent/hub.py:681 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot serialize 'Hub' object"] | {'args': 'gevent.hub.Hub'} |
| crash | dbt_common.exceptions.macros.UndefinedCompilationError | dbt_common/clients/jinja.py:541 | breaks |  | ['crash', "TypeError: UndefinedCompilationError.__init__() missing 2 required positional arguments: 'name' and 'node'"] |  |
| crash | dbt_common.exceptions.macros.CaughtMacroErrorWithNodeError | dbt_common/clients/jinja.py:420 | breaks |  | ['crash', "TypeError: CaughtMacroErrorWithNodeError.__init__() missing 2 required positional arguments: 'exc' and 'node'"] |  |
| fine | dbt_common.exceptions.base.DbtInternalError | dbt_common/behavior_flags.py:71 | equal |  | ['ok', ': '] |  |
| fine | dbt_common.exceptions.base.DbtRuntimeError | dbt_common/clients/agate_helper.py:193 | equal |  | ['ok', ': '] |  |
| fine | libcst._exceptions.ParserSyntaxError | libcst/_parser/base_parser.py:114 | equal |  | ['ok', ': '] |  |
| crash | passlib.exc.PasswordTruncateError | passlib/utils/handlers.py:489 | breaks |  | ['crash', "AttributeError: 'str' object has no attribute 'name'"] |  |
| fine | passlib.exc.InvalidTokenError | passlib/totp.py:1246 | equal |  | ['ok', ': '] |  |
| crash | bandit.core.utils.ProfileNotFound | bandit/cli/main.py:117 | breaks |  | ['crash', "TypeError: ProfileNotFound.__init__() missing 1 required positional argument: 'profile'"] |  |
| crash | bandit.core.utils.ConfigError | bandit/core/config.py:42 | breaks |  | ['crash', "TypeError: ConfigError.__init__() missing 1 required positional argument: 'config_file'"] |  |
| fine | langchain_community.utilities.cassandra_database.DatabaseError | langchain_community/utilities/cassandra_database.py:192 | equal |  | ['ok', ': '] |  |
| fine | oauth2client.client.HttpAccessTokenRefreshError | oauth2client/client.py:819 | equal |  | ['ok', ': '] |  |
