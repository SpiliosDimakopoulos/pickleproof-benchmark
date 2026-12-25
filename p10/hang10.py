"""hang10.py WAY PAIRS COMMIT: how often two tests of pexpect stand still, without pickleproof and with it switched off.

as-is   the tests as they are
split   the server of the test waits 0.3 s between its first two messages
joined  the server sends the two messages as one
"""

import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

WAY, PAIRS, COMMIT = sys.argv[1], int(sys.argv[2]), sys.argv[3]
LIMIT = 40  # seconds; a run that ends needs about 12
TESTS = ["test_interrupt", "test_multiple_interrupts"]
TWO = "                conn.send(self.motd)\n                conn.send(self.prompt1)\n"
NEW = {
    "split": "                conn.send(self.motd)\n                time.sleep(0.3)\n                conn.send(self.prompt1)\n",
    "joined": "                conn.sendall(self.motd + self.prompt1)\n",
}

work = Path(tempfile.mkdtemp())
source, python = work / "src", work / "env/bin/python"


def must(*command, cwd=work):
    subprocess.run([str(c) for c in command], cwd=cwd, check=True, timeout=600)


must("git", "clone", "-q", "--depth", "1", "--branch", "4.9", "https://github.com/pexpect/pexpect", source)
must(sys.executable, "-m", "venv", work / "env")
must(python, "-m", "pip", "install", "-q", "-e", ".", "pytest", cwd=source)
must(python, "-m", "pip", "install", "-q", f"git+https://github.com/SpiliosDimakopoulos/pickleproof@{COMMIT}")
if WAY in NEW:
    file = source / "tests/test_socket.py"
    text = file.read_text("utf-8")
    assert text.count(TWO) == 1
    file.write_text(text.replace(TWO, NEW[WAY]), "utf-8")

count = Counter()
for number in range(PAIRS):
    for test in TESTS:
        # "without": the plugin is not even loaded. The order changes with every pair.
        sides = [("without", ["-p", "no:pickleproof"]), ("off", ["--pickleproof=off"])]
        for side, options in sides if number % 2 else sides[::-1]:
            node = f"tests/test_socket_fd.py::ExpectTestCase::{test}"
            # `timeout` kills the group, so that no server keeps the port of the test.
            command = ["timeout", "-s", "KILL", LIMIT, python, "-m", "pytest", "-q", *options, node]
            done = subprocess.run([str(c) for c in command], cwd=source, capture_output=True, text=True)
            subprocess.run(["pkill", "-KILL", "-f", "test_socket_fd"], check=False)
            said = {0: "ends", 137: "stands still", -9: "stands still"}.get(done.returncode, f"exit {done.returncode}")
            count[side, test, said] += 1
            if said.startswith("exit"):
                print(done.stdout[-1500:], done.stderr[-500:], flush=True)
for (side, test, said), n in sorted(count.items()):
    print("RESULT", WAY, side, test, said.replace(" ", "-"), n, flush=True)
