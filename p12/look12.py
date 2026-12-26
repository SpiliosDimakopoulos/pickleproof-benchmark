"""Reads the tests of possible suites, without running or installing anything, and prints how many exceptions they expect.

    python p12/look12.py

One line for each project: classes of its own (not builtin) named in pytest.raises or assertRaises, the places where they are, the test files, the newest tags.
"""

import ast
import builtins
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPOS = """
encode/httpx encode/starlette encode/uvicorn encode/databases encode/typesystem python-attrs/cattrs lidatong/dataclasses-json Fatal1ty/aiofile konradhalas/dacite pallets-eco/blinker pallets/click pallets/jinja pallets/markupsafe
aio-libs/aiohttp aio-libs/multidict aio-libs/aiopg aio-libs/aiomysql aio-libs/async-timeout aio-libs/aiozipkin agronholm/anyio agronholm/apscheduler agronholm/exceptiongroup agronholm/asphalt agronholm/cbor2 samuelcolvin/arq samuelcolvin/watchfiles
python-jsonschema/jsonschema python-jsonschema/referencing python-openapi/openapi-spec-validator python-openapi/openapi-core p1c2u/jsonschema-path marshmallow-code/marshmallow marshmallow-code/flask-smorest alecthomas/injector
zopefoundation/zope.interface zopefoundation/zope.configuration zopefoundation/zope.testing zopefoundation/RestrictedPython zopefoundation/BTrees Pylons/venusian Pylons/waitress Pylons/translationstring Pylons/hupper Pylons/plaster
jazzband/tablib jazzband/prettytable jazzband/pip-tools jazzband/django-model-utils jazzband/icalevents jazzband/contextlib2 pypa/packaging pypa/build pypa/wheel pypa/installer pypa/hatch pypa/distlib pypa/flit pypa/pyproject-hooks pypa/setuptools pypa/twine pypa/gh-action-pypi-publish pypa/readme_renderer
sdispater/tomlkit hukkin/tomli hukkin/mdformat uiri/toml python-lsp/python-lsp-jsonrpc openlawlibrary/pygls microsoft/debugpy davidhalter/parso davidhalter/jedi Instagram/LibCST psf/black PyCQA/isort PyCQA/bandit PyCQA/pyflakes PyCQA/redbaron asottile/pyupgrade asottile/reorder-python-imports pre-commit/pre-commit pre-commit/identify
paramiko/paramiko fabric/invoke fabric/fabric ronf/asyncssh warner/magic-wormhole warner/python-ecdsa pyca/pynacl pyca/service-identity python-hyper/h2 python-hyper/hpack python-hyper/h11 python-hyper/wsproto python-hyper/rfc3986 python-hyper/priority python-hyper/hyperframe python-websockets/websockets websocket-client/websocket-client
miguelgrinberg/python-socketio miguelgrinberg/python-engineio miguelgrinberg/microdot redis/redis-py andymccurdy/redis-py dpkp/kafka-python Kludex/python-multipart Kludex/starlette scrapy/itemloaders scrapy/itemadapter scrapy/queuelib scrapy/protego scrapy/cssselect
jpadilla/pyjwt mpdavis/python-jose authlib/authlib oauthlib/oauthlib requests/requests-oauthlib latchset/jwcrypto wbond/oscrypto wbond/certvalidator etingof/pyasn1 pyasn1/pyasn1 etingof/pysnmp
simplistix/testfixtures simplistix/configurator simplistix/mush HypothesisWorks/hypothesis getsentry/responses kevin1024/vcrpy spulec/freezegun wolever/parameterized seddonym/import-linter seddonym/grimp nedbat/coveragepy
pyinvoke/invoke google/python-fire google/pytype google/pasta google/python-cloud-ndb google/textfsm google/etils google/ml-collections google/jsonnet abseil/abseil-py
rthalley/dnspython secdev/scapy kbandla/dpkt mitsuhiko/minijinja HBNetwork/python-decouple hylang/hy pyparsing/pyparsing dabeaz/ply dabeaz/sly igordejanovic/parglare neogeny/TatSu jszheng/py3antlr4book PyCQA/pycodestyle lark-parser/lark
python-pillow/Pillow mu-editor/mu dateutil/dateutil arrow-py/arrow collective/icalendar kjd/idna cdgriffith/puremagic ahupp/python-magic mattjj/autodidact pyutils/line_profiler
sybrenstuvel/python-rsa Legrandin/pycryptodome certbot/josepy tarekziade/boom ansible/ansible-runner ansible/molecule saltstack/pepper simple-salesforce/simple-salesforce python-gitlab/python-gitlab PyGithub/PyGithub sigmavirus24/github3.py pycontribs/jira python-caldav/caldav
googleapis/proto-plus-python googleapis/python-api-core grpc/grpc-python danielgtaylor/python-betterproto protocolbuffers/upb msgpack/msgpack-python jcrist/msgspec ijl/orjson nkanaev/bert construct/construct Rapptz/discord.py aiogram/aiogram LonamiWebs/Telethon
dry-python/classes proofit404/dependencies roman-right/beanie coleifer/huey coleifer/walrus rq/rq rq/rq-scheduler closeio/tasktiger Bogdanp/molten Bogdanp/apistar bakwc/PySyncObj SimpleITK/SimpleITK jmespath/jmespath.py kennethreitz/records h2non/jsonpath-ng h2non/filetype.py
pyeve/eve pyeve/cerberus rspivak/slimit burnash/gspread jookies/txamqp pika/pika celery/kombu celery/vine celery/billiard celery/py-amqp mosquito/aio-pika mosquito/aiormq eclipse/paho.mqtt.python sbtinstruments/aiomqtt
sympy/mpmath mpmath/mpmath sympy/sympy lebigot/uncertainties hgrecco/pint-pandas hgrecco/pyvisa pyvisa/pyvisa pyvisa/pyvisa-py pyserial/pyserial hbldh/bleak pyusb/pyusb python-lz4/python-lz4 andrix/python-snappy
simpleidserver/pysaml2 cloudtools/troposphere boto/botocore boto/boto3 boto/s3transfer awslabs/aws-lambda-powertools-python aws/chalice jschneier/django-storages ethereum/eth-account ethereum/eth-abi ethereum/py-evm ethereum/py-trie ethereum/py_ecc ethereum/pyrlp ethereum/hexbytes ethereum/web3.py ApeWorX/ape
""".split()
DIRS = {"test", "tests", "testing"}


