# By hand, scored by p3/handscore3.py

P5 crash: 18 of 20 real, 18 of 20 needed: pass

P5 fine: 1 of 20 with a fault or no answer, at most 2: pass

P7: 10 of 10 hold an object in a named attribute, 8 of 10 needed: pass

Of the classes of P7, with a real fault: 2; changed: 2

| group | class | site | pool | detail | check of the tool | holds |
|---|---|---|---|---|---|---|
| fine | airflow.providers.standard.operators.trigger_dagrun.DagIsPaused | airflow/providers/standard/operators/trigger_dagrun.py:300 | equal |  | ['ok', ': '] |  |
| fine | langgraph_api.event_streaming.capabilities.ProtocolV2UnsupportedError | langgraph_api/event_streaming/service.py:775 | breaks |  | ['crash', "AttributeError: 'str' object has no attribute 'error_message'"] |  |
| crash | acme.errors.BadNonce | acme/client.py:792 | breaks |  | ['crash', "TypeError: BadNonce.__init__() missing 2 required positional arguments: 'nonce' and 'error'"] |  |
| crash | agno.knowledge.page.types.SearchUnavailable | agno/knowledge/knowledge.py:636 | breaks |  | ['crash', 'TypeError: PageError.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | agno.fs.errors.VersionConflictError | agno/fs/db.py:449 | breaks |  | ['crash', "TypeError: VersionConflictError.__init__() missing 2 required keyword-only arguments: 'expected' and 'actual'"] |  |
| fine | agno.exceptions.EmbeddingError | agno/knowledge/embedder/base.py:22 | equal |  | ['ok', ': '] |  |
| fine | agno.exceptions.AgentRunException | agno/agents/_response.py:80 | equal |  | ['ok', ': '] |  |
| carries | agno.exceptions.DecisionRefusedError | agno/models/decision/base.py:425 | changed | args | ['changed', ': '] | {'result': 'agno.models.decision.types.DecisionResult'} |
| carries | agno.exceptions.DecisionOutputError | agno/models/decision/base.py:433 | equal |  | ['ok', ': '] | {'result': 'agno.models.decision.types.DecisionResult'} |
| crash | pydantic_handlebars._exceptions.TemplateSchemaError | pydantic_handlebars/_schema.py:707 | breaks |  | ['crash', "TypeError: TemplateSchemaError.__init__() missing 1 required keyword-only argument: 'result'"] |  |
| crash | jsonpath.exceptions.JSONPathRecursionError | jsonpath/segments.py:105 | breaks |  | ['crash', "TypeError: JSONPathRecursionError.__init__() missing 1 required keyword-only argument: 'token'"] |  |
| fine | jsonpath.exceptions.JSONPathValueError | jsonpath/parse.py:669 | equal |  | ['ok', ': '] |  |
| crash | cucumber_expressions.errors.CantEscape | cucumber_expressions/expression_tokenizer.py:87 | breaks |  | ['crash', "TypeError: CantEscape.__init__() missing 1 required positional argument: 'index'"] |  |
| fine | azure.cli.core.azclierror.ArgumentUsageError | azure/cli/core/util.py:1682 | equal |  | ['ok', ': '] |  |
| fine | azure.cli.core.azclierror.DeploymentError | azure/cli/core/commands/arm.py:104 | equal |  | ['ok', ': '] |  |
| carries | azure.cli.core.aaz._help.AAZShowHelp | azure/cli/core/aaz/_utils.py:39, raised on by _arg_action.py:131 once schema is set | equal |  | ['ok', ': '] | {'schema': 'azure.cli.core.aaz._arg.AAZStrArg'} |
| carries | azure.cli.core.azclierror.InvalidArgumentValueError | azure/cli/core/commands/validators.py:109, where error_msg is an object | equal |  | ['ok', ': '] | {'error_msg': 'knack.util.CLIError'} |
| fine | ase.utils.structure_comparator.SpgLibNotFoundError | ase/utils/structure_comparator.py:624 | equal |  | ['ok', ': '] |  |
| fine | ase.io.aims.AimsParseError | ase/io/aims.py:979 | equal |  | ['ok', ': '] |  |
| crash | opik.rest_api.errors.forbidden_error.ForbiddenError | opik/rest_api/attachments/raw_client.py:103 | breaks |  | ['crash', "TypeError: ForbiddenError.__init__() missing 1 required positional argument: 'body'"] |  |
| crash | opik.rest_api.errors.internal_server_error.InternalServerError | opik/rest_api/ollama/raw_client.py:87 | breaks |  | ['crash', "TypeError: InternalServerError.__init__() missing 1 required positional argument: 'body'"] |  |
| fine | opik.file_upload.s3_multipart_upload.s3_upload_error.S3UploadErrorFileIsTooLarge | opik/file_upload/s3_multipart_upload/file_parts_strategy.py:50 | equal |  | ['ok', ': '] |  |
| fine | copier.errors.InteractiveSessionError | copier/_main.py:530 | equal |  | ['ok', ': '] |  |
| carries | copier.errors.CopierAnswersInterrupt | copier/_main.py:689 | replaced | builtins.AttributeError | ['unsendable', "AttributeError: Can't get local object 'Worker._render_context.<locals>.<lambda>'"] | {'answers': 'copier._user_data.AnswersMap', 'last_question': 'copier._user_data.Question'} |
| crash | pybtex.scanner.PrematureEOF | pybtex/scanner.py:100 | breaks |  | ['crash', "AttributeError: 'str' object has no attribute 'filename'"] |  |
| crash | pybtex.database.input.bibtex.DuplicateField | pybtex/database/input/bibtex.py:380, raised by report_error, pybtex/errors.py:73 | breaks |  | ['crash', "TypeError: DuplicateField.__init__() missing 1 required positional argument: 'field_name'"] |  |
| fine | arango.exceptions.SortValidationError | arango/utils.py:167 | equal |  | ['ok', ': '] |  |
| crash | taskipy.exceptions.InvalidVariableError | taskipy/pyproject.py:60 | breaks |  | ['crash', "TypeError: InvalidVariableError.__init__() missing 2 required positional arguments: 'variable' and 'reason'"] |  |
| crash | dbus_fast.errors.DBusError | dbus_fast/aio/proxy_object.py:163 | breaks |  | ['crash', "TypeError: DBusError.__init__() missing 1 required positional argument: 'text'"] |  |
| carries | dropbox.exceptions.RateLimitError | dropbox/dropbox_client.py:802 | equal |  | ['ok', ': '] | {'error': 'dropbox.auth.RateLimitError'} |
| carries | dropbox.exceptions.AuthError | dropbox/dropbox_client.py:783 | equal |  | ['ok', ': '] | {'error': 'dropbox.auth.AuthError'} |
| crash | bleak.exc.BleakDeviceNotFoundError | bleak/backends/bluezdbus/client.py:152 | changed | message, args | ['changed', ': '] |  |
| crash | bleak.exc.BleakDBusError | bleak/backends/bluezdbus/utils.py:53 | changed | message, args | ['changed', ': '] |  |
| fine | bleak.exc.BleakBluetoothNotAvailableError | bleak/backends/bluezdbus/manager.py:497 | equal |  | ['ok', ': '] |  |
| fine | arpeggio.GrammarError | arpeggio/peg.py:239 | equal |  | ['ok', ': '] |  |
| fine | pycognito.exceptions.SoftwareTokenMFAChallengeException | pycognito/aws_srp.py:434 | equal |  | ['ok', ': '] |  |
| fine | algoliasearch.http.exceptions.AlgoliaUnreachableHostException | algoliasearch/http/transporter_sync.py:158 | equal |  | ['ok', ': '] |  |
| crash | pdpyras.PDHTTPError | pdpyras.py:836 | breaks |  | ['crash', "TypeError: PDHTTPError.__init__() missing 1 required positional argument: 'response'"] |  |
| crash | cloudflare.APIStatusError | cloudflare/_client.py:1580, returned by _make_status_error for a status without a class of its own and raised by _base_client.py | breaks |  | ['crash', "TypeError: APIStatusError.__init__() missing 2 required keyword-only arguments: 'response' and 'body'"] |  |
| crash | cloudflare.AuthenticationError | cloudflare/_client.py:1561, raised by _base_client.py | breaks |  | ['crash', "TypeError: APIStatusError.__init__() missing 2 required keyword-only arguments: 'response' and 'body'"] |  |
| crash | box_sdk_gen.box.errors.BoxAPIError | box_sdk_gen/networking/box_network_client.py:347 | breaks |  | ['crash', "TypeError: BoxAPIError.__init__() missing 2 required positional arguments: 'response_info' and 'message'"] |  |
| fine | box_sdk_gen.box.errors.BoxSDKError | box_sdk_gen/box/developer_token_auth.py:61 | equal |  | ['ok', ': '] |  |
| carries | evergreen.errors.exceptions.ActiveTaskMetricsException | evergreen/metrics/buildmetrics.py:284 | changed | message, args | ['changed', ': '] | {'task': 'evergreen.task.Task'} |
| crash | crewai.memory.storage.backend.EmbeddingDimensionMismatchError | crewai/memory/storage/lancedb_storage.py:326 | breaks |  | ['crash', "TypeError: EmbeddingDimensionMismatchError.__init__() missing 1 required positional argument: 'new_dim'"] |  |
| fine | crewai.tools.tool_usage.ToolUsageError | crewai/tools/tool_usage.py:861 | equal |  | ['ok', ': '] |  |
| carries | crewai.tools.tool_failure.ToolExecutionFailedError | crewai/tools/tool_failure.py:385 | breaks |  | ['crash', "AttributeError: 'str' object has no attribute 'summary'"] | {'record': 'crewai.tools.tool_failure.ToolFailureRecord'} |
| carries | crewai.hooks.llm_hooks.LegacyHookBlocked | crewai/hooks/llm_hooks.py:214 | equal |  | ['ok', ': '] | {'source': 'builtins.function'} |
| crash | traceloop.sdk.guardrail.model.GuardInputTypeError | traceloop/sdk/guardrail/guardrail.py:375 | breaks |  | ['crash', "TypeError: GuardInputTypeError.__init__() missing 3 required positional arguments: 'guard_index', 'expected_type', and 'actual_type'"] |  |
| fine | slackblocks.errors.TypeMismatchError | slackblocks/attachments.py:132 | equal |  | ['ok', ': '] |  |
| fine | slackblocks.errors.RangeError | slackblocks/utils.py:295 | equal |  | ['ok', ': '] |  |
