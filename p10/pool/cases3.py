"""The by-hand draw of round 9: how each drawn class is raised with the library's own arguments.

class -> (raise site, function). The function reaches the site, or raises with what the site passes ("constructor").
Written from the sources, committed before any of them went through a pool.
"""

import asyncio
import collections
import datetime
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading
import types
import zipfile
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


def answering_apart(status, body, kind):
    """The same in a process of its own: GDAL holds the lock of Python while it waits for the answer."""
    code = f"import cases3, time; print(cases3.answering({status}, {body!r}, {kind!r}), flush=True); time.sleep(120)"
    where = {**os.environ, "PYTHONPATH": str(Path(__file__).parent)}
    server = subprocess.Popen([sys.executable, "-c", code], stdout=subprocess.PIPE, text=True, env=where)
    return server.stdout.readline().strip()


def folder(**files):
    """A new folder with these files; "__" in a name stands for "/" and "_dot_" for "."."""
    path = Path(tempfile.mkdtemp())
    for name, text in files.items():
        file = path / name.replace("__", "/").replace("_dot_", ".")
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, "utf-8")
    return path


def openhands_window():
    from openhands.sdk import LLM

    LLM(model="gpt-4o", usage_id="agent", max_input_tokens=8000)


def openhands_plugin():
    from openhands.sdk.marketplace.registration import MarketplaceRegistration
    from openhands.sdk.marketplace.registry import MarketplaceRegistry

    places = []
    for name in ("one", "two"):
        listing = {"name": name, "owner": {"name": "team"}, "plugins": [{"name": "lint", "source": "./lint"}]}
        path = folder(_dot_plugin__marketplace_dot_json=json.dumps(listing), lint__README_dot_md="lint")
        places.append(MarketplaceRegistration(name=name, source=str(path)))
    MarketplaceRegistry(places)._resolve_from_all("lint")


def openhands_rate():
    from litellm.exceptions import RateLimitError
    from openhands.sdk.llm.exceptions.mapping import map_provider_exception

    raise map_provider_exception(RateLimitError("Too many requests", llm_provider="openai", model="gpt-4o"))  # as LLM does


def plaid_accounts(status):
    from plaid.client import Plaid

    body = json.dumps({"error_type": "RATE_LIMIT_EXCEEDED", "error_code": "ACCOUNTS_LIMIT", "error_message": "too many"})
    Plaid(base_url=answering(status, body.encode()), client_id="id", secret="secret").accounts.get(access_token="access")


def plaid_parameter():
    import plaid.legacy as plaid
    from plaid.legacy.api import plaid_api
    from plaid.legacy.model.accounts_get_request import AccountsGetRequest

    client = plaid_api.PlaidApi(plaid.ApiClient(plaid.Configuration(host="http://127.0.0.1:9")))
    client.accounts_get(AccountsGetRequest(access_token="access"), no_such_parameter=1)


def parallel_status(status):
    from parallel import Parallel

    client = Parallel(api_key="key", base_url=answering(status, b'{"error": {"message": "no"}}'), max_retries=0)
    client.get("/v1/tasks/runs/1", cast_to=object)


def inspect_zip():
    from inspect_ai._util.async_zip import AsyncZipReader
    from inspect_ai._util.asyncfiles import AsyncFilesystem

    path = os.path.join(tempfile.mkdtemp(), "a.zip")
    with zipfile.ZipFile(path, "w") as file:
        file.writestr("a.txt", "more than four")

    async def read():
        async with AsyncFilesystem() as files:
            await AsyncZipReader(files, path).read_member_fully("a.txt", max_size=4)

    asyncio.run(read())


def inspect_buffer():
    from inspect_ai._control.log_dir import samples
    from inspect_ai.log import EvalSampleSummary

    summary = EvalSampleSummary(id=1, epoch=1, input="question", target="answer")

    async def locate(*_):
        return types.SimpleNamespace(kind="buffer", summary=summary)

    samples._locate = locate
    asyncio.run(samples.sample_messages(None, types.SimpleNamespace(key="task"), "1", 1))