def git(*arguments, seconds=90):
    return subprocess.run(["git", *map(str, arguments)], capture_output=True, text=True, timeout=seconds).stdout


def named(call):
    function = call.func
    name = getattr(function, "attr", getattr(function, "id", ""))
    if name not in ("raises", "assertRaises", "assertRaisesRegex") or not call.args:
        return []
    first = call.args[0]
    for one in first.elts if isinstance(first, ast.Tuple) else [first]:
        text = getattr(one, "attr", getattr(one, "id", None))
        if text and text[0].isupper() and not hasattr(builtins, text):
            yield name == "raises", text


def look(repo):
    try:
        with tempfile.TemporaryDirectory() as folder:
            url = f"https://x:x@github.com/{repo}"  # so that a wrong name fails and does not ask
            git("clone", "-q", "--depth", "1", url, folder)
            tags = [line.rpartition("refs/tags/")[2] for line in git("ls-remote", "--tags", "--refs", "--sort=-v:refname", url).splitlines()][:4]
            raises, asserts, files = [], [], 0
            for path in Path(folder).rglob("*.py"):
                if "test" not in path.name and not DIRS & set(path.relative_to(folder).parts):
                    continue
                files += 1
                try:
                    tree = ast.parse(path.read_text("utf-8"))
                except (SyntaxError, ValueError):
                    continue
                for call in (n for n in ast.walk(tree) if isinstance(n, ast.Call)):
                    for modern, text in named(call):
                        (raises if modern else asserts).append(text)
            return f"{repo}: raises {len(set(raises))} classes {len(raises)} places, assertRaises {len(set(asserts))} {len(asserts)}, files {files}, {' '.join(tags)}", len(set(raises + asserts))
    except Exception as err:
        return f"{repo}: {type(err).__name__}", -1


if __name__ == "__main__":
    with ThreadPoolExecutor(12) as pool:
        for line, _ in sorted(pool.map(look, sorted(set(REPOS))), key=lambda pair: -pair[1]):
            print("LOOK", line)
    sys.exit(0)
