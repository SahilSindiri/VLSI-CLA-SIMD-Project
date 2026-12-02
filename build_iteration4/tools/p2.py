"""Part II: SIMD-reconfigurable 8-bit adder vs baseline 8-bit CLA."""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from sim import *

RES = os.path.join(ROOT, "results")
T = 3e-9


def ports(mod):
    p = [f"a{i}" for i in range(8)] + [f"b{i}" for i in range(8)] + ["c0"]
    p += ["mode"] if mod == "simd8" else []
    return p + [f"s{i}" for i in range(8)] + ["c8"]


def d_inc(kind, mod):
    d = os.path.join(ROOT, "spice" if kind == "pre" else "post")
    return d, (f"{mod}.cir" if kind == "pre" else f"{mod}_ext.cir")


def gate(kind):
    d, inc = d_inc(kind, "gate")
    body = "\n".join(["Xg c4 mode cin1 vdd 0 gate", "Ccin1 cin1 0 10f",
                      pwl("Vc4", "c4", [0, 1, 0, 1, 0, 1, 0, 1], 2e-9),
                      pwl("Vmode", "mode", [0, 0, 0, 0, 1, 1, 1, 1], 2e-9)])
    meas = [".meas tran tplh TRIG v(c4) VAL=0.9 RISE=1 TARG v(cin1) VAL=0.9 RISE=1",
            ".meas tran tphl TRIG v(c4) VAL=0.9 FALL=1 TARG v(cin1) VAL=0.9 FALL=1",
            ".meas tran vmax_mode1 MAX v(cin1) FROM=8.5n TO=16n"]
    cir = write(os.path.join(d, "tb_gate.cir"), "carry gating cell test", inc, body, "1p 16n", meas)
    tag = "P2_Q2_gate_pre" if kind == "pre" else "P2_Q2_gate_post"
    m, _ = run(cir, [(tag, stack(["mode", "c4", "cin1"]))])
    return m


VEC8 = [(0x00, 0x00, 0, 0), (0x0F, 0x01, 0, 0), (0x0F, 0x01, 0, 1), (0xFF, 0x00, 1, 0), (0xFF, 0x00, 1, 1),
        (0x37, 0x29, 0, 0), (0x37, 0x29, 0, 1), (0x88, 0x88, 1, 0), (0x88, 0x88, 1, 1), (0xA5, 0x5A, 1, 0),
        (0xA5, 0x5A, 1, 1), (0x00, 0x00, 0, 0)]


def expected(a, b, c, mode):
    if mode == 0:
        return a + b + c
    lo = (a & 15) + (b & 15) + c
    hi = (a >> 4) + (b >> 4)
    return ((hi & 31) << 4) | (lo & 15)


def functional(kind, mod="simd8"):
    d, inc = d_inc(kind, mod)
    A, B, C, Mo = zip(*VEC8)
    body = ["X1 " + " ".join(ports(mod)) + f" vdd 0 {mod}", bus("a", A, 8, T), bus("b", B, 8, T),
            pwl("Vc0", "c0", list(C), T)]
    if mod == "simd8":
        body.append(pwl("Vmode", "mode", list(Mo), T))
    outs = [f"s{i}" for i in range(8)] + ["c8"]
    meas = [f".meas tran {o}_{k} FIND v({o}) AT={fmt((k + 0.95) * T)}" for k in range(len(VEC8)) for o in outs]
    cir = write(os.path.join(d, f"tb_{mod}_func.cir"), f"{mod} functional", inc, "\n".join(body),
                f"1p {fmt(len(VEC8) * T)}", meas)
    tag = f"P2_Q1_{mod}_func_{kind}"
    sig = (["mode"] if mod == "simd8" else []) + ["c0", "c8"] + [f"s{i}" for i in range(7, -1, -1)]
    m, _ = run(cir, [(tag, stack(sig))], timeout=3000)
    got = [sum((1 << i) for i, o in enumerate(outs) if (m.get(f"{o}_{k}") or 0) > 0.9) for k in range(len(VEC8))]
    exp = [expected(a, b, c, mo if mod == "simd8" else 0) for a, b, c, mo in VEC8]
    return dict(got=got, exp=exp, ok=got == exp)


def tpd(kind, mod, mode):
    d, inc = d_inc(kind, mod)
    body = ["X1 " + " ".join(ports(mod)) + f" vdd 0 {mod}"]
    body += [f"Va{i} a{i} 0 1.8" for i in range(8)] + [f"Vb{i} b{i} 0 0" for i in range(8)]
    body += ["Vc0 c0 0 PULSE(0 1.8 1n 50p 50p 2.45n 5n)"]
    if mod == "simd8":
        body.append(f"Vmode mode 0 {1.8 if mode else 0}")
    meas = []
    outs = [f"s{i}" for i in range(8)] + ["c8"] if mode == 0 else [f"s{i}" for i in range(4)]
    for o in outs:
        e1, e2 = ("RISE", "FALL") if o == "c8" else ("FALL", "RISE")
        meas.append(f".meas tran r_{o} TRIG v(c0) VAL=0.9 RISE=1 TARG v({o}) VAL=0.9 {e1}=1")
        meas.append(f".meas tran f_{o} TRIG v(c0) VAL=0.9 FALL=1 TARG v({o}) VAL=0.9 {e2}=1")
    if mode == 1:
        meas += [f".meas tran min_s{i} MIN v(s{i}) FROM=0.9n TO=6n" for i in range(4, 8)]
    name = f"tb_{mod}_tpd_m{mode}"
    cir = write(os.path.join(d, name + ".cir"), f"{mod} worst case carry", inc, "\n".join(body), "1p 6n", meas)
    tag = f"P2_Q3_{mod}_mode{mode}_{kind}" if mod == "simd8" else f"P2_Q4_{mod}_{kind}"
    sig = ["c0"] + (["c8"] if mode == 0 else []) + [f"s{i}" for i in range(7, -1, -1)]
    m, _ = run(cir, [(tag, stack(sig) + " xlimit 0.5n 5.5n")], timeout=3000)
    r = {k: v for k, v in m.items() if k[:2] in ("r_", "f_", "mi")}
    dl = {k: v for k, v in r.items() if k[:2] in ("r_", "f_") and v}
    r["tpd_max"] = max(dl.values())
    r["worst"] = max((v, k) for k, v in dl.items())[1]
    r["tpd_s7"] = max(r.get("r_s7") or 0, r.get("f_s7") or 0) or None
    return r


