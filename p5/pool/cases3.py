"""The by-hand draw of round 4: how each drawn class is raised with the library's own arguments.

class -> (raise site, function). The function reaches the site, or raises with what the site passes ("constructor").
Written from the sources, committed before any of them went through a pool. Classes and functions that a real program
would define in a module stand at the top, because pickle cannot find one made in a function.
"""

import asyncio
import http.server
import os
import socket
import stat
import struct
import tempfile
import threading
import time
import types
import warnings

os.environ.setdefault("TRITON_INTERPRET", "1")  # before triton is imported; it runs a kernel without a GPU

try:
    from zope.interface import Interface, implementer
except ImportError:  # every other project
    pass
else:

    class IReader(Interface):
        def read(size):
            """Reads."""

    @implementer(IReader)
    class Reader:
        read = "not a method"


try:
    import torch
except ImportError:
    pass
else:

    def broken_backend(graph, example_inputs):
        """A backend of a user, that meets an operator whose result depends on the data."""
        from torch._subclasses.fake_tensor import FakeTensorMode

        with FakeTensorMode() as mode:
            mode.from_tensor(torch.ones(1)).item()

    @torch.compiler.allow_in_graph
    def allowed(value):
        return value + 1


def as_error(category, call):
    """A warning, given while the program turns this kind into errors."""
    with warnings.catch_warnings():
        warnings.simplefilter("error", category)
        call()


def answering(status, body=b"no", length=None):
    """The address of a server on this machine that gives one answer to everything."""

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            self.send_response(status)
            self.send_header("Content-Length", str(len(body) if length is None else length))
            self.end_headers()
            self.wfile.write(body)

        do_POST = do_GET

        def log_message(self, *_):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_address[1]}"


def torch_scalar():
    from torch.onnx._internal.torchscript_exporter._type_utils import JitScalarType

    graph = torch._C.Graph()  # a value lives as long as its graph
    JitScalarType.from_value(graph.addInput("x"))


def torch_operator():
    from torch._inductor import config
    from torch._inductor.compile_fx import compile_fx

    def backend(graph, example_inputs):
        return compile_fx(graph, example_inputs, decompositions={})

    with config.patch(implicit_fallbacks=False):
        torch.compile(torch.nn.functional.huber_loss, backend=backend)(torch.ones(3), torch.zeros(3))


def torch_index():
    def last(value):
        return value + [1, 2][5]

    torch.compile(last, backend="eager", fullgraph=True)(torch.ones(3))


def torch_shapes():
    torch.compile(lambda a, b: a @ b, backend="eager")(torch.ones(2, 3), torch.ones(2, 3))


def torch_backend():
    torch.compile(lambda value: allowed(value) * 2, backend=broken_backend)(torch.ones(3))


def torch_select():
    from torch._subclasses.fake_tensor import FakeTensorMode
    from torch.fx.experimental.symbolic_shapes import ShapeEnv

    shapes = ShapeEnv(allow_scalar_outputs=False)
    with FakeTensorMode(shape_env=shapes) as mode:
        mode.from_tensor(torch.ones(3)).select(0, shapes.create_unbacked_symint())


def astroid_order():
    import astroid

    code = "class X: pass\nclass Y: pass\nclass A(X, Y): pass\nclass B(Y, X): pass\nclass C(A, B): pass\n"
    astroid.parse(code)["C"].mro()


def astroid_getitem():
    import astroid

    call = astroid.extract_node("class A:\n    def __getitem__(self):\n        return 1\nA()")
    next(call.infer()).getitem(astroid.extract_node("1"))


def astroid_parent():
    from astroid import nodes

    nodes.Decorators(lineno=1, col_offset=0, parent=None, end_lineno=1, end_col_offset=5).scope()


def moto_transfer():
    from moto.transfer.models import TransferBackend

    TransferBackend("us-east-1", "123456789012").describe_server("s-1234567890abcdef0")


def moto_dax():
    from moto.dax.models import DAXBackend

    DAXBackend("us-east-1", "123456789012").delete_cluster("cluster")


def moto_s3():
    """The part of a request that the handlers of moto read, on a backend with one bucket."""
    from moto.s3.models import s3_backends

    backend = s3_backends["123456789012"]["aws"]
    if "bucket" not in backend.buckets:
        backend.create_bucket("bucket", "us-east-1")
    return types.SimpleNamespace(backend=backend, bucket_name="bucket", headers={}, body=b"")


def moto_body():
    from moto.s3.responses import S3Response

    request = moto_s3()
    request._lock_config_from_body = lambda: S3Response._lock_config_from_body(request)
    S3Response._process_lock_config_from_body(request)


