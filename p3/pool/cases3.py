"""The by-hand draw of round 2: how each drawn class is raised with the library's own arguments.

class -> (raise site, function). The function reaches the site, or raises with what the site passes ("constructor").
Skipped sites are noted. Written from the sources, committed before any of them went through a pool.
"""

import base64
import io
import json
import logging
import tempfile
import types
import warnings

try:
    from authlib.oauth2.rfc6749 import ClientMixin
except ImportError:  # every other project
    ClientMixin = object


class Client(ClientMixin):
    """The application's own model for authlib. It stands here because pickle cannot find a class made in a function."""

    client_metadata = {"backchannel_logout_uri": "https://rp.example.com/logout"}

    def get_client_id(self):
        return "app"


def babel_po():
    from babel.messages.pofile import read_po

    read_po(io.StringIO('msgfoo "a"\n'), abort_invalid=True)


def babel_unit():
    from babel.units import get_unit_name

    get_unit_name("battery", locale="fi")


def genai_status(status):
    from google.genai._gaos.errors.genaidefaulterror import GenAiDefaultError
    from google.genai._gaos.lib import compat_errors

    httpx = compat_errors.httpx
    request = httpx.Request("GET", "https://example.com/v1/interactions/a")
    response = httpx.Response(status, request=request, json={"error": {"code": "a", "message": "b"}})
    raise compat_errors.wrap_sdk_error(GenAiDefaultError("Unexpected response received", response))


def genai_delete():
    from google.genai._gaos.errors import deleteinteraction as errors
    from google.genai._gaos.lib.compat_errors import httpx
    from google.genai._gaos.utils.unmarshal_json_response import unmarshal_json_response

    request = httpx.Request("DELETE", "https://example.com/v1/interactions/a")
    response = httpx.Response(404, request=request, json={"error": {"code": "not_found", "message": "gone"}})
    data = unmarshal_json_response(errors.DeleteInteractionClientErrorData, response)
    raise errors.DeleteInteractionClientError(data, response)


def genai_socket():
    from google.genai._interactions_websocket import _closed_websocket_error

    raise _closed_websocket_error(1006)


def msal_token(**wanted):
    from msal.oauth2cli.oidc import decode_id_token

    claims = {"iss": "https://a.example.com", "sub": "s", "aud": "app", "exp": 4102444800, "iat": 1700000000}
    body = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode().rstrip("=")
    decode_id_token(f"e30.{body}.c2ln", **wanted)


def mako_open():
    from mako.template import Template

    Template("hello ${ name")


def google_body():
    from googleapiclient.http import RequestMockBuilder

    build = RequestMockBuilder({"a.get": (None, "{}", '{"a": 1}')})
    build(None, None, "https://example.com", methodId="a.get")


def google_core():
    from googleapiclient._universe import APICoreVersionError

    raise APICoreVersionError


def httplib2_auth(kind, header):
    import httplib2

    response = httplib2.Response({"www-authenticate": header})
    getattr(httplib2, kind)(("me", "secret"), "example.com", "/", {}, response, b"", httplib2.Http())


def alembic_range():
    from alembic.script.revision import Revision, RevisionMap

    revisions = [Revision("aaaa", None), Revision("bbbb", "aaaa"), Revision("cccc", "aaaa")]
    RevisionMap(lambda: revisions)._collect_downgrade_revisions("bbbb", "cccc", False, False, False)


def langchain_limit():
    from langchain.agents.middleware.model_call_limit import ModelCallLimitMiddleware

    ModelCallLimitMiddleware(run_limit=1, exit_behavior="error").before_model({"run_model_call_count": 1}, None)


def tornado_timeout():
    import asyncio
    import socket

    from tornado.simple_httpclient import SimpleAsyncHTTPClient

    async def fetch(url):
        client = SimpleAsyncHTTPClient(force_instance=True, max_clients=1)
        first = client.fetch(url, request_timeout=30)  # keeps the only place
        try:
            await client.fetch(url, connect_timeout=0.3, request_timeout=30)
        finally:
            first.cancel()
            client.close()

    with socket.create_server(("127.0.0.1", 0)) as server:
        asyncio.run(fetch(f"http://127.0.0.1:{server.getsockname()[1]}/"))


def tornado_closed():
    from tornado.simple_httpclient import HTTPStreamClosedError

    raise HTTPStreamClosedError("Stream closed")


