"""The by-hand draw of round 10: how each drawn class is raised with the library's own arguments.

class -> (raise site, function). The function reaches the site, or raises with what the site passes ("constructor").
Written from the sources, committed before any of them went through a pool.
"""

import http.server
import json
import os
import struct
import tempfile
import threading
from pathlib import Path


def answering(status, body=b"no", kind="application/json"):
    """The address of a server on this machine that gives one answer to everything."""

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            self.send_response(status)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)

        do_POST = do_PUT = do_HEAD = do_GET

        def log_message(self, *_):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_address[1]}"


def folder(**files):
    """A new folder with these files; "__" in a name stands for "/" and "_dot_" for "."."""
    path = Path(tempfile.mkdtemp())
    for name, text in files.items():
        file = path / name.replace("__", "/").replace("_dot_", ".")
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, "utf-8")
    return path


def suds_build():
    from suds.client import Client

    text = """<?xml version="1.0"?>
<definitions name="shop" targetNamespace="urn:shop" xmlns:tns="urn:shop"
  xmlns="http://schemas.xmlsoap.org/wsdl/" xmlns:xs="http://www.w3.org/2001/XMLSchema">
<types><xs:schema targetNamespace="urn:shop" elementFormDefault="qualified">
<xs:complexType name="Order"><xs:sequence><xs:element name="buyer" type="tns:Missing"/></xs:sequence></xs:complexType>
</xs:schema></types></definitions>"""
    Client((folder(shop_dot_wsdl=text) / "shop.wsdl").as_uri(), cache=None).factory.create("Order")


def marimo_pixi(text=None):
    """With `text` a pixi that prints it, without none at all."""
    from marimo._environments import pixi

    path = Path(tempfile.mkdtemp())
    if text:
        (path / "pixi").write_text(f"#!/bin/sh\necho '{text}'\n", "utf-8")
        (path / "pixi").chmod(0o755)
    os.environ["PATH"] = str(path)
    pixi.ensure_supported_pixi()


def marimo_reschedule():
    from marimo._ast.compiler import compile_cell
    from marimo._runtime.dataflow import DirectedGraph
    from marimo._runtime.executor.lifecycles.cached import CachedLifecycle

    class Stub:  # what the loader puts in place of a value that could not be stored
        __marimo_unhashable__ = True

    graph = DirectedGraph()
    for name, code in {"0": "x = object()", "1": "y = x"}.items():
        graph.register_cell(name, compile_cell(code, cell_id=name))
    CachedLifecycle(graph)._preflight_refs(graph.cells["1"], {"x": Stub()})


def marimo_missing():
    from marimo._ast.compiler import compile_cell
    from marimo._runtime.dataflow import DirectedGraph
    from marimo._runtime.exceptions import MarimoRuntimeException, unwrap_user_exception

    graph = DirectedGraph()
    graph.register_cell("0", compile_cell("x = 1", cell_id="0"))
    try:
        try:
            exec("x", {})
        except NameError as error:
            raise MarimoRuntimeException from error
    except MarimoRuntimeException as error:
        raise unwrap_user_exception(error, graph)


def marimo_frame():
    import marimo
    import pandas
    from marimo._plugins.ui._impl.dataframes.dataframe import EmptyArgs

    frame = marimo.ui.dataframe(pandas.DataFrame({"a": [1]}))
    frame._convert_value({"transforms": [{"type": "no_such_transform"}]})
    frame._get_dataframe(EmptyArgs())


def azure_outside():
    from azure.ai.ml._utils._path_containment import validate_resolved_path_in_spec_root

    validate_resolved_path_in_spec_root("/etc/hosts", folder(job_dot_yml="a: 1"), "code")


def azure_condition():
    from azure.ai.ml import command
    from azure.ai.ml.dsl._condition import condition

    condition(command(command="echo 1", environment="azureml:env:1"))


def azure_endpoint():
    from azure.ai.ml.operations._local_endpoint_helper import _LocalEndpointHelper

    _LocalEndpointHelper(requests_pipeline=None).create_or_update(None)


def stone_spec():
    from stone.frontend.frontend import specs_to_ir

    specs_to_ir([("a.stone", "namespace a\n\nstruct\n")])


def stone_type():
    from stone.backends.python_rsrc.stone_serializers import json_encode

    json_encode(object(), 1)


def telegram(status, content):
    from aiogram import Bot
    from aiogram.client.session.aiohttp import AiohttpSession
    from aiogram.methods import GetMe

    content = content if isinstance(content, str) else json.dumps(content)
    AiohttpSession().check_response(Bot("42:TEST"), GetMe(), status, content)


def telegram_keyword():
    from aiogram import Router

    Router().message.register(lambda message: None, commands=["start"])


