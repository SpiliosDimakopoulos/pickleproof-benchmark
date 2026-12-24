"""The by-hand draw of round 3: how each drawn class is raised with the library's own arguments.

class -> (raise site, function). The function reaches the site, or raises with what the site passes ("constructor").
Written from the sources, committed before any of them went through a pool. Classes that a real program would define
in a module stand at the top, because pickle cannot find a class made in a function.
"""

import asyncio
import gzip
import http.server
import io
import os
import socket
import tempfile
import threading
import types
import warnings

try:
    from antlr4 import CommonTokenStream, InputStream, Parser, ParserATNSimulator, ParserRuleContext
    from antlr4 import PredictionContextCache
    from antlr4.atn.ATNDeserializer import ATNDeserializer
    from antlr4.dfa.DFA import DFA
    from antlr4.error.Errors import RecognitionException
    from antlr4.xpath.XPathLexer import XPathLexer
except ImportError:  # every other project
    pass
else:

    class PathParser(Parser):
        """What ANTLR generates for  path : ROOT BANG | ROOT WILDCARD ;  on the tokens of the package's XPathLexer."""

        # version, parser, last token, 8 states (type, rule, end of a block), no special ones, 1 rule, no modes, no sets,
        # 8 edges (from, to, type, arguments; 1 is epsilon, 5 a token), 1 decision
        atn = ATNDeserializer().deserialize(
            [4, 1, 8, 8, 2, 0, 7, 0, 3, 0, 3, 8, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0]
            + [8, 0, 2, 1, 0, 0, 0, 2, 4, 1, 0, 0, 0, 2, 6, 1, 0, 0, 0, 4, 5, 5, XPathLexer.ROOT, 0, 0]
            + [5, 3, 5, XPathLexer.BANG, 0, 0, 6, 7, 5, XPathLexer.ROOT, 0, 0, 7, 3, 5, XPathLexer.WILDCARD, 0, 0]
            + [3, 1, 1, 0, 0, 0, 1, 2]
        )
        decisionsToDFA = [DFA(state, i) for i, state in enumerate(atn.decisionToState)]
        sharedContextCache = PredictionContextCache()
        grammarFileName = "Path.g4"
        literalNames = XPathLexer.literalNames
        symbolicNames = XPathLexer.symbolicNames
        ruleNames = ["path"]

        def __init__(self, text):
            super().__init__(CommonTokenStream(XPathLexer(InputStream(text))))
            self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)

        def path(self):
            local = ParserRuleContext(self._ctx, self.state)
            self.enterRule(local, 0, 0)
            try:
                self.state = 2
                self._errHandler.sync(self)
                choice = self._interp.adaptivePredict(self._input, 0, self._ctx)
                self.state = 4 if choice == 1 else 6
                self.match(XPathLexer.ROOT)
                self.state += 1
                self.match(XPathLexer.BANG if choice == 1 else XPathLexer.WILDCARD)
            except RecognitionException as error:
                local.exception = error
                self._errHandler.reportError(self, error)
                self._errHandler.recover(self, error)
            finally:
                self.exitRule()
            return local


def antlr_parse(text):
    # ANTLR keeps the error in the tree; a program that wants it raises it from there
    raise PathParser(text).path().exception


def antlr_bail():
    from antlr4.error.ErrorStrategy import BailErrorStrategy

    parser = PathParser("/a")
    parser._errHandler = BailErrorStrategy()
    parser.path()


def antlr_end():
    CommonTokenStream(XPathLexer(InputStream(""))).consume()


def as_error(category, call):
    """A warning, given while the program turns this kind into errors."""
    with warnings.catch_warnings():
        warnings.simplefilter("error", category)
        call()


def litellm_resend():
    import httpx
    import openai
    from litellm.llms.openai.common_utils import rejected_resend_error

    request = httpx.Request("POST", "https://api.openai.com/v1/chat/completions")
    body = {"error": {"message": "bad parameter", "type": "invalid_request_error"}}
    response = httpx.Response(422, request=request, json=body)
    raise rejected_resend_error(openai.UnprocessableEntityError("bad parameter", response=response, body=body))


def litellm_azure():
    from litellm.llms.azure.audio_transcription.transformation import AzureSpeechAudioTranscriptionConfig

    AzureSpeechAudioTranscriptionConfig().validate_environment({}, "speech", [], {}, {})


def keyvalue_large():
    from key_value.aio.errors.key_value import ValueTooLargeError

    raise ValueTooLargeError(size=3000, max_size=2560, collection="default_collection", key="a")


