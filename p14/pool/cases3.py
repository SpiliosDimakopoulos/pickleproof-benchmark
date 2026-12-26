"""The by-hand draw of round 13: how each drawn class is raised with the library's own arguments.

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


def chargebee_failed():
    from chargebee.http_request import handle_api_resp_error

    answer = {"type": "operation_failed", "api_error_code": "internal_error", "message": "try again"}
    handle_api_resp_error("https://shop.chargebee.com/api/v2/customers", 500, answer, {"retry-after": "5"})


def stream_client(package):
    """A client of the library's own base, that names no stream class of its own."""
    import importlib

    base = importlib.import_module(f"{package}._base_client").SyncAPIClient
    address = answering(200, b"data: {}\n\n", "text/event-stream")
    base(version="1", base_url=address, _strict_response_validation=False).post("/chat", cast_to=object, stream=True)


def whoosh_version():
    """An index whose file says a version that this whoosh does not know."""
    from whoosh.fields import TEXT, Schema
    from whoosh.index import _CURRENT_TOC_VERSION, create_in, open_dir

    path = folder()
    create_in(str(path), Schema(text=TEXT))
    file = next(path.glob("*.toc"))
    old, new = (struct.pack("!i", number) for number in (_CURRENT_TOC_VERSION, -999))
    file.write_bytes(file.read_bytes().replace(old, new, 1))
    open_dir(str(path))


def brightdata():
    from crewai_tools.tools.brightdata_tool import brightdata_dataset

    brightdata_dataset.BRIGHTDATA_API_URL = answering(401, b"no such key")
    tool = brightdata_dataset.BrightDataDatasetTool()
    asyncio.run(tool.get_dataset_data_async("amazon_product", "json", "https://www.amazon.com/dp/B0"))


def nebius_request(channel=None):
    from nebius.aio.request import Request
    from nebius.api.nebius.storage.v1 import Bucket, GetBucketRequest

    message = GetBucketRequest(id="bucket")
    return Request(channel or SimpleNamespace(), "nebius.storage.v1.BucketService", "Get", message, Bucket)


def nebius_cancelled():
    request = nebius_request()
    request.cancel()
    request._send(None)


def nebius_sent():
    async def late():
        request = nebius_request()
        request._ensure_submitted()
        request.timeout = 5.0

    asyncio.run(late())


def nebius_deadline():
    """A channel with a synchronous runner of its own, that gets no answer in time."""

    def run_sync(work, timeout=None):
        raise TimeoutError

    nebius_request(SimpleNamespace(run_sync=run_sync)).wait()


def nebius_empty():
    from nebius.aio.service_descriptor import ExtractorChannel

    ExtractorChannel().get_service_name()


def opensandbox_status():
    from opensandbox.api.lifecycle import Client
    from opensandbox.api.lifecycle.api.credential_vault import get_egress_signing_jwk

    client = Client(base_url=answering(500, b"broken"), raise_on_unexpected_status=True)
    get_egress_signing_jwk.sync_detailed("sbx.a.b.c", client=client)


def opensandbox_connection():
    import httpx
    from opensandbox.adapters.converter.exception_converter import ExceptionConverter

    try:
        httpx.get("http://127.0.0.1:9")
    except httpx.ConnectError as error:
        raise ExceptionConverter.to_sandbox_exception(error)


def vercel_command():
    """A process that ends with 2 stands in for the one of the sandbox."""
    from vercel.sandbox._internal.service import SandboxService
    from vercel.sandbox._internal.state import ProcessState

    class Service(SandboxService):
        def __init__(self):
            pass

        async def _wait_process(self, *, session_id, command, args, cwd):
            given = {"id": "c", "name": command, "args": tuple(args), "cwd": "/", "started_at": 1}
            return ProcessState(session_id=session_id, returncode=2, **given)

    async def collect(command):
        return b"", b"sh: permission denied"

    ask = {"operation": "exists", "operator": "-e", "session_id": "s", "path": "/a", "cwd": None}
    asyncio.run(Service()._predicate(collect_output=collect, **ask))


def vercel_response():
    from vercel.sandbox._internal.api_client import _CommandResponse

    _CommandResponse().to_command()


def sky_prechecks():
    """A resource that can not take the annotations stands in for a pod_config that does not fit."""
    from sky.jobs.controller import JobController

    def copy(**_):
        raise ValueError("pod_config does not fit")

    task = SimpleNamespace(name="train", resources=[SimpleNamespace(copy=copy)])

    async def run():
        lock = asyncio.Lock()
        await JobController(1, set(), lock, asyncio.Condition(lock))._run_one_task(0, task)

    asyncio.run(run())