def inspect_pruned():
    from inspect_ai._eval import evalset
    from inspect_ai._eval.eval_set_selection import EvalSetSelection, EvalSetSelectionTask

    evalset.pruning_active = evalset.pruned_anything = lambda: True
    selection = EvalSetSelection(version=1, eval_set_id="set", tasks=[EvalSetSelectionTask(identifier="task@model")])
    evalset._selected_eval_set_tasks([], selection, None)


def inspect_exclude():
    from inspect_ai.log._file import excluded_dir_names

    os.environ["INSPECT_LOG_EXCLUDE_DIRS"] = "old/logs"
    try:
        excluded_dir_names()
    finally:
        del os.environ["INSPECT_LOG_EXCLUDE_DIRS"]


def bdd_background():
    from pytest_bdd.parser import FeatureParser

    text = "Feature: a\n  Background:\n    Given b\n  Background:\n    Given c\n  Scenario: d\n    Given e\n"
    FeatureParser(str(folder(a_dot_feature=text)), "a.feature").parse()


def bdd_step():
    from pytest_bdd.parser import FeatureParser

    text = "Feature: a\n  Scenario: b\n    And c\n"
    FeatureParser(str(folder(a_dot_feature=text)), "a.feature").parse()


def xhtml_nth():
    from xhtml2pdf.w3c.css import CSSMutableSelector

    CSSMutableSelector("p").addLogicalPseudo("nth-child", [], nth="bad")


def prime_client(address):
    from prime_sandboxes.core.client import APIClient

    client = APIClient(api_key="key")
    client.base_url = address
    return client


def prime_failed():
    from prime_sandboxes.volumes import Volumes

    client = prime_client(answering(200, b'{"sync_id": "s1", "state": "FAILED", "failure": "BUSY"}'))
    Volumes(types.SimpleNamespace(client=client)).sync("sandbox-1", "data")


def prime_superseded():
    from prime_sandboxes.volumes import Volumes

    answers = iter([{"sync_id": "s1", "state": "PUBLISHING"}, {"sync_id": "s2", "state": "UNMOUNTING"}])
    client = types.SimpleNamespace(request=lambda *_, **__: next(answers))
    Volumes(types.SimpleNamespace(client=client)).sync("sandbox-1", "data")


def prime_download(status):
    from prime_sandboxes.sandbox import SandboxClient

    address = answering(status, b'{"detail": "no"}')
    client = SandboxClient(prime_client(address))
    entry = {"gateway_url": address, "user_ns": "user", "job_id": "job", "token": "token"}
    client._auth_cache = types.SimpleNamespace(get_or_refresh=lambda _: entry, invalidate=lambda _: None)
    client.download_file("sandbox-1", "/data/a.txt", os.path.join(tempfile.mkdtemp(), "a.txt"))


def whale(says):
    from python_on_whales import DockerClient

    path = folder(docker=f"#!/bin/sh\ncat > /dev/null\n{says}\nexit 1\n") / "docker"
    path.chmod(0o755)
    return DockerClient(client_call=[str(path)])


def whale_load():
    whale('echo "permission denied while trying to connect to the Docker daemon socket" >&2').container.stop("web")


def whale_container():
    whale('echo "Error response from daemon: No such container: web" >&2').container.stop("web")


def mssql_rollback():
    from mssql_python import _native_fetch

    class Cursor:
        fetchone = fetchmany = fetchval = __next__ = lambda self: None

    class Row:
        def _fast_create(self):
            pass

    def fails(*_):
        raise RuntimeError("Native fetch context is busy")

    names = ("_begin_native_fetch_install", "_disable_native_fetch_install", "_native_fetch_context")
    stub = types.SimpleNamespace(**dict.fromkeys(names, lambda *_: None))
    stub._fetch_observer, stub._native_fetch_methods = object(), tuple((lambda self: None) for _ in range(4))
    stub._activate_native_fetch_install = stub._abort_native_fetch_install = fails
    _native_fetch.ddbc_bindings = stub
    _native_fetch.install(Cursor, Row, {})


def mssql_nul():
    from mssql_python.async_query._connection_context import build_async_connection_context

    build_async_connection_context("Server=a\x00b", 1)


