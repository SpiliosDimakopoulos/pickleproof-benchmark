"""Reads a wheel without importing anything from it."""

import ast
import re
import zipfile

# The same names pickleproof leaves out: tests, examples, benchmarks and vendored code.
SKIP = re.compile(
    r"(^|\.)(_?tests?|_?testing|conftest|__main__|setup|examples?|benchmarks?"
    r"|_?vendor(ed)?|test_[^.]*|[^.]*_tests?|_testbase)(\.|$)"
)


def files(archive):
    """{path as installed in site-packages: name in the zip}"""
    found = {}
    for name in archive.namelist():
        path = name
        data = re.match(r"[^/]+\.data/([^/]+)/(.+)", name)
        if data:
            if data[1] not in ("purelib", "platlib"):
                continue
            path = data[2]
        if ".dist-info/" not in path and not path.endswith("/"):
            found[path] = name
    return found


def _is_module(path, archive, inside):
    """A top-level file that Python can import; a plain shared library is not one."""
    if "/" in path or not path.endswith((".py", ".so")):
        return False
    name = path.split(".")[0]
    return path.endswith(".py") or f"PyInit_{name}".encode() in archive.read(inside)


def import_names(archive):
    """The outermost folders with an __init__.py, and single modules at the top."""
    paths = files(archive)
    packages = {tuple(p.split("/")[:-1]) for p in paths if p.endswith("/__init__.py")}
    names = {
        ".".join(p) for p in packages if not any(p[:cut] in packages for cut in range(1, len(p)))
    }
    names |= {p.split(".")[0] for p, inside in paths.items() if _is_module(p, archive, inside)}
    good = {n for n in names if all(part.isidentifier() for part in n.split("."))}
    return sorted(n for n in good if not SKIP.search(n))


def _base_name(node):
    return node.id if isinstance(node, ast.Name) else getattr(node, "attr", "")


def _walk(node, trail):
    for child in ast.iter_child_nodes(node):
        if isinstance(child, ast.ClassDef):
            here = [*trail, child.name]
            named = any(
                _base_name(b).endswith(("Error", "Exception", "Warning")) for b in child.bases
            )
            if named:
                yield ".".join(here)
            yield from _walk(child, here)
        elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield from _walk(child, [*trail, child.name, "<locals>"])
        else:
            yield from _walk(child, trail)


def exception_classes(wheel, names):
    """Rows of module, qualname and skipped, for classes with a base named ...Error and so on."""
    rows, unread = {}, []
    with zipfile.ZipFile(wheel) as archive:
        for path, inside in sorted(files(archive).items()):
            if not path.endswith(".py"):
                continue
            module = path[:-3].replace("/", ".")
            module = module.removesuffix(".__init__")
            root = next((n for n in names if module == n or module.startswith(n + ".")), None)
            if root is None:
                continue
            try:
                tree = ast.parse(archive.read(inside))
            except (SyntaxError, ValueError, RecursionError) as err:
                unread.append(f"{path}: {type(err).__name__}")
                continue
            for qualname in _walk(tree, []):
                rows[module, qualname] = bool(SKIP.search(module[len(root) :]))
    found = [{"module": m, "qualname": q, "skipped": s} for (m, q), s in rows.items()]
    return found, unread
