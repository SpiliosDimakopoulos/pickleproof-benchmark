"""The by-hand draw of round 11: how each drawn class is raised with the library's own arguments.

class -> (raise site, function). The function reaches the site, or raises with what the site passes ("constructor").
Written from the sources, committed before any of them went through a pool.
"""

import asyncio
import http.server
import json
import os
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


def agno_search():
    """The search of the pages takes longer than the two seconds that the library gives it."""
    from agno.knowledge.knowledge import Knowledge

    class Slow(Knowledge):
        def _pages(self):
            return SimpleNamespace(search=lambda *_, **__: time.sleep(5))

    asyncio.run(Slow().asearch_pages("price"))


def agno_file():
    from agno.fs.db import DbFileSystem

    files = DbFileSystem(db_url=f"sqlite:///{folder() / 'files.db'}")
    for _ in range(2):
        files.write("shop", "a.txt", "text", expected_version=0)


def agno_embedding():
    from agno.knowledge.embedder.base import raise_embedding_error

    raise_embedding_error(RuntimeError("quota used up"), "small", "OpenAI")


def agno_run():
    from agno.agents._response import ResponseDisplay
    from agno.run.agent import RunOutput
    from agno.run.base import RunStatus

    display = ResponseDisplay(label="agent", input="hello", markdown=False, show_message=False)
    display.result = RunOutput(content="the model did not answer", status=RunStatus.error)
    display.finish(raise_on_error=True)


def agno_refused():
    from agno.models.decision.base import _complete
    from agno.models.decision.types import DecisionResult, RefusalAnswer

    _complete(DecisionResult(answers={"urgent": RefusalAnswer()}, model="small"), None, False)


def agno_output():
    from agno.models.decision.base import _complete
    from agno.models.decision.types import BinaryAnswer, DecisionResult
    from pydantic import BaseModel, field_validator

    class Ticket(BaseModel):
        urgent: bool

        @field_validator("urgent")
        @classmethod
        def never(cls, value):
            raise ValueError("nothing is urgent")

    answer = BinaryAnswer(probability=0.9, value=True)
    _complete(DecisionResult(answers={"urgent": answer}, model="small"), Ticket, False)


def bibtex(text):
    from pybtex.database import parse_string

    parse_string(text, "bibtex")


def opik_client(status):
    from opik.rest_api.client import OpikApi

    return OpikApi(base_url=answering(status))


def opik_forbidden():
    opik_client(403).attachments.attachment_list(project_id="p", entity_type="trace", entity_id="e", path="p")


def opik_large():
    from opik.file_upload.s3_multipart_upload.file_parts_strategy import BaseFilePartsStrategy

    BaseFilePartsStrategy("video.mp4", 60 * 10**12).calculate()


def taskipy_variable():
    from taskipy.pyproject import PyProject

    PyProject(folder(pyproject_dot_toml="[tool.taskipy.variables]\nport = 80\n")).variables


def box_api():
    from box_sdk_gen.networking.box_network_client import BoxNetworkClient
    from box_sdk_gen.networking.fetch_options import FetchOptions

    BoxNetworkClient().fetch(FetchOptions(url=answering(404, b'{"message": "Not Found"}'), method="GET"))


def box_token():
    from box_sdk_gen.box.developer_token_auth import BoxDeveloperTokenAuth

    auth = BoxDeveloperTokenAuth("token")
    auth.token_storage.clear()
    auth.retrieve_token()


def handlebars():
    from pydantic_handlebars._schema import check_template_compatibility

    schema = {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}
    check_template_compatibility("Hello {{nam}}", schema, raise_on_error=True)


def jsonpath_deep():
    import jsonpath

    data = {}
    for _ in range(200):
        data = {"a": data}
    jsonpath.findall("$..b", data)


def jsonpath_infinite():
    import jsonpath

    jsonpath.compile("$[?@.price == 1e999]")


