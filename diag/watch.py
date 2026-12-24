"""Prints the free memory and the biggest processes, and kills the biggest one before the machine dies.

It only finds the cause of a lost runner. It gives no number of the round.
"""

import os
import signal
import subprocess
import sys
import time

FLOOR = 1500  # MB


def free():
    for line in open("/proc/meminfo"):
        if line.startswith("MemAvailable"):
            return int(line.split()[1]) // 1024


def biggest(count):
    out = subprocess.run(["ps", "-eo", "pid,ppid,rss,etimes,args", "--sort=-rss"], capture_output=True, text=True)
    return [line.split(None, 4) for line in out.stdout.splitlines()[1 : count + 1]]


def say(*parts):
    print(time.strftime("%H:%M:%S"), *parts, flush=True)


last = 0
while True:
    mb = free()
    if mb < FLOOR or time.monotonic() - last > 30:
        last = time.monotonic()
        load = open("/proc/loadavg").read().split()
        say("free", mb, "MB, load", load[0], "processes", load[3])
        for pid, ppid, rss, age, args in biggest(3):
            say("   ", pid, ppid, int(rss) // 1024, "MB", age, "s", args[:160])
    if mb < FLOOR:
        pid = int(biggest(1)[0][0])
        try:
            shown = subprocess.run(["sudo", sys.argv[1], "dump", "--pid", str(pid)], capture_output=True, text=True, timeout=20)
            say("STACK", shown.stdout[-3500:], shown.stderr[-300:])
        except Exception as error:
            say("no stack", error)
        say("KILLED", pid)
        try:
            os.kill(pid, signal.SIGKILL)
        except OSError as error:
            say(error)
    time.sleep(1)
