"""The by-hand draw: how each drawn class is raised with the library's own arguments.

One entry per class of drawn.json: the raise site, and a function that reaches it, or that gives the
constructor what the site gives it ("constructor"). Sites skipped before it are noted. None: the
library never raises it, which by the protocol is no success. Written from reading the sources,
committed before any of them went through a pool.
"""

import asyncio
import io
import os
import tempfile


def pip_egg():
    from pip._internal.models.link import Link

    Link("git+https://example.com/repo.git#egg=demo>=1.0")._egg_fragment()


def pip_metadata():
    from pip._internal.exceptions import MetadataGenerationFailed

    raise MetadataGenerationFailed(package_details="demo==1.0 from file:///tmp/demo-1.0.tar.gz")


def tomlkit_char():
    import tomlkit

    tomlkit.value("true x")


def tomlkit_internal():
    from tomlkit.items import StringType
    from tomlkit.parser import Parser

    Parser("a")._parse_string(StringType.SLB)


def werkzeug_map():
    from werkzeug.routing import Map, Rule

    return Map([Rule("/a/", endpoint="a")])


def werkzeug_path():
    rules = werkzeug_map()
    rules.update()
    rules._matcher.match("", "/a", "GET", False)


def werkzeug_redirect():
    werkzeug_map().bind("example.com").match("/a")


def mcp_token():
    from mcp.server.auth.provider import TokenError

    raise TokenError(
        error="unsupported_grant_type",
        error_description="The JWT bearer grant is not supported by this authorization server",
    )


def defusedxml_external():
    from defusedxml.ElementTree import fromstring

    text = '<!DOCTYPE r [<!ENTITY e SYSTEM "http://example.com/e">]><r>&e;</r>'
    fromstring(text, forbid_dtd=False, forbid_entities=False, forbid_external=True)


def anyio_read():
    import anyio
    from anyio.streams.buffered import BufferedByteReceiveStream

    async def read():
        send, receive = anyio.create_memory_object_stream(1)
        await send.send(b"ab")
        await send.aclose()
        async with receive:
            await BufferedByteReceiveStream(receive).receive_exactly(4)

    anyio.run(read)


def dns_transfer():
    import dns.rcode
    import dns.xfr

    raise dns.xfr.TransferError(dns.rcode.REFUSED)


def fonttools_overflow():
    from fontTools.feaLib.location import FeatureLibLocation
    from fontTools.otlLib.error import OpenTypeLibError

    raise OpenTypeLibError("All candidates overflowed", FeatureLibLocation("features.fea", 3, 1))


def oauth2_updated():
    from oauthlib.oauth2.rfc6749.tokens import OAuth2Token
    from requests_oauthlib.oauth2_session import TokenUpdated

    raise TokenUpdated(OAuth2Token({"access_token": "a", "token_type": "Bearer", "expires_in": 60}))


def oauth1_denied():
    import requests
    from requests_oauthlib.oauth1_session import TokenRequestDenied

    r = requests.Response()
    r.status_code, r._content, r.url = 401, b"denied", "https://example.com/token"
    error = "Token request failed with code %s, response was '%s'."
    raise TokenRequestDenied(error % (r.status_code, r.text), r)


def urllib3_headers():
    import http.client

    from urllib3.util.response import assert_header_parsing

    assert_header_parsing(http.client.parse_headers(io.BytesIO(b"A: b\r\nno colon here\r\nC: d\r\n\r\n")))


def s3_exceeded():
    from s3transfer.bandwidth import RequestExceededException

    raise RequestExceededException(requested_amt=262144, retry_time=0.25)


def httpx2_not_read():
    import httpx2

    httpx2.Response(200, content=iter([b"a"])).content  # noqa: B018


def boto3_and():
    from boto3.dynamodb.conditions import Attr

    Attr("a").eq(1) & 5  # noqa: B018


def redis_cluster():
    from redis.asyncio.cluster import ClusterNode
    from redis.exceptions import ClusterError

    e = ClusterError("TTL exhausted.")
    e.connection = ClusterNode("127.0.0.1", 7000)
    raise e


def redis_timeout():
    from redis.exceptions import TimeoutError

    raise TimeoutError("Timeout reading from socket")


def sqlalchemy_async():
    from sqlalchemy.ext.asyncio import create_async_engine

    create_async_engine("postgresql+asyncpg://localhost/x", server_side_cursors=True)


def sqlalchemy_asyncpg():
    import asyncpg
    from sqlalchemy.dialects.postgresql import asyncpg as dialect

    error = asyncpg.exceptions.ConnectionDoesNotExistError("connection was closed")
    dbapi = dialect.AsyncAdapt_asyncpg_dbapi(asyncpg)
    dialect.AsyncAdapt_asyncpg_connection._handle_exception_no_connection(dbapi, error)