def llama(status):
    from llama_cloud import LlamaCloud

    LlamaCloud(api_key="key", base_url=answering(status, b"{}"), max_retries=0).get("/jobs", cast_to=object)


def blosc2_group():
    import blosc2.hdf5_source as source
    import fsspec
    import h5py

    path = Path(tempfile.mkdtemp()) / "a.h5"
    with h5py.File(path, "w") as file:
        file["group/data"] = [1, 2, 3]
    fsspec.filesystem("memory").pipe_file("/a.h5", path.read_bytes())
    source.HDF5NDSource("memory://a.h5", "group")


def apify(status, kind):
    from apify_client import ApifyClient

    body = json.dumps({"error": {"type": kind, "message": "Actor was not found"}}).encode()
    ApifyClient(token="token", api_url=answering(status, body), max_retries=0).actor("me/actor").start()


def lark_token():
    from lark_oapi.core.access_token.client import AccessToken
    from lark_oapi.core.model import Config

    config = Config()
    config.app_id, config.app_secret = "app", "secret"
    config.oauth_base_url = answering(400, b'{"code": 20003, "error": "invalid_grant", "error_description": "code expired"}')
    AccessToken(config).retrieve_by_authorization_code("code")


def lark_event():
    """As the websocket client does it. `do` raises the same at line 139, but keeps it to itself."""
    from lark_oapi.event.dispatcher_handler import EventDispatcherHandler

    body = b'{"schema": "2.0", "header": {"event_type": "im.message.receive_v1"}, "event": {}}'
    EventDispatcherHandler()._do_without_validation(body)


def bibtex_state():
    from bibtexparser.splitter import Splitter

    # no input leads there, the library calls it an internal error
    Splitter("@a{b, c = 1}")._move_to_comma_or_closing_delimiter(currently_quote_escaped=True, num_open_curls=1)


def ibis_drop():
    from ibis.backends.impala import Backend

    backend = Backend()
    backend.list_udfs = lambda **_: ["f(int)", "f(string)"]  # what a server with two overloads gives
    backend.drop_udf("f", database="db")


def ibis_return():
    import ibis

    @ibis.udf.scalar.builtin
    def shout(text: str): ...


def ibis_schema():
    import ibis

    ibis.schema(ibis.dtype("int64"))


def fal_message():
    from fal_client.client import _decode_realtime_message

    _decode_realtime_message('{"type": "x-fal-error", "error": "TIMEOUT", "reason": "runner gone"}', None)


def hatchet(status):
    import urllib3
    from hatchet_sdk.clients.rest.exceptions import ApiException
    from hatchet_sdk.clients.rest.rest import RESTResponse

    response = RESTResponse(urllib3.PoolManager().request("GET", answering(status, b'{"errors": []}')))
    body = response.read().decode()
    ApiException.from_response(http_resp=response, body=body, data=None)


def db2_closed():
    import ibm_db_dbi

    ibm_db_dbi.connect("DATABASE=shop;HOSTNAME=127.0.0.1;PORT=1;PROTOCOL=TCPIP;UID=me;PWD=secret;")


def db2_binary():
    import ibm_db_dbi

    ibm_db_dbi.Binary("text")


def dynamo(call):
    from pynamodb.connection import Connection

    body = b'{"__type": "com.amazonaws.dynamodb.v20120810#ValidationException", "message": "bad request"}'
    call(
        Connection(
            region="us-east-1",
            host=answering(400, body, "application/x-amz-json-1.0"),
            max_retry_attempts=0,
            aws_access_key_id="id",
            aws_secret_access_key="key",
        )
    )


def magic_all():
    from magic_filter.operations.getitem import GetItemOperation

    GetItemOperation(slice(None)).resolve([1, 2], [1, 2])


def codec(name):
    import imagecodecs

    getattr(imagecodecs, name)(b"not an image" * 8)


def expand_negative():
    import expandvars

    os.environ["WORD"] = "abcdef"
    expandvars.expandvars("${WORD:0:-3}")


def mss_region():
    from mss import MSS

    MSS.__new__(MSS).grab((5, 5, 5, 5))  # no screen on the runner; the check comes before it is used


def milvus_key():
    from pymilvus import CollectionSchema, DataType, FieldSchema

    key = FieldSchema("id", DataType.INT64, is_primary=True)
    CollectionSchema([key, FieldSchema("flag", DataType.BOOL, is_clustering_key=True)])


def racer_promise():
    from py_mini_racer import MiniRacer

    racer = MiniRacer()  # a name, or it is closed before the answer
    racer.eval("Promise.reject(new Error('no'))").get(timeout=20)


def smb_negotiate():
    from smb.base import SMB

    header = struct.pack("<4sHHIHHI", b"\xfeSMB", 64, 0, 0xC00000BB, 0, 1, 1)  # a reply: NOT_SUPPORTED
    header += struct.pack("<IQIIQ16s", 0, 0, 0, 0, 0, bytes(16))
    SMB("me", "secret", "here", "there").onNMBSessionMessage(0, header + struct.pack("<HBBIB", 9, 0, 0, 0, 0))


