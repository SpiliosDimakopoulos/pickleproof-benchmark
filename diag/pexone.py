"""One class of pex in a pool of its own, with nothing of the benchmark. MODE warm: the parent has imported it before."""
import concurrent.futures as cf, importlib, multiprocessing as mp, sys, traceback
name, mode = sys.argv[1:]

def get():
    parts = name.split(".")
    for cut in range(len(parts) - 1, 0, -1):
        try:
            x = importlib.import_module(".".join(parts[:cut]))
        except ModuleNotFoundError as err:
            if ".".join(parts[:cut]).startswith(err.name): continue
            raise
        for p in parts[cut:]: x = getattr(x, p)
        return x

def work():
    raise get()("text")

if __name__ == "__main__":
    if mode == "warm":
        try: get()
        except BaseException: print("PARENT IMPORT FAILS\n" + traceback.format_exc()[-1500:])
    with cf.ProcessPoolExecutor(1, mp_context=mp.get_context("spawn")) as pool:
        try: pool.submit(work).result(60)
        except BaseException as err:
            print(name, mode, "->", type(err).__module__, type(err).__name__, str(err)[:200])
            if "Broken" in type(err).__name__: print(str(err.__cause__)[-2500:])
