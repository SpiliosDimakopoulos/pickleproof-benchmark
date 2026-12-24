# By hand, scored by p3/handscore3.py

P5 crash: 20 of 20 real, 18 of 20 needed: pass

P5 fine: 1 of 20 with a fault or no answer, at most 2: pass

P7: 8 of 10 hold an object in a named attribute, 8 of 10 needed: pass

Of the classes of P7, with a real fault: 0; changed: 0

| group | class | site | pool | detail | check of the tool | holds |
|---|---|---|---|---|---|---|
| fine | zmq.error.Again | zmq/_future.py:438 | equal |  | ['ok', ': '] |  |
| fine | pyproject_hooks._impl.UnsupportedOperation | pyproject_hooks/_impl.py:421 | equal |  | ['ok', ': '] |  |
| crash | duckdb.experimental.spark.errors.exceptions.base.PySparkValueError | duckdb/experimental/spark/sql/column.py:668 | breaks |  | ['crash', 'AssertionError: '] |  |
| crash | duckdb.experimental.spark.errors.exceptions.base.PySparkNotImplementedError | duckdb/experimental/spark/sql/dataframe.py:216 | breaks |  | ['crash', 'AssertionError: '] |  |
| fine | fastmcp.exceptions.PromptError | fastmcp/prompts/function_prompt.py:356 | equal |  | ['ok', ': '] |  |
| fine | fastmcp.exceptions.ValidationError | fastmcp/prompts/function_prompt.py:348 | equal |  | ['ok', ': '] |  |
| crash | numba.core.errors.UntypedAttributeError | numba/core/typeinfer.py:718 | breaks |  | ['crash', "TypeError: UntypedAttributeError.__init__() missing 1 required positional argument: 'attr'"] |  |
| fine | numba.core.errors.NumbaInvalidConfigWarning | numba/core/codegen.py:207 | equal |  | ['ok', ': '] |  |
| fine | numba.core.errors.VerificationError | numba/core/ir.py:1346 | equal |  | ['ok', ': '] |  |
| carries | numba.core.errors.NumbaExperimentalFeatureWarning | numba/core/types/npytypes.py:236 | equal |  | ['ok', ': '] | {'loc': None} |
| carries | numba.core.errors.ForbiddenConstruct | numba/core/pylowering.py:466 | equal |  | ['ok', ': '] | {'loc': 'numba.core.ir.Loc'} |
| fine | typeguard.TypeCheckWarning | typeguard/_functions.py:364 | equal |  | ['ok', ': '] |  |
| fine | typeguard.InstrumentationWarning | typeguard/_decorators.py:233 | equal |  | ['ok', ': '] |  |
| crash | parso.parser.InternalParseError | parso/parser.py:137 | breaks |  | ['crash', "TypeError: InternalParseError.__init__() missing 3 required positional arguments: 'type_', 'value', and 'start_pos'"] |  |
| crash | cyclopts.exceptions.TokenizationError | cyclopts/bind.py:61 | breaks |  | ['crash', 'TypeError: TokenizationError.__init__() takes from 1 to 9 positional arguments but 10 were given'] |  |
| crash | cyclopts.exceptions.RequiresEqualsError | cyclopts/bind.py:964 | breaks |  | ['crash', 'TypeError: RequiresEqualsError.__init__() takes from 1 to 9 positional arguments but 11 were given'] |  |
| crash | key_value.aio.errors.key_value.ValueTooLargeError | key_value/aio/stores/keyring/store.py:125, constructor (the store refuses a size only on Windows) | breaks |  | ['crash', "TypeError: ValueTooLargeError.__init__() missing 1 required positional argument: 'max_size'"] |  |
| fine | key_value.aio.errors.wrappers.CorruptedDataError | key_value/aio/wrappers/encryption/base.py:91 | equal |  | ['ok', ': '] |  |
| fine | key_value.aio.errors.wrappers.DecryptionError | key_value/aio/wrappers/encryption/base.py:136 | equal |  | ['ok', ': '] |  |
| carries | typedload.exceptions.TypedloadAttributeError | typedload/dataloader.py:466 | equal |  | ['ok', ': '] | {'type_': 'types.GenericAlias'} |
| carries | typedload.exceptions.TypedloadValueError | typedload/datadumper.py:178 | equal |  | ['ok', ': '] | {'args': None, 'type_': None} |
| crash | polars.io.iceberg._utils.UnconvertiblePredicateError | polars/io/iceberg/_utils.py:1479 | breaks |  | ['crash', "TypeError: UnconvertiblePredicateError.__init__() missing 1 required positional argument: 'reason'"] |  |
| carries | py4j.protocol.Py4JNetworkError | py4j/clientserver.py:530 | equal |  | ['ok', ': '] | {'cause': 'builtins.AttributeError'} |
| crash | litellm.llms.openai.common_utils.OpenAIRejectedResendError | litellm/llms/openai/common_utils.py:752 | breaks |  | ['crash', "TypeError: OpenAIError.__init__() missing 1 required positional argument: 'message'"] |  |
| crash | litellm.llms.azure.audio_transcription.transformation.AzureSpeechAudioTranscriptionException | litellm/llms/azure/audio_transcription/transformation.py:77 | breaks |  | ['crash', "TypeError: BaseLLMException.__init__() missing 1 required positional argument: 'message'"] |  |
| crash | debugpy.common.messaging.JsonIOError | debugpy/common/messaging.py:328 | replaced | builtins.AttributeError | ['unsendable', "AttributeError: Can't get local object 'JsonIOStream.from_socket.<locals>.cleanup'"] |  |
| crash | databricks.sdk.mixins.files._RetryableException | databricks/sdk/mixins/files.py:621 | breaks |  | ['crash', "TypeError: _RetryableException.__init__() missing 2 required positional arguments: 'message' and 'http_status_code'"] |  |
| fine | databricks.sdk.errors.platform.TooManyRequests | databricks/sdk/errors/mapper.py:23 | equal |  | ['ok', ': '] |  |
| fine | databricks.sdk.errors.platform.NotImplemented | databricks/sdk/errors/mapper.py:23 | equal |  | ['ok', ': '] |  |
| fine | hypothesis.errors.FlakyFailure | hypothesis/core.py:1248 | equal |  | ['ok', ': '] |  |
| carries | hypothesis.errors.FlakyReplay | hypothesis/internal/conjecture/datatree.py:1180 | equal |  | ['ok', ': '] | {'_interesting_origins': 'hypothesis.internal.escalation.InterestingOrigin'} |
| fine | wsproto.frame_protocol.ParseFailed | wsproto/frame_protocol.py:304 | equal |  | ['ok', ': '] |  |
| carries | wsproto.utilities.RemoteProtocolError | wsproto/handshake.py:138 | equal |  | ['ok', ': '] | {'event_hint': 'wsproto.events.RejectConnection'} |
| crash | nbconvert.exporters.pdf.LatexFailed | nbconvert/exporters/pdf.py:156, handed over by run_latex; 203 is the first by name | breaks |  | ['crash', "TypeError: LatexFailed.__init__() missing 1 required positional argument: 'output'"] |  |
| fine | beartype.roar._roarexc.BeartypeConfParamException | beartype/_conf/_confoverrides.py:74 | equal |  | ['ok', ': '] |  |
| fine | beartype.roar._roarwarn.BeartypeConfShellVarWarning | beartype/_conf/_confget.py:119 | equal |  | ['ok', ': '] |  |
| crash | langsmith._exceptions.ConflictError | langsmith/_client.py:466 | breaks |  | ['crash', "TypeError: APIStatusError.__init__() missing 2 required keyword-only arguments: 'response' and 'body'"] |  |
| crash | langsmith._response.MissingStreamClassError | langsmith/_response.py:172, constructor | breaks |  | ['crash', 'TypeError: MissingStreamClassError.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | awscli.customizations.cloudtrail.validation.DigestSignatureError | awscli/customizations/cloudtrail/validation.py:413 | breaks |  | ['crash', "TypeError: DigestSignatureError.__init__() missing 1 required positional argument: 'key'"] |  |
| crash | awscli.argprocess.ParamError | awscli/argprocess.py:183 | breaks |  | ['crash', "TypeError: ParamError.__init__() missing 1 required positional argument: 'message'"] |  |
| fine | awscli.botocore.exceptions.InvalidExpressionError | awscli/botocore/utils.py:328, constructor (the site uses the copy named botocore) | equal |  | ['ok', ': '] |  |
| fine | awscli.botocore.exceptions.InvalidDefaultsMode | awscli/botocore/session.py:1083, constructor (the site uses the copy named botocore) | equal |  | ['ok', ': '] |  |
| carries | awscli.botocore.utils.BadIMDSRequestError | awscli/botocore/utils.py:486 | equal |  | ['ok', ': '] | {'request': 'botocore.awsrequest.AWSRequest'} |
| carries | invoke.exceptions.UnexpectedExit | invoke/runners.py:536 | equal |  | ['ok', ': '] | {'result': 'invoke.runners.Result'} |
| carries | invoke.exceptions.ParseError | invoke/parser/parser.py:455 | equal |  | ['ok', ': '] | {'context': 'invoke.parser.context.ParserContext'} |
| crash | antlr4.error.Errors.NoViableAltException | antlr4/atn/ParserATNSimulator.py:1537 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle 'TextIOWrapper' instances"] |  |
| crash | antlr4.error.Errors.InputMismatchException | antlr4/error/ErrorStrategy.py:231 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle 'TextIOWrapper' instances"] |  |
| fine | antlr4.error.Errors.IllegalStateException | antlr4/BufferedTokenStream.py:98 | equal |  | ['ok', ': '] |  |
| fine | antlr4.error.Errors.ParseCancellationException | antlr4/error/ErrorStrategy.py:697 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle 'TextIOWrapper' instances"] |  |
| crash | langgraph_sdk.errors.UnprocessableEntityError | langgraph_sdk/errors.py:201 | breaks |  | ['crash', "TypeError: APIStatusError.__init__() missing 2 required keyword-only arguments: 'response' and 'body'"] |  |