def bleak_missing():
    """A scanner that finds nothing stands in for the one that needs a radio."""
    from bleak.backends.bluezdbus import client
    from bleak.backends.bluezdbus.version import BlueZFeatures

    class Scanner:
        @staticmethod
        async def find_device_by_address(*_, **__):
            return None

    async def connect():
        one = client.BleakClientBlueZDBus("00:11:22:33:44:55", disconnected_callback=None, timeout=1.0, bluez={})
        await one.connect(False)

    BlueZFeatures.checked_bluez_version = True
    client.BleakScanner = Scanner
    asyncio.run(connect())


def bleak_reply():
    from bleak.backends.bluezdbus.utils import assert_reply
    from dbus_fast.constants import MessageType
    from dbus_fast.message import Message

    assert_reply(
        Message(
            message_type=MessageType.ERROR,
            error_name="org.bluez.Error.Failed",
            reply_serial=1,
            signature="s",
            body=["le-connection-abort-by-local"],
        )
    )


def bleak_adapter():
    from bleak.backends.bluezdbus.manager import BlueZManager

    async def ask():
        BlueZManager().get_default_adapter()

    asyncio.run(ask())


def cucumber():
    from cucumber_expressions.expression import CucumberExpression
    from cucumber_expressions.parameter_type_registry import ParameterTypeRegistry

    CucumberExpression("I have \\many cucumbers", ParameterTypeRegistry())


def cloudflare(status):
    from cloudflare import Cloudflare

    Cloudflare(api_token="token", base_url=answering(status), max_retries=0).get("/zones", cast_to=object)


def pagerduty():
    import pdpyras
    import requests

    pdpyras.successful_response(requests.get(answering(404)))


def acme_nonce():
    from acme.client import ClientNetwork

    address = answering(200, Replay_Nonce="a")
    ClientNetwork()._get_nonce(address, address)


def long_enough(size: int) -> bool:
    return size > 3


def guard_input():
    from traceloop.sdk.guardrail.guardrail import Guardrails

    Guardrails(long_enough)._validate_inputs(["text"])


def dbus_property():
    """A bus that gives the property with another type than its description says."""
    from dbus_fast import introspection as intr
    from dbus_fast.aio.proxy_object import ProxyInterface
    from dbus_fast.message import Message
    from dbus_fast.signature import Variant

    class Bus:
        async def call(self, message):
            message.serial = 1
            return Message.new_method_return(message, "v", [Variant("s", "loud")])

    volume = intr.Property("Volume", "i")
    interface = ProxyInterface("org.shop", "/org/shop", intr.Interface("org.shop.Player", properties=[volume]), Bus())
    interface._add_property(volume)
    asyncio.run(interface.get_volume())


def crewai_dimension():
    from crewai.memory.storage.lancedb_storage import LanceDBStorage
    from crewai.memory.types import MemoryRecord

    records = [MemoryRecord(content="a", embedding=[0.1, 0.2]), MemoryRecord(content="b", embedding=[0.1, 0.2, 0.3])]
    LanceDBStorage(path=folder()).save(records)


def crewai_calling():
    """A converter that gives nothing useful stands in for the answer of a model."""
    from crewai.tools import tool_usage

    class Converter:
        def __init__(self, **_):
            pass

        def to_pydantic(self):
            return None

    tool_usage.Converter = Converter
    model = SimpleNamespace(model="small", supports_function_calling=lambda: True)
    tool_usage.ToolUsage(None, [], None, model)._function_calling("search")


def crewai_failure():
    from crewai.tools.tool_failure import ToolFailure, handle_tool_failure

    tool = SimpleNamespace(tool_failure_policy="raise")
    handle_tool_failure(ToolFailure(message="channel not found"), tool_name="post", tool_args={"to": "a"}, tool=tool)


def no_calls(context):
    return False


def crewai_blocked():
    """Through run_hooks, that puts the hook in `source`; the raise line itself leaves it empty."""
    from crewai.hooks.dispatch import InterceptionPoint, run_hooks
    from crewai.hooks.llm_hooks import LLMCallHookContext, before_llm_call_reducer

    context = LLMCallHookContext(messages=[])
    run_hooks(InterceptionPoint.PRE_MODEL_CALL, context, [no_calls], reducer=before_llm_call_reducer)


