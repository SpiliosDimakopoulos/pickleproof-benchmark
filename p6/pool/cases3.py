"""The by-hand draw of round 5: how each drawn class is raised with the library's own arguments.

class -> (raise site, function). The function reaches the site, or raises with what the site passes ("constructor").
Written from the sources, committed before any of them went through a pool. Functions that a real program would define
in a module stand at the top, because pickle cannot find one made in a function.
"""

import asyncio
import base64
import http.server
import json
import pickle
import threading
import time
import types


def weather(city: str) -> str:
    """A tool of a user."""
    return "sunny in " + city


def answering(status, body=b"no", kind="application/json"):
    """The address of a server on this machine that gives one answer to everything."""

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            self.send_response(status)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        do_POST = do_GET

        def log_message(self, *_):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_address[1]}"


def tesseract_missing():
    from pytesseract import pytesseract

    pytesseract.tesseract_cmd = "tesseract-that-is-not-installed"
    pytesseract.run_tesseract("page.png", "out", "txt", None)


def bandit_profile():
    from bandit.cli.main import _get_profile
    from bandit.core.config import BanditConfig

    _get_profile(BanditConfig(), "strict", "bandit.yaml")


def bandit_config():
    from bandit.core.config import BanditConfig

    BanditConfig("no-such-folder/bandit.yaml")


def pylint_pragma():
    from pylint.utils.pragma_parser import parse_pragma

    list(parse_pragma("disable="))


def pylint_option():
    from pylint.lint import PyLinter

    PyLinter()._parse_configuration_file(["--no-such-option"])


def langfuse_client(status, code):
    from langfuse.api.client import LangfuseAPI

    body = json.dumps({"message": "not allowed", "code": code}).encode()
    return LangfuseAPI(base_url=answering(status, body), username="pk", password="sk")


def langfuse_models(status, code):
    langfuse_client(status, code).organization_models.list(request_options={"max_retries": 0})


def langfuse_feedback():
    from langfuse.api.feedback.types.feedback_target_type import FeedbackTargetType

    client = langfuse_client(409, "conflict")
    client.feedback.submit(
        target_type=FeedbackTargetType.CLI, target="run", feedback="good", request_options={"max_retries": 0}
    )


def langfuse_health():
    langfuse_client(503, "internal_error").health.health(request_options={"max_retries": 0})


def supabase_status():
    import httpx
    from supabase_auth.helpers import handle_exception

    request = httpx.Request("POST", "https://project.example/auth/v1/token")
    answer = httpx.Response(400, json={"error_code": "invalid_credentials", "msg": "Invalid login credentials"}, request=request)
    try:
        answer.raise_for_status()
    except httpx.HTTPStatusError as error:
        raise handle_exception(error)  # as _request of the client does


def supabase_user():
    from supabase_auth import AsyncGoTrueClient

    class Client(AsyncGoTrueClient):
        async def get_user(self, jwt=None):
            return None

    def part(data):
        return base64.urlsafe_b64encode(json.dumps(data).encode()).decode().rstrip("=")

    token = ".".join([part({"alg": "HS256", "typ": "JWT"}), part({"sub": "1", "exp": int(time.time()) + 3600}), "c2ln"])
    asyncio.run(Client(url="http://127.0.0.1:9").set_session(token, "refresh"))


def mlflow_registry():
    from mlflow.tracking._model_registry.registry import ModelRegistryStoreRegistry

    ModelRegistryStoreRegistry().get_store_builder("carrier-pigeon://store")


def mlflow_chat():
    from mlflow.genai.judges.adapters.utils import send_chat_request

    body = b'{"error": {"message": "Unknown model", "type": "invalid_request_error"}}'
    send_chat_request(answering(400, body), {}, {"model": "judge", "messages": []}, 0)


def mlflow_project():
    import os
    import tempfile

    folder = tempfile.mkdtemp()
    with open(os.path.join(folder, "MLproject"), "w") as file:
        file.write("name: a\nentry_points:\n  main:\n    command: echo a\n")
    os.environ["MLFLOW_ALLOW_FILE_STORE"] = "true"
    os.environ["MLFLOW_TRACKING_URI"] = "file://" + os.path.join(tempfile.mkdtemp(), "new")  # it makes experiment 0 in a new folder only
    from mlflow.projects import _run

    _run(folder, "0", "main", None, {}, None, "no-such-backend", {}, None, "local", True, None, False, None)


