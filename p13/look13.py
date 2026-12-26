"""Reads the tests of possible suites, without running or installing anything, and prints how many exceptions they expect.

    python p12/look13.py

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
encode/httpx boto/botocore python-attrs/cattrs marshmallow-code/marshmallow marshmallow-code/flask-smorest ansible/molecule ApeWorX/ape ethereum/py-evm ethereum/eth-account ethereum/eth-utils ethereum/eth-keys agronholm/asphalt jcrist/msgspec psf/black
jd/tenacity andialbrecht/sqlparse pyca/cryptography pyca/pyopenssl pyca/bcrypt psf/requests pypa/virtualenv sphinx-doc/sphinx python/mypy graphql-python/graphene mirumee/ariadne cherrypy/cherrypy cherrypy/cheroot libgit2/pygit2 fsspec/filesystem_spec fsspec/s3fs docker/docker-py
wbond/asn1crypto jsonpickle/jsonpickle fastapi/typer pyinfra-dev/pyinfra streamlink/streamlink kurtmckee/feedparser pdm-project/pdm tkem/cachetools Bogdanp/dramatiq spotify/luigi Neoteroi/BlackSheep Tinche/aiofiles inyutin/aiohttp_retry betamaxpy/betamax python-trio/trustme python-trio/trio-websocket
googleapis/google-auth-library-python stripe/stripe-python twilio/twilio-python slackapi/python-slack-sdk slackapi/bolt-python praw-dev/praw praw-dev/prawcore spotipy-dev/spotipy vyperlang/vyper python-semver/python-semver grantjenks/python-sortedcontainers pytoolz/toolz Suor/funcy dry-python/returns rustedpy/result
mongodb/mongo-python-driver MongoEngine/mongoengine ponyorm/pony fastapi/sqlmodel frictionlessdata/frictionless-py frictionlessdata/tableschema-py stefankoegl/python-json-pointer stefankoegl/python-json-patch apiflask/apiflask python-restx/flask-restx flask-restful/flask-restful django/daphne django/asgiref django/channels
poezio/slixmpp torproject/stem twisted/klein twisted/treq scrapy/parsel Kozea/tinycss2 lepture/mistune Python-Markdown/markdown readthedocs/commonmark.py malthe/chameleon jg-rp/liquid noahmorrison/chevron
canonical/operator canonical/craft-parts canonical/craft-cli canonical/charmcraft canonical/pylxd canonical/cloud-init pulp/pulpcore ansible/ansible-lint ansible/ansible-builder ansible/ansible-navigator ansible/ansible-compat
Yelp/bravado Yelp/bravado-core Yelp/swagger_spec_validator Yelp/py_zipkin Yelp/detect-secrets Yelp/elastalert elastic/elastic-transport-python elastic/elasticsearch-py opensearch-project/opensearch-py confluentinc/confluent-kafka-python
planetlabs/planet-client-python stac-utils/pystac stac-utils/pystac-client jupyter/nbformat jupyter/nbclient jupyter/nbconvert jupyter/jupyter_client jupyter-server/jupyter_server jupyterhub/jupyterhub jupyterhub/oauthenticator ipython/traitlets nteract/papermill
conan-io/conan conda/conda conda/conda-build conda/conda-lock conda/grayskull spack/spack pantsbuild/pex linkedin/shiv python-poetry/poetry python-poetry/cleo pypa/pipenv pypa/pipx pypa/cibuildwheel pypa/auditwheel pypa/pip-audit pypa/hatch-vcs
PyCQA/pylint PyCQA/astroid PyCQA/flake8 PyCQA/pydocstyle PyCQA/docformatter tox-dev/filelock tox-dev/pyproject-api pytest-dev/pytest-django pytest-dev/pytest-bdd behave/behave robotframework/robotframework
datamodel-code-generator/datamodel-code-generator koxudaxi/datamodel-code-generator tefra/xsdata mvantellingen/python-zeep lxml/lxml tiran/defusedxml martinblech/xmltodict sissaschool/xmlschema sissaschool/elementpath SAML-Toolkits/python3-saml IdentityPython/pyFF IdentityPython/satosa IdentityPython/pyjwkest
lepture/python-jose digitalbazaar/pyld RDFLib/rdflib RDFLib/pySHACL CasperWA/voila openstack/oslo.config openstack/oslo.utils openstack/oslo.messaging openstack/oslo.policy openstack/keystoneauth openstack/openstacksdk openstack/stevedore openstack/taskflow openstack/ironic-lib openstack/python-novaclient openstack/python-glanceclient
zeromq/pyzmq saltstack/salt jaraco/keyring jaraco/path jaraco/tempora tomerfiliba-org/rpyc tomerfiliba/plumbum amoffat/sh pexpect/ptyprocess giampaolo/pyftpdlib giampaolo/psutil benoitc/gunicorn benoitc/restkit simonw/datasette simonw/llm
qiskit-community/qiskit-aer quantumlib/Cirq networkx/networkx geopy/geopy pyproj4/pyproj shapely/shapely Toblerone/fiona rasterio/rasterio Unidata/MetPy pydata/xarray pydicom/pydicom pydicom/pynetdicom hl7apy/hl7apy nazrulworld/fhir.resources johnpaulett/python-hl7 beda-software/fhir-py
python-babel/babel python-babel/flask-babel projectfluent/python-fluent daviddrysdale/python-phonenumbers arthurdejong/python-stdnum mdomke/schwifty SmileyChris/django-countries carltongibson/django-filter jazzband/djangorestframework-simplejwt jazzband/django-oauth-toolkit jazzband/dj-database-url jazzband/geojson jazzband/pathlib2 jazzband/python-geojson
juju/python-libjuju tailhook/injections ets-labs/python-dependency-injector ivankorobkov/python-inject google/pinject tobgu/pyrsistent eigenein/protobuf nats-io/nats.py aio-libs/aiohttp-security aio-libs/yarl aio-libs/aiosmtpd aio-libs/janus aio-libs/aiocache aio-libs/aiobotocore
opencontainers/distribution-spec oras-project/oras-py containers/podman-py containers/podman-compose kubernetes-client/python tektoncd/results hvac/hvac hashicorp/python-tfe python-openapi/openapi-schema-validator PrefectHQ/prefect PrefectHQ/marvin pyupio/safety trailofbits/pip-audit sigstore/sigstore-python in-toto/in-toto theupdateframework/python-tuf secure-systems-lab/securesystemslib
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