def copier_conflict():
    """No keyboard, as in a job of a server: the input of the process is /dev/null."""
    from copier import run_copy

    os.dup2(os.open(os.devnull, os.O_RDONLY), 0)
    source = folder(copier_dot_yml="_min_copier_version: '9'\n", a_dot_txt="new")
    run_copy(str(source), folder(a_dot_txt="old"))


def copier_interrupt():
    """Ctrl-C at the first question."""
    from copier import run_copy
    from prompt_toolkit.application import create_app_session
    from prompt_toolkit.input import create_pipe_input
    from prompt_toolkit.output import DummyOutput

    source = folder(copier_dot_yml="name:\n  type: str\n", a_dot_txt="new")
    with create_pipe_input() as keys, create_app_session(input=keys, output=DummyOutput()):
        keys.send_text("\x03")
        run_copy(str(source), folder())


def arango_sort():
    from arango.utils import validate_sort_parameters

    validate_sort_parameters([{"sort_by": "name"}])


def slack_color():
    from slackblocks.attachments import Attachment

    Attachment(blocks=[], color="reddish")


def slack_range():
    from slackblocks.utils import validate_int

    validate_int(120, min_value=1, max_value=100)


def airflow_paused():
    """A task instance that says the other DAG is paused stands in for the server of Airflow."""
    os.environ.setdefault("AIRFLOW_HOME", tempfile.mkdtemp())
    from airflow.providers.standard.operators.trigger_dagrun import TriggerDagRunOperator

    operator = TriggerDagRunOperator(
        task_id="start",
        trigger_dag_id="other",
        fail_when_dag_is_paused=True,
        openlineage_inject_parent_info=False,
    )
    operator.execute({"ti": SimpleNamespace(get_dag=lambda name: SimpleNamespace(is_paused=True))})


def langgraph_flag():
    """The server with FF_V2_EVENT_STREAMING=false."""
    os.environ.update(
        FF_V2_EVENT_STREAMING="false",
        LANGGRAPH_RUNTIME_EDITION="inmem",
        DATABASE_URI=":memory:",
        REDIS_URI="fake",
        MIGRATIONS_PATH="__inmem",
    )
    from langgraph_api.event_streaming.service import ThreadRunManager

    asyncio.run(ThreadRunManager(thread_id="t", runs=None, threads=None)._create_or_resume_run("a", {}))


def ase_spglib():
    from ase.build import bulk
    from ase.utils.structure_comparator import SymmetryEquivalenceCheck

    SymmetryEquivalenceCheck(to_primitive=True).compare(bulk("Cu", cubic=True), bulk("Cu", cubic=True))


def ase_aims():
    from ase.io.aims import AimsOutHeaderChunk

    AimsOutHeaderChunk(["Invoking FHI-aims ..."]).initial_atoms


def arpeggio_escape():
    from arpeggio.peg import ParserPEG

    ParserPEG("start <- '\\N{NO SUCH NAME}' EOF;", "start")


def azure_command():
    from azure.cli.core.util import run_cmd

    run_cmd("az version")


def azure_deployment():
    from azure.cli.core.commands.arm import raise_subdivision_deployment_error

    raise_subdivision_deployment_error("the deployment failed", "Conflict")


def azure_help():
    """Through the action of an argument, that fills `schema`; the raise line itself leaves it empty."""
    from azure.cli.core.aaz import AAZStrArg
    from azure.cli.core.aaz._arg_action import AAZArgActionOperations

    AAZStrArg(options=["--name"])._build_cmd_action().setup_operations(AAZArgActionOperations(), "??")


def azure_file():
    from azure.cli.core.commands.validators import validate_file_or_dict

    validate_file_or_dict("missing.json")