def keyvalue_wrapper():
    from key_value.aio.stores.memory import MemoryStore
    from key_value.aio.wrappers.encryption.base import BaseEncryptionWrapper

    def decrypt(data, version):
        raise ValueError("bad key")

    return BaseEncryptionWrapper(MemoryStore(), encryption_fn=bytes, decryption_fn=decrypt, encryption_version=1)


def cloudtrail_digest():
    import awscli  # noqa: F401
    from awscli.customizations.cloudtrail.validation import DigestProvider

    answer = {"Body": io.BytesIO(gzip.compress(b"{}")), "Metadata": {}}
    client = types.SimpleNamespace(get_object=lambda **_: answer)
    clients = types.SimpleNamespace(get_client=lambda bucket: client)
    DigestProvider(clients, "123456789012", "trail", "us-east-1").fetch_digest("bucket", "AWSLogs/digest.json.gz")


def awscli_json():
    import awscli  # noqa: F401
    from awscli.argprocess import unpack_cli_arg
    from awscli.botocore.model import StringShape

    model = StringShape("Json", {"type": "string", "jsonvalue": True, "location": "header"})
    unpack_cli_arg(types.SimpleNamespace(argument_model=model, cli_name="--session"), "{")


def awscli_path():
    # The site raises the same class from the second copy of the module that awscli loads, "botocore.exceptions"
    from awscli.botocore.exceptions import InvalidExpressionError

    raise InvalidExpressionError(expression="")


def awscli_mode():
    # As above
    from awscli.botocore.exceptions import InvalidDefaultsMode

    modes = "legacy, auto, standard, in-region, cross-region, mobile"
    raise InvalidDefaultsMode(mode="fast", valid_modes=modes)


def awscli_imds():
    from awscli.botocore.utils import IMDSFetcher

    class Refuses(http.server.BaseHTTPRequestHandler):
        def do_PUT(self):
            self.send_response(400)
            self.send_header("Content-Length", "0")
            self.end_headers()

        def log_message(self, *args):
            pass

    with http.server.HTTPServer(("127.0.0.1", 0), Refuses) as server:
        threading.Thread(target=server.handle_request, daemon=True).start()
        IMDSFetcher(base_url=f"http://127.0.0.1:{server.server_port}/", env={})._fetch_metadata_token()


def duckdb_bool():
    import duckdb
    from duckdb.experimental.spark.sql.column import Column

    bool(Column(duckdb.ConstantExpression(1)))


def duckdb_columns():
    from duckdb.experimental.spark.sql.dataframe import _raise_no_columns

    _raise_no_columns()


def parso_end():
    import parso
    from parso.parser import BaseParser
    from parso.python.token import PythonTokenTypes
    from parso.python.tokenize import PythonToken

    grammar = parso.load_grammar()._pgen_grammar
    BaseParser(grammar).parse([PythonToken(PythonTokenTypes.NAME, "if", (1, 0), "")])


def langsmith_conflict():
    from langsmith._client import Langsmith
    from langsmith._httpx import httpx

    request = httpx.Request("POST", "https://api.smith.langchain.com/api/v1/sessions")
    body = {"detail": "exists"}
    response = httpx.Response(409, request=request, json=body)
    raise Langsmith(api_key="k")._make_status_error("Error code: 409", body=body, response=response)


def langsmith_stream():
    from langsmith._response import MissingStreamClassError

    raise MissingStreamClassError()


def cyclopts_tokens():
    from cyclopts.bind import normalize_tokens

    normalize_tokens("say 'hi")


def cyclopts_equals():
    from typing import Annotated

    from cyclopts import App, Parameter

    app = App()

    @app.default
    def main(*, name: Annotated[str, Parameter(requires_equals=True)]):
        pass

    app.parse_args(["--name", "a"], print_error=False, exit_on_error=False)


def polars_filter():
    import polars as pl
    from polars.io.iceberg._utils import predicate_to_pyiceberg_delete_filter
    from pyiceberg.schema import Schema
    from pyiceberg.types import NestedField, StringType

    schema = Schema(NestedField(1, "a", StringType(), required=False))
    table = types.SimpleNamespace(schema=lambda: schema)
    predicate_to_pyiceberg_delete_filter(pl.col("a").str.reverse() == "b", table)


def databricks_response(status):
    import requests

    response = requests.Response()
    response.status_code = status
    response._content = b"busy"
    response.request = requests.Request("GET", "https://example.com/api/2.0/clusters/list").prepare()
    return response


def databricks_retry():
    from databricks.sdk.mixins.files import _RetryableException

    raise _RetryableException.make_error(databricks_response(503))


