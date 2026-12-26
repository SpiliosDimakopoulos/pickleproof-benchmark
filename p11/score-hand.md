# By hand, scored by p3/handscore3.py

P5 crash: 20 of 20 real, 18 of 20 needed: pass

P5 fine: 1 of 20 with a fault or no answer, at most 2: pass

P7: 7 of 10 hold an object in a named attribute, 8 of 10 needed: FAIL

Of the classes of P7, with a real fault: 0; changed: 2

| group | class | site | pool | detail | check of the tool | holds |
|---|---|---|---|---|---|---|
| fine | pymilvus.exceptions.ClusteringKeyException | pymilvus/orm/schema.py:84 | equal |  | ['ok', ': '] |  |
| carries | fasttransport.errors.APIError | fasttransport/errors.py:216 | changed | args | ['changed', ': '] | {'response': 'httpx2.Response'} |
| fine | pynamodb.exceptions.TransactGetError | pynamodb/connection/base.py:1015 | changed | cause | ['changed', ': '] |  |
| fine | pynamodb.exceptions.ScanError | pynamodb/connection/base.py:1171 | changed | cause | ['changed', ': '] |  |
| carries | smb.smb_structs.ProtocolError | smb/base.py:260 | equal |  | ['ok', ': '] | {'smb_message': 'smb.smb2_structs.SMB2Message'} |
| fine | magic_filter.exceptions.SwitchModeToAll | magic_filter/operations/getitem.py:29 | equal |  | ['ok', ': '] |  |
| carries | runtype.pytypes.LengthMismatchError | runtype/pytypes.py:82 | equal |  | ['ok', ': '] | {'args': 'runtype.pytypes.ProductType'} |
| fine | hatchet_sdk.clients.rest.exceptions.UnauthorizedException | hatchet_sdk/clients/rest/exceptions.py:148 | equal |  | ['ok', ': '] |  |
| fine | hatchet_sdk.clients.rest.exceptions.NotFoundError | hatchet_sdk/clients/rest/exceptions.py:154 | equal |  | ['ok', ': '] |  |
| fine | mss.exception.ScreenShotError | mss/base.py:309 | equal |  | ['ok', ': '] |  |
| fine | fal_client.client.RealtimeError | fal_client/client.py:893 | equal |  | ['ok', ': '] |  |
| crash | vllm.exceptions.EngineFaultedError | vllm/v1/engine/async_llm.py:377 | breaks |  | ['crash', 'TypeError: EngineFaultedError.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | vllm.exceptions.MaxQueuedTokensError | vllm/v1/engine/async_llm.py:410 | breaks |  | ['crash', 'TypeError: MaxQueuedTokensError.__init__() takes 1 positional argument but 2 were given'] |  |
| fine | vllm.exceptions.VLLMValidationError | vllm/config/lora.py:117 | equal |  | ['ok', ': '] |  |
| fine | vllm.exceptions.LoRAAdapterNotFoundError | vllm/lora/worker_manager.py:200 | equal |  | ['ok', ': '] |  |
| crash | suds.BuildError | suds/client.py:264 | breaks |  | ['crash', "TypeError: BuildError.__init__() missing 1 required positional argument: 'exception'"] |  |
| crash | lark_oapi.core.exception.AccessTokenException | lark_oapi/core/access_token/client.py:102 | breaks |  | ['crash', "TypeError: AccessTokenException.__init__() missing 3 required positional arguments: 'code', 'error', and 'error_description'"] |  |
| fine | lark_oapi.core.exception.EventException | lark_oapi/event/dispatcher_handler.py:199 | equal |  | ['ok', ': '] |  |
| crash | marimo._environments.pixi.PixiUnsupportedVersionError | marimo/_environments/pixi.py:123 | breaks |  | ['crash', 'TypeError: PixiUnsupportedVersionError.__init__() takes 1 positional argument but 2 were given'] |  |
| crash | marimo._environments.pixi.PixiNotFoundError | marimo/_environments/pixi.py:106 | breaks |  | ['crash', 'TypeError: PixiNotFoundError.__init__() takes 1 positional argument but 2 were given'] |  |
| fine | marimo._runtime.exceptions.MarimoMissingRefError | marimo/_runtime/exceptions.py:75 | equal |  | ['ok', ': '] |  |
| fine | marimo._plugins.ui._impl.dataframes.dataframe.GetDataFrameError | marimo/_plugins/ui/_impl/dataframes/dataframe.py:277 | equal |  | ['ok', ': '] |  |
| carries | marimo._runtime.exceptions.MarimoRescheduleError | marimo/_runtime/executor/lifecycles/cached.py:348 | equal |  | ['ok', ': '] | {'cells_to_rerun': None} |
| fine | ibm_db_dbi.OperationalError | ibm_db_dbi.py:483 | equal |  | ['ok', ': '] |  |
| fine | ibm_db_dbi.InterfaceError | ibm_db_dbi.py:302 | equal |  | ['ok', ': '] |  |
| carries | onnxscript.rewriter._basics.MatchFailureError | onnxscript/rewriter/_fusion_utils.py:31 | equal |  | ['ok', ': '] | {'args': None} |
| crash | aiogram.exceptions.TelegramForbiddenError | aiogram/client/session/base.py:138 | breaks |  | ['crash', "TypeError: TelegramAPIError.__init__() missing 2 required positional arguments: 'method' and 'message'"] |  |
| crash | aiogram.exceptions.TelegramRetryAfter | aiogram/client/session/base.py:118 | breaks |  | ['crash', "TypeError: TelegramRetryAfter.__init__() missing 3 required positional arguments: 'method', 'message', and 'retry_after'"] |  |
| fine | aiogram.exceptions.UnsupportedKeywordArgument | aiogram/dispatcher/event/telegram.py:77 | equal |  | ['ok', ': '] |  |
| carries | aiogram.exceptions.ClientDecodeError | aiogram/client/session/base.py:96 | equal |  | ['ok', ': '] | {'original': 'pydantic_core._pydantic_core.ValidationError'} |
| crash | apify_client.errors.NotFoundError | apify_client/http_clients/_base.py:795 | breaks |  | ['crash', "TypeError: ApifyApiError.__new__() missing 1 required positional argument: 'attempt'"] |  |
| crash | apify_client.errors.ServerError | apify_client/http_clients/_base.py:795 | breaks |  | ['crash', "TypeError: ApifyApiError.__new__() missing 1 required positional argument: 'attempt'"] |  |
| carries | py_mini_racer._exc.JSPromiseError | py_mini_racer/_context.py:204 | changed | message, args | ['changed', ': '] | {'reason': None} |
| crash | expandvars.NegativeSubStringExpression | expandvars.py:389 | breaks |  | ['crash', "TypeError: NegativeSubStringExpression.__init__() missing 1 required positional argument: 'expr'"] |  |
| crash | llama_cloud.ConflictError | llama_cloud/_client.py:377 | breaks |  | ['crash', "TypeError: APIStatusError.__init__() missing 2 required keyword-only arguments: 'response' and 'body'"] |  |
| crash | llama_cloud.InternalServerError | llama_cloud/_client.py:386 | breaks |  | ['crash', "TypeError: APIStatusError.__init__() missing 2 required keyword-only arguments: 'response' and 'body'"] |  |
| carries | modelscope_hub.errors.QuotaExceededError | modelscope_hub/errors.py, by the map at 527 | equal |  | ['ok', ': '] | {'response': 'requests.models.Response'} |
| carries | modelscope_hub.errors.APIError | modelscope_hub/errors.py, end of raise_for_status, response is filled at modelscope_hub/_legacy_api.py:328; at the site first drawn, _legacy_api.py:1050, it stays empty | equal |  | ['ok', ': '] | {'response': 'requests.models.Response'} |
| crash | azure.ai.ml._utils._path_containment.LocalPathContainmentError | azure/ai/ml/_utils/_path_containment.py:202 | breaks |  | ['crash', "TypeError: LocalPathContainmentError.__init__() missing 1 required positional argument: 'no_personal_data_message'"] |  |
| crash | azure.ai.ml.exceptions.InvalidLocalEndpointError | azure/ai/ml/operations/_local_endpoint_helper.py:52 | breaks |  | ['crash', "TypeError: InvalidLocalEndpointError.__init__() missing 1 required positional argument: 'no_personal_data_message'"] |  |
| fine | azure.ai.ml.exceptions.UserErrorException | azure/ai/ml/dsl/_condition.py:68 | equal |  | ['ok', ': '] |  |
| fine | ibis.common.exceptions.DuplicateUDFError | ibis/backends/impala/__init__.py:955 | equal |  | ['ok', ': '] |  |
| fine | ibis.common.exceptions.MissingReturnAnnotationError | ibis/expr/operations/udf.py:121 | replaced | builtins.AttributeError | ['unsendable', "AttributeError: Can't get local object 'ibis_return.<locals>.shout'"] |  |
| carries | ibis.common.exceptions.InputTypeError | ibis/expr/schema.py:448 | equal |  | ['ok', ': '] | {'args': 'ibis.expr.datatypes.core.Int64'} |
| crash | imagecodecs._lerc.LercError | imagecodecs/_lerc.pyx:308 | breaks |  | ['crash', 'TypeError: __init__() takes exactly 3 positional arguments (2 given)'] |  |
| crash | imagecodecs._webp.WebpError | imagecodecs/_webp.pyx:305 | breaks |  | ['crash', 'TypeError: __init__() takes exactly 3 positional arguments (2 given)'] |  |
| crash | blosc2.hdf5_source.HDF5GroupError | blosc2/hdf5_source.py:1141 | replaced | builtins.TypeError | ['unsendable', "TypeError: cannot pickle '_thread.lock' object"] |  |
| crash | bibtexparser.exceptions.ParserStateException | bibtexparser/splitter.py:196 | breaks |  | ['crash', "TypeError: ParserStateException.__init__() missing 1 required positional argument: 'message'"] |  |
| crash | stone.frontend.exception.InvalidSpec | stone/frontend/frontend.py:48 | breaks |  | ['crash', "TypeError: InvalidSpec.__init__() missing 2 required positional arguments: 'msg' and 'lineno'"] |  |
| fine | stone.backends.python_rsrc.stone_validators.ValidationError | stone/backends/python_rsrc/stone_serializers.py:160 | equal |  | ['ok', ': '] |  |
