"""The by-hand draw of round 14: how each drawn class is raised with the library's own arguments.

class -> (raise site, function). The function reaches the site, or raises with what the site passes ("constructor").
Written from the sources, committed before any of them went through a pool.
"""

import asyncio
import http.server
import io
import json
import os
import socket
import struct
import tempfile
import threading
import time
from pathlib import Path
from types import SimpleNamespace


def answering(status, body=b"{}", kind="application/json", **headers):
    """The address of a server on this machine that gives one answer to everything."""

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            self.send_response(status)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            for name, value in headers.items():
                self.send_header(name.replace("_", "-"), value)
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


def silent():
    """The address of a server on this machine that takes the connection and never answers."""
    server = socket.create_server(("127.0.0.1", 0))
    KEPT.append(server)
    return f"http://127.0.0.1:{server.getsockname()[1]}"


KEPT = []


def broken(answer):
    """The address of a server on this machine that sends these bytes and hangs up."""
    server = socket.create_server(("127.0.0.1", 0))

    def serve():
        while True:
            peer = server.accept()[0]
            peer.recv(65536)
            peer.sendall(answer)
            peer.close()

    threading.Thread(target=serve, daemon=True).start()
    return f"http://127.0.0.1:{server.getsockname()[1]}"


def elastic_required():
    from elasticapm.conf import Config

    Config({"SERVICE_NAME": "shop"}).server_url = None


def stagehand_answer():
    from stagehand.cdp_client import CDPClient

    async def main():
        client = object.__new__(CDPClient)
        future = asyncio.get_running_loop().create_future()
        client._pending = {1: ("Page.navigate", future)}
        client._handle_response(1, {"id": 1, "error": {"code": -32000, "message": "Cannot navigate"}})
        await future

    asyncio.run(main())


def studio_answer():
    from sagemaker_studio.local_kernel import AppApiClient

    body = b'{"error": {"code": "NotFound", "message": "no such connection"}}'
    AppApiClient(answering(200, body), "token").call("connections/get", {"identifier": "c-1"})


def heygen_answer():
    import aiohttp
    from pipecat.services.heygen.api_interactive_avatar import HeyGenApi

    async def main():
        async with aiohttp.ClientSession() as session:
            api = HeyGenApi("key", session)
            api.BASE_URL = answering(500, b"out of order", "text/plain")
            await api._request("/streaming.new", {})

    asyncio.run(main())


def yt_short():
    from yt.packages.urllib3.response import HTTPResponse

    answer = HTTPResponse(
        io.BytesIO(b"abc"), {"content-length": "10"}, 200, preload_content=False,
        enforce_content_length=True, request_method="GET",
    )  # fmt: skip
    while True:
        answer.read(20)


def scene_rate():
    """A video whose container gives no rate: cv2 says 0 then."""
    import cv2
    from scenedetect.backends.opencv import VideoStreamCv2

    class Capture:
        def __init__(self, *_):
            pass

        def isOpened(self):
            return True

        def getBackendName(self):
            return "FFMPEG"

        def get(self, what):
            return {cv2.CAP_PROP_FRAME_WIDTH: 64.0, cv2.CAP_PROP_FRAME_HEIGHT: 48.0}.get(what, 0.0)

    cv2.VideoCapture = Capture
    VideoStreamCv2(str(folder(**{"clip.avi": "x"}) / "clip.avi"))


def gto_path():
    from gto.index import Artifact, Index

    index = Index(state={"churn": Artifact(type="model", path="models/a.pkl")})
    index.add("fraud", "model", "models/a.pkl", must_exist=False, allow_same_path=False, labels=[],
              description="", custom=None, update=False)  # fmt: skip


def gto_type():
    from gto.config import NoFileConfig

    NoFileConfig(types=["model"]).assert_type("dataset")


def baidu_empty():
    from deep_translator import BaiduTranslator

    translator = BaiduTranslator(appid="id", appkey="key", source="en", target="zh")
    translator._base_url = answering(200, b"{}")
    translator.translate("lighthouse")


def apitools_status():
    from apitools.base.py.http_wrapper import CheckResponse, Response

    CheckResponse(Response({"status": "503"}, "try later", "https://storage.googleapis.com/b/x"))


def kopf_status():
    import aiohttp
    from kopf._cogs.clients.errors import check_response

    body = b'{"kind": "Status", "code": 500, "message": "etcd is away"}'

    async def main():
        async with aiohttp.ClientSession() as session, session.get(answering(500, body)) as response:
            await check_response(response)

    asyncio.run(main())