def mlflow_validation():
    from mlflow.models.evaluation.validation import MetricThreshold, _validate

    _validate({"accuracy": MetricThreshold(threshold=0.9, greater_is_better=True)}, {"accuracy": 0.5}, {})


def dbt_undefined():
    from dbt_common.clients.jinja import create_undefined

    node = types.SimpleNamespace(name="my_model", resource_type="model", original_file_path="models/my_model.sql")
    pickle.dumps(create_undefined(node)(name="missing_macro"))


def dbt_macro():
    from dbt_common.clients.jinja import CallableMacroGenerator

    macro = types.SimpleNamespace(
        name="my_macro", resource_type="macro", original_file_path="macros/my_macro.sql", macro_sql="", unique_id="macro.a.b"
    )
    with CallableMacroGenerator(macro).exception_handler():
        len()  # what a macro does that is called with too few arguments


def dbt_flag():
    from dbt_common.behavior_flags import BehaviorFlagRendered

    BehaviorFlagRendered({"name": "new_way", "default": False}, {})


def dbt_columns():
    import agate
    from dbt_common.clients.agate_helper import ColumnTypeBuilder

    types_ = ColumnTypeBuilder()
    types_["id"] = agate.data_types.Text()
    types_["id"] = agate.data_types.Boolean()


def dbt_relation(name):
    from dbt.adapters.base.relation import BaseRelation

    return BaseRelation.create(database="db", schema="main", identifier=name)


def dbt_cache():
    from dbt.adapters.cache import _CachedRelation

    base, old, new = (_CachedRelation(dbt_relation(name)) for name in ("base", "old", "new"))
    base.add_reference(old)
    base.add_reference(new)
    base.rename_key(old.key(), new.key())


def dbt_snapshot():
    from dbt.adapters.base.impl import BaseAdapter
    from dbt.adapters.base.relation import BaseRelation

    column = types.SimpleNamespace(name="id")
    adapter = types.SimpleNamespace(Relation=BaseRelation, get_columns_in_relation=lambda relation: [column])
    BaseAdapter.valid_snapshot_target(adapter, dbt_relation("orders"))


def dbt_match():
    dbt_relation("Orders").matches(database="db", schema="main", identifier="orders")


def ai_context(messages=()):
    from pydantic_ai.models.test import TestModel
    from pydantic_ai.tools import RunContext
    from pydantic_ai.usage import RunUsage

    return RunContext(deps=None, model=TestModel(), usage=RunUsage(), messages=list(messages), run_step=1)


def ai_resolve(tool, messages=()):
    from pydantic_ai.messages import ToolCallPart
    from pydantic_ai.tool_manager import ToolManager
    from pydantic_ai.toolsets import FunctionToolset

    async def call():
        manager = await ToolManager(FunctionToolset([tool])).for_run_step(ai_context(messages))
        manager._resolve_tool(ToolCallPart("weather", {"city": "Athens"}))

    asyncio.run(call())


def ai_unavailable():
    from pydantic_ai import Tool

    ai_resolve(Tool(weather, defer_loading=True))


def ai_withdrawn():
    from pydantic_ai import Tool
    from pydantic_ai.messages import ModelRequest, ToolAvailabilityDeltaPart

    ai_resolve(Tool(weather), [ModelRequest(parts=[ToolAvailabilityDeltaPart(tools_removed=["weather"])])])


def ai_gated():
    from pydantic_ai.tools import ToolDefinition
    from pydantic_ai.toolsets._deferred_capability_loader import _refuse_gated_tools_in_session

    tool = ToolDefinition(name="weather", capability_id="travel", description_authority="user")
    _refuse_gated_tools_in_session({"weather": tool}, "travel", types.SimpleNamespace(realtime=True))


def ai_queue():
    from pydantic_ai.concurrency import ConcurrencyLimiter

    async def two():
        limiter = ConcurrencyLimiter(1, max_queued=0, name="model")
        await limiter.acquire("agent:a")
        await limiter.acquire("agent:b")

    asyncio.run(two())