def tornado_quiet():
    from tornado.http1connection import _ExceptionLoggingContext

    log = logging.Logger("quiet")
    log.addHandler(logging.NullHandler())
    with _ExceptionLoggingContext(log):
        raise ValueError("a")


def tornado_stream():
    from tornado.iostream import StreamClosedError

    raise StreamClosedError()


def tornado_404():
    from tornado.httpclient import HTTPRequest, HTTPResponse

    HTTPResponse(HTTPRequest("http://example.com/"), 404, buffer=io.BytesIO(b"no")).rethrow()


def sympy_transform():
    from sympy import FourierTransform, Function
    from sympy.abc import k, x

    FourierTransform(Function("f")(x), x, k).doit(needeval=True)


def sympy_vector():
    from sympy.physics.vector import ReferenceFrame

    ReferenceFrame("N").dcm(3)


def sympy_deprecated():
    from sympy.utilities.exceptions import sympy_deprecation_warning

    with warnings.catch_warnings():
        warnings.simplefilter("error")
        sympy_deprecation_warning("old", deprecated_since_version="1.5", active_deprecations_target="old-thing")


def sympy_series():
    from sympy import ZZ
    from sympy.abc import x
    from sympy.holonomic.holonomic import DifferentialOperators, HolonomicFunction

    _, d = DifferentialOperators(ZZ.old_poly_ring(x), "Dx")
    HolonomicFunction(d**2 - d - 1, x, 0, [0, 1]).to_hyper()


def sympy_facts():
    from sympy import Symbol

    Symbol("x", integer=True, real=False)


def openssl_context():
    import datetime

    from cryptography import x509
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.x509.oid import NameOID
    from OpenSSL.crypto import X509, X509Store, X509StoreContext

    key = ec.generate_private_key(ec.SECP256R1())
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "example.com")])
    start = datetime.datetime(2026, 1, 1)
    made = x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key())
    made = made.serial_number(1).not_valid_before(start).not_valid_after(start + datetime.timedelta(days=3650))
    cert = X509.from_cryptography(made.sign(key, hashes.SHA256()))
    X509StoreContext(X509Store(), cert).verify_certificate()


def h2_settings():
    from h2.settings import SettingCodes, Settings

    Settings(initial_values={SettingCodes.ENABLE_PUSH: 5})


def h2_length():
    from h2.exceptions import InvalidBodyLengthError

    raise InvalidBodyLengthError(1, 2)


def sklearn_version():
    from sklearn.linear_model import LinearRegression

    with warnings.catch_warnings():
        warnings.simplefilter("error")
        LinearRegression().__setstate__({"_sklearn_version": "1.0"})


def arff(text):
    from sklearn.externals import _arff

    _arff.loads(text)


def gunicorn_chunk():
    from gunicorn.http.body import ChunkedReader
    from gunicorn.http.unreader import IterUnreader

    ChunkedReader(None, IterUnreader([b"0\r\n"])).read(10)


def gunicorn_halt():
    from gunicorn.arbiter import Arbiter
    from gunicorn.errors import HaltServer

    raise HaltServer("Worker failed to boot.", Arbiter.WORKER_BOOT_ERROR)


def playwright_closed():
    from playwright._impl._greenlets import connection_closed_error

    raise connection_closed_error()


def playwright_node():
    from playwright._impl._errors import Error

    raise Error(
        "This installation of Playwright does not include Node.js. "
        "Set PLAYWRIGHT_NODEJS_PATH pointing to Node.js executable."
    )


def executing_only():
    from executing.executing import only

    only([1, 2])


def ruamel_twice():
    from ruamel.yaml import YAML

    yaml = YAML(typ="safe", pure=True)
    yaml.allow_duplicate_keys = None
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        yaml.load("a: 1\na: 2\n")


def ruamel_character():
    from ruamel.yaml import YAML

    YAML().load("a: \x01\n")


def kiwi_edit():
    from kiwisolver import Solver, Variable

    Solver().removeEditVariable(Variable("x"))


def kiwi_both():
    from kiwisolver import Solver, Variable

    solver, x = Solver(), Variable("x")
    solver.addConstraint(x == 1)
    solver.addConstraint(x == 2)


def authlib_signature():
    from authlib.jose import JsonWebSignature

    jws = JsonWebSignature(["HS256"])
    text = jws.serialize_compact({"alg": "HS256"}, b"hello", "k" * 40)
    jws.deserialize_compact(text, "o" * 40)


