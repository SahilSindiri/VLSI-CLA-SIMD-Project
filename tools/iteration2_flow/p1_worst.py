"""Search for the worst-case input transition of the 4-bit adder (with loads)."""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from sim import *

T = 2e-9


def search(kind, n=300, seed=7):
    rnd = random.Random(seed)
    vec = [(15, 0, 0), (15, 0, 1), (15, 0, 0)]
    vec += [(rnd.randrange(16), rnd.randrange(16), rnd.randrange(2)) for _ in range(n)]
    A, B, C = zip(*vec)
    d = os.path.join(ROOT, "spice" if kind == "pre" else "post")
    inc = "add4l.cir" if kind == "pre" else "add4l_ext.cir"
    ports = [f"a{i}" for i in range(4)] + [f"b{i}" for i in range(4)] + ["c0"] + [f"s{i}" for i in range(4)] + ["c4"]
    outs = [f"s{i}" for i in range(4)] + ["c4"]
    body = "\n".join(["Xadd " + " ".join(ports) + " vdd 0 add4l", bus("a", A, 4, T), bus("b", B, 4, T),
                      pwl("Vc0", "c0", list(C), T)])
    txt = ["adder worst case search", ".include TSMC_180nm.txt", f".include {inc}", "Vdd vdd 0 1.8", body,
           f".tran 2p {len(vec) * T * 1e9:g}n", ".control"] + settle_control(outs, len(vec), T) + [".endc", ".end"]
    cir = os.path.join(d, "tb_worst.cir")
    open(cir, "w").write("\n".join(txt) + "\n")
    _, log = run(cir, timeout=6000)
    return parse_settle(log, vec, outs)


if __name__ == "__main__":
    out = {}
    for kind in ("pre", "post"):
        w = search(kind)
        out[kind] = w[:10]
        print(kind, "transitions:", len(w))
        for row in w[:6]:
            print(f"  {row[0] * 1e12:7.1f} ps  {row[1]} -> {row[2]}  slowest {row[3]}")
    json.dump(out, open(os.path.join(ROOT, "results", "worst.json"), "w"), indent=1)