def ai_filter():
    from pydantic_ai.images.cloudflare import CloudflareImageGenerationModel
    from pydantic_ai.providers.cloudflare import CloudflareProvider

    body = b'{"success": false, "errors": [{"message": "Input prompt contains NSFW content"}]}'
    provider = CloudflareProvider(api_key="key", base_url=answering(400, body))
    model = CloudflareImageGenerationModel("@cf/black-forest-labs/flux-1-schnell", provider=provider)
    asyncio.run(model.generate("a picture"))


def ai_no_output():
    from pydantic_ai._agent_graph import CallToolsNode

    schema = types.SimpleNamespace(toolset=None, allows_image=False, text_processor=None)
    deps = types.SimpleNamespace(output_schema=schema, tool_manager=types.SimpleNamespace(tools=None))
    context = types.SimpleNamespace(deps=deps)
    asyncio.run(CallToolsNode._handle_non_tool_response(None, context, text="", files=[]))


def acp_options():
    from acp.contrib.permissions import PermissionBroker
    from acp.schema import ToolCallUpdate

    async def requester(request):
        raise AssertionError("not reached")

    broker = PermissionBroker("session", requester)
    asyncio.run(broker.request_for("call", options=[], tool_call=ToolCallUpdate(tool_call_id="call")))


def acp_message():
    from acp._jsonrpc import decode_message

    decode_message("{")


def gevent_shutdown():
    import gevent
    from gevent import socket

    ours, _theirs = socket.socketpair()
    waiting = gevent.spawn(ours.recv, 1)
    gevent.sleep(0.01)
    ours.shutdown(0)
    waiting.get()


def gevent_forever():
    from gevent.event import Event

    Event().wait()


def awscrt_code():
    from awscrt.exceptions import from_code

    raise from_code(1029)  # as the callbacks of the library do


def passlib_long():
    from passlib.hash import des_crypt

    des_crypt.using(truncate_error=True).hash("longer than eight")


def passlib_token():
    from passlib.totp import TOTP

    TOTP("s3jdvb7qd2r7jpxx", format="base32")._find_match("123456", 5, 5)


def strands_abort():
    from strands.sandbox.stream_process import _stream_process

    async def read():
        stop = threading.Event()
        stop.set()
        async for _ in _stream_process("sleep", ["1"], cancel_signal=stop):
            pass

    asyncio.run(read())


def strands_time_limit():
    import boto3
    from aws_sdk_bedrock_runtime.models import ValidationException
    from strands.bidi.models.bedrock import BedrockNovaSonicModel

    class Output:
        async def receive(self):
            raise ValidationException(message="Session expired. InternalErrorCode=531::")

    class Stream:
        async def await_output(self):
            return None, Output()

    async def read():
        session = boto3.Session("a", "b", region_name="us-east-1")
        model = BedrockNovaSonicModel(boto_session=session, model_id="amazon.nova-2-sonic-v1:0")
        model._connection_id, model._stream = "connection", Stream()
        async for _ in model.receive():
            pass

    asyncio.run(read())


def cassandra_query():
    from langchain_community.utilities.cassandra_database import CassandraDatabase

    CassandraDatabase._validate_cql(None, "DROP TABLE users")


def libcst_incomplete():
    from libcst._parser.detect_config import detect_config
    from libcst._parser.grammar import get_grammar
    from libcst._parser.python_parser import PythonCSTParser
    from libcst._parser.types.config import PartialParserConfig

    found = detect_config("x = 1\n", partial=PartialParserConfig(), detect_trailing_newline=True, detect_default_newline=True)
    grammar = get_grammar(found.config.version, found.config.future_imports)
    PythonCSTParser(tokens=[], config=found.config, pgen_grammar=grammar).parse()


def strictyaml_token():
    import strictyaml

    strictyaml.load("name: @here")


def strictyaml_node():
    from strictyaml.parser import StrictYAMLConstructor
    from strictyaml.ruamel.main import compose

    StrictYAMLConstructor.construct_mapping(None, compose("only text"), dict)