def cognito():
    """A client that asks for the code of an app stands in for the one of boto3."""
    from pycognito.aws_srp import AWSSRP

    class Client:
        def initiate_auth(self, **_):
            values = {"USER_ID_FOR_SRP": "ann", "SALT": "ab12", "SRP_B": "b" * 64, "SECRET_BLOCK": "c2VjcmV0"}
            return {"ChallengeName": "PASSWORD_VERIFIER", "ChallengeParameters": values}

        def respond_to_auth_challenge(self, **_):
            return {"ChallengeName": "SOFTWARE_TOKEN_MFA", "Session": "session", "ChallengeParameters": {}}

    AWSSRP("ann", "secret", "eu-west-1_shop", "client", client=Client()).authenticate_user()


def algolia():
    from algoliasearch.http.hosts import Host, HostsCollection
    from algoliasearch.search.client import SearchClientSync
    from algoliasearch.search.config import SearchConfig

    config = SearchConfig("app", "key")
    config.hosts = HostsCollection([Host("127.0.0.1", "http", int(answering(500).rpartition(":")[2]))])
    SearchClientSync.create_with_config(config).list_indices()


def dropbox(status, error):
    import requests
    from dropbox import Dropbox

    answer = requests.get(answering(status, json.dumps({"error_summary": "no", "error": error}).encode()))
    Dropbox("token").raise_dropbox_error_for_resp(answer)


def evergreen_task():
    from evergreen.api import EvergreenApi
    from evergreen.metrics.buildmetrics import BuildMetrics
    from evergreen.task import Task

    task = {"task_id": "t", "status": "started", "scheduled_time": "2026-01-01T00:00:00.000Z", "finish_time": None}
    BuildMetrics(None)._count_task(Task(task, EvergreenApi()))