def versioningit_nothing():
    from versioningit import Versioningit

    Versioningit.from_project_dir(folder())


def platformio_manifest():
    from platformio.package.manifest.schema import ManifestSchema

    ManifestSchema().load_manifest({"version": "1.0.0"})


def scene_timecode():
    from scenedetect._cli.config import TimecodeValue

    TimecodeValue.from_config("noon", TimecodeValue(0))


def niquests_binary():
    import niquests

    answer = niquests.Response()
    answer._content = bytes(range(256))
    answer.status_code = 200
    answer.json()


def hyperopt_annotation():
    from hyperopt import fmin, tpe

    def loss(x: int):
        return x

    fmin(loss, space="annotated", algo=tpe.suggest, max_evals=1)


def pytensor_gradient():
    """grad_scale changes the gradient on purpose, so the two do not agree."""
    import numpy
    from pytensor.gradient import grad_scale, verify_grad

    verify_grad(lambda x: grad_scale(x, 3.0) ** 2, [numpy.array([1.0, 2.0])], rng=numpy.random.default_rng(1))


def niquests_rewind():
    from niquests import Request
    from niquests.utils import rewind_body

    file = open(folder(body="text") / "body", "rb")
    prepared = Request("POST", "http://localhost/", data=file).prepare()
    file.close()
    prepared.body = Closed()
    rewind_body(prepared)


class Closed:
    """A body that can not go back, as a pipe."""

    def __iter__(self):
        return iter(())

    def read(self, *_):
        return b""

    def seek(self, *_):
        raise OSError(29, "Illegal seek")


def niquests_chunked():
    import niquests

    niquests.get(broken(b"HTTP/1.1 200 OK\r\nContent-Length: 100\r\n\r\nshort")).content


def niquests_tls():
    import niquests

    niquests.get(answering(200).replace("http:", "https:"))


def niquests_nowhere():
    from niquests import Request
    from niquests.adapters import HTTPAdapter

    prepared = Request("GET", "http://localhost/").prepare()
    prepared.url = "http:///path"
    HTTPAdapter().send(prepared)


def yt_stream():
    import sys

    from yt.wrapper.py_runner_helpers import StreamWrapper

    StreamWrapper(sys.stdin).read


def yt_filter():
    from yt.cli.yt_binary import find

    find(name=None, account=None, owner=None, attribute_filter="{", long_format=False)


def dashscope_slow():
    import httpx
    from dashscope.applications.agentstudio import exceptions
    from dashscope.applications.agentstudio.streaming import raise_stream_read_error

    try:
        httpx.get(silent(), timeout=0.3)
    except httpx.TimeoutException as error:
        raise_stream_read_error(error, exceptions, "req-1")


def dashscope_closed():
    import httpx
    from dashscope.applications.agentstudio.streaming import EventStream

    stream = EventStream(httpx.Response(200, headers={"content-type": "text/event-stream"}, content=b""))
    stream.close()
    next(iter(stream))


def dashscope_event():
    import httpx
    from dashscope.transport.sse import _parse_event
    from pydantic import BaseModel

    class Chunk(BaseModel):
        text: str

    _parse_event(Chunk.model_validate, {"text": 5}, httpx.Response(200, json={"text": 5}))


def yaml_twice():
    import warnings

    from ruyaml import YAML

    warnings.simplefilter("error")
    yaml = YAML(typ="safe", pure=True)
    yaml.allow_duplicate_keys = None
    yaml.load("a: 1\na: 2\n")


def yaml_document():
    from ruyaml import YAML

    YAML(typ="safe", pure=True).load("%YAML 1.1\na: 1\n")


def patch_context():
    from whatthepatch.patch import parse_context_diff

    list(parse_context_diff("*** a.txt\n--- b.txt\n***************\n*** 1,2 ****\n  x\n  y\n"))


def rx_disposed():
    from rx.scheduler import EventLoopScheduler

    scheduler = EventLoopScheduler()
    scheduler.dispose()
    scheduler.schedule_absolute(scheduler.now, lambda *_: None)


def strawberry(resolver):
    from django.conf import settings

    if not settings.configured:
        settings.configure()
    import django

    django.setup()
    from strawberry_django.fields.filter_order import FilterOrderFieldResolver

    FilterOrderFieldResolver(resolver, resolver_type="filter").validate_filter_arguments()


def strawberry_missing():
    def search(self, value: str):
        return value

    strawberry(search)


def strawberry_forbidden():
    def search(self, value: str, prefix: str, sequence):
        return value

    strawberry(search)