def curl_socket():
    from curl_cffi import Curl
    from curl_cffi.requests.websockets import WebSocket

    WebSocket(Curl())._get_sock_fd()


def curl_cipher():
    from curl_cffi import Curl
    from curl_cffi.requests.utils import set_ja3_options

    set_ja3_options(Curl(), "771,65535,0-23,29-23,0")


def curl_status():
    from curl_cffi import requests

    requests.get(answering(500)).raise_for_status()


def oauth_refresh():
    import httplib2
    from oauth2client.client import OAuth2Credentials

    address = answering(400, b'{"error": "invalid_grant", "error_description": "Token has been revoked."}')
    OAuth2Credentials("access", "id", "secret", "refresh", None, address, "agent").refresh(httplib2.Http())


def storage_keys():
    from storage3._async.vectors import AsyncVectorIndexScope

    asyncio.run(AsyncVectorIndexScope(None, "bucket", "index").delete([]))


def face_parse(*arguments):
    from face import Flag, Parser

    Parser("tool", flags=[Flag("--level", parse_as=int, doc="how much")]).parse(["tool", *arguments])


def inflect_pattern():
    import inflect

    inflect.engine().defa("(")


def openapi_rust():
    from openapi_spec_validator.schemas.backend.jsonschema_rs import create_validator

    create_validator({"type": "object", "required": ["openapi"]}).validate({})