def databricks_status(status):
    from databricks.sdk.errors.mapper import _error_mapper

    raise _error_mapper(databricks_response(status), {"error_code": "OTHER", "message": "busy"})


def debugpy_closed():
    from debugpy.common.messaging import JsonIOStream

    ours, theirs = socket.socketpair()
    theirs.close()
    JsonIOStream.from_socket(ours).write_json({"seq": 1})


def langgraph_status():
    import httpx
    from langgraph_sdk.errors import _raise_for_status_typed

    request = httpx.Request("POST", "https://example.com/threads")
    _raise_for_status_typed(httpx.Response(422, request=request, json={"detail": "bad"}))


def nbconvert_latex():
    from nbconvert.exporters.pdf import PDFExporter

    PDFExporter(latex_command=["false"]).run_latex("notebook.tex")


def numba_attribute():
    # numba puts the text of this error into a TypingError of its own, so the step that raises it is called itself
    from numba import types as nb
    from numba.core import ir
    from numba.core.registry import cpu_target
    from numba.core.typeinfer import GetAttrConstraint, TypeVar

    loc = ir.Loc("a.py", 1)
    typing = types.SimpleNamespace(typevars={"value": None}, context=cpu_target.typing_context)
    typing.typevars["value"] = TypeVar(typing, "value")
    typing.typevars["value"].add_type(nb.int64, loc)
    scope = ir.Scope(None, loc)
    value = ir.Var(scope, "value", loc)
    inst = ir.Assign(ir.Expr.getattr(value, "name", loc), ir.Var(scope, "$1", loc), loc)
    GetAttrConstraint("$1", attr="name", value=value, loc=loc, inst=inst)(typing)


def numba_locals():
    import numba

    @numba.jit(forceobj=True)
    def look():
        return locals()

    look()


def numba_name():
    import numba
    from numba.core.errors import NumbaInvalidConfigWarning

    space = {}
    name = "long" * 60
    exec(f"def {name}(x):\n    return x + 1\n", space)
    compiled = numba.njit(space[name])
    compiled(1)
    graph = compiled.inspect_cfg(compiled.signatures[0])
    as_error(NumbaInvalidConfigWarning, graph.display)


def numba_record():
    from numba import types as nb
    from numba.core.errors import NumbaExperimentalFeatureWarning

    wide = nb.Record.make_c_struct([("a", nb.int32), ("b", nb.int32)])
    narrow = nb.Record.make_c_struct([("a", nb.int32)])
    as_error(NumbaExperimentalFeatureWarning, lambda: wide.can_convert_to(None, narrow))


def numba_block():
    from numba.core.ir import Block, Loc, Scope

    loc = Loc("a.py", 1)
    Block(Scope(None, loc), loc).verify()


def beartype_conflict():
    from beartype import BeartypeConf, BeartypeHintOverrides

    BeartypeConf(hint_overrides=BeartypeHintOverrides({float: str}), is_pep484_tower=True)


def beartype_color():
    from beartype import BeartypeConf
    from beartype.roar import BeartypeConfShellVarWarning

    os.environ["BEARTYPE_IS_COLOR"] = "True"
    as_error(BeartypeConfShellVarWarning, lambda: BeartypeConf(is_color=False))


def fastmcp_prompt(broken):
    from typing import Annotated

    from fastmcp.prompts.function_prompt import FunctionPrompt
    from pydantic import BeforeValidator

    def validate(value):
        if broken:
            raise TypeError("broken validator")
        return value

    def ask(count: Annotated[int, BeforeValidator(validate)]) -> str:
        """Ask."""
        return "a" * count

    asyncio.run(FunctionPrompt.from_function(ask).render({"count": "many"}))


def zmq_timeout():
    import zmq
    import zmq.asyncio

    async def wait():
        with zmq.asyncio.Context() as context, context.socket(zmq.PULL) as pull:
            pull.rcvtimeo = 50
            pull.bind_to_random_port("tcp://127.0.0.1")
            await pull.recv()

    asyncio.run(wait())


def typeguard_check():
    from typeguard import TypeCheckWarning, check_type, warn_on_error

    as_error(TypeCheckWarning, lambda: check_type("a", int, typecheck_fail_callback=warn_on_error))


def typeguard_builtin():
    from typeguard import InstrumentationWarning, typechecked

    as_error(InstrumentationWarning, lambda: typechecked(len))