def robot_continue():
    from robot.libraries.BuiltIn import BuiltIn

    BuiltIn.continue_for_loop(types.SimpleNamespace(_context=types.SimpleNamespace(allow_loop_control=True)))


def robot_limit():
    from robot.running.bodyrunner import IterationCountLimit

    limit = IterationCountLimit(1, None, None)
    for _ in range(2):
        with limit:
            pass


def gcovr_hits():
    from gcovr.formats.gcov.parser.common import NegativeHitsError

    NegativeHitsError.raise_if_not_ignored("branch  0 taken -1", set(), {"location": ("main.gcov", 5)})


def sagemaker_failed():
    from sagemaker.core.remote_function.job import _check_job_status

    answer = {"TrainingJobStatus": "Failed", "FailureReason": "AlgorithmError: exit code 1"}
    _check_job_status("train-1", answer, "TrainingJobStatus")


def scapy_fragments():
    from scapy.layers.inet import IP, _defrag_ip_pkt
    from scapy.packet import Raw

    found = collections.defaultdict(list)
    ends = {"src": "10.0.0.1", "dst": "10.0.0.2", "id": 1, "proto": 17}
    _defrag_ip_pkt(IP(flags="MF", frag=0, **ends) / Raw(b"a" * 16), found)
    _defrag_ip_pkt(IP(flags=0, frag=1, **ends) / Raw(b"b" * 16), found)


def scapy_state():
    from scapy.automaton import ATMT, Automaton

    class Machine(Automaton):
        @ATMT.state(initial=1)
        def BEGIN(self):
            raise self.FAILED()

        @ATMT.state(error=1)
        def FAILED(self):
            return "no answer"

    Machine(ll=lambda **_: None, recvsock=lambda **_: None).run()


def intelhex_empty():
    from intelhex import IntelHex

    IntelHex()._get_start_end()


def intelhex_end():
    from io import StringIO

    from intelhex import IntelHex

    IntelHex(StringIO(":0100000100FE\n"))


def keycloak_realm():
    from keycloak import KeycloakAdmin

    address = answering(409, b'{"message": "Conflict detected"}')
    token = {"access_token": "access", "refresh_token": "refresh", "expires_in": 300}
    KeycloakAdmin(server_url=address + "/", token=token, realm_name="master").import_realm({"realm": "shop"})


def beam_copy():
    from apache_beam.io.azure.blobstorageio import BlobStorageIO
    from azure.storage.blob import BlobServiceClient

    client = BlobServiceClient(answering(404, b"", "text/plain") + "/account", credential="a2V5")
    BlobStorageIO(client=client).copy("azfs://account/box/a", "azfs://account/box/b")


def ecs_failures():
    from airflow.providers.amazon.aws.operators.ecs import EcsRunTaskOperator

    answer = {"tasks": [], "failures": [{"arn": "arn:aws:ecs:eu-west-1:1:container-instance/1", "reason": "RESOURCE:MEMORY"}]}
    task = collections.defaultdict(lambda: None, cluster="main", task_definition="job", overrides={}, owner="team")
    task["client"] = types.SimpleNamespace(run_task=lambda **_: answer)

    class Task:
        def __getattr__(self, name):
            return task[name]

    EcsRunTaskOperator._start_task(Task())


def openapi_server():
    from jsonschema_path import SchemaPath
    from openapi_core.templating.paths.finders import APICallPathFinder

    spec = {
        "openapi": "3.1.0",
        "info": {"title": "Shop", "version": "1"},
        "servers": [{"url": "https://api.example/v1"}],
        "paths": {"/pets": {"get": {"responses": {"200": {"description": "ok"}}}}},
    }
    APICallPathFinder(SchemaPath.from_dict(spec)).find("get", "https://other.example/v2/pets")


def clerk(status, code):
    from clerk_backend_api import Clerk

    errors = [{"message": code, "long_message": "It is " + code, "code": code}]
    return Clerk(bearer_auth="sk_test", server_url=answering(status, json.dumps({"errors": errors}).encode()))


