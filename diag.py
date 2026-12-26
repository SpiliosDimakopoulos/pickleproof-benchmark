"""Does the crash while PyQt5 is imported come from pickleproof, or from where things lie in memory?

plain   no pickleproof at all: the modules in the same order, after some memory was taken
padded  pickleproof 4f3e5af with dead functions added to _carries.py, nothing else changed
tool    both commits, unchanged
trace   the native stack of the crash
"""
import collections
import concurrent.futures
import json
import pathlib
import subprocess
import sys

OLD, NEW = "4f3e5afe91f235b612d3737b0f9e3858706a4e44", "7cf2564ed8d0aabdf9adbb459bc699dcdc43d5cd"
SOURCE = "git+https://github.com/SpiliosDimakopoulos/pickleproof@"
PY = "env/bin/python"
PLAIN = """
import importlib, pkgutil, sys
take = [b"x" * 600 + bytes([i % 256]) for i in range(int(sys.argv[1]))]
import PyQt5
for m in sorted(pkgutil.iter_modules(PyQt5.__path__), key=lambda m: m.name):
    print(m.name, flush=True)
    try: importlib.import_module("PyQt5." + m.name)
    except Exception: pass
print("END", flush=True)
"""


def sh(*command, **more):
    return subprocess.run([str(c) for c in command], capture_output=True, text=True, **more)


def many(times, read, *command, **more):
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        return dict(collections.Counter(pool.map(lambda _: read(sh(*command, **more)), range(times))))


def tool(commit, folder):
    got = sh(PY, "-m", "pip", "install", "-q", "--no-deps", "--target", folder, SOURCE + commit)
    assert got.returncode == 0, got.stderr[-800:]


def audit(folder, times):
    code = ("import json; from pickleproof._run import audit; r = audit('PyQt5'); "
            "print(json.dumps([len(r['classes']), [k for k, v in r['failed_imports'].items() if v.startswith('hung')]]))")
    env = {"PYTHONPATH": str(pathlib.Path(folder).resolve()), "PATH": "/usr/bin:/bin"}
    return many(times, lambda got: got.stdout.strip() or got.stderr[-200:], PY, "-c", code, env=env)


sh(sys.executable, "-m", "venv", "env")
got = sh(PY, "-m", "pip", "install", "-q", "pyqt5==5.15.12")
assert got.returncode == 0, got.stderr[-800:]
arm, part = sys.argv[1:]
if arm == "plain":
    for take in [(0, 100, 500, 1000, 2000, 3000), (5000, 8000, 12000, 20000, 40000)][int(part)]:
        seen = many(20, lambda got: (got.stdout.split() or ["?"])[-1] + f" exit {got.returncode}", PY, "-c", PLAIN, take)
        print("plain, taken", take, seen, flush=True)
elif arm == "tool":
    for commit in ([OLD, NEW][int(part)],):
        tool(commit, commit[:7])
        print(commit[:7], audit(commit[:7], 25), flush=True)
elif arm == "padded":
    for size in (int(part),):
        folder = f"pad{size}"
        tool(OLD, folder)
        with open(f"{folder}/pickleproof/_carries.py", "a") as out:
            for i in range(size):
                out.write(f"\n\ndef _dead{i}(a, b):\n    c = [a, b, {i}, 'text {i}']\n    return c\n")
        print("old with", size, "dead functions", audit(folder, 12), flush=True)
else:
    for commit in ([OLD, NEW][int(part)],):
        tool(commit, commit[:7])
        for _ in range(4):
            options = json.dumps({"name": "PyQt5", "skip": [], "skip_fix": [], "import_budget": 100})
            got = sh("gdb", "-batch", "-ex", "set disable-randomization off", "-ex", "run", "-ex", "bt 14", "-ex", "x/3i $pc", "--args",
                     PY, "-m", "pickleproof._audit", options,
                     env={"PYTHONPATH": str(pathlib.Path(commit[:7]).resolve()), "PATH": "/usr/bin:/bin", "HOME": "/tmp"})
            lines = [x[:170] for x in got.stdout.splitlines() if x.startswith(("#", "=>", "Thread", "Program")) or '"import"' in x]
            print(commit[:7], *lines[-20:], sep="\n  ", flush=True)
