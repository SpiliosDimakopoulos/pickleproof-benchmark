"""Reads the tests of possible suites, without running or installing anything, and prints how many exceptions they expect.

    python p15/look15.py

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
python-trio/trio agronholm/anyio agronholm/apscheduler agronholm/cbor2 agronholm/typeguard agronholm/sqlacodegen python-websockets/websockets aaugustin/websockets miguelgrinberg/python-socketio miguelgrinberg/python-engineio Pylons/pyramid Pylons/webob
Pylons/colander Pylons/deform Pylons/waitress zopefoundation/zope.interface zopefoundation/zope.configuration zopefoundation/zope.schema zopefoundation/RestrictedPython zopefoundation/transaction zopefoundation/persistent zopefoundation/zope.component plone/plone.api sqlalchemy/alembic
sqlalchemy/mako sqlalchemy/dogpile.cache coleifer/peewee tortoise/tortoise-orm piccolo-orm/piccolo wtforms/wtforms lepture/authlib oauthlib/oauthlib jpadilla/pyjwt mpdavis/python-jose latchset/jwcrypto python-hyper/h2
python-hyper/hpack python-hyper/wsproto lark-parser/lark pyparsing/pyparsing pyasn1/pyasn1 etingof/pysnmp secdev/scapy rthalley/dnspython sdispater/pendulum arrow-py/arrow python-jsonschema/jsonschema python-jsonschema/referencing
pyeve/cerberus pyeve/eve alecthomas/voluptuous keleshev/schema schematics/schematics dfm/emcee lidatong/dataclasses-json Fatal1ty/mashumaro lincolnloop/python-qrcode konradhalas/dacite yukinarit/pyserde omry/omegaconf
facebookresearch/hydra dynaconf/dynaconf theskumar/python-dotenv pallets/click pallets/jinja pallets/werkzeug pallets/itsdangerous falconry/falcon bottlepy/bottle sanic-org/sanic tornadoweb/tornado litestar-org/litestar
starlette/starlette encode/starlette encode/django-rest-framework vitalik/django-ninja graphql-python/gql graphql-python/graphql-core strawberry-graphql/strawberry nephila/giturlparse gitpython-developers/GitPython jelmer/dulwich PyGithub/PyGithub python-gitlab/python-gitlab
pycontribs/jira atlassian-api/atlassian-python-api gorakhargosh/watchdog celery/kombu celery/billiard celery/py-amqp celery/vine rq/rq coleifer/huey procrastinate-org/procrastinate taskiq-python/taskiq mosquito/aio-pika
pika/pika dpkp/kafka-python aio-libs/aiokafka ag2ai/faststream redis/redis-py memcached/pymemcache pinterest/pymemcache psycopg/psycopg PyMySQL/PyMySQL MagicStack/asyncpg jazzband/tablib jazzband/pip-tools
jazzband/django-redis jazzband/django-model-utils jazzband/prettytable kayak/pypika tobymao/sqlglot sqlfluff/sqlfluff dbt-labs/dbt-core dbt-labs/dbt-common ibis-project/ibis ronf/asyncssh fabric/fabric pyinvoke/invoke
ansible-community/molecule ansible/ansible-runner ansible/receptor ktbyers/netmiko napalm-automation/napalm carlmontanari/scrapli netbox-community/pynetbox nornir-automation/nornir Juniper/py-junos-eznc ncclient/ncclient getpelican/pelican mkdocs/mkdocs
squidfunk/mkdocs-material copier-org/copier cookiecutter/cookiecutter nedbat/coveragepy HypothesisWorks/hypothesis pytest-dev/pluggy pytest-dev/pytest-asyncio pytest-dev/pytest-xdist tox-dev/tox wntrblm/nox pypa/packaging pypa/pip
pypa/setuptools pypa/twine pypa/build pypa/hatch pypa/flit pypa/pyproject-hooks pypa/gh-action-pypi-publish beancount/beancount beancount/fava beetbox/beets beetbox/mediafile quodlibet/mutagen
mopidy/mopidy python-mpd/python-mpd2 mido/mido borgbackup/borg borgbackup/borgmatic certbot/certbot letsencrypt/boulder mitmproxy/mitmproxy kivy/kivy kivy/python-for-android kivy/buildozer matrix-org/synapse
matrix-nio/matrix-nio python-telegram-bot/python-telegram-bot aiogram/aiogram LonamiWebs/Telethon Rapptz/discord.py slixmpp/slixmpp irmen/Pyro5 datalad/datalad iterative/dvc treeverse/dvc-data treeverse/dvc iterative/dvc-objects
snakemake/snakemake nipy/nipype common-workflow-language/cwltool common-workflow-language/schema_salad galaxyproject/planemo galaxyproject/gxformat2 bioconda/bioconda-utils biopython/biopython pyca/pynacl pyauth/pyotp duo-labs/py_webauthn Yubico/python-fido2
Yubico/yubikey-manager aws/aws-cdk aws/chalice aws/serverless-application-model aws-cloudformation/cfn-lint aws-cloudformation/cloudformation-cli getmoto/moto localstack/localstack aws/aws-encryption-sdk-python aws/aws-dynamodb-encryption-python googleapis/python-api-core googleapis/python-storage
googleapis/google-api-python-client Azure/azure-cli Azure/msrest-for-python AzureAD/microsoft-authentication-library-for-python wal-g/wal-g zalando/patroni zalando/connexion spec-first/connexion python-openapi/openapi-core python-openapi/openapi-spec-validator mesonbuild/meson scikit-build/scikit-build-core
scikit-build/scikit-build conda/conda-package-handling prefix-dev/rattler-build pyodide/pyodide-build beeware/briefcase beeware/toga nuitka/nuitka pyinstaller/pyinstaller cython/cython pybind/pybind11 python-cffi/cffi davidhalter/parso
davidhalter/jedi Instagram/LibCST Instagram/Fixit ethereum/web3.py ethereum/eth-abi ethereum/hexbytes ethereum/eth-typing ethereum/py-solc-x ApeWorX/py-solc-x trailofbits/manticore crytic/slither crytic/crytic-compile
bitcoinlib/bitcoinlib petertodd/python-bitcoinlib spesmilo/electrum richardkiss/pycoin obspy/obspy astropy/astropy astropy/astroquery sunpy/sunpy poliastro/poliastro sympy/sympy pytransitions/transitions fgmacedo/python-statemachine
pyqtgraph/pyqtgraph hgrecco/pint hgrecco/pyvisa pyvisa/pyvisa-py lebigot/uncertainties unionai-oss/pandera pandera-dev/pandera great-expectations/great_expectations frictionlessdata/datapackage-py simpleeval/simpleeval danthedeckie/simpleeval asteval/asteval
lmfit/asteval pyupio/dparse sarugaku/resolvelib sarugaku/requirementslib madmaze/pytesseract mammoth/mammoth py-pdf/pypdf pdfminer/pdfminer.six pikepdf/pikepdf python-openxml/python-docx jmcnamara/XlsxWriter openstack/oslo.service
openstack/oslo.db openstack/oslo.concurrency openstack/oslo.serialization openstack/oslo.versionedobjects openstack/python-keystoneclient openstack/python-cinderclient openstack/python-swiftclient openstack/python-heatclient openstack/python-ironicclient openstack/tooz openstack/automaton openstack/osc-lib
openstack/ironic-python-agent openstack/octavia-lib openstack/os-brick openstack/os-vif openstack/neutron-lib openstack/swift openstack/heat-translator openstack/tosca-parser openstack/keystonemiddleware openstack/diskimage-builder openstack/reno canonical/snapcraft
canonical/rockcraft canonical/craft-application canonical/craft-providers canonical/craft-store canonical/craft-archives canonical/craft-grammar canonical/pebble canonical/cloudinstall canonical/ubuntu-pro-client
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