def sky_zones():
    """A client that gets AuthFailure stands in for the one of boto3."""
    from botocore.exceptions import ClientError
    from sky.catalog.data_fetchers import fetch_aws

    def refused():
        raise ClientError({"Error": {"Code": "AuthFailure", "Message": "no"}}, "DescribeAvailabilityZones")

    fetch_aws.aws.client = lambda *_, **__: SimpleNamespace(describe_availability_zones=refused)
    fetch_aws._get_availability_zones("us-east-1")


def sky_unavailable():
    from sky.exceptions import ServerTemporarilyUnavailableError
    from sky.server.rest import _retry_on_server_unavailable

    def ask():
        raise ServerTemporarilyUnavailableError("the server restarts")

    _retry_on_server_unavailable(max_wait_seconds=-1)(ask)()


def hogland(status):
    import httpx
    from hogland._http import raise_for_status

    raise_for_status(httpx.get(answering(status, b'{"title": "no", "detail": "the box can not start"}')))


def perplexity_connection():
    from perplexity import Perplexity

    Perplexity(api_key="key", base_url="http://127.0.0.1:9", max_retries=0).get("/search", cast_to=object)


def together_timeout():
    from together import Together

    Together(api_key="key", base_url=silent(), timeout=0.5, max_retries=0).get("/models", cast_to=object)


def posthog_email():
    from posthoganalytics.emails import _attachments

    _attachments("invoice.pdf", {"text": "hello"})


def posthog_regex():
    from posthoganalytics.feature_flags import _defer_regex

    _defer_regex()


def soda_contract():
    from soda_core.common.soda_cloud import SodaCloud

    port = answering(400, b'{"code": "contract_not_found"}').rpartition(":")[2]
    cloud = SodaCloud("127.0.0.1", "id", "secret", "token", port, "http")
    cloud.fetch_contract_for_dataset("source/shop/public/orders")


def dvc_missing():
    """A file system of the library that asks for a package that is not installed."""
    from dvc_objects.fs.memory import MemoryFileSystem

    MemoryFileSystem.REQUIRES = {"s3fs": "s3fs_that_is_not_there"}
    MemoryFileSystem()


def agents_invoke():
    """From the method itself: at :502 the same function catches it again."""
    from microsoft_agents.hosting.core.activity_handler import ActivityHandler

    asyncio.run(ActivityHandler().on_sign_in_invoke(None))


def grib(number):
    from gribapi.errors import raise_grib_error

    raise_grib_error(number)


def triad_none():
    from triad.utils.assertion import assert_arg_not_none

    assert_arg_not_none(None, "path")


def mercurial():
    from bumpversion.vcs import Mercurial

    Mercurial.tag(True, "v1.0", "release")


def eventlet_answer(data):
    from eventlet.green.http.client import HTTPResponse

    HTTPResponse(SimpleNamespace(makefile=lambda mode: io.BytesIO(data))).begin()


def simple_conflict():
    from dataclasses import make_dataclass

    from simple_parsing import ArgumentParser, ConflictResolution

    parser = ArgumentParser(conflict_resolution=ConflictResolution.NONE)
    for name in ("Train", "Test"):
        parser.add_arguments(make_dataclass(name, [("size", int, 1)]), dest=name.lower())
    parser.parse_args([])


def markdown_boolean():
    from pymarkdown.api import PyMarkdownApi

    PyMarkdownApi().set_boolean_property("plugins.md007.enabled", "yes")


def kaggle_nobody():
    for name in [name for name in os.environ if name.startswith("KAGGLE")]:
        del os.environ[name]
    os.environ["HOME"] = os.environ["KAGGLE_CONFIG_DIR"] = str(folder())
    from kagglehub.auth import whoami

    whoami()


def agent_setting():
    from typing import TypedDict

    from agent_framework._settings import load_settings

    settings = TypedDict("Settings", {"api_key": str}, total=False)
    load_settings(settings, env_prefix="SHOP_", required_fields=["api_key"])


def lit_cd():
    from lit.InprocBuiltins import executeBuiltinCd
    from lit.ShCommands import Command

    executeBuiltinCd(Command(["cd", "a", "b"], []), None)


def nab_sdist():
    from nab_provider._provider.build_remote import build_remote_sdist
    from packaging.version import Version

    build_remote_sdist(SimpleNamespace(versions_cache={}), "shop", Version("1.0"))


def nab_setting():
    from nab.config.assignments import parse_settings

    parse_settings(["python"], {}, {})


def nab_backend():
    from nab_project._build.metadata import parse_backend_metadata

    parse_backend_metadata("Name: shop\n", Path("METADATA"))


