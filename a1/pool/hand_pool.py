"""Raises the by-hand exceptions in real pools: python hand_pool.py build|pool names.json out.json

"build" only makes them, in a process of its own, to see that the case reaches its raise site.
"""

import json
import os
import sys

import a1_pool
import hand_cases


def main():
    mode, source, target = sys.argv[1:]
    with open(source, encoding="utf-8") as file:
        names = json.load(file)
    a1_pool.prepare = hand_cases.prepare  # sent to the worker by its name in hand_cases
    rows = []
    for name in names:
        site, case = hand_cases.CASES[name]
        row = {"cls": name, "site": site}
        pool = a1_pool.Pool()
        if case is None:
            row["pool"] = "never raised"
        elif mode == "build":
            row["pool"], row["detail"] = pool.submit(hand_cases.prepare, name, "", None, "").result(240)
        else:
            row["pool"], row["detail"] = a1_pool.sure_trip(pool, name, "")
            pool.drop()
            try:
                row["tool"], row["tool detail"] = pool.submit(hand_cases.says, name).result(240)
            except BaseException as error:
                row["tool"] = f"failed: {type(error).__name__}"
        pool.drop()
        rows.append(row)
    with open(target, "w", encoding="utf-8") as file:
        json.dump(rows, file, indent=1)
    sys.stdout.flush()
    os._exit(0)


if __name__ == "__main__":
    main()
