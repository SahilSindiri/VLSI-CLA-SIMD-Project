import itertools, json, os, sys
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import size_dff

GRID = dict(ts1=[(8, 20), (8, 28), (12, 32), (12, 24)], ts2=[(16, 8), (24, 8), (24, 12), (32, 12)],
            ts3=[(16, 24), (24, 24), (24, 32), (32, 32)], inv2=[(12, 24), (16, 28), (20, 32)])


def job(args):
    i, sz = args
    r, _ = size_dff.evaluate(sz, f"g{i}")
    try:
        os.remove(os.path.join(size_dff.T, f"sz_g{i}.cir"))
    except OSError:
        pass
    ok = all(v[0] and v[1] is not None for v in r.values())
    cost = (max(r["r"][0], r["f"][0]) * 1e12 + max(r["r"][1], r["f"][1])) if ok else 1e9
    return cost, sz, r


if __name__ == "__main__":
    combos = [dict(zip(GRID, c)) for c in itertools.product(*GRID.values())]
    with ProcessPoolExecutor(16) as ex:
        res = list(ex.map(job, enumerate(combos)))
    res.sort(key=lambda x: x[0])
    json.dump([[c, s, r] for c, s, r in res], open("sweep.json", "w"))
    for c, s, r in res[:12]:
        print(f"{c:6.1f}", s, {k: (round(v[0] * 1e12, 1), v[1]) for k, v in r.items()})
