"""Reads the tests of possible suites, without running or installing anything, and prints how many exceptions they expect.

    python p11/look11.py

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
reagento/adaptix mewwts/addict aio-libs/aiocache wyfo/apischema mirumee/ariadne textX/Arpeggio django/asgiref wbond/asn1crypto lmfit/asteval
aio-libs/async-lru python-babel/babel litl/backoff beancount/beancount BeanieODM/beanie danielgtaylor/python-betterproto mozilla/bleach
tkem/cachetools ebroecker/canmatrix niklasrosenstein/python-chess Delgan/loguru datafolklabs/cement niklasf/python-chess openstack/cliff
beetbox/confuse python-consul/python-consul simonw/datasette HBNetwork/python-decouple Pylons/deform gabrielfalcao/desert reagento/dishka
pydoit/doit theskumar/python-dotenv Bogdanp/dramatiq itamarst/eliot ethereum/eth-utils ethereum/eth-keys hynek/environ-config ecederstrand/exchangelib
harlowja/fasteners flasgger/flasgger maxcountryman/flask-login wtforms/flask-wtf formencode/formencode frictionlessdata/framework jaraco/jaraco.functools
Suor/funcy jazzband/geojson google/gin-config isislovecruft/python-gnupg tkrajina/gpxpy graphql-python/graphene ets-labs/python-dependency-injector
ivankorobkov/python-inject johnpaulett/python-hl7 vacanza/holidays python-hyper/hyperlink mjs/imapclient MagicStack/immutables chaimleib/intervaltree
aio-libs/janus stefankoegl/python-json-pointer gazpachoking/jsonref ramonhagenaars/jsons maldoinc/wireup meadsteve/lagom hynek/svcs
executablebooks/mdformat mido/mido lepture/mistune trezor/python-mnemonic py-moneyed/py-moneyed MongoEngine/mongoengine wolph/python-progressbar mbr/mt940
nameko/nameko ncclient/ncclient nornir-automation/nornir savoirfairelinux/num2words csingley/ofxtools holoviz/param scrapy/parsel drhagen/parsita python-parsy/parsy
erocarrera/pefile Pylons/peppercorn zopefoundation/persistent petl-developers/petl SecurityInnovation/PGPy piccolo-orm/piccolo zmitchell/picobox tomerfiliba/plumbum
ponyorm/pony AlexandreDecan/portion bobbyhadz/punq danielfm/pybreaker pycountry/pycountry dgilland/pydash chimpler/pyhocon ecordell/pymacaroons pynamodb/PynamoDB
Knio/pynmea2 IdentityPython/pysaml2 danifus/pyzipper pallets/quart tmbo/questionary requests-cache/requests-cache dry-python/returns Neoteroi/rodi python-rope/rope
Qiskit/rustworkx schematics/schematics mdomke/schwifty python-semver/python-semver simpeg/simpy AlexandreDecan/sismic RaRe-Technologies/smart_open grantjenks/python-sortedcontainers
facelessuser/soupsieve arskom/spyne simonw/sqlite-utils andialbrecht/sqlparse openstack/stevedore Knio/svgwrite neogeny/TatSu google/textfsm Thriftpy/thriftpy2
Kozea/tinycss2 msiemens/tinydb john-kurkowski/tldextract zopefoundation/transaction python-trio/trustme regebro/tzlocal unytproject/unyt python-validators/validators
podio/valideer pypa/virtualenv py-vobject/vobject Pylons/webtest martinblech/xmltodict zopefoundation/ZODB zopefoundation/zope.component zopefoundation/zope.schema
dwolfhub/zxcvbn-python prometheus/client_python asottile/dead igraph/python-igraph pyrates/roll laurent-laporte-pro/deprecated agronholm/typeguard ross/ruyaml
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
        for line, _ in sorted(pool.map(look, REPOS), key=lambda pair: -pair[1]):
            print("LOOK", line)
    sys.exit(0)