def modelscope(status, body):
    """By a request with a time budget: only there `response` is set (_legacy_api.py:328)."""
    from modelscope_hub import _legacy_api

    api = _legacy_api.LegacyClient(None, answering(status, json.dumps(body).encode()), max_retries=0)
    api._request("GET", "models/me/model/repo/files", single_attempt=True)


def onnx_shape():
    import onnx_ir
    from onnxscript.rewriter._fusion_utils import check_shape

    check_shape({}, onnx_ir.Value(name="x"), ["B", "S"])


def transport_error():
    import fasttransport.errors
    import httpx2

    try:
        httpx2.get(answering(500, b'{"error": {"message": "overloaded", "type": "server_error"}}')).raise_for_status()
    except httpx2.HTTPStatusError as error:
        raise error.api_error(provider="openai", model="gpt-4o")


def runtype_length():
    from typing import Tuple

    from runtype.pytypes import type_caster

    type_caster.to_canon(Tuple[int, int]).validate_instance((1,))


def vllm_engine(faulted=False):
    """An engine without a model: only what check_admission looks at."""
    from types import SimpleNamespace as Space

    from vllm.v1.engine.async_llm import AsyncLLM

    engine = AsyncLLM.__new__(AsyncLLM)
    engine.vllm_config = Space(parallel_config=Space(enable_fault_tolerance=faulted))
    engine.engine_core = Space(engine_status={"status": "faulted"})
    engine.scheduler_config = Space(max_num_queued_reqs=None, max_num_queued_tokens=100)
    engine.output_processor = Space(get_num_queued_tokens=lambda: 100)
    engine.logger_manager = None
    engine.check_admission(request_id="a")


def vllm_logprobs():
    from vllm.config.lora import LoRAConfig
    from vllm.sampling_params import SamplingParams

    LoRAConfig(target_modules=["lm_head"]).validate_prompt_logprobs(SamplingParams(prompt_logprobs=1))


def vllm_adapter():
    """The manager without a model; the folder of the adapter is empty."""
    from types import SimpleNamespace as Space

    from vllm.lora.request import LoRARequest
    from vllm.lora.worker_manager import WorkerLoRAManager

    manager = WorkerLoRAManager.__new__(WorkerLoRAManager)
    manager._adapter_manager = Space(supported_lora_modules=["q_proj"], packed_modules_mapping={})
    manager.max_position_embeddings = None
    manager._load_adapter(LoRARequest("mine", 1, str(folder())))