def authlib_logout():
    from authlib.oidc.backchannel import BackchannelLogoutSender

    class Sender(BackchannelLogoutSender):
        def get_issuer(self):
            return "https://auth.example.com"

        def get_logout_sessions(self, sub, sid):
            return [(Client(), "session")]

    try:
        Sender().send_logout(sub="me", sid="session")  # no signing key
    except ExceptionGroup as group:
        error = group.exceptions[0]
    raise error


def git_refresh():
    import git

    git.refresh("/nowhere/git")


def git_bare():
    from git import Blob, Repo

    Blob(Repo.init(tempfile.mkdtemp(), bare=True), b"\1" * 20, 0o100644, "a").abspath


def jeepney_fds():
    from jeepney.auth import Authenticator

    auth = Authenticator(enable_fds=True)
    auth.feed(b"OK 1234\r\n")
    auth.feed(b"ERROR\r\n")


def flask_files():
    from flask import Flask, request
    from flask.debughelpers import attach_enctype_error_multidict

    with Flask("app").test_request_context("/", method="POST", data={"photo": "a.png"}):
        attach_enctype_error_multidict(request._get_current_object())
        request.files["photo"]


def flask_apps():
    from flask import Flask
    from flask.cli import find_best_app

    module = types.ModuleType("site_app")
    module.one, module.two = Flask("one"), Flask("two")
    find_best_app(module)


def jsonpatch_path():
    import jsonpatch

    jsonpatch.JsonPatch([{"op": "add", "value": 1}])


def execnet_end():
    import execnet
    from execnet.gateway_base import Message

    gateway = execnet.makegateway()
    Message(Message.GATEWAY_TERMINATE).received(gateway)


def docutils_group():
    from docutils.utils.math.latex2mathml import tex_group

    tex_group("{a")