def moto_policy():
    from moto.s3.responses import S3Response

    S3Response.get_bucket_policy(moto_s3())


def moto_copy():
    from moto.s3.responses import S3Response

    request = moto_s3()
    request.backend.put_object("bucket", "old", b"data", storage="GLACIER")
    request.headers["x-amz-copy-source"] = "/bucket/old"
    request.parse_key_name = lambda: "new"
    request._get_lock_details = lambda bucket, enabled: (None, None, None)
    S3Response.copy_object(request)


def moto_marker():
    backend = moto_s3().backend
    backend.put_bucket_versioning("bucket", "Enabled")
    backend.put_object("bucket", "gone", b"data")
    backend.delete_object("bucket", "gone")
    backend.head_object("bucket", "gone")


def socks_closed():
    import socks

    with socket.create_server(("127.0.0.1", 0)) as server:
        port = server.getsockname()[1]
    proxied = socks.socksocket()
    proxied.set_proxy(socks.SOCKS5, "127.0.0.1", port)
    proxied.connect(("example.com", 80))


def dulwich_symlink():
    from dulwich.index import build_file_from_blob
    from dulwich.objects import Blob

    build_file_from_blob(Blob.from_string(b"target"), stat.S_IFLNK, os.fsencode(tempfile.mkdtemp()) + b"/.gitmodules")


def dulwich_conflict():
    from dulwich import porcelain
    from dulwich.rebase import rebase

    folder = tempfile.mkdtemp()
    repo = porcelain.init(folder)

    def commit(text):
        with open(os.path.join(folder, "file"), "w") as file:
            file.write(text)
        porcelain.add(repo, [os.path.join(folder, "file")])
        who = b"A <a@example.com>"
        return porcelain.commit(repo, message=text.encode(), author=who, committer=who)

    commit("one\n")
    porcelain.branch_create(repo, "side")
    upstream = commit("two\n")
    porcelain.checkout(repo, "side")
    commit("three\n")
    rebase(repo, upstream)


def dulwich_extension():
    from dulwich.repo import Repo

    folder = tempfile.mkdtemp()
    Repo.init(folder).close()
    with open(os.path.join(folder, ".git", "config"), "a") as file:
        file.write("[extensions]\n\trefStorage = other\n")
    Repo(folder)


def dulwich_remote():
    from dulwich import porcelain

    folder = tempfile.mkdtemp()
    porcelain.init(folder).close()
    for _ in range(2):
        porcelain.remote_add(folder, "origin", "https://example.com/a.git")


def ddtrace_tags():
    from ddtrace.internal._tagset import decode_tagset_string

    decode_tagset_string("_dd.p.a=" + "b" * 600)


def ddtrace_status():
    from ddtrace.internal.ci_visibility._api_client import ITR_SKIPPING_LEVEL, AgentlessTestVisibilityAPIClient
    from ddtrace.internal.ci_visibility.git_data import GitData
    from ddtrace.internal.ci_visibility.telemetry.api_request import APIRequestMetricNames

    git = GitData("https://example.com/a.git", "main", "0" * 40, "message")
    client = AgentlessTestVisibilityAPIClient(ITR_SKIPPING_LEVEL.TEST, git, {}, "key", agentless_url=answering(404))
    names = APIRequestMetricNames(count="a", duration="b", response_bytes="c", error="d")
    client._do_request_with_telemetry("POST", "/api", {}, names, read_from_cache=False)


def zstd_member():
    from backports.zstd.tarfile import AbsolutePathError, TarInfo

    raise AbsolutePathError(TarInfo("C:/file"))


def installer_entry():
    from installer.records import RecordEntry

    RecordEntry.from_elements("file.py", "nohash", "many")


def modal_status(name):
    from grpclib import GRPCError, Status
    from modal._grpc_client import grpc_error_to_modal_exception

    raise grpc_error_to_modal_exception(GRPCError(getattr(Status, name), "the server said no"))


def modal_build():
    from modal.exception import ImageBuildError

    raise ImageBuildError("Image build for im-123 failed with the exception:\nValueError: a", "im-123")


def future_status():
    from future.backports.urllib.request import urlopen

    urlopen(answering(404))


def future_short():
    from future.backports.urllib.request import urlretrieve

    # a server that closes early, told by the response object: the client of this package reads what there is
    urlretrieve(answering(200, b"short", 100))


def future_local_part():
    from future.backports.email._header_value_parser import get_local_part

    raise get_local_part("\u00e9@example.com")[0].defects[0]


