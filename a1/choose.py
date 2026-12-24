"""Chooses the 60 fresh projects of part A1 by the rules in PROTOCOL2.md. Nothing is installed or imported.

    python a1/choose.py chosen.json [HOW_MANY]
"""

import hashlib
import json
import platform
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

from packaging.specifiers import InvalidSpecifier, SpecifierSet
from packaging.tags import sys_tags
from packaging.utils import InvalidWheelFilename, parse_wheel_filename
from packaging.version import InvalidVersion, Version
from wheelread import exception_classes, import_names

ROOT = Path(__file__).parent.parent
CUTOFF = "2026-12-24T00:00:00"
KNOWN = [
    name
    for file in ("packages.txt", "packages-heldout.txt")
    for name in (ROOT / file).read_text("utf-8").split()
]


def related(a, b):
    return a == b or a.startswith(b + ".") or b.startswith(a + ".")


def fetch(request):
    """The open answer. Tries again unless the server says 404."""
    for wait in (5, 20, 60):
        try:
            return urllib.request.urlopen(request, timeout=120)
        except urllib.error.HTTPError as err:
            if err.code == 404:
                raise
        except OSError:
            pass
        time.sleep(wait)
    return urllib.request.urlopen(request, timeout=120)


def index(project):
    """The files of a project, or None if PyPI does not have it."""
    url = f"https://pypi.org/simple/{re.sub(r'[-_.]+', '-', project).lower()}/"
    request = urllib.request.Request(
        url, headers={"Accept": "application/vnd.pypi.simple.v1+json"}
    )
    try:
        with fetch(request) as answer:
            return json.load(answer)["files"]
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return None
        raise


def installs_here(file):
    try:
        return SpecifierSet(file.get("requires-python") or "").contains(platform.python_version())
    except InvalidSpecifier:
        return False


def pick_wheel(project, ranks):
    """(version, file) of the newest version, or the reason there is none."""
    versions, found = {}, index(project)
    if found is None:
        return None, "not on PyPI"
    for file in found:
        # A reason for yanking may be an empty string.
        if file.get("yanked", False) is not False or file["upload-time"][:19] >= CUTOFF:
            continue
        name = file["filename"]
        try:
            if name.endswith(".whl"):
                _, version, build, tags = parse_wheel_filename(name)
            else:
                stem = re.sub(r"(\.tar\.\w+|\.tgz|\.zip)$", "", name)
                version, build, tags = Version(stem.rpartition("-")[2]), (), ()
        except (InvalidWheelFilename, InvalidVersion):
            continue
        if not version.is_prerelease:
            versions.setdefault(version, []).append((file, build, tags))
    if not versions:
        return None, "no release"
    newest = max(versions)
    usable = []
    for file, build, tags in versions[newest]:
        fitting = [ranks[tag] for tag in tags if tag in ranks]
        if fitting and installs_here(file):
            pure = all(tag.platform == "any" and tag.abi == "none" for tag in tags)
            usable.append((pure, -min(fitting), build, file["filename"], file))
    if not usable:
        return None, "no wheel for Linux on 3.12"
    return str(newest), max(usable)[4]


def look(project, ranks, taken):
    version, file = pick_wheel(project, ranks)
    if version is None:
        return None, file
    with tempfile.TemporaryDirectory() as folder:
        wheel = Path(folder, "wheel.zip")
        # A failure here stops the choice: the next project must not take the place.
        with fetch(file["url"]) as answer, wheel.open("wb") as out:
            digest = hashlib.sha256()
            while block := answer.read(1 << 20):
                digest.update(block)
                out.write(block)
        if digest.hexdigest() != file["hashes"]["sha256"]:
            raise RuntimeError(f"{file['filename']}: wrong hash")
        with zipfile.ZipFile(wheel) as archive:
            names = import_names(archive)
        if not names:
            return None, "no import name"
        if any(related(name, known) for name in names for known in KNOWN):
            return None, "among the 51"
        if set(names) <= taken:
            return None, "same import names as a chosen one"
        classes, unread = exception_classes(wheel, names)
    count = sum(not row["skipped"] for row in classes)
    if count < 3:
        return None, "fewer than 3 exception classes"
    return {
        "project": project,
        "version": version,
        "names": names,
        "wheel": file["filename"],
        "url": file["url"],
        "sha256": file["hashes"]["sha256"],
        "counted": count,
        "unread": unread,
    }, "chosen"


def main():
    target, wanted = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 60
    ranking = json.loads((ROOT / "top-pypi.json").read_text("utf-8"))["rows"]
    ranks = {tag: i for i, tag in reversed(list(enumerate(sys_tags())))}
    chosen, log, taken = [], [], set()
    for rank, row in enumerate(ranking, 1):
        if len(chosen) == wanted:
            break
        found, why = look(row["project"], ranks, taken)
        log.append({"rank": rank, "project": row["project"], "result": why})
        print(rank, row["project"], why, flush=True)
        if found:
            taken.update(found["names"])
            chosen.append({"rank": rank, **found})
    Path(target).write_text(json.dumps({"chosen": chosen, "log": log}, indent=1), "utf-8")


if __name__ == "__main__":
    main()