def mqtt_refused():
    from asyncio_mqtt import Client
    from paho.mqtt.packettypes import PacketTypes
    from paho.mqtt.reasoncodes import ReasonCodes

    async def main():
        client = Client("localhost")
        client._on_connect(client._client, None, {}, ReasonCodes(PacketTypes.CONNACK, "Not authorized"))
        await client._connected

    asyncio.run(main())


def returns_nothing():
    from returns.maybe import Nothing

    Nothing.unwrap()


def awkward_parameters():
    """The tree of the datashape, then the transformer; from_datashape does both in one step."""
    from awkward.types._awkward_datashape_parser import Lark_StandAlone
    from awkward.types.type import _DataShapeTransformer

    tree = Lark_StandAlone().parse('[unknown, parameters={"x": 1}]')
    _DataShapeTransformer().transform(tree)


def pytensor_view():
    """An Op that gives its input back and does not say so in view_map."""
    import numpy
    import pytensor
    import pytensor.tensor as pt
    from pytensor.compile.debug.debugmode import DebugMode
    from pytensor.graph.op import Op

    class Same(Op):
        itypes = [pt.dvector]
        otypes = [pt.dvector]
        __props__ = ()

        def make_node(self, x):
            from pytensor.graph.basic import Apply

            return Apply(self, [x], [x.type()])

        def perform(self, node, inputs, outputs):
            outputs[0][0] = inputs[0]

    x = pt.dvector("x")
    pytensor.function([x], Same()(x), mode=DebugMode(check_c_code=False))(numpy.array([1.0, 2.0]))


def kopf_startup():
    import kopf
    from kopf._core.actions import lifecycles
    from kopf._core.engines.activities import run_activity
    from kopf._core.engines.indexing import OperatorIndexers
    from kopf._core.intents.causes import Activity

    registry = kopf.OperatorRegistry()

    @kopf.on.startup(registry=registry)
    def connect(**_):
        raise kopf.PermanentError("no database")

    asyncio.run(
        run_activity(
            lifecycle=lifecycles.all_at_once, registry=registry, settings=kopf.OperatorSettings(),
            activity=Activity.STARTUP, indices=OperatorIndexers().indices, memo=kopf.Memo(),
        )
    )  # fmt: skip


def jh2_unknown():
    from jh2.connection import H2Connection

    H2Connection()._get_stream_by_id(5)


def jh2_idle():
    from jh2.stream import H2StreamStateMachine, StreamInputs

    H2StreamStateMachine(1).process_input(StreamInputs.RECV_DATA)


def redshift(code):
    """boto3's own client, its requests answered on this machine with this error."""
    import boto3

    body = json.dumps({"__type": code, "Message": "refused"}).encode()
    return boto3.client(
        "redshift-data", region_name="us-east-1", aws_access_key_id="key", aws_secret_access_key="secret",
        endpoint_url=answering(400, body, "application/x-amz-json-1.1"),
    )  # fmt: skip


def redshift_limit():
    from sagemaker_studio.sql_engine._sqlalchemy_redshift_data_api.dbapi.connection_params import ConnectionParams
    from sagemaker_studio.sql_engine._sqlalchemy_redshift_data_api.dbapi.cursor import StatementExecutor

    connection = SimpleNamespace(
        client=redshift("ActiveStatementsExceededException"),
        connection_params=ConnectionParams("dev", cluster_identifier="c-1"),
        get_transaction_id=lambda: None, _invalidate_session_if_expired=lambda: None,
        _persist_session=False, _session_id=None, _session_keep_alive_seconds=0,
    )  # fmt: skip
    StatementExecutor(connection).execute_statement("select 1")


def redshift_cluster():
    from sagemaker_studio.sql_engine._sqlalchemy_redshift_data_api.dbapi.client import RedshiftDataAPIClient
    from sagemaker_studio.sql_engine._sqlalchemy_redshift_data_api.dbapi.connection_params import ConnectionParams

    client = object.__new__(RedshiftDataAPIClient)
    client.connection_params = ConnectionParams("dev", cluster_identifier="c-1")
    client._client = redshift("ClusterNotFoundFault")
    client._validate_connection()


def vercel_registry():
    from vercel.queue._internal.http import httpx
    from vercel.queue._internal.response import send_response_error

    raise asyncio.run(send_response_error(httpx.Response(503, text="no registry")))


def vercel_duplicate():
    from vercel.queue._internal.client import _raise_or_redirect_response
    from vercel.queue._internal.http import httpx

    asyncio.run(_raise_or_redirect_response(httpx.Response(409, json={"originalMessageId": "m-1"}), "m-2"))


