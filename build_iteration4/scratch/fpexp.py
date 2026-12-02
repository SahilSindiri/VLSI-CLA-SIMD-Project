"""Floorplan experiments on add4l: build, LVS, worst-vector delay."""
import os, subprocess, sys, json
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "tools"))
import mkflat, lvs
sys.path.insert(0, H)
import wv

pg = lambda i: f"ad_pg_b{i}"
cl = lambda i: f"ad_cl_c{i}"
sm = lambda i: f"ad_sm_x{i}"
V = {
    "cols": [[[pg(i)] for i in range(4)], [[cl(i + 1)] for i in range(4)], [[sm(i), f"ld{i}"] for i in range(4)]],
    "cols_c4mid": [[[pg(i)] for i in range(4)], [[cl(1)], [cl(2)], [cl(4)], [cl(3)]], [[sm(i), f"ld{i}"] for i in range(4)]],
    "cols_sum_mid": [[[pg(i)] for i in range(4)], [[sm(i), f"ld{i}"] for i in range(4)], [[cl(i + 1)] for i in range(4)]],
}
MW = {"wide": {"*": 400}, "std": {"*": mkflat.MAXW}, "mid": {"*": 330}}

if __name__ == "__main__":
    res = {}
    for vn in sys.argv[1:]:
        v, mw = vn.split(":")
        mkflat.FP["add4l"] = V[v]
        mkflat.FP_MAXW["add4l"] = MW[mw]
        info = mkflat.build("add4l", verbose=False)
        r = lvs.compare("add4l")
        dst = os.path.join(H, f"fp_{v}_{mw}_add4l_ext.cir")
        os.replace(os.path.join(H, "..", "post", "add4l_ext.cir"), dst)
        t, k = wv.tpd(dst, f"{v}_{mw}")
        res[vn] = (round(t * 1e12, 1), info["w"], info["h"], r["graph_match"])
        print(vn, res[vn], flush=True)