def fiona_s3():
    import fiona

    body = b'<?xml version="1.0"?><Error><Code>SignatureDoesNotMatch</Code><Message>The signature does not match</Message></Error>'
    os.environ["AWS_S3_ENDPOINT"] = answering_apart(403, body, "application/xml").removeprefix("http://")
    os.environ.update(AWS_HTTPS="NO", AWS_VIRTUAL_HOSTING="FALSE", AWS_REGION="us-east-1")
    os.environ.update(AWS_ACCESS_KEY_ID="id", AWS_SECRET_ACCESS_KEY="secret", GDAL_HTTP_TIMEOUT="20")
    fiona.open("/vsis3/bucket/a.shp")


def fiona_http():
    import fiona

    os.environ["GDAL_HTTP_TIMEOUT"] = "20"
    fiona.open("/vsicurl/" + answering_apart(403, b"no", "text/plain") + "/a.shp")


def bump_commit():
    from commitizen import cli

    config = '[tool.commitizen]\nname = "cz_conventional_commits"\nversion = "0.1.0"\n'
    path = folder(_dot_cz_dot_toml=config)
    os.chdir(path)
    git = ["git", "-c", "user.name=a", "-c", "user.email=a@example.com"]
    for step in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "feat: first"]):
        subprocess.run([*git, *step], check=True)
    hook = path / ".git/hooks/pre-commit"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\necho the checks fail >&2\nexit 1\n")
    hook.chmod(0o755)
    sys.argv = ["cz", "bump", "--yes"]
    cli.main()


def cz_empty():
    from commitizen.config import read_cfg

    read_cfg(str(folder(pyproject_dot_toml="[tool.other]\na = 1\n") / "pyproject.toml"))


def safety_timeout():
    import httpx
    from safety.platform.http_utils import parse_response

    def ask():
        raise httpx.ReadTimeout("The read operation timed out", request=httpx.Request("GET", "https://platform.example"))

    parse_response(ask)()


def pygls_message():
    from pygls.protocol import JsonRPCProtocol, default_converter

    JsonRPCProtocol(None, default_converter()).structure_message({"jsonrpc": "2.0", "id": 1, "error": {}})


def airtable_circle():
    from pyairtable.formulas import Compound, Formula

    formula = Compound("AND", [Formula("1")])
    formula.components.append(formula)
    formula.flatten()


def conan_call(method):
    from conan.api.model import Remote
    from conan.internal.rest.remote_manager import RemoteManager

    manager = RemoteManager.__new__(RemoteManager)
    manager._auth_manager = types.SimpleNamespace(call_rest_api_method=method)
    manager._call_remote(Remote("company", "https://conan.example"), "upload_recipe")


def conan_upload(_remote, _method):
    import requests
    from conan.internal.rest.file_uploader import FileUploader

    def put(url, source_credentials=None, **options):
        return requests.put(url, **options)

    uploader = FileUploader(types.SimpleNamespace(put=put), True, None)
    uploader._dedup(answering(500, b"Internal error", "text/plain"), {}, None)


def conan_login(remote, _method):
    from conan.internal.errors import AuthenticationException
    from conan.internal.rest.auth_manager import ConanApiAuthManager

    def refuse(*_):
        raise AuthenticationException("Wrong user or password")

    given = types.SimpleNamespace(auth=lambda _: ("user", "password", False))
    login = types.SimpleNamespace(_get_remote_creds=lambda: given, _authenticate=refuse)
    ConanApiAuthManager._get_credentials_and_authenticate(login, None, "user", remote)


NOW = datetime.datetime(2026, 12, 25, tzinfo=datetime.timezone.utc)


def tableau(endpoint, item):
    waiting = endpoint(types.SimpleNamespace(assert_at_least_version=lambda *_: None))
    waiting.get_by_id = lambda _: item
    waiting.wait_for_job("1")


def tableau_flow():
    from tableauserverclient import FlowRunItem
    from tableauserverclient.server.endpoint.flow_runs_endpoint import FlowRuns

    item = FlowRunItem()
    item._id, item._status, item._progress, item._completed_at = "1", "Cancelled", "50", NOW
    tableau(FlowRuns, item)


def tableau_job():
    from tableauserverclient import JobItem
    from tableauserverclient.server.endpoint.jobs_endpoint import Jobs

    tableau(Jobs, JobItem("1", "RefreshExtract", "100", NOW, NOW, NOW, JobItem.FinishCode.Failed, ["no connection"]))