CASES = {
    "babel.messages.pofile.PoFileError": ("babel/messages/pofile.py:377", babel_po),
    "babel.units.UnknownUnitError": ("babel/units.py:55", babel_unit),
    "google.genai._interactions.APIError": ("google/genai/_interactions_errors.py:82", lambda: genai_status(302)),
    "google.genai._interactions.ConflictError": ("google/genai/_interactions_errors.py:80", lambda: genai_status(409)),
    "google.genai._gaos.errors.deleteinteraction.DeleteInteractionClientError": ("google/genai/_gaos/interactions.py:792, constructor", genai_delete),
    "google.genai._interactions_errors.APIWebSocketError": ("google/genai/_interactions_websocket.py:53", genai_socket),
    "msal.oauth2cli.oidc.IdTokenIssuerError": ("msal/oauth2cli/oidc.py:130", lambda: msal_token(issuer="https://b.example.com")),
    "msal.oauth2cli.oidc.IdTokenAudienceError": ("msal/oauth2cli/oidc.py:141", lambda: msal_token(client_id="other")),
    "mako.exceptions.SyntaxException": ("mako/lexer.py:125", mako_open),
    "googleapiclient.errors.UnexpectedBodyError": ("googleapiclient/http.py:1878", google_body),
    "googleapiclient._universe.APICoreVersionError": ("googleapiclient/_universe.py:97, constructor (needs an old google-api-core)", google_core),
    # Both classes of httplib2 cannot be built: every site gives one argument, the constructor needs three, so a
    # TypeError comes out instead (574 and 577; 650, 655 and 660). They stay in and are no success.
    "httplib2.error.UnimplementedDigestAuthOptionError": ("httplib2/__init__.py:574", lambda: httplib2_auth("DigestAuthentication", 'Digest realm="r", nonce="n", qop="auth-int"')),
    "httplib2.error.UnimplementedHmacDigestAuthOptionError": ("httplib2/__init__.py:650", lambda: httplib2_auth("HmacDigestAuthentication", 'HMACDigest realm="r"')),
    "alembic.script.revision.RangeNotAncestorError": ("alembic/script/revision.py:1415", alembic_range),
    "langchain.agents.middleware.model_call_limit.ModelCallLimitExceededError": ("langchain/agents/middleware/model_call_limit.py:195", langchain_limit),
    "tornado.simple_httpclient.HTTPTimeoutError": ("tornado/simple_httpclient.py:241", tornado_timeout),
    "tornado.simple_httpclient.HTTPStreamClosedError": ("tornado/simple_httpclient.py:553, constructor", tornado_closed),
    "tornado.http1connection._QuietException": ("tornado/http1connection.py:94", tornado_quiet),
    "tornado.iostream.StreamClosedError": ("tornado/http1connection.py:515, constructor", tornado_stream),
    "tornado.httpclient.HTTPClientError": ("tornado/httpclient.py:665", tornado_404),
    # transforms.py:116 is skipped: it reads self.__class__.name, which these classes do not have.
    "sympy.integrals.transforms.IntegralTransformError": ("sympy/integrals/transforms.py:198", sympy_transform),
    "sympy.physics.vector.vector.VectorTypeError": ("sympy/physics/vector/frame.py:1575", sympy_vector),
    # tensor.py:1076 is skipped: it makes the warning and drops it.
    "sympy.utilities.exceptions.SymPyDeprecationWarning": ("sympy/utilities/exceptions.py:204", sympy_deprecated),
    "sympy.holonomic.holonomicerrors.NotHyperSeriesError": ("sympy/holonomic/holonomic.py:1902", sympy_series),
    "sympy.core.facts.InconsistentAssumptions": ("sympy/core/facts.py:591", sympy_facts),
    "OpenSSL.crypto.X509StoreContextError": ("OpenSSL/crypto.py:1572", openssl_context),
    "h2.exceptions.InvalidSettingsValueError": ("h2/settings.py:149", h2_settings),
    "h2.exceptions.InvalidBodyLengthError": ("h2/stream.py:1406, constructor", h2_length),
    "sklearn.exceptions.InconsistentVersionWarning": ("sklearn/base.py:526", sklearn_version),
    "sklearn.externals._arff.BadDataFormat": ("sklearn/externals/_arff.py:466", lambda: arff("@RELATION r\n@ATTRIBUTE a NUMERIC\n@DATA\n{5 1}\n")),
    "sklearn.externals._arff.BadRelationFormat": ("sklearn/externals/_arff.py:708", lambda: arff("@RELATION a b\n@DATA\n")),
    "gunicorn.http.errors.ChunkMissingTerminator": ("gunicorn/http/body.py:89", gunicorn_chunk),
    "gunicorn.errors.HaltServer": ("gunicorn/arbiter.py:683, constructor", gunicorn_halt),
    "playwright._impl._errors.TargetClosedError": ("playwright/_impl/_greenlets.py:66", playwright_closed),
    "playwright._impl._errors.Error": ("playwright/_impl/_driver.py:35, constructor", playwright_node),
    "executing.executing.NotOneValueFound": ("executing/executing.py:96", executing_only),
    "ruamel.yaml.constructor.DuplicateKeyFutureWarning": ("ruamel/yaml/constructor.py:279", ruamel_twice),
    "ruamel.yaml.reader.ReaderError": ("ruamel/yaml/reader.py:221", ruamel_character),
    "kiwisolver.exceptions.UnknownEditVariable": ("kiwisolver/_cext, Solver.removeEditVariable", kiwi_edit),
    "kiwisolver.exceptions.UnsatisfiableConstraint": ("kiwisolver/_cext, Solver.addConstraint", kiwi_both),
    "authlib.jose.errors.BadSignatureError": ("authlib/jose/rfc7515/jws.py:119", authlib_signature),
    "authlib.oidc.backchannel.errors.LogoutTokenError": ("authlib/oidc/backchannel/sender.py:158", authlib_logout),
    "git.exc.GitCommandNotFound": ("git/cmd.py:953", git_refresh),
    "git.exc.WorkTreeRepositoryUnsupported": ("git/objects/base.py:309", git_bare),
    "jeepney.auth.FDNegotiationError": ("jeepney/auth.py:113", jeepney_fds),
    "flask.debughelpers.DebugFilesKeyError": ("flask/debughelpers.py:98", flask_files),
    "flask.cli.NoAppException": ("flask/cli.py:60", flask_apps),
    "jsonpatch.InvalidJsonPatch": ("jsonpatch.py:467", jsonpatch_path),
    "execnet.gateway_base.GatewayReceivedTerminate": ("execnet/gateway_base.py:615", execnet_end),
    "docutils.utils.math.MathError": ("docutils/utils/math/latex2mathml.py:455", docutils_group),
}