def gto_ambiguous():
    """One version, registered at two commits."""
    import subprocess

    from gto.api import describe

    path = folder()

    def git(*words):
        subprocess.run(["git", "-c", "user.name=a", "-c", "user.email=a@example.com", *words], cwd=path, check=True)

    git("init", "--quiet")
    for n in "12":
        git("commit", "--quiet", "--allow-empty", "-m", n)
        git("tag", "-a", f"churn@v1.0.0#{n}", "-m", n)
    describe(str(path), "churn@v1.0.0")


def socks_reply(code):
    """A SOCKS server that takes the greeting and refuses the request with this code."""
    from txtorcon.socks import _SocksMachine

    machine = _SocksMachine("RESOLVE", "example.com")
    failures = []
    machine.when_done().addErrback(failures.append)
    machine.connection()
    machine.feed_data(b"\x05\x00")
    machine.feed_data(bytes([5, code, 0, 1, 0, 0, 0, 0, 0, 0]))
    failures[0].raiseException()


def microsoft_answer():
    from deep_translator import MicrosoftTranslator

    MicrosoftTranslator._get_supported_languages = lambda self: {"english": "en", "german": "de"}
    translator = MicrosoftTranslator(source="en", target="de", api_key="key")
    translator._base_url = answering(401, b'{"error": {"code": 401000, "message": "no credentials"}}')
    translator.translate("lighthouse")


def transcribe_limit():
    from amazon_transcribe.deserialize import TranscribeStreamingResponseParser
    from amazon_transcribe.response import Response

    response = Response(429, {"x-amzn-errortype": "LimitExceededException:"})
    raise TranscribeStreamingResponseParser().parse_exception(response, b'{"Message": "too many streams"}')


def yt_batch():
    """The proxy answers that its queue is full (code 108)."""
    from yt.wrapper import batch_execution
    from yt.wrapper.batch_response import BatchResponse

    error = {"code": 108, "message": "Request queue size limit exceeded", "attributes": {}, "inner_errors": []}
    batch_execution.get_api_version = lambda client: "v3"
    batch_execution.execute_batch = lambda tasks, concurrency, client: [{"error": error}]
    batch_execution.BatchRequestRetrier([{"command": "get"}], [BatchResponse()], 100, 1).action()


def yson_broken():
    from yt.yson.parser import loads

    loads(b"{a=1;a=2}")