CASES = {
    "agno.knowledge.page.types.SearchUnavailable": ("agno/knowledge/knowledge.py:636", agno_search),
    "pybtex.scanner.PrematureEOF": ("pybtex/scanner.py:100", lambda: bibtex("@article")),
    "pybtex.database.input.bibtex.DuplicateField": ("pybtex/database/input/bibtex.py:380, raised by report_error, pybtex/errors.py:73", lambda: bibtex("@article{a, year = 1, year = 2}")),
    "opik.rest_api.errors.forbidden_error.ForbiddenError": ("opik/rest_api/attachments/raw_client.py:103", opik_forbidden),
    "taskipy.exceptions.InvalidVariableError": ("taskipy/pyproject.py:60", taskipy_variable),
    "opik.rest_api.errors.internal_server_error.InternalServerError": ("opik/rest_api/ollama/raw_client.py:87", lambda: opik_client(500).ollama.list_models(base_url="http://localhost:11434")),
    "agno.fs.errors.VersionConflictError": ("agno/fs/db.py:449", agno_file),
    "box_sdk_gen.box.errors.BoxAPIError": ("box_sdk_gen/networking/box_network_client.py:347", box_api),
    "pydantic_handlebars._exceptions.TemplateSchemaError": ("pydantic_handlebars/_schema.py:707", handlebars),
    "jsonpath.exceptions.JSONPathRecursionError": ("jsonpath/segments.py:105", jsonpath_deep),
    "bleak.exc.BleakDeviceNotFoundError": ("bleak/backends/bluezdbus/client.py:152", bleak_missing),
    "cucumber_expressions.errors.CantEscape": ("cucumber_expressions/expression_tokenizer.py:87", cucumber),
    "cloudflare.APIStatusError": ("cloudflare/_client.py:1580, returned by _make_status_error for a status without a class of its own and raised by _base_client.py", lambda: cloudflare(418)),
    "cloudflare.AuthenticationError": ("cloudflare/_client.py:1561, raised by _base_client.py", lambda: cloudflare(401)),
    "pdpyras.PDHTTPError": ("pdpyras.py:836", pagerduty),
    "bleak.exc.BleakDBusError": ("bleak/backends/bluezdbus/utils.py:53", bleak_reply),
    "acme.errors.BadNonce": ("acme/client.py:792", acme_nonce),
    "traceloop.sdk.guardrail.model.GuardInputTypeError": ("traceloop/sdk/guardrail/guardrail.py:375", guard_input),
    "dbus_fast.errors.DBusError": ("dbus_fast/aio/proxy_object.py:163", dbus_property),
    "crewai.memory.storage.backend.EmbeddingDimensionMismatchError": ("crewai/memory/storage/lancedb_storage.py:326", crewai_dimension),
    "copier.errors.InteractiveSessionError": ("copier/_main.py:530", copier_conflict),
    "opik.file_upload.s3_multipart_upload.s3_upload_error.S3UploadErrorFileIsTooLarge": ("opik/file_upload/s3_multipart_upload/file_parts_strategy.py:50", opik_large),
    "arango.exceptions.SortValidationError": ("arango/utils.py:167", arango_sort),
    "agno.exceptions.EmbeddingError": ("agno/knowledge/embedder/base.py:22", agno_embedding),
    "slackblocks.errors.TypeMismatchError": ("slackblocks/attachments.py:132", slack_color),
    "jsonpath.exceptions.JSONPathValueError": ("jsonpath/parse.py:669", jsonpath_infinite),
    "airflow.providers.standard.operators.trigger_dagrun.DagIsPaused": ("airflow/providers/standard/operators/trigger_dagrun.py:300", airflow_paused),
    "langgraph_api.event_streaming.capabilities.ProtocolV2UnsupportedError": ("langgraph_api/event_streaming/service.py:775", langgraph_flag),
    "ase.utils.structure_comparator.SpgLibNotFoundError": ("ase/utils/structure_comparator.py:624", ase_spglib),
    "slackblocks.errors.RangeError": ("slackblocks/utils.py:295", slack_range),
    "arpeggio.GrammarError": ("arpeggio/peg.py:239", arpeggio_escape),
    "azure.cli.core.azclierror.ArgumentUsageError": ("azure/cli/core/util.py:1682", azure_command),
    "azure.cli.core.azclierror.DeploymentError": ("azure/cli/core/commands/arm.py:104", azure_deployment),
    "box_sdk_gen.box.errors.BoxSDKError": ("box_sdk_gen/box/developer_token_auth.py:61", box_token),
    "bleak.exc.BleakBluetoothNotAvailableError": ("bleak/backends/bluezdbus/manager.py:497", bleak_adapter),
    "agno.exceptions.AgentRunException": ("agno/agents/_response.py:80", agno_run),
    "pycognito.exceptions.SoftwareTokenMFAChallengeException": ("pycognito/aws_srp.py:434", cognito),
    "crewai.tools.tool_usage.ToolUsageError": ("crewai/tools/tool_usage.py:861", crewai_calling),
    "ase.io.aims.AimsParseError": ("ase/io/aims.py:979", ase_aims),
    "algoliasearch.http.exceptions.AlgoliaUnreachableHostException": ("algoliasearch/http/transporter_sync.py:158", algolia),
    "dropbox.exceptions.RateLimitError": ("dropbox/dropbox_client.py:802", lambda: dropbox(429, {"reason": {".tag": "too_many_requests"}, "retry_after": 5})),
    "copier.errors.CopierAnswersInterrupt": ("copier/_main.py:689", copier_interrupt),
    "crewai.tools.tool_failure.ToolExecutionFailedError": ("crewai/tools/tool_failure.py:385", crewai_failure),
    "agno.exceptions.DecisionRefusedError": ("agno/models/decision/base.py:425", agno_refused),
    "crewai.hooks.llm_hooks.LegacyHookBlocked": ("crewai/hooks/llm_hooks.py:214", crewai_blocked),
    "azure.cli.core.aaz._help.AAZShowHelp": ("azure/cli/core/aaz/_utils.py:39, raised on by _arg_action.py:131 once schema is set", azure_help),
    "agno.exceptions.DecisionOutputError": ("agno/models/decision/base.py:433", agno_output),
    "dropbox.exceptions.AuthError": ("dropbox/dropbox_client.py:783", lambda: dropbox(401, {".tag": "expired_access_token"})),
    "azure.cli.core.azclierror.InvalidArgumentValueError": ("azure/cli/core/commands/validators.py:109, where error_msg is an object", azure_file),
    "evergreen.errors.exceptions.ActiveTaskMetricsException": ("evergreen/metrics/buildmetrics.py:284", evergreen_task),
}