def future_multipart():
    from future.backports.email import message_from_string

    text = "Content-Type: multipart/mixed; boundary=a\nContent-Transfer-Encoding: base64\n\n--a\n\ntext\n--a--\n"
    raise message_from_string(text).defects[0]


def temporal_child():
    from temporalio.api.failure.v1 import Failure
    from temporalio.converter import DefaultFailureConverter, DefaultPayloadConverter

    failure = Failure(message="Child Workflow execution failed")
    info = failure.child_workflow_execution_failure_info
    info.namespace = "default"
    info.workflow_execution.workflow_id = "child"
    info.workflow_execution.run_id = "run"
    info.workflow_type.name = "Child"
    info.initiated_event_id = 5
    info.started_event_id = 6
    info.retry_state = 5
    raise DefaultFailureConverter().from_failure(failure, DefaultPayloadConverter())


def temporal_client(error):
    """A client whose server gives this error."""
    from temporalio.client import Client

    async def refuse(*_, **__):
        raise error

    service = types.SimpleNamespace(start_workflow_execution=refuse, query_workflow=refuse)
    config = types.SimpleNamespace(identity="me", lazy=False)
    return Client(types.SimpleNamespace(workflow_service=service, config=config))


def temporal_started():
    from temporalio.api.common.v1 import GrpcStatus
    from temporalio.api.errordetails.v1 import WorkflowExecutionAlreadyStartedFailure
    from temporalio.service import RPCError, RPCStatusCode

    status = GrpcStatus(code=6, message="Workflow execution already started")
    status.details.add().Pack(WorkflowExecutionAlreadyStartedFailure(run_id="run"))
    error = RPCError(status.message, RPCStatusCode.ALREADY_EXISTS, status.SerializeToString())

    async def start():
        await temporal_client(error).start_workflow("Flow", id="flow", task_queue="queue")

    asyncio.run(start())


def temporal_query():
    from temporalio.service import RPCError, RPCStatusCode

    error = RPCError("unknown query", RPCStatusCode.INVALID_ARGUMENT, b"")

    async def ask():
        await temporal_client(error).get_workflow_handle("flow").query("state")

    asyncio.run(ask())


def temporal_truncate():
    from temporalio.contrib.workflow_streams import WorkflowStream

    stream = object.__new__(WorkflowStream)  # __init__ wants to run inside a workflow
    stream._base_offset, stream._log = 0, []
    stream.truncate(3)


def temporal_deadlock():
    from temporalio.worker._workflow import _DeadlockError

    thread = threading.Thread(target=time.sleep, args=(5,), daemon=True)
    thread.start()
    workflow = types.SimpleNamespace(get_thread_id=lambda: thread.ident)
    raise _DeadlockError.from_deadlocked_workflow(workflow, 2)


def openai_status():
    import httpx
    import openai
    from langchain_openai.chat_models.base import _handle_openai_api_error

    body = {"message": "Incorrect API key provided", "type": "invalid_request_error", "code": "invalid_api_key"}
    request = httpx.Request("POST", "https://api.openai.com/v1/chat/completions")
    response = httpx.Response(401, request=request, json={"error": body})
    _handle_openai_api_error(openai.AuthenticationError("Incorrect API key", response=response, body=body))


def openai_connection():
    import httpx
    import openai
    from langchain_openai.chat_models.base import _handle_openai_api_error

    request = httpx.Request("POST", "https://api.openai.com/v1/chat/completions")
    _handle_openai_api_error(openai.APIConnectionError(request=request))


def nltk_boxer():
    from nltk.sem.boxer import BoxerDrsParser

    BoxerDrsParser().parse("pred(d, x, [], 1, a, n, 0)")


def nltk_prover():
    from nltk.inference.prover9 import Prover9

    # nltk runs nothing from a folder below one that others can write, like /tmp
    binary = os.path.join(tempfile.mkdtemp(dir=os.path.expanduser("~")), "prover9")
    with open(binary, "w") as file:
        file.write("#!/bin/sh\necho '%%ERROR: max_seconds'\nexit 4\n")
    os.chmod(binary, 0o700)
    prover = Prover9()
    prover._prover9_bin = binary
    prover._call_prover9("formulas(goals).\nend_of_list.\n")


def nltk_terms():
    from nltk.inference.resolution import _unify_terms
    from nltk.sem import Expression

    _unify_terms(Expression.fromstring("man(x)"), Expression.fromstring("walks(x)"))