def httpx2_protocol():
    import httpx2

    def answer(request):
        return httpx2.Response(302, headers={"Location": "https://exa mple:x/"})

    with httpx2.Client(transport=httpx2.MockTransport(answer), follow_redirects=True) as client:
        client.get("https://example.com/")


def h11_error():
    import h11

    connection = h11.Connection(h11.CLIENT)
    connection.send_failed()
    connection.send(h11.EndOfMessage())


def referencing_unknown():
    import referencing

    referencing.Resource.from_contents(True)


def referencing_pointer():
    from referencing import Registry
    from referencing.jsonschema import DRAFT202012

    DRAFT202012.create_resource({"a": {}}).pointer("/b", resolver=Registry().resolver())


def dns_nxdomain():
    import dns.e164
    import dns.message
    import dns.resolver

    class Resolver:
        def resolve(self, qname, rdtype):  # the raise of dns/resolver.py:759
            answer = dns.message.make_response(dns.message.make_query(qname, rdtype))
            raise dns.resolver.NXDOMAIN(qnames=[qname], responses={qname: answer})

    dns.e164.query("16505551212", ["e164.arpa."], resolver=Resolver())


def coverage_nocode():
    from coverage.execfile import make_code_from_pyc

    make_code_from_pyc("missing.pyc")


def pyasn1_short():
    from pyasn1.codec.ber import decoder

    decoder.decode(b"\x06\x02\x2a\x81")


def yaml_parser():
    import yaml

    yaml.safe_load("%YAML 1.1\nfoo")


def yaml_reader():
    import yaml

    yaml.safe_load("a: \x01")


def google_missing():
    import google.auth

    google.auth.load_credentials_from_file("missing.json")


def lxml_result():
    from lxml import etree

    raise etree._TargetParserResult(["start r", "end r"])


def packaging_required():
    from packaging.pylock import _get_required

    _get_required({}, str, "created-by")


def fastapi_body():
    from fastapi import HTTPException

    raise HTTPException(status_code=400, detail="There was an error parsing the body")


def pytest_lookup():
    import builtins

    import pytest

    text = (
        "import builtins\n"
        "def test_it(request):\n"
        "    try:\n"
        "        request.raiseerror('no such thing')\n"
        "    except LookupError as error:\n"
        "        builtins.kept_error = error\n"
    )
    folder = tempfile.mkdtemp()
    path = os.path.join(folder, "test_lookup_case.py")
    with open(path, "w", encoding="utf-8") as file:
        file.write(text)
    pytest.main(["-q", "-p", "no:cacheprovider", "--rootdir", folder, path])
    raise builtins.kept_error


def filelock_pending():
    import functools

    from filelock._core import ReleasePendingError
    from filelock._soft._strict._lock import StrictSoftFileLock
    from filelock._soft._strict._release import StrictRelease

    lock = StrictSoftFileLock(os.path.join(tempfile.mkdtemp(), "a.lock"))
    state, pending = lock._context, StrictRelease()
    msg = f"release of {state.lock_file!r} is still pending"
    raise ReleasePendingError(msg, functools.partial(lock._observe_release, state, pending))


def pyparsing_recursive():
    from pyparsing import Forward, Literal

    expr = Forward()
    expr <<= expr + Literal("x")
    expr._checkRecursion([])


