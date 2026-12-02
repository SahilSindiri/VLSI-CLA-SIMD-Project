"""Worst-vector delay (9,0,0)->(13,11,1)->(9,0,0) of an add4l netlist, no plots."""
import os, re, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from sim import bus, pwl
T = 2e-9


def tpd(netlist, tag):
    ports = [f"a{i}" for i in range(4)] + [f"b{i}" for i in range(4)] + ["c0"] + [f"s{i}" for i in range(4)] + ["c4"]
    vec = [(9, 0, 0), (13, 11, 1), (9, 0, 0)]
    A, B, C = zip(*vec)
    meas = []
    for o in ("s0", "s1", "s2", "s3", "c4"):
        meas.append(f".meas tran set1_{o} WHEN v({o})=0.9 CROSS=LAST FROM=2.0n TO=4.0n")
        meas.append(f".meas tran set2_{o} WHEN v({o})=0.9 CROSS=LAST FROM=4.0n TO=6.0n")
    txt = ["wv", ".include ../spice/TSMC_180nm.txt", f".include {netlist}", "Vdd vdd 0 1.8",
           "Xadd " + " ".join(ports) + " vdd 0 add4l", bus("a", A, 4, T), bus("b", B, 4, T),
           pwl("Vc0", "c0", list(C), T), ".tran 1p 6n"] + meas + [".end"]
    p = f"wv_{tag}.cir"
    open(p, "w").write("\n".join(txt) + "\n")
    out = subprocess.run(["ngspice", "-b", p], capture_output=True, text=True).stdout
    m = {k: float(v) for k, v in re.findall(r"^(set\d_\w+)\s*=\s*([-+0-9.eE]+)", out, re.M)}
    r = {k: (v - 2.025e-9 if k.startswith("set1") else v - 4.025e-9) for k, v in m.items()}
    return max(r.values()), max(r, key=r.get)


if __name__ == "__main__":
    for i, n in enumerate(sys.argv[1:]):
        t, k = tpd(n, i)
        print(f"{n}: {t * 1e12:.1f} ps ({k})")