def olefile_open():
    import olefile

    free, end = 0xFFFFFFFF, 0xFFFFFFFE
    header = struct.pack("<8s16sHHHHHHLLLLLLLLLL", olefile.MAGIC, bytes(16), 0x3E, 3, 0xFFFE, 9, 6, 0, 0, 0, 1, 1, 0, 0x1000, end, 0, end, 0)
    header += struct.pack("<109L", 0, *[free] * 108)
    table = struct.pack("<128L", 0xFFFFFFFD, end, *[free] * 126)
    root = struct.pack("<64sHBBLLL16sLQQLQ", "Root Entry".encode("utf-16-le"), 22, 5, 1, free, free, free, bytes(16), 0, 0, 0, end, 0)
    path = os.path.join(tempfile.mkdtemp(), "a.ole")
    with open(path, "wb") as file:
        file.write(header + table + root + bytes(384))
    file = olefile.OleFileIO(path)
    file.warn_if_not_closed = True
    # what __del__ of a forgotten file calls; an error in __del__ itself never reaches a program
    as_error(olefile.OleFileIONotClosed, lambda: file._close(warn=True))


def template_name():
    from uri_template.variable import Variable

    Variable("=a")


def altair_renderer():
    import altair

    altair.renderers.enable("nope")


def triton_memory():
    from triton.runtime.errors import OutOfResources

    raise OutOfResources(65536, 49152, "shared memory")


def triton_kernel():
    global tl  # the interpreter looks for it beside the kernel
    import triton.language as tl
    from triton.runtime.interpreter import GridExecutor

    def kernel(count):
        raise ValueError(f"count is {count}")

    GridExecutor(kernel, ["count"], (1,))(3)


def flake8_plugin():
    import importlib.metadata

    from flake8.plugins.finder import Plugin, _load_plugin

    entry = importlib.metadata.EntryPoint("X", "a_missing_module:Plugin", "flake8.extension")
    _load_plugin(Plugin("flake8-x", "1.0", entry))


def posthog_regex():
    from posthog.feature_flags import match_feature_flag_properties

    rule = {"key": "name", "value": r"^\w+$", "operator": "regex", "type": "person"}
    flag = {"key": "flag", "filters": {"groups": [{"properties": [rule], "rollout_percentage": 100}]}}
    match_feature_flag_properties(flag, "user", {"name": "\u00e9"}, bucketing_value="user")


def portalocker_closed():
    import portalocker

    file = open(os.path.join(tempfile.mkdtemp(), "lock"), "w")
    os.close(file.fileno())
    portalocker.lock(file, portalocker.LockFlags.EXCLUSIVE)


def zope_method():
    from zope.interface.verify import verifyObject

    verifyObject(IReader, Reader())