CASES = {
    "pytesseract.pytesseract.TesseractNotFoundError": ("pytesseract/pytesseract.py:280", tesseract_missing),
    "bandit.core.utils.ProfileNotFound": ("bandit/cli/main.py:117", bandit_profile),
    "pylint.utils.pragma_parser.InvalidPragmaError": ("pylint/utils/pragma_parser.py:63", pylint_pragma),
    "langfuse.api.organization_models.errors.organization_models_access_denied_error.OrganizationModelsAccessDeniedError": ("langfuse/api/organization_models/raw_client.py:123", lambda: langfuse_models(403, "access_denied")),
    "langfuse.api.organization_models.errors.organization_models_unauthorized_error.OrganizationModelsUnauthorizedError": ("langfuse/api/organization_models/raw_client.py:112", lambda: langfuse_models(401, "authentication_failed")),
    "supabase_auth.errors.AuthApiError": ("supabase_auth/helpers.py:174", supabase_status),
    "mlflow.tracking.registry.UnsupportedModelRegistryStoreURIException": ("mlflow/tracking/registry.py:84", mlflow_registry),
    "mlflow.genai.judges.adapters.utils.ChatCompletionError": ("mlflow/genai/judges/adapters/utils.py:282", mlflow_chat),
    "dbt_common.exceptions.macros.UndefinedCompilationError": ("dbt_common/clients/jinja.py:541", dbt_undefined),
    "supabase_auth.errors.UserDoesntExist": ("supabase_auth/_async/gotrue_client.py:756, with a server that knows no user", supabase_user),
    "pydantic_ai.tool_manager._ToolUnavailable": ("pydantic_ai/tool_manager.py:1093", ai_unavailable),
    "bandit.core.utils.ConfigError": ("bandit/core/config.py:42", bandit_config),
    "acp.contrib.permissions.MissingPermissionOptionsError": ("acp/contrib/permissions.py:92", acp_options),
    "gevent._socketcommon.cancel_wait_ex": ("gevent/_socketcommon.py:514", gevent_shutdown),
    "awscrt.exceptions.AwsCrtError": ("awscrt/exceptions.py:26", awscrt_code),
    "dbt_common.exceptions.macros.CaughtMacroErrorWithNodeError": ("dbt_common/clients/jinja.py:420", dbt_macro),
    "pylint.config.exceptions._UnrecognizedOptionError": ("pylint/config/arguments_manager.py:217", pylint_option),
    "pydantic_ai.tool_manager._ToolWithdrawn": ("pydantic_ai/tool_manager.py:1136", ai_withdrawn),
    "passlib.exc.PasswordTruncateError": ("passlib/utils/handlers.py:489", passlib_long),
    "acp.exceptions.RequestError": ("acp/_jsonrpc.py:14", acp_message),
    "dbt.adapters.exceptions.cache.NewNameAlreadyInCacheError": ("dbt/adapters/cache.py:143", dbt_cache),
    "dbt_common.exceptions.base.DbtInternalError": ("dbt_common/behavior_flags.py:71", dbt_flag),
    "pydantic_ai.exceptions.ConcurrencyLimitExceeded": ("pydantic_ai/concurrency.py:224", ai_queue),
    "langfuse.api.feedback.errors.feedback_not_configured_error.FeedbackNotConfiguredError": ("langfuse/api/feedback/raw_client.py:91", langfuse_feedback),
    "strands.sandbox.errors.SandboxAbortError": ("strands/sandbox/stream_process.py:88", strands_abort),
    "langchain_community.utilities.cassandra_database.DatabaseError": ("langchain_community/utilities/cassandra_database.py:192", cassandra_query),
    "libcst._exceptions.ParserSyntaxError": ("libcst/_parser/base_parser.py:114", libcst_incomplete),
    "strands.bidi.models.model.ConnectionTimeoutError": ("strands/bidi/models/bedrock.py:463", strands_time_limit),
    "dbt.adapters.exceptions.compilation.SnapshotTargetNotSnapshotTableError": ("dbt/adapters/base/impl.py:1002", dbt_snapshot),
    "strictyaml.ruamel.scanner.ScannerError": ("strictyaml/ruamel/scanner.py:324", strictyaml_token),
    "pydantic_ai.toolsets._deferred_capability_loader._GatedInSession": ("pydantic_ai/toolsets/_deferred_capability_loader.py:281", ai_gated),
    "mlflow.exceptions.ExecutionException": ("mlflow/projects/__init__.py:204", mlflow_project),
    "curl_cffi.requests.websockets.WebSocketError": ("curl_cffi/requests/websockets.py:259", curl_socket),
    "curl_cffi.requests.exceptions.ImpersonateError": ("curl_cffi/requests/utils.py:255", curl_cipher),
    "dbt_common.exceptions.base.DbtRuntimeError": ("dbt_common/clients/agate_helper.py:193", dbt_columns),
    "langfuse.api.health.errors.service_unavailable_error.ServiceUnavailableError": ("langfuse/api/health/raw_client.py:55", langfuse_health),
    "oauth2client.client.HttpAccessTokenRefreshError": ("oauth2client/client.py:819", oauth_refresh),
    "mlflow.models.evaluation.validation.ModelValidationFailedException": ("mlflow/models/evaluation/validation.py:440", mlflow_validation),
    "storage3.exceptions.VectorBucketException": ("storage3/_async/vectors.py:169", storage_keys),
    "passlib.exc.InvalidTokenError": ("passlib/totp.py:1246", passlib_token),
    "pydantic_ai.exceptions.ToolRetryError": ("pydantic_ai/_agent_graph.py:7685, with a stub of the run", ai_no_output),
    "face.errors.DuplicateFlag": ("face/parser.py:36", lambda: face_parse("--level", "1", "--level", "2")),
    "dbt.adapters.exceptions.compilation.ApproximateMatchError": ("dbt/adapters/base/relation.py:193", dbt_match),
    "curl_cffi.requests.exceptions.HTTPError": ("curl_cffi/requests/models.py:226", curl_status),
    "strictyaml.ruamel.constructor.ConstructorError": ("strictyaml/parser.py:40", strictyaml_node),
    "pydantic_ai.exceptions.ContentFilterError": ("pydantic_ai/images/cloudflare.py:133 (7622 of _agent_graph.py fills no __cause__)", ai_filter),
    "inflect.BadUserDefinedPatternError": ("inflect/__init__.py:2216", inflect_pattern),
    "face.errors.UnknownFlag": ("face/parser.py:816", lambda: face_parse("--no-such-flag")),
    "gevent.exceptions.LoopExit": ("gevent/hub.py:681", gevent_forever),
    "openapi_spec_validator.schemas.backend.jsonschema_rs.JsonschemaRsValidatorError": ("openapi_spec_validator/schemas/backend/jsonschema_rs.py:92", openapi_rust),
}