def zenpy_missing():
    import requests
    from zenpy import Zenpy

    answer = requests.get(answering(404, b'{"error": "RecordNotFound", "description": "Not found"}'))
    Zenpy(subdomain="shop", email="ann@example.com", token="token").users._check_response(answer)


def nab_admission():
    """The search is a stand-in, the withdrawn release it gives back is a real one."""
    from nab_provider.yanked.catalogue import Candidate
    from nab_provider.yanked.search import YankSearchProvider
    from packaging.ranges import VersionRange
    from packaging.version import Version

    everything = VersionRange.full()
    withdrawn = Candidate("shop", Version("1.0"), yanked=True)
    search = SimpleNamespace(
        catalogue=SimpleNamespace(
            choices=lambda _: [withdrawn], ordered=lambda *_: [withdrawn], missing_listings=set()
        ),
        constraints={},
        roots={},
        decisions={"desk": 0},
        _full_version_range=everything,
        _mixed_release_packages={"shop"},
        _live_trial=True,
        _pinned_yanked_choice=lambda yanked: yanked[0],
        identify=lambda _: 0,
        eligible=lambda _: False,
        encode_tokens=lambda tokens: SimpleNamespace(is_empty=not list(tokens)),
    )
    YankSearchProvider.encode_range(search, "shop", everything)


def nab_conflict():
    from nab_provider.overrides import IndexOverride, PackageOverride
    from nab_provider.policy import DistPolicy
    from nab_provider.provider import Provider, _dist_policy_value
    from packaging.ranges import VersionRange
    from packaging.requirements import Requirement
    from packaging.version import Version

    provider = object.__new__(Provider)
    of_package = PackageOverride(
        requirement=Requirement("shop"), name="shop", version_range=VersionRange.full(), dist_policy=DistPolicy.WHEEL_ONLY
    )
    provider._package_overrides = {"shop": (of_package,)}
    provider._index_overrides = {"company": IndexOverride(dist_policy=DistPolicy.WHEEL_OR_SDIST)}
    provider._effective_field(
        "shop",
        Version("1.0"),
        "company",
        field="dist-policy",
        value=_dist_policy_value,
        default=DistPolicy.WHEEL_OR_SDIST,
    )


def nab_resolution():
    """shop wants tax 1 and desk wants tax 2."""
    from nab_resolver.ranges import Range
    from nab_resolver.resolver import BaseProvider, Resolver

    needs = {"shop": {"tax": Range.singleton(1)}, "desk": {"tax": Range.singleton(2)}, "tax": {}}
    versions = {"shop": [1], "desk": [1], "tax": [2, 1]}

    class Shelf(BaseProvider):
        def choose_version(self, package, version_range):
            return next((v for v in versions[package] if v in version_range), None)

        def has_satisfying_version(self, package, version_range):
            return self.choose_version(package, version_range) is not None

        def get_dependencies(self, package, version):
            return needs[package]

        def prioritize(self, package, version_range, conflict_counts, culprit_counts=None):
            return (0, package)

        def widen_decision(self, package, version):
            return None

    Resolver(Shelf()).resolve({"shop": Range.full(), "desk": Range.full()})


def agent_budget():
    """A model that takes longer than the agent may."""
    from agent_framework import Agent, AgentBudget, AgentLoopMiddleware, BaseChatClient, ChatResponse, ResponseStream

    class Slow(BaseChatClient):
        def _inner_get_response(self, *, messages, stream, options, **_):
            async def updates():
                await asyncio.sleep(30)
                yield None

            return ResponseStream(updates(), finalizer=ChatResponse.from_updates)

    async def run():
        loop = AgentLoopMiddleware(lambda **_: False, budget=AgentBudget(max_duration=0.5))
        async for _ in Agent(client=Slow(), middleware=[loop]).run("hello", stream=True):
            pass

    asyncio.run(run())


def sky_retry():
    """No cloud has room; what the launch asks of the machine around it is a stand-in."""
    import sky
    from sky import exceptions
    from sky.backends import cloud_vm_ray_backend as module

    def full(*_, **__):
        raise exceptions.ResourcesUnavailableError("no room in any region")

    backend = module.CloudVmRayBackend()
    task = sky.Task("train", num_nodes=1)
    wanted = module.RetryingVmProvisioner.ToProvisionConfig("train", sky.Resources(), 1, None, None, False, None)
    backend._check_existing_cluster = lambda *_, **__: wanted
    module.wheel_utils.build_sky_wheel = lambda *_, **__: (Path("wheel"), "hash")
    module.global_user_state.add_cluster_event = lambda *_, **__: None
    module.RetryingVmProvisioner = lambda *_, **__: SimpleNamespace(provision_with_retries=full, log_dir=backend.log_dir)
    backend._locked_provision("train", task, sky.Resources(), False, False, "train", retry_until_up=True)