CASES = {
    "elasticapm.conf.ConfigurationError": ("elasticapm/conf/__init__.py:149", elastic_required),
    "awkward.types._awkward_datashape_parser.VisitError": ("awkward/types/_awkward_datashape_parser.py:584", awkward_parameters),
    "stagehand.cdp_client._CDPCommandError": ("stagehand/cdp_client.py:638", stagehand_answer),
    "sagemaker_studio.exceptions.LocalAppError": ("sagemaker_studio/local_kernel.py:396", studio_answer),
    "pytensor.compile.debug.debugmode.BadViewMap": ("pytensor/compile/debug/debugmode.py:599", pytensor_view),
    "pipecat.services.heygen.api_interactive_avatar.HeygenApiError": ("pipecat/services/heygen/api_interactive_avatar.py:184", heygen_answer),
    "yt.packages.urllib3.exceptions.IncompleteRead": ("yt/packages/urllib3/response.py:599", yt_short),
    "scenedetect.video_stream.FrameRateUnavailable": ("scenedetect/backends/opencv.py:431", scene_rate),
    "gto.exceptions.PathIsUsed": ("gto/index.py:196", gto_path),
    "deep_translator.exceptions.TranslationNotFound": ("deep_translator/baidu.py:103", baidu_empty),
    "gto.exceptions.UnknownType": ("gto/config.py:52", gto_type),
    "apitools.base.py.exceptions.BadStatusCodeError": ("apitools/base/py/http_wrapper.py:223", apitools_status),
    "kopf._cogs.clients.errors.APIServerError": ("kopf/_cogs/clients/errors.py:189", kopf_status),
    "versioningit.errors.NoConfigFileError": ("versioningit/core.py:183", versioningit_nothing),
    "kopf._core.engines.activities.ActivityError": ("kopf/_core/engines/activities.py:146", kopf_startup),
    "platformio.package.exception.ManifestValidationError": ("platformio/package/manifest/schema.py:38", platformio_manifest),
    "scenedetect._cli.config.OptionParseFailure": ("scenedetect/_cli/config.py:99", scene_timecode),
    "niquests.exceptions.JSONDecodeError": ("niquests/models.py:1597", niquests_binary),
    "hyperopt.exceptions.InvalidAnnotatedParameter": ("hyperopt/fmin.py:525", hyperopt_annotation),
    "pytensor.gradient.GradientError": ("pytensor/gradient.py:1959", pytensor_gradient),
    "niquests.exceptions.UnrewindableBodyError": ("niquests/utils.py:1016", niquests_rewind),
    "jh2.exceptions.NoSuchStreamError": ("jh2/connection.py:770", jh2_unknown),
    "yt.wrapper.py_runner_helpers.YtStandardStreamAccessError": ("yt/wrapper/py_runner_helpers.py:30", yt_stream),
    "sagemaker_studio.sql_engine._sqlalchemy_redshift_data_api.dbapi.exceptions.StatementLimitExceededError": ("sagemaker_studio/sql_engine/_sqlalchemy_redshift_data_api/dbapi/exceptions.py:333", redshift_limit),
    "yt.wrapper.batch_execution.YtBatchRequestFailedError": ("yt/wrapper/batch_execution.py:58", yt_batch),
    "niquests.exceptions.ChunkedEncodingError": ("niquests/models.py:1294", niquests_chunked),
    "dashscope.errors.APITimeoutError": ("dashscope/applications/agentstudio/streaming.py:69", dashscope_slow),
    "vercel.queue._internal.errors.ConsumerRegistryNotConfiguredError": ("vercel/queue/_internal/response.py:68", vercel_registry),
    "dashscope.applications.agentstudio.exceptions.StreamClosedError": ("dashscope/applications/agentstudio/streaming.py:123", dashscope_closed),
    "gto.exceptions.NotImplementedInGTO": ("gto/api.py:59", gto_ambiguous),
    "ruyaml.constructor.DuplicateKeyFutureWarning": ("ruyaml/constructor.py:312 (given as a warning)", yaml_twice),
    "ruyaml.parser.ParserError": ("ruyaml/parser.py:230", yaml_document),
    "sagemaker_studio.sql_engine._sqlalchemy_redshift_data_api.dbapi.exceptions.ClusterNotFoundError": ("sagemaker_studio/sql_engine/_sqlalchemy_redshift_data_api/dbapi/client.py:292", redshift_cluster),
    "txtorcon.socks.TtlExpiredError": ("txtorcon/socks.py:631 (made through the map of codes)", lambda: socks_reply(6)),
    "whatthepatch.exceptions.ParseException": ("whatthepatch/patch.py:670", patch_context),
    "deep_translator.exceptions.MicrosoftAPIerror": ("deep_translator/microsoft.py:106", microsoft_answer),
    "txtorcon.socks.HostUnreachableError": ("txtorcon/socks.py:631 (made through the map of codes)", lambda: socks_reply(4)),
    "amazon_transcribe.exceptions.LimitExceededException": ("amazon_transcribe/deserialize.py:80", transcribe_limit),
    "rx.internal.exceptions.DisposedException": ("rx/scheduler/eventloopscheduler.py:94", rx_disposed),
    "vercel.queue._internal.client._DuplicateMessageRedirect": ("vercel/queue/_internal/client.py:1094", vercel_duplicate),
    "yt.yson.common.YsonError": ("yt/yson/common.py:10", yson_broken),
    "yt.common.YtError": ("yt/cli/yt_binary.py:422 (fills inner_errors; the very first is cli/command_explain_id.py:12)", yt_filter),
    "strawberry_django.exceptions.MissingFieldArgumentError": ("strawberry_django/fields/filter_order.py:60", strawberry_missing),
    "jh2.exceptions.StreamClosedError": ("jh2/stream.py:351 (fills _events; the very first is connection.py:772)", jh2_idle),
    "niquests.exceptions.SSLError": ("niquests/adapters.py:980 (fills request; the very first is adapters.py:203)", niquests_tls),
    "dashscope.errors.APIResponseValidationError": ("dashscope/transport/sse.py:150", dashscope_event),
    "asyncio_mqtt.error.MqttConnectError": ("asyncio_mqtt/client.py:690", mqtt_refused),
    "niquests.exceptions.InvalidURL": ("niquests/adapters.py:854", niquests_nowhere),
    "strawberry_django.exceptions.ForbiddenFieldArgumentError": ("strawberry_django/fields/filter_order.py:71", strawberry_forbidden),
    "returns.primitives.exceptions.UnwrapFailedError": ("returns/maybe.py:381", returns_nothing),
}