CASES = {
    "pip._internal.exceptions.InvalidEggFragment": ("models/link.py:526", pip_egg),
    "tomlkit.exceptions.UnexpectedCharError": ("api.py:315", tomlkit_char),
    "pip._internal.exceptions.MetadataGenerationFailed": (
        "operations/build/metadata.py:36, constructor", pip_metadata),
    "aiohttp.web_exceptions.HTTPBadGateway": ("never raised by aiohttp, for its users", None),
    "aiohttp.web_exceptions.HTTPGatewayTimeout": ("never raised by aiohttp, for its users", None),
    "werkzeug.routing.exceptions.RequestPath": ("routing/matcher.py:172", werkzeug_path),
    "mcp.server.auth.provider.AuthorizeError": ("never raised by mcp, only caught", None),
    "defusedxml.common.ExternalReferenceForbidden": ("ElementTree.py:131", defusedxml_external),
    "tomlkit.exceptions.InternalParserError": ("parser.py:874", tomlkit_internal),
    "anyio.IncompleteRead": ("streams/buffered.py:121", anyio_read),
    "dns.xfr.TransferError": ("xfr.py:139, constructor", dns_transfer),
    "fontTools.otlLib.error.OpenTypeLibError": (
        "otlLib/builder.py:479, constructor; 262 is a log message, not a raise", fonttools_overflow),
    "requests_oauthlib.oauth2_session.TokenUpdated": (
        "oauth2_session.py:559, constructor", oauth2_updated),
    "requests_oauthlib.oauth1_session.TokenRequestDenied": (
        "oauth1_session.py:364, constructor", oauth1_denied),
    "urllib3.exceptions.HeaderParsingError": ("util/response.py:88", urllib3_headers),
    "mcp.server.auth.provider.TokenError": ("server/auth/provider.py:368, constructor", mcp_token),
    "s3transfer.bandwidth.RequestExceededException": ("bandwidth.py:296, constructor", s3_exceeded),
    "httpx2.ResponseNotRead": ("_models.py:658", httpx2_not_read),
    "boto3.exceptions.DynamoDBOperationNotSupportedError": ("dynamodb/conditions.py:51", boto3_and),
    "werkzeug.routing.exceptions.RequestRedirect": ("routing/map.py:609", werkzeug_redirect),
    "redis.exceptions.ClusterError": ("asyncio/cluster.py:2341, constructor", redis_cluster),
    "sqlalchemy.ext.asyncio.exc.AsyncMethodRequired": (
        "ext/asyncio/engine.py:105, needs greenlet", sqlalchemy_async),
    "httpx2.RemoteProtocolError": ("_client.py:512", httpx2_protocol),
    "h11._util.LocalProtocolError": ("_connection.py:553", h11_error),
    "redis.exceptions.TimeoutError": ("_parsers/hiredis.py:225, constructor", redis_timeout),
    "referencing.exceptions.CannotDetermineSpecification": ("_core.py:46", referencing_unknown),
    "dns.resolver.NXDOMAIN": ("e164.py, `raise e_nx`", dns_nxdomain),
    "coverage.exceptions.NoCode": ("execfile.py:312", coverage_nocode),
    "pyasn1.error.SubstrateUnderrunError": ("codec/ber/decoder.py:476", pyasn1_short),
    "yaml.parser.ParserError": ("parser.py:171", yaml_parser),
    "sqlalchemy.dialects.postgresql.asyncpg.AsyncAdapt_asyncpg_dbapi.OperationalError": (
        "dialects/postgresql/asyncpg.py:855, needs asyncpg", sqlalchemy_asyncpg),
    "google.auth.exceptions.DefaultCredentialsError": ("_default.py:178", google_missing),
    "lxml.etree._TargetParserResult": ("parsertarget.pxi:180, constructor", lxml_result),
    "packaging.pylock._PylockRequiredKeyError": ("pylock.py:143", packaging_required),
    "yaml.reader.ReaderError": ("reader.py:143", yaml_reader),
    "referencing.exceptions.PointerToNowhere": ("_core.py:278", referencing_pointer),
    "fastapi.exceptions.HTTPException": (
        "routing.py:520, constructor; exceptions.py:40 is a docstring", fastapi_body),
    "_pytest.fixtures.FixtureLookupError": ("fixtures.py:663, live request", pytest_lookup),
    "filelock._core._errors.ReleasePendingError": (
        "_soft/_strict/_release.py:211, constructor (the site is Windows only)", filelock_pending),
    "pyparsing.exceptions.RecursiveGrammarException": ("core.py:5246", pyparsing_recursive),
}  # fmt: skip


def raised(name):
    """The exception as the library made it, or a LookupError."""
    try:
        CASES[name][1]()
    except BaseException as error:
        found = f"{type(error).__module__}.{type(error).__qualname__}"
        # Some packages show a class under a public name: compare the last part and the package.
        if (found.rpartition(".")[2], found.partition(".")[0]) == (
            name.rpartition(".")[2],
            name.partition(".")[0],
        ):
            return error
        raise LookupError(f"got {found}: {error}"[:200]) from None
    raise LookupError("nothing was raised")


def prepare(name, how, fix_on, fix_kind):
    """Takes the place of a1_pool.prepare, in the worker."""
    import a1_pool

    a1_pool.kept.clear()
    try:
        error = raised(name)
    except BaseException as problem:
        return "not built", f"{type(problem).__name__}: {problem}"[:200]
    a1_pool.kept.append(error)
    return "built", a1_pool.describe(error)


def says(name):
    """What the check of the tool says about the same live exception. Beside the marks."""
    from pickleproof._check import check

    result = check(raised(name))
    return result.outcome, f"{result.error_type}: {result.error}"[:200]
