# By hand, scored by p3/handscore3.py

P5 crash: 20 of 20 real, 18 of 20 needed: pass

P5 fine: 1 of 20 with a fault or no answer, at most 2: pass

P7: 9 of 10 hold an object in a named attribute, 8 of 10 needed: pass

Of the classes of P7, with a real fault: 3; changed: 1

| group | class | site | pool | detail | check of the tool | holds |
|---|---|---|---|---|---|---|
| fine | ruyaml.constructor.DuplicateKeyFutureWarning | ruyaml/constructor.py:312 (given as a warning) | equal |  | ['ok', ': '] |  |
| fine | ruyaml.parser.ParserError | ruyaml/parser.py:230 | equal |  | ['ok', ': '] |  |
| carries | asyncio_mqtt.error.MqttConnectError | asyncio_mqtt/client.py:690 | breaks |  | ['crash', "TypeError: MqttConnectError.__init__() missing 1 required positional argument: 'rc'"] | {'rc': 'paho.mqtt.reasoncodes.ReasonCodes'} |
| fine | vercel.queue._internal.errors.ConsumerRegistryNotConfiguredError | vercel/queue/_internal/response.py:68 | equal |  | ['ok', ': '] |  |
| fine | vercel.queue._internal.client._DuplicateMessageRedirect | vercel/queue/_internal/client.py:1094 | equal |  | ['ok', ': '] |  |
| carries | returns.primitives.exceptions.UnwrapFailedError | returns/maybe.py:381 | equal |  | ['ok', ': '] | {'halted_container': 'returns.maybe._Nothing'} |
| crash | kopf._cogs.clients.errors.APIServerError | kopf/_cogs/clients/errors.py:189 | breaks |  | ['crash', 'TypeError: APIError.__init__() takes from 1 to 2 positional arguments but 3 were given'] |  |
| crash | kopf._core.engines.activities.ActivityError | kopf/_core/engines/activities.py:146 | breaks |  | ['crash', "TypeError: ActivityError.__init__() missing 1 required keyword-only argument: 'outcomes'"] |  |
| crash | awkward.types._awkward_datashape_parser.VisitError | awkward/types/_awkward_datashape_parser.py:584 | breaks |  | ['crash', "TypeError: VisitError.__init__() missing 2 required positional arguments: 'obj' and 'orig_exc'"] |  |
| fine | amazon_transcribe.exceptions.LimitExceededException | amazon_transcribe/deserialize.py:80 | equal |  | ['ok', ': '] |  |
| crash | apitools.base.py.exceptions.BadStatusCodeError | apitools/base/py/http_wrapper.py:223 | breaks |  | ['crash', "TypeError: HttpError.__init__() missing 2 required positional arguments: 'content' and 'url'"] |  |
| crash | platformio.package.exception.ManifestValidationError | platformio/package/manifest/schema.py:38 | breaks |  | ['crash', "TypeError: ManifestValidationError.__init__() missing 3 required positional arguments: 'messages', 'data', and 'valid_data'"] |  |
| crash | pipecat.services.heygen.api_interactive_avatar.HeygenApiError | pipecat/services/heygen/api_interactive_avatar.py:184 | breaks |  | ['crash', "TypeError: HeygenApiError.__init__() missing 2 required positional arguments: 'status' and 'response_text'"] |  |
| crash | niquests.exceptions.JSONDecodeError | niquests/models.py:1597 | breaks |  | ['crash', "TypeError: JSONDecodeError.__init__() missing 2 required positional arguments: 'doc' and 'pos'"] |  |
| fine | niquests.exceptions.UnrewindableBodyError | niquests/utils.py:1016 | equal |  | ['ok', ': '] |  |
| fine | niquests.exceptions.ChunkedEncodingError | niquests/models.py:1294 | breaks |  | ['crash', "TypeError: IncompleteRead.__init__() missing 1 required positional argument: 'partial'"] |  |
| carries | niquests.exceptions.SSLError | niquests/adapters.py:980 (fills request; the very first is adapters.py:203) | changed | message | ['changed', ': '] | {'request': 'niquests.models.PreparedRequest'} |
| carries | niquests.exceptions.InvalidURL | niquests/adapters.py:854 | equal |  | ['ok', ': '] | {'request': 'niquests.models.PreparedRequest'} |
| crash | yt.packages.urllib3.exceptions.IncompleteRead | yt/packages/urllib3/response.py:599 | breaks |  | ['crash', "TypeError: IncompleteRead.__init__() missing 1 required positional argument: 'expected'"] |  |
| fine | yt.wrapper.py_runner_helpers.YtStandardStreamAccessError | yt/wrapper/py_runner_helpers.py:30 | equal |  | ['ok', ': '] |  |
| fine | yt.wrapper.batch_execution.YtBatchRequestFailedError | yt/wrapper/batch_execution.py:58 | equal |  | ['ok', ': '] |  |
| carries | yt.yson.common.YsonError | yt/yson/common.py:10 | equal |  | ['ok', ': '] | {'code': None} |
| carries | yt.common.YtError | yt/cli/yt_binary.py:422 (fills inner_errors; the very first is cli/command_explain_id.py:12) | equal |  | ['ok', ': '] | {'code': None, 'inner_errors': 'yt.yson.common.YsonError'} |
| crash | gto.exceptions.PathIsUsed | gto/index.py:196 | breaks |  | ['crash', "TypeError: PathIsUsed.__init__() missing 2 required positional arguments: 'name' and 'path'"] |  |
| crash | gto.exceptions.UnknownType | gto/config.py:52 | breaks |  | ['crash', "TypeError: UnknownType.__init__() missing 1 required positional argument: 'types'"] |  |
| fine | gto.exceptions.NotImplementedInGTO | gto/api.py:59 | equal |  | ['ok', ': '] |  |
| crash | versioningit.errors.NoConfigFileError | versioningit/core.py:183 | breaks |  | ['crash', "TypeError: NoConfigFileError.__init__() missing 1 required positional argument: 'project_dir'"] |  |
| crash | stagehand.cdp_client._CDPCommandError | stagehand/cdp_client.py:638 | breaks |  | ['crash', "TypeError: _CDPCommandError.__init__() missing 1 required positional argument: 'error'"] |  |
| fine | jh2.exceptions.NoSuchStreamError | jh2/connection.py:770 | equal |  | ['ok', ': '] |  |
| carries | jh2.exceptions.StreamClosedError | jh2/stream.py:351 (fills _events; the very first is connection.py:772) | equal |  | ['ok', ': '] | {'_events': 'jh2.events.StreamReset'} |
| crash | sagemaker_studio.exceptions.LocalAppError | sagemaker_studio/local_kernel.py:396 | breaks |  | ['crash', "TypeError: LocalAppError.__init__() missing 1 required positional argument: 'detail'"] |  |
| fine | sagemaker_studio.sql_engine._sqlalchemy_redshift_data_api.dbapi.exceptions.StatementLimitExceededError | sagemaker_studio/sql_engine/_sqlalchemy_redshift_data_api/dbapi/exceptions.py:333 | equal |  | ['ok', ': '] |  |
| fine | sagemaker_studio.sql_engine._sqlalchemy_redshift_data_api.dbapi.exceptions.ClusterNotFoundError | sagemaker_studio/sql_engine/_sqlalchemy_redshift_data_api/dbapi/client.py:292 | equal |  | ['ok', ': '] |  |
| crash | elasticapm.conf.ConfigurationError | elasticapm/conf/__init__.py:149 | breaks |  | ['crash', "TypeError: ConfigurationError.__init__() missing 1 required positional argument: 'field_name'"] |  |
| crash | deep_translator.exceptions.TranslationNotFound | deep_translator/baidu.py:103 | breaks |  | ['crash', "TypeError: TranslationNotFound.__init__() missing 1 required positional argument: 'val'"] |  |
| fine | deep_translator.exceptions.MicrosoftAPIerror | deep_translator/microsoft.py:106 | equal |  | ['ok', ': '] |  |
| fine | txtorcon.socks.TtlExpiredError | txtorcon/socks.py:631 (made through the map of codes) | equal |  | ['ok', ': '] |  |
| fine | txtorcon.socks.HostUnreachableError | txtorcon/socks.py:631 (made through the map of codes) | equal |  | ['ok', ': '] |  |
| fine | whatthepatch.exceptions.ParseException | whatthepatch/patch.py:670 | equal |  | ['ok', ': '] |  |
| fine | rx.internal.exceptions.DisposedException | rx/scheduler/eventloopscheduler.py:94 | equal |  | ['ok', ': '] |  |
| fine | dashscope.errors.APITimeoutError | dashscope/applications/agentstudio/streaming.py:69 | equal |  | ['ok', ': '] |  |
| fine | dashscope.applications.agentstudio.exceptions.StreamClosedError | dashscope/applications/agentstudio/streaming.py:123 | equal |  | ['ok', ': '] |  |
| carries | dashscope.errors.APIResponseValidationError | dashscope/transport/sse.py:150 | equal |  | ['ok', ': '] | {'cause': 'pydantic_core._pydantic_core.ValidationError'} |
| crash | hyperopt.exceptions.InvalidAnnotatedParameter | hyperopt/fmin.py:525 | breaks |  | ['crash', "TypeError: InvalidAnnotatedParameter.__init__() missing 1 required positional argument: 'result'"] |  |
| crash | pytensor.compile.debug.debugmode.BadViewMap | pytensor/compile/debug/debugmode.py:599 | replaced | builtins.AttributeError | ['unsendable', "AttributeError: Can't get local object 'pytensor_view.<locals>.Same'"] |  |
| crash | pytensor.gradient.GradientError | pytensor/gradient.py:1959 | breaks |  | ['crash', "TypeError: GradientError.__init__() missing 9 required positional arguments: 'arg', 'err_pos', 'shape', 'val1', 'val2', 'abs_err', 'rel_err', 'abs_tol', and 'rel_tol'"] |  |
| carries | strawberry_django.exceptions.MissingFieldArgumentError | strawberry_django/fields/filter_order.py:60 | replaced | builtins.AttributeError | ['unsendable', "AttributeError: Can't get local object 'strawberry_missing.<locals>.search'"] | {'args (resolver)': 'strawberry_django.fields.filter_order.FilterOrderFieldResolver'} |
| carries | strawberry_django.exceptions.ForbiddenFieldArgumentError | strawberry_django/fields/filter_order.py:71 | replaced | builtins.AttributeError | ['unsendable', "AttributeError: Can't get local object 'strawberry_forbidden.<locals>.search'"] | {'args (resolver)': 'strawberry_django.fields.filter_order.FilterOrderFieldResolver'} |
| crash | scenedetect.video_stream.FrameRateUnavailable | scenedetect/backends/opencv.py:431 | breaks |  | ['crash', 'TypeError: FrameRateUnavailable.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | scenedetect._cli.config.OptionParseFailure | scenedetect/_cli/config.py:99 | breaks |  | ['crash', "TypeError: OptionParseFailure.__init__() missing 1 required positional argument: 'error'"] |  |