def power(kind, mod, mode, Tc, ncyc=10, seed=11):
    rnd = random.Random(seed)
    vec = [(rnd.randrange(256), rnd.randrange(256), k % 2) for k in range(ncyc + 2)]
    A, B, C = zip(*vec)
    d, inc = d_inc(kind, mod)
    body = ["X1 " + " ".join(ports(mod)) + f" vdd 0 {mod}", bus("a", A, 8, Tc), bus("b", B, 8, Tc),
            pwl("Vc0", "c0", list(C), Tc)]
    if mod == "simd8":
        body.append(f"Vmode mode 0 {1.8 if mode else 0}")
    t1, t2 = Tc, (ncyc + 1) * Tc
    meas = [f".meas tran iavg AVG i(Vdd) FROM={fmt(t1)} TO={fmt(t2)}", ".meas tran pavg PARAM='-1.8*iavg'"]
    name = f"tb_{mod}_pow_m{mode}"
    cir = write(os.path.join(d, name + ".cir"), f"{mod} power", inc, "\n".join(body), f"1p {fmt(t2)}", meas)
    tag = f"P2_Q4_power_{mod}_m{mode}_{kind}"
    m, _ = run(cir, [(tag, f"p_vdd xlimit {fmt(t1)} {fmt(t2)}", ['let p_vdd = -1.8*"i(vdd)"'])], timeout=3000)
    return dict(pavg=-1.8 * m["iavg"] if m.get("iavg") else None, Tc=Tc)


def search(kind, mod, mode, n=200, seed=5):
    """Random multi-bit transitions: worst last-settling time of any sum bit."""
    rnd = random.Random(seed)
    vec = [(0xFF, 0x00, 0), (0xFF, 0x00, 1), (0xFF, 0x00, 0)]
    vec += [(rnd.randrange(256), rnd.randrange(256), rnd.randrange(2)) for _ in range(n)]
    A, B, C = zip(*vec)
    d, inc = d_inc(kind, mod)
    outs = [f"s{i}" for i in range(8)] + ["c8"]
    body = ["X1 " + " ".join(ports(mod)) + f" vdd 0 {mod}", bus("a", A, 8, T), bus("b", B, 8, T),
            pwl("Vc0", "c0", list(C), T)]
    if mod == "simd8":
        body.append(f"Vmode mode 0 {1.8 if mode else 0}")
    txt = [f"{mod} worst case search", ".include TSMC_180nm.txt", f".include {inc}", "Vdd vdd 0 1.8",
           "\n".join(body), f".tran 2p {fmt(len(vec) * T)}", ".control"] + settle_control(outs, len(vec), T) + [
           ".endc", ".end"]
    cir = os.path.join(d, f"tb_{mod}_m{mode}_search.cir")
    open(cir, "w").write("\n".join(txt) + "\n")
    _, log = run(cir, timeout=9000)
    return parse_settle(log, vec, outs)[:8]


if __name__ == "__main__":
    path = os.path.join(RES, "p2.json")
    out = json.load(open(path)) if os.path.exists(path) else {}
    what = sys.argv[1:] or ["gate", "func", "tpd"]
    for kind in ("pre", "post"):
        if "gate" in what:
            out[f"gate_{kind}"] = gate(kind)
        if "func" in what:
            out[f"func_simd8_{kind}"] = functional(kind, "simd8")
            out[f"func_base8_{kind}"] = functional(kind, "base8")
        if "search" in what and kind == "post":
            out["search_simd8_m0_post"] = search(kind, "simd8", 0)
            out["search_simd8_m1_post"] = search(kind, "simd8", 1)
            out["search_base8_post"] = search(kind, "base8", 0)
        if "power" in what and kind == "post":
            dff = json.load(open(os.path.join(RES, "dff.json")))["post"]
            t8 = max(out["tpd_simd8_m0_post"]["tpd_max"], out["search_simd8_m0_post"][0][0])
            f8 = 1 / (t8 + dff["tsetup"] + dff["thold"])
            Tc = round(1 / f8 * 1e11 + 0.5) / 1e11
            out["f8"] = dict(tpd8=t8, tsu=dff["tsetup"], th=dff["thold"], f=f8, Tc=Tc)
            out["pow_base8_post"] = power(kind, "base8", 0, Tc)
            out["pow_simd8_m0_post"] = power(kind, "simd8", 0, Tc)
            out["pow_simd8_m1_post"] = power(kind, "simd8", 1, Tc)
        if "tpd" in what:
            out[f"tpd_simd8_m0_{kind}"] = tpd(kind, "simd8", 0)
            out[f"tpd_simd8_m1_{kind}"] = tpd(kind, "simd8", 1)
            out[f"tpd_base8_{kind}"] = tpd(kind, "base8", 0)
        json.dump(out, open(path, "w"), indent=1)
        for k, v in out.items():
            if k.endswith(kind):
                print(k, v)