def pystache_tag():
    from pystache.parser import parse

    parse("{{#a}}text{{/b}}")


def anymail_send():
    import django
    from django.conf import settings

    if not settings.configured:
        settings.configure(ANYMAIL={"POSTMARK_SERVER_TOKEN": "token"}, INSTALLED_APPS=["anymail"])
        django.setup()
    from anymail.backends.postmark import EmailBackend
    from anymail.message import AnymailMessage

    backend = EmailBackend(api_url=answering(500, b'{"ErrorCode": 1, "Message": "no"}') + "/")
    backend.send_messages([AnymailMessage("Hello", "text", "from@example.com", ["to@example.com"])])


CASES = {
    "openhands.sdk.llm.exceptions.types.LLMContextWindowTooSmallError": ("openhands/sdk/llm/llm.py:3260", openhands_window),
    "openhands.sdk.marketplace.registry.AmbiguousPluginError": ("openhands/sdk/marketplace/registry.py:260", openhands_plugin),
    "plaid.errors.client_request_error.ClientRequestError": ("plaid/accounts/raw_client.py:133", lambda: plaid_accounts(418)),
    "inspect_ai._util.compression.DecompressedSizeError": ("inspect_ai/_util/async_zip.py:537", inspect_zip),
    "pytest_bdd.exceptions.BackgroundError": ("pytest_bdd/gherkin_parser.py:339, by its table of patterns", bdd_background),
    "parallel.NotFoundError": ("parallel/_client.py:571", lambda: parallel_status(404)),
    "inspect_ai._control.log_dir.samples.SampleUnsupportedError": ("inspect_ai/_control/log_dir/samples.py:169", inspect_buffer),
    "xhtml2pdf.w3c.cssParser.CSSParseError": ("xhtml2pdf/w3c/css.py:608", xhtml_nth),
    "parallel.InternalServerError": ("parallel/_client.py:583", lambda: parallel_status(500)),
    "prime_sandboxes.exceptions.VolumeSyncFailedError": ("prime_sandboxes/volumes.py:292", prime_failed),
    "python_on_whales.exceptions.DockerException": ("python_on_whales/utils.py:198, chosen by get_docker_exception_type; the site first drawn, components/image/cli_wrapper.py:451, always ends in a TypeError of its own", whale_load),
    "mssql_python._native_fetch._InstallRollbackError": ("mssql_python/_native_fetch.py:424", mssql_rollback),
    "plaid.errors.too_many_requests_error.TooManyRequestsError": ("plaid/accounts/raw_client.py:111", lambda: plaid_accounts(429)),
    "pytest_bdd.exceptions.StepError": ("pytest_bdd/parser.py:391", bdd_step),
    "robot.errors.ContinueLoop": ("robot/libraries/BuiltIn.py:3673", robot_continue),
    "robot.running.bodyrunner.LimitExceeded": ("robot/running/bodyrunner.py:887", robot_limit),
    "python_on_whales.exceptions.NoSuchContainer": ("python_on_whales/utils.py:198, chosen by get_docker_exception_type", whale_container),
    "gcovr.formats.gcov.parser.common.NegativeHitsError": ("gcovr/formats/gcov/parser/common.py, end of raise_if_not_ignored", gcovr_hits),
    "sagemaker.core.exceptions.UnexpectedStatusException": ("sagemaker/core/remote_function/job.py:2074; the site first drawn, common_utils.py:2600, always ends in an AttributeError of its own", sagemaker_failed),
    "prime_sandboxes.exceptions.VolumeSyncSupersededError": ("prime_sandboxes/volumes.py:77", prime_superseded),
    "scapy.layers.inet.BadFragments": ("scapy/layers/inet.py:1465; it is caught there, the one that leaves is made at 1496", scapy_fragments),
    "intelhex.EmptyIntelHexError": ("intelhex/__init__.py:295", intelhex_empty),
    "keycloak.exceptions.KeycloakPostError": ("keycloak/keycloak_admin.py:322, by raise_error_from_response", keycloak_realm),
    "apache_beam.io.azure.blobstorageio.BlobStorageError": ("apache_beam/io/azure/blobstorageio.py:186", beam_copy),
    "plaid.legacy.exceptions.ApiTypeError": ("plaid/legacy/api_client.py:836", plaid_parameter),
    "airflow.providers.amazon.aws.exceptions.EcsOperatorError": ("airflow/providers/amazon/aws/operators/ecs.py:715", ecs_failures),
    "intelhex.EOFRecordError": ("intelhex/__init__.py:154", intelhex_end),
    "openapi_core.templating.paths.exceptions.ServerNotFound": ("openapi_core/templating/paths/finders.py:60", openapi_server),
    "scapy.automaton.Automaton.ErrorState": ("scapy/automaton.py:1406", scapy_state),
    "inspect_ai._eval.evalset.PrunedTaskMissing": ("inspect_ai/_eval/evalset.py:1911", inspect_pruned),
    "clerk_backend_api.models.createadminportallinktokenop.CreateAdminPortalLinkTokenAdminPortalLinkTokensResponseBody": ("clerk_backend_api/admin_portal_link_tokens.py:113", lambda: clerk(400, "form_param_missing").admin_portal_link_tokens.create_admin_portal_link_token(organization_id="org_1")),
    "openhands.sdk.llm.exceptions.types.LLMRateLimitError": ("openhands/sdk/llm/exceptions/mapping.py:50, returned", openhands_rate),
    "mssql_python.exceptions.InterfaceError": ("mssql_python/async_query/_connection_context.py:15", mssql_nul),
    "fiona._err.CPLE_AWSSignatureDoesNotMatchError": ("fiona/_err.pyx:224 by its table of numbers; the wheel has it compiled only, read in the tag 1.10.1", fiona_s3),
    "commitizen.exceptions.BumpCommitFailedError": ("commitizen/commands/bump.py:417", bump_commit),
    "fiona._err.CPLE_HttpResponseError": ("fiona/_err.pyx:224 by its table of numbers; the wheel has it compiled only, read in the tag 1.10.1", fiona_http),
    "safety.errors.RequestTimeoutError": ("safety/platform/http_utils.py:118", safety_timeout),
    "clerk_backend_api.models.getapikeyop.GetAPIKeyAPIKeysResponseResponseBody": ("clerk_backend_api/api_keys.py:571", lambda: clerk(404, "resource_not_found").api_keys.get_api_key(api_key_id="ak_1")),
    "pygls.exceptions.JsonRpcInvalidParams": ("pygls/protocol/json_rpc.py:480", pygls_message),
    "commitizen.exceptions.ConfigFileIsEmpty": ("commitizen/config/__init__.py:41", cz_empty),
    "pyairtable.exceptions.CircularFormulaError": ("pyairtable/formulas.py:244", airtable_circle),
    "prime_sandboxes.core.client.PaymentRequiredError": ("prime_sandboxes/core/client.py:481, returned", lambda: prime_download(402)),
    "conan.internal.errors.InternalErrorException": ("conan/internal/rest/file_uploader.py:44; remote is filled at conan/internal/rest/remote_manager.py:340", lambda: conan_call(conan_upload)),
    "tableauserverclient.server.endpoint.exceptions.FlowRunCancelledException": ("tableauserverclient/server/endpoint/flow_runs_endpoint.py:81", tableau_flow),
    "conan.internal.errors.AuthenticationException": ("conan/internal/rest/auth_manager.py:102; remote is filled at conan/internal/rest/remote_manager.py:340", lambda: conan_call(conan_login)),
    "prime_sandboxes.exceptions.SandboxFileNotFoundError": ("prime_sandboxes/sandbox.py:5428", lambda: prime_download(404)),
    "inspect_ai.log._file.LogExcludeDirsError": ("inspect_ai/log/_file.py:145", inspect_exclude),
    "tableauserverclient.server.endpoint.exceptions.JobFailedException": ("tableauserverclient/server/endpoint/jobs_endpoint.py:193", tableau_job),
    "pystache.parser.ParsingError": ("pystache/parser.py:342", pystache_tag),
    "anymail.exceptions.AnymailRequestsAPIError": ("anymail/backends/base_requests.py:120", anymail_send),
}