CASES = {
    "torch.onnx.errors.SymbolicValueError": ("torch/onnx/_internal/torchscript_exporter/_type_utils.py:241", torch_scalar),
    "astroid.exceptions.InconsistentMroError": ("astroid/nodes/scoped_nodes/scoped_nodes.py:89", astroid_order),
    "moto.transfer.exceptions.ServerNotFound": ("moto/transfer/models.py:129", moto_transfer),
    "socks.ProxyConnectionError": ("socks.py:800", socks_closed),
    "moto.s3.exceptions.MissingRequestBody": ("moto/s3/responses.py:2778", moto_body),
    "torch._inductor.exc.MissingOperatorWithDecomp": ("torch/_inductor/graph.py:1559", torch_operator),
    "dulwich.index.InvalidPathError": ("dulwich/index.py:2197", dulwich_symlink),
    "ddtrace.internal._tagset.TagsetMaxSizeDecodeError": ("decode_tagset_string in ddtrace/internal/_tagset, compiled code", ddtrace_tags),
    "backports.zstd.tarfile.AbsolutePathError": ("backports/zstd/tarfile.py:842, constructor (reached only with drives, on Windows)", zstd_member),
    "installer.records.InvalidRecordEntry": ("installer/records.py:214", installer_entry),
    "modal.exception.ImageBuildError": ("modal/_image.py:898, constructor (the site needs the service that builds)", modal_build),
    "future.backports.urllib.error.HTTPError": ("future/backports/urllib/request.py:626", future_status),
    "future.backports.urllib.error.ContentTooShortError": ("future/backports/urllib/request.py:241", future_short),
    "temporalio.exceptions.ChildWorkflowError": ("temporalio/converter/_failure_converter.py:397", temporal_child),
    "langchain_openai.chat_models.base.OpenAIConnectionError": ("langchain_openai/chat_models/base.py:781", openai_connection),
    "nltk.sem.logic.LogicalExpressionException": ("nltk/sem/boxer.py:1073", nltk_boxer),
    "dulwich.rebase.RebaseConflict": ("dulwich/rebase.py:969", dulwich_conflict),
    "langchain_openai.chat_models.base.OpenAIAuthenticationError": ("langchain_openai/chat_models/base.py:761", openai_status),
    "temporalio.exceptions.WorkflowAlreadyStartedError": ("temporalio/client/_impl.py:208", temporal_started),
    "nltk.inference.prover9.Prover9LimitExceededException": ("nltk/inference/prover9.py:432", nltk_prover),
    "dulwich.repo.UnsupportedExtension": ("dulwich/repo.py:1776", dulwich_extension),
    "future.backports.email.errors.NonASCIILocalPartDefect": ("future/backports/email/_header_value_parser.py:1824, taken from the list of defects", future_local_part),
    "moto.dax.exceptions.ClusterNotFoundFault": ("moto/dax/models.py:216", moto_dax),
    "moto.s3.exceptions.NoSuchBucketPolicy": ("moto/s3/responses.py:1427", moto_policy),
    "olefile.olefile.OleFileIONotClosed": ("olefile/olefile.py:1432", olefile_open),
    "dulwich.porcelain.RemoteExists": ("dulwich/porcelain/__init__.py:5828", dulwich_remote),
    "uri_template.variable.VariableInvalidError": ("uri_template/variable.py:44", template_name),
    "modal.exception.InternalError": ("modal/_grpc_client.py:48", lambda: modal_status("INTERNAL")),
    "future.backports.email.errors.InvalidMultipartContentTransferEncodingDefect": ("future/backports/email/feedparser.py:323, taken from the list of defects", future_multipart),
    "torch._dynamo.exc.ObservedIndexError": ("torch/_dynamo/variables/lists.py:219", torch_index),
    "torch._dynamo.exc.TorchRuntimeError": ("torch/_dynamo/symbolic_convert.py:3194 (939 of convert_frame.py needs an accelerator)", torch_shapes),
    "modal.exception.ServiceError": ("modal/_grpc_client.py:48", lambda: modal_status("UNAVAILABLE")),
    "temporalio.client._exceptions.WorkflowQueryFailedError": ("temporalio/client/_impl.py:462", temporal_query),
    "altair.utils.plugin_registry.NoSuchEntryPoint": ("altair/utils/plugin_registry.py:222", altair_renderer),
    "triton.runtime.errors.OutOfResources": ("triton/compiler/compiler.py:472, constructor (the site needs a GPU)", triton_memory),
    "flake8.exceptions.FailedToLoadPlugin": ("flake8/plugins/finder.py:293", flake8_plugin),
    "ddtrace.internal.ci_visibility.errors.CIVisibilityAPIClientError": ("ddtrace/internal/ci_visibility/_api_client.py:382", ddtrace_status),
    "temporalio.exceptions.ApplicationError": ("temporalio/contrib/workflow_streams/_stream.py:359", temporal_truncate),
    "posthog.feature_flags._DeferredRegex": ("posthog/feature_flags.py:1085", posthog_regex),
    "astroid.exceptions.ParentMissingError": ("astroid/nodes/node_classes.py:2224", astroid_parent),
    "moto.s3.exceptions.ObjectNotInActiveTierError": ("moto/s3/responses.py:2469", moto_copy),
    "nltk.inference.resolution.BindingException": ("nltk/inference/resolution.py:536", nltk_terms),
    "portalocker.exceptions.LockException": ("portalocker/portalocker.py:1017", portalocker_closed),
    "torch._dynamo.exc.BackendCompilerFailed": ("torch/_dynamo/output_graph.py:3606", torch_backend),
    "torch._subclasses.fake_tensor.DataDependentOutputException": ("torch/_subclasses/fake_impls.py:923", torch_select),
    "temporalio.worker._workflow._DeadlockError": ("temporalio/worker/_workflow.py:897 (line 495 empties it before it is logged)", temporal_deadlock),
    "zope.interface.exceptions.BrokenMethodImplementation": ("zope/interface/verify.py:157", zope_method),
    "astroid.exceptions.AstroidTypeError": ("astroid/bases.py:451", astroid_getitem),
    "moto.s3.exceptions.HeadOnDeleteMarker": ("moto/s3/models.py:2508", moto_marker),
    "triton.runtime.errors.InterpreterError": ("triton/runtime/interpreter.py:1515", triton_kernel),
}