CASES = {
    "suds.BuildError": ("suds/client.py:264", suds_build),
    "vllm.exceptions.EngineFaultedError": ("vllm/v1/engine/async_llm.py:377", lambda: vllm_engine(faulted=True)),
    "vllm.exceptions.MaxQueuedTokensError": ("vllm/v1/engine/async_llm.py:410", vllm_engine),
    "marimo._environments.pixi.PixiUnsupportedVersionError": ("marimo/_environments/pixi.py:123", lambda: marimo_pixi("Usage: pixi install")),
    "imagecodecs._lerc.LercError": ("imagecodecs/_lerc.pyx:308", lambda: codec("lerc_decode")),
    "azure.ai.ml._utils._path_containment.LocalPathContainmentError": ("azure/ai/ml/_utils/_path_containment.py:202", azure_outside),
    "marimo._environments.pixi.PixiNotFoundError": ("marimo/_environments/pixi.py:106", marimo_pixi),
    "imagecodecs._webp.WebpError": ("imagecodecs/_webp.pyx:305", lambda: codec("webp_decode")),
    "stone.frontend.exception.InvalidSpec": ("stone/frontend/frontend.py:48", stone_spec),
    "aiogram.exceptions.TelegramForbiddenError": ("aiogram/client/session/base.py:138", lambda: telegram(403, {"ok": False, "error_code": 403, "description": "Forbidden"})),
    "llama_cloud.ConflictError": ("llama_cloud/_client.py:377", lambda: llama(409)),
    "blosc2.hdf5_source.HDF5GroupError": ("blosc2/hdf5_source.py:1141", blosc2_group),
    "llama_cloud.InternalServerError": ("llama_cloud/_client.py:386", lambda: llama(500)),
    "apify_client.errors.NotFoundError": ("apify_client/http_clients/_base.py:795", lambda: apify(404, "record-not-found")),
    "lark_oapi.core.exception.AccessTokenException": ("lark_oapi/core/access_token/client.py:102", lark_token),
    "bibtexparser.exceptions.ParserStateException": ("bibtexparser/splitter.py:196", bibtex_state),
    "apify_client.errors.ServerError": ("apify_client/http_clients/_base.py:795", lambda: apify(500, "internal-error")),
    "aiogram.exceptions.TelegramRetryAfter": ("aiogram/client/session/base.py:118", lambda: telegram(
            429,
            {"ok": False, "error_code": 429, "description": "Too Many Requests", "parameters": {"retry_after": 5}},
        )),
    "azure.ai.ml.exceptions.InvalidLocalEndpointError": ("azure/ai/ml/operations/_local_endpoint_helper.py:52", azure_endpoint),
    "expandvars.NegativeSubStringExpression": ("expandvars.py:389", expand_negative),
    "azure.ai.ml.exceptions.UserErrorException": ("azure/ai/ml/dsl/_condition.py:68", azure_condition),
    "vllm.exceptions.VLLMValidationError": ("vllm/config/lora.py:117", vllm_logprobs),
    "ibis.common.exceptions.DuplicateUDFError": ("ibis/backends/impala/__init__.py:955", ibis_drop),
    "fal_client.client.RealtimeError": ("fal_client/client.py:893", fal_message),
    "hatchet_sdk.clients.rest.exceptions.UnauthorizedException": ("hatchet_sdk/clients/rest/exceptions.py:148", lambda: hatchet(401)),
    "ibm_db_dbi.OperationalError": ("ibm_db_dbi.py:483", db2_closed),
    "aiogram.exceptions.UnsupportedKeywordArgument": ("aiogram/dispatcher/event/telegram.py:77", telegram_keyword),
    "marimo._runtime.exceptions.MarimoMissingRefError": ("marimo/_runtime/exceptions.py:75", marimo_missing),
    "ibm_db_dbi.InterfaceError": ("ibm_db_dbi.py:302", db2_binary),
    "vllm.exceptions.LoRAAdapterNotFoundError": ("vllm/lora/worker_manager.py:200", vllm_adapter),
    "pynamodb.exceptions.TransactGetError": ("pynamodb/connection/base.py:1015", lambda: dynamo(lambda c: c.transact_get_items([{"TableName": "t", "Key": {"id": {"S": "1"}}}]))),
    "magic_filter.exceptions.SwitchModeToAll": ("magic_filter/operations/getitem.py:29", magic_all),
    "hatchet_sdk.clients.rest.exceptions.NotFoundError": ("hatchet_sdk/clients/rest/exceptions.py:154", lambda: hatchet(404)),
    "mss.exception.ScreenShotError": ("mss/base.py:309", mss_region),
    "ibis.common.exceptions.MissingReturnAnnotationError": ("ibis/expr/operations/udf.py:121", ibis_return),
    "pynamodb.exceptions.ScanError": ("pynamodb/connection/base.py:1171", lambda: dynamo(lambda c: c.scan("t"))),
    "pymilvus.exceptions.ClusteringKeyException": ("pymilvus/orm/schema.py:84", milvus_key),
    "stone.backends.python_rsrc.stone_validators.ValidationError": ("stone/backends/python_rsrc/stone_serializers.py:160", stone_type),
    "lark_oapi.core.exception.EventException": ("lark_oapi/event/dispatcher_handler.py:199", lark_event),
    "marimo._plugins.ui._impl.dataframes.dataframe.GetDataFrameError": ("marimo/_plugins/ui/_impl/dataframes/dataframe.py:277", marimo_frame),
    "py_mini_racer._exc.JSPromiseError": ("py_mini_racer/_context.py:204", racer_promise),
    "smb.smb_structs.ProtocolError": ("smb/base.py:260", smb_negotiate),
    "marimo._runtime.exceptions.MarimoRescheduleError": ("marimo/_runtime/executor/lifecycles/cached.py:348", marimo_reschedule),
    "modelscope_hub.errors.QuotaExceededError": ("modelscope_hub/errors.py, by the map at 527", lambda: modelscope(403, {"code": "QuotaLimitExceed", "message": "quota used up"})),
    "modelscope_hub.errors.APIError": ("modelscope_hub/errors.py, end of raise_for_status, response is filled at modelscope_hub/_legacy_api.py:328; at the site first drawn, _legacy_api.py:1050, it stays empty", lambda: modelscope(418, {"message": "no"})),
    "onnxscript.rewriter._basics.MatchFailureError": ("onnxscript/rewriter/_fusion_utils.py:31", onnx_shape),
    "aiogram.exceptions.ClientDecodeError": ("aiogram/client/session/base.py:96", lambda: telegram(200, "<html>")),
    "fasttransport.errors.APIError": ("fasttransport/errors.py:216", transport_error),
    "runtype.pytypes.LengthMismatchError": ("runtype/pytypes.py:82", runtype_length),
    "ibis.common.exceptions.InputTypeError": ("ibis/expr/schema.py:448", ibis_schema),
}