def sky_stopped():
    """The record of a stopped cluster stands in for the database."""
    import sky
    from sky.backends import CloudVmRayResourceHandle, backend_utils
    from sky.utils import status_lib

    handle = CloudVmRayResourceHandle(
        cluster_name="train",
        cluster_name_on_cloud="train-1a2b",
        cluster_yaml=None,
        launched_nodes=1,
        launched_resources=sky.Resources(),
    )
    stopped = status_lib.ClusterStatus.STOPPED
    backend_utils.global_user_state.get_cluster_from_name = lambda *_, **__: {"status": stopped, "handle": handle}
    backend_utils.refresh_cluster_status_handle = lambda *_, **__: (stopped, handle)
    backend_utils.check_cluster_available("train", operation="executing tasks")


def posthog_definition():
    from posthoganalytics._feature_flags_v2 import _evaluate_definition

    flag = {"key": "new-shop", "active": True, "filters": {"version": 3}}
    _evaluate_definition(flag, {}, distinct_id="ann", properties={}, property_matching_version=2, timezone=None)


def opensandbox_drain():
    """A sandbox that takes longer to stop than the pool may."""
    from datetime import timedelta

    from opensandbox._pool_store import InMemoryPoolStateStore
    from opensandbox.pool_manager import SandboxPoolManagerSync
    from opensandbox.pool_types import PoolDestroyOptions

    store = InMemoryPoolStateStore()
    store.put_idle("shop", "sandbox-1")
    slow = SimpleNamespace(kill_sandbox=lambda _: time.sleep(0.2), close=lambda: None)
    pools = SandboxPoolManagerSync(state_store=store, sandbox_manager_factory=lambda _: slow)
    pools.destroy("shop", PoolDestroyOptions(drain_timeout=timedelta(milliseconds=10)))


def markdown_tokens():
    """The real tokenizer before its settings were applied, so it fails inside."""
    from pymarkdown.file_scan_helper import FileScanHelper
    from pymarkdown.general.source_providers import InMemorySourceProvider
    from pymarkdown.general.tokenized_markdown import TokenizedMarkdown

    helper = object.__new__(FileScanHelper)
    helper._FileScanHelper__tokenizer = TokenizedMarkdown()
    helper._FileScanHelper__scan_file(InMemorySourceProvider("# Shop\n"), "shop.md", None)


def soda_columns():
    from soda_core.common.yaml import ContractYamlSource
    from soda_core.contracts.impl.contract_yaml import ContractYaml

    ContractYaml(ContractYamlSource.from_str("dataset: source/shop/public/orders\n"))


