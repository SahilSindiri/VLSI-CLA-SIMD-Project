"""Per-cell characterisation (every size of every gate), schematic vs extracted layout."""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from sim import *
import cells, design

MAG = os.path.join(ROOT, "magic")


def extract_cells():
    tcl = []
    for c in cells.CELLS:
        tcl += [f"load {c}", "extract all", "ext2spice format ngspice", "ext2spice scale off",
                "ext2spice cthresh 0", "ext2spice rthresh 0", "ext2spice"]
    tcl.append("quit -noprompt")
    open(os.path.join(MAG, "ext_cells.tcl"), "w").write("\n".join(tcl) + "\n")
    subprocess.run(["magic", "-dnull", "-noconsole", "-T", "SCN6M_DEEP.09.tech27", "ext_cells.tcl"],
                   cwd=MAG, capture_output=True)
    out = []
    for c in cells.CELLS:
        txt = open(os.path.join(MAG, f"{c}.spice")).read()
        lines = [l for l in txt.splitlines() if l.strip() and not l.startswith("*")]
        t = "\n".join(lines) + "\n"
        t = re.sub(rf"^\.subckt {c} ", f".subckt {c}_ext ", t, flags=re.M)
        t = t.replace(" nfet ", " CMOSN ").replace(" pfet ", " CMOSP ")
        out.append(t)
    open(os.path.join(ROOT, "post", "cells_ext.cir"), "w").write("\n".join(out))
    open(os.path.join(ROOT, "spice", "cells.cir"), "w").write(
        "\n\n".join(design.leaf_spice(c) for c in cells.CELLS) + "\n")
    open(os.path.join(ROOT, "post", "cells.cir"), "w").write(
        "\n\n".join(design.leaf_spice(c) for c in cells.CELLS) + "\n")


def tb(kind, c):
    d = os.path.join(ROOT, "spice" if kind == "pre" else "post")
    k = cells.nin(c)
    sub = c if kind == "pre" else f"{c}_ext"
    if c == "aoi22":
        fixed = {"A2": "1.8", "A3": "0", "A4": "0"}
        drive = "A1"
    else:
        drive = f"A{k}"
        fixed = {f"A{i + 1}": "1.8" for i in range(k - 1)}
    pins = [f"A{i + 1}" for i in range(k)]
    nets = [("in" if p == drive else p.lower()) for p in pins]
    body = [f"X1 {' '.join(nets)} y vdd 0 {sub}"]
    body += [f"V{p} {p.lower()} 0 {v}" for p, v in fixed.items()]
    body += ["Vin in 0 PULSE(0 1.8 0.5n 50p 50p 1.95n 4n)"]
    body += [f"XL{i} y l{i} vdd 0 inv" for i in range(4)]
    inc = "cells.cir" if kind == "pre" else "cells.cir\n.include cells_ext.cir"
    meas = [".meas tran tphl TRIG v(in) VAL=0.9 RISE=1 TARG v(y) VAL=0.9 FALL=1",
            ".meas tran tplh TRIG v(in) VAL=0.9 FALL=1 TARG v(y) VAL=0.9 RISE=1"]
    cir = write(os.path.join(d, f"tb_cell_{c}.cir"), f"{c} delay with fan-out of 4 inverters", inc,
                "\n".join(body), "1p 4.5n", meas)
    plots = []
    if c in ("inv", "invl"):
        plots = [(f"P1_Q5_cell_{c}_{kind}", "v(in) v(y)")]
    m, _ = run(cir, plots)
    return {k2: m.get(k2) for k2 in ("tphl", "tplh")}


if __name__ == "__main__":
    extract_cells()
    out = {}
    for kind in ("pre", "post"):
        for c in cells.CELLS:
            out[f"{c}_{kind}"] = r = tb(kind, c)
            print(c, kind, {k: round(v * 1e12, 1) if v else v for k, v in r.items()})
    json.dump(out, open(os.path.join(ROOT, "results", "cells.json"), "w"), indent=1)
