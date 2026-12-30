"""The by-hand draw of round 15: how each drawn class is raised with the library's own arguments.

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


def stand_in(**programs):
    """Puts programs of these names first on the PATH: shell lines, for tools that this machine does not have."""
    path = folder()
    for name, lines in programs.items():
        file = path / name.replace("_", "-")
        file.write_text("#!/bin/sh\n" + lines + "\n", "utf-8")
        file.chmod(0o755)
    os.environ["PATH"] = f"{path}{os.pathsep}{os.environ['PATH']}"


def uv_manifest():
    from aws_lambda_builders.workflows.python_uv.packager import PythonUvDependencyBuilder

    PythonUvDependencyBuilder(runtime="python3.12", uv_runner=SimpleNamespace())._get_manifest_handler("uv.lock")


def oauth_client(**settings):
    from requests_oauth2client import OAuth2Client

    return OAuth2Client("https://as.example.com/token", client_id="shop", client_secret="s" * 48, **settings)


def oauth_audience():
    import jwskate
    from requests_oauth2client import AuthorizationResponse, BearerToken

    key = jwskate.SymmetricJwk.from_bytes("s" * 48, alg="HS256")
    now = int(time.time())
    claims = {"iss": "https://as.example.com", "aud": "another", "sub": "u-1", "iat": now, "exp": now + 600}
    token = BearerToken("at-1", id_token=str(jwskate.Jwt.sign(claims, key, alg="HS256")))
    answer = AuthorizationResponse(code="c-1", issuer="https://as.example.com")
    token.validate_id_token(oauth_client(id_token_signed_response_alg="HS256"), answer)


def oauth_endpoint():
    from requests_oauth2client import OAuth2Client

    OAuth2Client("http://as.example.com/token", ("shop", "secret"))


def oauth_verifier():
    from requests_oauth2client import PkceUtils

    PkceUtils.derive_challenge("too short")


def oauth_no_refresh():
    from requests_oauth2client import BearerToken

    oauth_client().refresh_token(BearerToken("at-1"))


def oauth_no_token():
    from requests_oauth2client import BearerToken

    BearerToken("at-1", id_token="neither one nor the other")


def sam_stage():
    from samcli.hook_packages.terraform.hooks.prepare import resource_linking, types

    root = types.TFModule(None, None, {}, {}, {}, {})
    address = "aws_apigatewayv2_stage.live"
    stage = types.TFResource(address, "aws_apigatewayv2_stage", root, {"api_id": types.References(["local.api_id"])})
    resource_linking._link_gateway_v2_stage_to_api({address: stage}, {address: [{"Properties": {}}]}, {})


def sam_template():
    import inspect

    from samcli.commands.deploy.deploy_context import DeployContext

    given = {name: None for name, p in inspect.signature(DeployContext).parameters.items() if p.default is p.empty}
    given.update(template_file=str(folder(template_dot_yaml="only a sentence") / "template.yaml"), stack_name="shop")
    DeployContext(**given).run()


def sam_remote():
    from samcli.commands.remote.remote_invoke_context import RemoteInvokeContext
    from samcli.lib.remote_invoke.remote_invoke_executors import RemoteInvokeExecutionInfo, RemoteInvokeOutputFormat

    bucket = SimpleNamespace(
        resource_type="AWS::S3::Bucket", logical_resource_id="Files", physical_resource_id="files-1",
        logical_id="Files", resource_status="CREATE_COMPLETE",
    )  # fmt: skip
    stack = SimpleNamespace(resource_summaries=SimpleNamespace(all=lambda: [bucket]))
    cloud = SimpleNamespace(Stack=lambda name: stack)
    with RemoteInvokeContext(lambda name: None, lambda name: cloud, "shop", "Files") as context:
        context.run(RemoteInvokeExecutionInfo("{}", None, None, None, {}, RemoteInvokeOutputFormat.TEXT))


def sam_terraform():
    from samcli.hook_packages.terraform.hooks.prepare.hook import _generate_plan_file

    said = "Error: Saving a generated plan is currently not supported. "
    said += "Terraform Cloud does not support saving the generated execution plan"
    stand_in(terraform=f"[ \"$1\" = init ] && exit 0\necho '{said}' >&2\nexit 1")
    _generate_plan_file(False, str(folder()))


def ldap_tag():
    from ldaptor.protocols import pureber

    pureber.berDecodeObject(pureber.BERDecoderContext(), bytes([0x4F, 1, 0]))


def ldap_busy():
    from ldaptor.protocols import pureldap
    from ldaptor.protocols.ldap.ldapclient import LDAPClient
    from twisted.internet.testing import StringTransport

    client = LDAPClient()
    client.makeConnection(StringTransport())
    client.send(pureldap.LDAPBindRequest())
    client._startTLS(None)


def ldap_scope():
    from ldaptor.inmemory import ReadOnlyInMemoryLDAPEntry

    ReadOnlyInMemoryLDAPEntry("dc=example,dc=com", {"objectClass": ["dcObject"], "dc": ["example"]}).search(scope=7)


def ldap_no_posix():
    from ldaptor.inmemory import ReadOnlyInMemoryLDAPEntry
    from ldaptor.protocols.ldap.autofill.posixAccount import Autofill_posix

    person = ReadOnlyInMemoryLDAPEntry("cn=ann,dc=example,dc=com", {"objectClass": ["person"], "cn": ["ann"]})
    Autofill_posix("dc=example,dc=com").start(person)


def jwt_no_alg():
    from jwskate import SignedJwt

    SignedJwt("e30.e30.AAAA").alg


def orb_answer(kind):
    from orb import Orb

    body = {"type": f"https://docs.withorb.com/reference/error-responses#{kind}", "title": "Too large", "status": 413}
    Orb(api_key="key", base_url=answering(413, json.dumps(body).encode()), max_retries=0).customers.fetch("c-1")


def fireworks_chat(address):
    from fireworks import Fireworks

    client = Fireworks(api_key="key", account_id="shop", base_url=address, max_retries=0)
    return client.chat.completions, {"model": "m", "messages": [{"role": "user", "content": "Hello"}]}


def fireworks_denied():
    chat, question = fireworks_chat(answering(403, b'{"error": {"message": "no access to this model"}}'))
    chat.create(**question)


def fireworks_twice():
    chat, question = fireworks_chat(answering(200, b'{"id": "c-1"}'))
    with chat.with_streaming_response.create(**question) as answer:
        for _ in answer.iter_bytes():
            pass
        answer.read()


def training_answer(status):
    from fireworks.training.sdk._core._client import AsyncTrainingHTTPClient

    async def main():
        body = b'{"error": "no such run"}'
        client = AsyncTrainingHTTPClient(api_key="tml-key", base_url=answering(status, body), max_retries=0)
        await client.get("/api/v1/training_runs/r-1", cast_to=object)

    asyncio.run(main())


def training_failed():
    from fireworks.training.sdk._core.lib import api_future_impl as lib

    async def main():
        future = object.__new__(lib._APIFuture)
        future.model_cls = dict
        future.request_type = "ForwardBackward"
        future.holder = SimpleNamespace(get_telemetry=lambda: None)
        future.untyped_future = SimpleNamespace(request_id="r-1")
        failed = lib._Failed("out of memory", lib.RequestErrorCategory.Server)
        await future._handle_outcome(failed, lib._LoopState(), None, 0, time.time())

    asyncio.run(main())


def bluetooth_refused():
    from habluetooth.channels.att import ATTClient

    async def main():
        async def send(_):
            client.data_received(struct.pack("<BBHB", 0x01, 0x0A, 3, 0x0A))

        client = ATTClient(send)
        await client._request(bytes([0x0A, 3, 0]), 0x0B)

    asyncio.run(main())


def prisma_value():
    from prisma.engine.utils import handle_response_errors

    said = "A value is required but not set for `data.name`"
    facing = {"error_code": "P2009", "message": said, "meta": {"query_validation_error": said}}
    handle_response_errors(None, [{"error": "query failed", "user_facing_error": facing}])


def prisma_nobody():
    """prisma.client is written by `prisma generate`, which loads programs from the net: only its class stands here."""
    import sys
    import types

    client = types.ModuleType("prisma.client")
    client.Prisma = type("Prisma", (), {})
    sys.modules["prisma.client"] = client
    from prisma._registry import get_client

    get_client()


def pager_redirect():
    import httpx2
    from pagerduty import RestApiV2Client

    def answer(request):
        return httpx2.Response(302, headers={"Location": "https://example.com/"}, request=request)

    RestApiV2Client("key", transport=httpx2.MockTransport(answer)).request("GET", "/users")


def pager_method():
    from pagerduty import RestApiV2Client

    RestApiV2Client("key").request("TRACE", "/users")


def action_unknown():
    from aws_lambda_builders.actions import BaseAction, Purpose
    from aws_lambda_builders.workflow import BaseWorkflow, BuildDirectory, BuildInSourceSupport

    class Copy(BaseAction):
        NAME = "CopyLicense"
        PURPOSE = Purpose.COPY_SOURCE

        def execute(self):
            (folder() / "LICENSE").read_text("utf-8")

    class Workflow(BaseWorkflow):
        __TESTING__ = True
        NAME = "ShopBuilder"
        BUILD_IN_SOURCE_SUPPORT = BuildInSourceSupport.NOT_SUPPORTED
        DEFAULT_BUILD_DIR = BuildDirectory.SCRATCH

        def get_resolvers(self):
            return []  # this build needs no program

    place = folder()
    workflow = Workflow(str(place), str(place / "out"), str(place / "tmp"), str(place / "requirements.txt"))
    workflow.actions = [Copy()]
    workflow.run()


class Tokens:
    """A lexer whose rule hands out a kind of token that it does not name."""

    tokens = ("NUMBER",)
    t_ignore = " "

    def t_NUMBER(self, t):
        r"\d+"
        t.type = "INTEGER"
        return t

    def t_error(self, t):
        t.lexer.skip(1)


def pyomo_token():
    from pyomo.tpl.ply import lex

    lexer = lex.lex(module=Tokens())
    lexer.input("12 13")
    lexer.token()


def pyomo_nonlinear():
    from pyomo.repn.linear_template import LinearTemplateRepn

    LinearTemplateRepn().to_expression(None)


def einx_rank():
    import einx
    import numpy

    einx.id("a -> a b...", numpy.zeros(3))


def agentmail_limit():
    from agentmail import AgentMail
    from agentmail.environment import AgentMailEnvironment

    address = answering(403, b'{"name": "AppSignupLimitError", "message": "no more sign-ups"}')
    AgentMail(api_key="key", environment=AgentMailEnvironment(http=address, websockets=address)).apps.connect("firecrawl")


def presto_answer(kind):
    import prestodb

    error = {"message": "line 1:8: Column 'x' cannot be resolved", "errorCode": 1, "errorName": "BAD", "errorType": kind}
    port = answering(200, json.dumps({"id": "q-1", "error": error}).encode()).rpartition(":")[2]
    prestodb.dbapi.connect(host="127.0.0.1", port=int(port), user="ann").cursor().execute("SELECT x")


def jsonrpc_answer():
    from pylsp_jsonrpc.endpoint import Endpoint

    endpoint = Endpoint({}, lambda message: None, id_generator=lambda: "m-1")
    future = endpoint.request("textDocument/hover", {})
    error = {"code": -32700, "message": "Parse Error", "data": {"line": 1}}
    endpoint.consume({"jsonrpc": "2.0", "id": "m-1", "error": error})
    endpoint.shutdown()
    future.result(5)


def inngest_other_step():
    from inngest._internal import server_lib, step_lib
    from inngest._internal.execution_lib.v0 import ExecutionV0

    step = step_lib.StepInfo(display_name="send mail", id="a1", op=server_lib.Opcode.STEP_RUN)
    ExecutionV0(None, None, None, "b2", None)._handle_skip(step)


def inngest_batch():
    import inngest

    client = inngest.Inngest(app_id="shop", is_production=False, api_base_url=answering(200, b'{"events": []}'))
    asyncio.run(client._get_batch("r-1"))


def edgar_empty():
    from edgar.xbrl.statements import Statement

    filing = SimpleNamespace(get_statement=lambda *_, **__: [])
    Statement(filing, "BalanceSheet")._validate_statement()


def edgar_no_time():
    from edgar import Filing

    filing = Filing(320193, "Apple Inc.", "10-Q", "2026-07-31", "0000320193-26-000020")
    filing.__dict__["index_headers"] = SimpleNamespace(acceptance_datetime=None)
    filing.accepted_at


def rock_code():
    from rock.sdk.common.exceptions import raise_for_code

    raise_for_code(1000, "the sandbox gave an unknown answer")


def rock_archive():
    from rock.admin.entrypoints import sandbox_api

    config = SimpleNamespace(lifecycle=SimpleNamespace(archive=SimpleNamespace(enabled=False)))
    sandbox_api.set_sandbox_manager(SimpleNamespace(rock_config=config))
    asyncio.run(sandbox_api.archive.__wrapped__("s-1", None))


def snmp_type():
    from pysnmp.proto.rfc1902 import Integer32, OctetString
    from pysnmp.smi import builder

    (scalar,) = builder.MibBuilder().import_symbols("SNMPv2-SMI", "MibScalarInstance")
    name = (1, 3, 6, 1, 2, 1, 1, 5)
    host = scalar(name, (0,), OctetString("host"))
    host._checkType(((*name, 0), Integer32(1)), acFun=lambda *_, **__: None)


def snmp_value():
    from pysnmp.smi import builder

    mibs = builder.MibBuilder()
    (column,) = mibs.import_symbols("SNMP-USM-DH-OBJECTS-MIB", "usmDHUserAuthKeyChange")
    column.writeTest((column.name + (1, 2, 3), bytes(256)))


def agno_config():
    from agnoctl.clients.base import read_json_strict

    read_json_strict(folder(mcp_dot_json="{not json") / "mcp.json")


def c2pa_missing():
    from c2pa import c2pa

    c2pa._raise_typed_c2pa_error("FileNotFound: photo.jpg")


def proxy_short():
    from proxyprotocol.detect import ProxyProtocolDetect

    ProxyProtocolDetect().unpack(b"PRO")


def no_negative_prices(rows):
    if any(price < 0 for price in rows):
        raise ValueError("a price is below zero")


def kedro_rows():
    from kedro.io import DataCatalog
    from kedro.validation.core import ValidatorSpec

    spec = ValidatorSpec(class_path=f"{__name__}.no_negative_prices")
    DataCatalog()._validate("prices", [3, -1], "load", spec=spec)


def arxiv_empty():
    import arxiv

    feed = b'<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom"><title>none</title></feed>'
    client = arxiv.Client(delay_seconds=0, num_retries=0)
    client._parse_feed(answering(200, feed, "application/atom+xml") + "/api/query", first_page=False)


def keychain_refused():
    """`security` is a program of macOS: here one stands in for it that refuses."""
    from codemagic.tools.keychain import Keychain

    stand_in(security="echo 'security: SecKeychainCreate: no permission' >&2; exit 1")
    Keychain(folder() / "shop.keychain").create("secret")


def xcode_refused():
    """`xcodebuild` is a program of macOS: here one stands in for it that fails, with an Xcode 15."""
    import plistlib
    from unittest import mock

    from codemagic.cli import CliApp
    from codemagic.models import xcodebuild
    from codemagic.tools import xcode_project

    stand_in(xcodebuild="echo '** ARCHIVE FAILED **'; exit 65")
    place = folder()
    (place / "options.plist").write_bytes(plistlib.dumps({"method": "app-store"}))
    xcode = SimpleNamespace(version=xcodebuild.Version("15.0"), build_version="15A240d")
    app = xcode_project.XcodeProject()
    with (
        mock.patch.object(CliApp, "_running_app", app),
        mock.patch.object(xcode_project.Xcode, "get_selected", lambda: xcode),
        mock.patch.object(xcodebuild, "CoreSimulatorService"),
    ):
        app.build_ipa(
            xcode_project_path=place / "Shop.xcodeproj", scheme_name="Shop", disable_show_build_settings=True,
            archive_directory=place / "archive", export_options_plist=place / "options.plist", disable_xcpretty=True,
        )  # fmt: skip


CASES = {
    "aws_lambda_builders.workflows.python_uv.exceptions.UvBuildError": ("aws_lambda_builders/workflows/python_uv/packager.py:377", uv_manifest),
    "requests_oauth2client.tokens.MismatchingIdTokenAudience": ("requests_oauth2client/tokens.py:435", oauth_audience),
    "samcli.hook_packages.terraform.hooks.prepare.exceptions.GatewayV2StageToGatewayV2ApiLocalVariablesLinkingLimitationException": ("samcli/hook_packages/terraform/hooks/prepare/resource_linking.py:463 (the class is handed over at line 2357)", sam_stage),
    "ldaptor.protocols.pureber.UnknownBERTag": ("ldaptor/protocols/pureber.py:382", ldap_tag),
    "samcli.commands.deploy.exceptions.DeployFailedError": ("samcli/commands/deploy/deploy_context.py:142", sam_template),
    "requests_oauth2client.client.InvalidEndpointUri": ("requests_oauth2client/client.py:420", oauth_endpoint),
    "jwskate.token.MissingHeader": ("jwskate/token.py:130", jwt_no_alg),
    "orb.ResourceTooLarge": ("orb/_client.py:500", lambda: orb_answer("413-resource-too-large")),
    "fireworks.PermissionDeniedError": ("fireworks/_client.py:456", fireworks_denied),
    "habluetooth.channels.att.ATTError": ("habluetooth/channels/att.py:342", bluetooth_refused),
    "prisma.errors.MissingRequiredValueError": ("prisma/engine/utils.py:163", prisma_value),
    "orb.RequestTooLarge": ("orb/_client.py:497", lambda: orb_answer("413-request-too-large")),
    "prisma.errors.ClientNotRegisteredError": ("prisma/_registry.py:45", prisma_nobody),
    "pagerduty.errors.ServerHttpError": ("pagerduty/api_client.py:346", pager_redirect),
    "fireworks._response.StreamAlreadyConsumed": ("fireworks/_response.py:333", fireworks_twice),
    "aws_lambda_builders.exceptions.WorkflowUnknownError": ("aws_lambda_builders/workflow.py:400", action_unknown),
    "ldaptor.protocols.ldap.ldapclient.LDAPStartTLSBusyError": ("ldaptor/protocols/ldap/ldapclient.py:329", ldap_busy),
    "pyomo.tpl.ply.lex.LexError": ("pyomo/tpl/ply/lex.py:385", pyomo_token),
    "einx.errors.RankError": ("einx/_src/namedtensor/stage2/solve.py:189", einx_rank),
    "agentmail.apps.errors.app_signup_limit_error.AppSignupLimitError": ("agentmail/apps/raw_client.py:361", agentmail_limit),
    "pagerduty.errors.Error": ("pagerduty/api_client.py:286", pager_method),
    "prestodb.exceptions.PrestoQueryError": ("prestodb/client.py:388", lambda: presto_answer("INTERNAL_ERROR")),
    "pylsp_jsonrpc.exceptions.JsonRpcParseError": ("pylsp_jsonrpc/endpoint.py:257 (made by exceptions.py:38 for code -32700, set on the future of the request)", jsonrpc_answer),
    "inngest._internal.step_lib.base.SkipInterrupt": ("inngest/_internal/execution_lib/v0.py:65", inngest_other_step),
    "pysnmp.smi.error.WrongTypeError": ("pysnmp/smi/mibs/SNMPv2-SMI.py:901", snmp_type),
    "fireworks.training.sdk._core._exceptions.NotFoundError": ("fireworks/training/sdk/_core/_client.py:352", lambda: training_answer(404)),
    "edgar.xbrl.statements.StatementValidationError": ("edgar/xbrl/statements.py:1981", edgar_empty),
    "rock.sdk.common.exceptions.RockException": ("rock/sdk/common/exceptions.py:72", rock_code),
    "requests_oauth2client.authorization_request.InvalidCodeVerifierParam": ("requests_oauth2client/authorization_request.py:93", oauth_verifier),
    "fireworks.training.sdk._core._exceptions.UnprocessableEntityError": ("fireworks/training/sdk/_core/_client.py:358", lambda: training_answer(422)),
    "pyomo.common.errors.InvalidExpressionError": ("pyomo/repn/linear_template.py:104", pyomo_nonlinear),
    "samcli.commands.remote.exceptions.ResourceNotSupportedForRemoteInvoke": ("samcli/commands/remote/remote_invoke_context.py:109", sam_remote),
    "samcli.lib.hook.exceptions.TerraformCloudException": ("samcli/hook_packages/terraform/hooks/prepare/hook.py:240", sam_terraform),
    "prestodb.exceptions.PrestoUserError": ("prestodb/client.py:386", lambda: presto_answer("USER_ERROR")),
    "rock.sdk.common.exceptions.BadRequestRockError": ("rock/admin/entrypoints/sandbox_api.py:180", rock_archive),
    "edgar.exceptions.ParsingError": ("edgar/_filings.py:2212", edgar_no_time),
    "pysnmp.smi.error.WrongValueError": ("pysnmp/smi/mibs/SNMP-USM-DH-OBJECTS-MIB.py:319", snmp_value),
    "ldaptor.protocols.ldap.ldaperrors.LDAPProtocolError": ("ldaptor/entryhelpers.py:356", ldap_scope),
    "agnoctl.errors.CLIError": ("agnoctl/clients/base.py:91", agno_config),
    "c2pa.c2pa._C2paFileNotFound": ("c2pa/c2pa.py:1814 (as C2paError.FileNotFound, the same class)", c2pa_missing),
    "requests_oauth2client.client.MissingRefreshToken": ("requests_oauth2client/client.py:793", oauth_no_refresh),
    "proxyprotocol.ProxyProtocolIncompleteError": ("proxyprotocol/detect.py:48", proxy_short),
    "ldaptor.protocols.ldap.autofill.ObjectMissingObjectClassException": ("ldaptor/protocols/ldap/autofill/posixAccount.py:27", ldap_no_posix),
    "requests_oauth2client.tokens.InvalidIdToken": ("requests_oauth2client/tokens.py:226 (passes id_token, a text there)", oauth_no_token),
    "inngest._internal.errors.BodyInvalidError": ("inngest/_internal/client_lib/client.py:354 (args gets a text there)", inngest_batch),
    "codemagic.tools.xcode_project.XcodeProjectException": ("codemagic/tools/xcode_project.py:285 (cli_process, from the args of xcodebuild.py:333); the very first site is :95 and fills nothing", xcode_refused),
    "kedro.validation.exceptions.DataValidationError": ("kedro/io/data_catalog.py:1369", kedro_rows),
    "arxiv.UnexpectedEmptyPageError": ("arxiv/__init__.py:576", arxiv_empty),
    "codemagic.tools.keychain.KeychainError": ("codemagic/tools/keychain.py:149", keychain_refused),
    "fireworks.training.sdk._core._exceptions.RequestFailedError": ("fireworks/training/sdk/_core/lib/api_future_impl.py:794", training_failed),
}