def hooks_sdist():
    from pyproject_hooks import BuildBackendHookCaller

    with tempfile.TemporaryDirectory() as folder:
        with open(os.path.join(folder, "backend.py"), "w") as file:
            file.write("class UnsupportedOperation(Exception):\n    pass\n\n\n")
            file.write("def build_sdist(folder, settings=None):\n    raise UnsupportedOperation('no sdist')\n")
        BuildBackendHookCaller(folder, "backend", backend_path=["."]).build_sdist(folder)


def wsproto_frame():
    from wsproto.frame_protocol import Frame, MessageDecoder, Opcode

    MessageDecoder().process_frame(Frame(Opcode.CONTINUATION, b"a", True, True))


def wsproto_http():
    from wsproto import ConnectionType
    from wsproto.handshake import H11Handshake

    H11Handshake(ConnectionType.SERVER).receive_data(b"nonsense\r\n\r\n")


def typedload_list():
    import typedload

    typedload.load([1], dict[str, int])


def typedload_object():
    import typedload

    typedload.dump(object())


def invoke_exit():
    import invoke

    invoke.run("exit 3", hide=True, in_stream=False)


def invoke_unknown():
    from invoke.parser import Parser, ParserContext

    Parser(contexts=[ParserContext("build")]).parse_argv(["build", "nope"])


def py4j_closed():
    from py4j.clientserver import ClientServerConnection, JavaParameters, PythonParameters

    with socket.create_server(("127.0.0.1", 0)) as server:
        java = JavaParameters(port=server.getsockname()[1])
        pool = types.SimpleNamespace(pool=None)
        connection = ClientServerConnection(java, PythonParameters(), pool, None)
        connection.connect_to_java_server()
        connection.close()
        connection.send_command("c\n")


def hypothesis_replay():
    from hypothesis.internal.conjecture.data import Status
    from hypothesis.internal.conjecture.datatree import DataTree
    from hypothesis.internal.escalation import InterestingOrigin

    tree = DataTree()
    for kind in (ValueError, KeyError):
        try:
            raise kind("a")
        except kind as error:
            origin = InterestingOrigin.from_exception(error)
        tree.new_observer().conclude_test(Status.INTERESTING, origin)


def hypothesis_once():
    from hypothesis import given, settings
    from hypothesis import strategies as st

    calls = []

    @settings(database=None)
    @given(st.integers())
    def check(number):
        calls.append(number)
        if len(calls) == 1:
            raise ValueError("only the first time")

    check()