CASES = {
    "chargebee.api_error.OperationFailedError": ("chargebee/http_request.py:367", chargebee_failed),
    "together._response.MissingStreamClassError": ("together/_response.py:172", lambda: stream_client("together")),
    "whoosh.index.IndexVersionError": ("whoosh/index.py:648", whoosh_version),
    "perplexity._response.MissingStreamClassError": ("perplexity/_response.py:173", lambda: stream_client("perplexity")),
    "crewai_tools.tools.brightdata_tool.brightdata_dataset.BrightDataDatasetToolException": ("crewai_tools/tools/brightdata_tool/brightdata_dataset.py:508", brightdata),
    "nebius.aio.request.RequestIsCancelledError": ("nebius/aio/request.py:664", nebius_cancelled),
    "opensandbox.api.lifecycle.errors.UnexpectedStatus": ("opensandbox/api/lifecycle/api/credential_vault/get_egress_signing_jwk.py:67", opensandbox_status),
    "vercel.sandbox._internal.errors.SandboxFilesystemCommandError": ("vercel/sandbox/_internal/service.py:1038", vercel_command),
    "sky.exceptions.ProvisionPrechecksError": ("sky/jobs/controller.py:1153", sky_prechecks),
    "hogland._errors.ValidationError": ("hogland/_errors.py:77", lambda: hogland(422)),
    "perplexity.APIConnectionError": ("perplexity/_base_client.py:1046", perplexity_connection),
    "hogland._errors.ServerError": ("hogland/_errors.py:77", lambda: hogland(500)),
    "posthoganalytics.emails.EmailError": ("posthoganalytics/emails.py:953", posthog_email),
    "soda_core.common.exceptions.ContractNotFoundException": ("soda_core/common/soda_cloud.py:1657", soda_contract),
    "sky.exceptions.AWSAzFetchingError": ("sky/catalog/data_fetchers/fetch_aws.py:169", sky_zones),
    "dvc_objects.fs.errors.RemoteMissingDepsError": ("dvc_objects/fs/base.py:280", dvc_missing),
    "microsoft_agents.hosting.core.activity_handler._InvokeResponseException": ("microsoft_agents/hosting/core/activity_handler.py:520", agents_invoke),
    "nebius.aio.request.RequestIsSentError": ("nebius/aio/request.py:591", nebius_sent),
    "nab_provider.yanked.search._AdmissionRequiredError": ("nab_provider/yanked/search.py:220", nab_admission),
    "agent_framework._harness._loop_budget.AgentLoopBudgetTimeoutError": ("agent_framework/_harness/_loop.py:833", agent_budget),
    "gribapi.errors.InvalidGribError": ("gribapi/errors.py:386", lambda: grib(-28)),
    "triad.exceptions.NoneArgumentError": ("triad/utils/assertion.py:61", triad_none),
    "bumpversion.exceptions.MercurialDoesNotSupportSignedTagsException": ("bumpversion/vcs.py:173", mercurial),
    "opensandbox.exceptions.sandbox.SandboxConnectionException": ("opensandbox/adapters/converter/exception_converter.py:111", opensandbox_connection),
    "sky.exceptions.ExecutionRetryableError": ("sky/backends/cloud_vm_ray_backend.py:3717", sky_retry),
    "nebius.aio.service_descriptor.NoMethodsInServiceError": ("nebius/aio/service_descriptor.py:144", nebius_empty),
    "eventlet.green.http.client.RemoteDisconnected": ("eventlet/green/http/client.py:320", lambda: eventlet_answer(b"")),
    "together.APITimeoutError": ("together/_base_client.py:1030", together_timeout),
    "posthoganalytics.feature_flags.InconclusiveMatchError": ("posthoganalytics/_feature_flags_v2.py:1622", posthog_definition),
    "sky.exceptions.ServerTemporarilyUnavailableError": ("sky/server/rest.py:276", sky_unavailable),
    "simple_parsing.conflicts.ConflictResolutionError": ("simple_parsing/conflicts.py:95", simple_conflict),
    "pymarkdown.api.PyMarkdownApiArgumentException": ("pymarkdown/api.py:762", markdown_boolean),
    "kagglehub.exceptions.UnauthenticatedError": ("kagglehub/auth.py:163", kaggle_nobody),
    "agent_framework.exceptions.SettingNotFoundError": ("agent_framework/_settings.py:393", agent_setting),
    "opensandbox.exceptions.sandbox.PoolDestroyIncompleteException": ("opensandbox/pool_manager.py:114", opensandbox_drain),
    "pymarkdown.general.bad_tokenization_error.BadTokenizationError": ("pymarkdown/file_scan_helper.py:302", markdown_tokens),
    "gribapi.errors.ConceptNoMatchError": ("gribapi/errors.py:386", lambda: grib(-36)),
    "eventlet.green.http.client.BadStatusLine": ("eventlet/green/http/client.py:333", lambda: eventlet_answer(b"SSH-2.0-OpenSSH_9.6\r\n")),
    "soda_core.common.exceptions.ContractParserException": ("soda_core/contracts/impl/contract_yaml.py:252", soda_columns),
    "posthoganalytics.feature_flags._DeferredRegex": ("posthoganalytics/feature_flags.py:1699", posthog_regex),
    "nab_resolver.errors.ResolutionError": ("nab_resolver/_search/report.py:67", nab_resolution),
    "lit.ShellEnvironment.InternalShellError": ("lit/InprocBuiltins.py:24", lit_cd),
    "nab_provider.errors.OverrideConflictError": ("nab_provider/provider.py:1394", nab_conflict),
    "vercel.sandbox._internal.errors.SandboxResponseError": ("vercel/sandbox/_internal/api_client.py:614", vercel_response),
    "nebius.aio.service_error.RequestError": ("nebius/aio/request.py:781", nebius_deadline),
    "nab.config.errors.SourceConfigError": ("nab/config/assignments.py:101", nab_setting),
    "zenpy.lib.exception.RecordNotFoundException": ("zenpy/lib/api.py:392", zenpy_missing),
    "nab_provider.errors.UnsupportedSdistError": ("nab_provider/_provider/build_remote.py:70", nab_sdist),
    "sky.exceptions.ClusterNotUpError": ("sky/backends/backend_utils.py:4407", sky_stopped),
    "nab_project._build.errors.BuildBackendError": ("nab_project/_build/metadata.py:31", nab_backend),
}
