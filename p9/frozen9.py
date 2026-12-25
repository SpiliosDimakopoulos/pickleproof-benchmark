"""The trip of crosscheck.py with the clock frozen: hangs before the mend, "equal" after. Linux only."""
import os, sys, time, tempfile
sys.path[:0]=["p3/help","a1/pool"]
import shutil
d=tempfile.mkdtemp(); shutil.copy("a1/pool/a1b_pool.py", d+"/a1_pool.py"); sys.path.insert(0,d)
import crosscheck
now=time.monotonic(); time.monotonic=lambda: now
if "old" in sys.argv:
    crosscheck.RealClock = lambda: time
print(crosscheck.trip(ValueError("x")), crosscheck.trip(KeyError(3)))