CASES = {
    "litellm.llms.openai.common_utils.OpenAIRejectedResendError": ("litellm/llms/openai/common_utils.py:752", litellm_resend),
    "litellm.llms.azure.audio_transcription.transformation.AzureSpeechAudioTranscriptionException": ("litellm/llms/azure/audio_transcription/transformation.py:77", litellm_azure),
    "key_value.aio.errors.key_value.ValueTooLargeError": ("key_value/aio/stores/keyring/store.py:125, constructor (the store refuses a size only on Windows)", keyvalue_large),
    "awscli.customizations.cloudtrail.validation.DigestSignatureError": ("awscli/customizations/cloudtrail/validation.py:413", cloudtrail_digest),
    "duckdb.experimental.spark.errors.exceptions.base.PySparkValueError": ("duckdb/experimental/spark/sql/column.py:668", duckdb_bool),
    "awscli.argprocess.ParamError": ("awscli/argprocess.py:183", awscli_json),
    "duckdb.experimental.spark.errors.exceptions.base.PySparkNotImplementedError": ("duckdb/experimental/spark/sql/dataframe.py:216", duckdb_columns),
    "parso.parser.InternalParseError": ("parso/parser.py:137", parso_end),
    "langsmith._exceptions.ConflictError": ("langsmith/_client.py:466", langsmith_conflict),
    "cyclopts.exceptions.TokenizationError": ("cyclopts/bind.py:61", cyclopts_tokens),
    "cyclopts.exceptions.RequiresEqualsError": ("cyclopts/bind.py:964", cyclopts_equals),
    "langsmith._response.MissingStreamClassError": ("langsmith/_response.py:172, constructor", langsmith_stream),
    "antlr4.error.Errors.NoViableAltException": ("antlr4/atn/ParserATNSimulator.py:1537", lambda: antlr_parse("/a")),
    "polars.io.iceberg._utils.UnconvertiblePredicateError": ("polars/io/iceberg/_utils.py:1479", polars_filter),
    "databricks.sdk.mixins.files._RetryableException": ("databricks/sdk/mixins/files.py:621", databricks_retry),
    "antlr4.error.Errors.InputMismatchException": ("antlr4/error/ErrorStrategy.py:231", lambda: antlr_parse("!")),
    "debugpy.common.messaging.JsonIOError": ("debugpy/common/messaging.py:328", debugpy_closed),
    "langgraph_sdk.errors.UnprocessableEntityError": ("langgraph_sdk/errors.py:201", langgraph_status),
    "nbconvert.exporters.pdf.LatexFailed": ("nbconvert/exporters/pdf.py:156, handed over by run_latex; 203 is the first by name", nbconvert_latex),
    "numba.core.errors.UntypedAttributeError": ("numba/core/typeinfer.py:718", numba_attribute),
    "antlr4.error.Errors.IllegalStateException": ("antlr4/BufferedTokenStream.py:98", antlr_end),
    "awscli.botocore.exceptions.InvalidExpressionError": ("awscli/botocore/utils.py:328, constructor (the site uses the copy named botocore)", awscli_path),
    "fastmcp.exceptions.PromptError": ("fastmcp/prompts/function_prompt.py:356", lambda: fastmcp_prompt(True)),
    "beartype.roar._roarexc.BeartypeConfParamException": ("beartype/_conf/_confoverrides.py:74", beartype_conflict),
    "awscli.botocore.exceptions.InvalidDefaultsMode": ("awscli/botocore/session.py:1083, constructor (the site uses the copy named botocore)", awscli_mode),
    "beartype.roar._roarwarn.BeartypeConfShellVarWarning": ("beartype/_conf/_confget.py:119", beartype_color),
    "key_value.aio.errors.wrappers.CorruptedDataError": ("key_value/aio/wrappers/encryption/base.py:91", lambda: keyvalue_wrapper()._decrypt_value({"__encrypted_data__": "YQ=="})),
    "key_value.aio.errors.wrappers.DecryptionError": ("key_value/aio/wrappers/encryption/base.py:136", lambda: keyvalue_wrapper()._decrypt_value({"__encrypted_data__": "YQ==", "__encryption_version__": 1})),
    "databricks.sdk.errors.platform.TooManyRequests": ("databricks/sdk/errors/mapper.py:23", lambda: databricks_status(429)),
    "databricks.sdk.errors.platform.NotImplemented": ("databricks/sdk/errors/mapper.py:23", lambda: databricks_status(501)),
    "numba.core.errors.NumbaInvalidConfigWarning": ("numba/core/codegen.py:207", numba_name),
    "numba.core.errors.VerificationError": ("numba/core/ir.py:1346", numba_block),
    "zmq.error.Again": ("zmq/_future.py:438", zmq_timeout),
    "typeguard.TypeCheckWarning": ("typeguard/_functions.py:364", typeguard_check),
    "typeguard.InstrumentationWarning": ("typeguard/_decorators.py:233", typeguard_builtin),
    "antlr4.error.Errors.ParseCancellationException": ("antlr4/error/ErrorStrategy.py:697", antlr_bail),
    "pyproject_hooks._impl.UnsupportedOperation": ("pyproject_hooks/_impl.py:421", hooks_sdist),
    "fastmcp.exceptions.ValidationError": ("fastmcp/prompts/function_prompt.py:348", lambda: fastmcp_prompt(False)),
    "wsproto.frame_protocol.ParseFailed": ("wsproto/frame_protocol.py:304", wsproto_frame),
    "hypothesis.errors.FlakyFailure": ("hypothesis/core.py:1248", hypothesis_once),
    "numba.core.errors.NumbaExperimentalFeatureWarning": ("numba/core/types/npytypes.py:236", numba_record),
    "numba.core.errors.ForbiddenConstruct": ("numba/core/pylowering.py:466", numba_locals),
    "typedload.exceptions.TypedloadAttributeError": ("typedload/dataloader.py:466", typedload_list),
    "awscli.botocore.utils.BadIMDSRequestError": ("awscli/botocore/utils.py:486", awscli_imds),
    "typedload.exceptions.TypedloadValueError": ("typedload/datadumper.py:178", typedload_object),
    "invoke.exceptions.UnexpectedExit": ("invoke/runners.py:536", invoke_exit),
    "wsproto.utilities.RemoteProtocolError": ("wsproto/handshake.py:138", wsproto_http),
    "py4j.protocol.Py4JNetworkError": ("py4j/clientserver.py:530", py4j_closed),
    "hypothesis.errors.FlakyReplay": ("hypothesis/internal/conjecture/datatree.py:1180", hypothesis_replay),
    "invoke.exceptions.ParseError": ("invoke/parser/parser.py:455", invoke_unknown),
}
