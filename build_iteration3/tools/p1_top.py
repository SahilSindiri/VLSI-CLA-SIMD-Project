"""Full Fig.1(i) circuit: registered 4-bit CLA (top4)."""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from sim import *

RES = os.path.join(ROOT, "results")
PORTS = ([f"a{i}" for i in range(4)] + [f"b{i}" for i in range(4)] + ["cin", "clk"] +
         [f"sq{i}" for i in range(4)] + ["cq4"])
OUTS = [f"sq{i}" for i in range(4)] + ["cq4"]
_W = json.load(open(os.path.join(RES, "worst.json")))["post"][0]
FUNCVEC = [(0, 0, 0), tuple(_W[1]), tuple(_W[2]), (15, 0, 1), (15, 0, 0), (7, 8, 1), (9, 9, 0), (3, 12, 1),
           (10, 5, 0), (15, 15, 1), (1, 14, 0), (0, 0, 0)]


def bench(kind, Tc, vec, name, extra_meas=(), tran_end=None):
    d = os.path.join(ROOT, "spice" if kind == "pre" else "post")
    inc = "top4.cir" if kind == "pre" else "top4_ext.cir"
    A, B, C = zip(*vec)
    body = ["Xtop " + " ".join(PORTS) + " vdd 0 top4",
            f"Vclk clk 0 PULSE(0 1.8 {fmt(Tc / 2)} 50p 50p {fmt(Tc / 2 - 50e-12)} {fmt(Tc)})",
            bus("a", A, 4, Tc), bus("b", B, 4, Tc), pwl("Vcin", "cin", list(C), Tc)]
    body += [f"C{o} {o} 0 5f" for o in OUTS]
    n = len(vec)
    meas = []
    for k in range(n - 2):
        ts = (k + 2) * Tc + Tc / 2 - 0.08 * Tc
        meas += [f".meas tran {o}_{k} FIND v({o}) AT={fmt(ts)}" for o in OUTS]
    meas += list(extra_meas)
    end = tran_end or n * Tc
    return write(os.path.join(d, f"tb_{name}.cir"), f"{name} registered CLA adder", inc, "\n".join(body),
                 f"1p {fmt(end)}", meas), n


def check(m, vec):
    got, exp = [], []
    for k in range(len(vec) - 2):
        got.append(sum((1 << i) for i, o in enumerate(OUTS) if (m.get(f"{o}_{k}") or 0) > 0.9))
        exp.append(sum(vec[k]))
    return got, exp


def functional(kind, Tc, tag, vec=FUNCVEC, plot=True):
    cir, n = bench(kind, Tc, vec, f"top_{tag}")
    plots = [(tag, stack(["clk", "cin", "a3", "b3", "cq4", "sq3", "sq2", "sq1", "sq0"]))] if plot else []
    m, _ = run(cir, plots, timeout=3000)
    got, exp = check(m, vec)
    return dict(Tc=Tc, got=got, exp=exp, ok=got == exp)


def clk_to_sum(kind, Tc=4e-9):
    """Clock edge -> last settling of internal sum node for the worst vector pair."""
    w0, w1 = tuple(_W[1]), tuple(_W[2])
    vec = [w0, w0, w1, w1, (15, 0, 0), (15, 0, 1), (15, 0, 1)]
    edge = 2 * Tc + Tc / 2 + 25e-12
    meas = []
    for o in ("s0", "s1", "s2", "s3", "c4"):
        meas.append(f".meas tran last_{o} WHEN v(xtop.{o})=0.9 CROSS=LAST FROM={fmt(edge)} TO={fmt(edge + Tc)}")
    edge2 = 5 * Tc + Tc / 2 + 25e-12
    for o in ("s0", "s1", "s2", "s3", "c4"):
        meas.append(f".meas tran clast_{o} WHEN v(xtop.{o})=0.9 CROSS=LAST FROM={fmt(edge2)} TO={fmt(edge2 + Tc)}")
    cir, n = bench(kind, Tc, vec, f"top_clk2s_{kind}", meas)
    if kind == "post":
        txt = open(cir).read().replace("v(xtop.", "v(xtop.")
        open(cir, "w").write(txt)
    tag = "P1_Q6_clk_to_sum_pre" if kind == "pre" else "P1_Q8_clk_to_sum_post"
    m, _ = run(cir, [(tag, f"v(clk)+8 v(xtop.s3)+6 v(xtop.s2)+4 v(xtop.s1)+2 v(xtop.s0) xlimit "
                           f"{fmt(edge - 0.3e-9)} {fmt(edge + 2e-9)}")], timeout=3000)
    r = {}
    for o in ("s0", "s1", "s2", "s3", "c4"):
        if m.get(f"last_{o}"):
            r[f"ab_{o}"] = m[f"last_{o}"] - edge
        if m.get(f"clast_{o}"):
            r[f"c0_{o}"] = m[f"clast_{o}"] - edge2
    r["max"] = max(r.values())
    return r


def power(kind, Tc, ncyc=12, seed=3, tag=None):
    rnd = random.Random(seed)
    vec = [(rnd.randrange(16), rnd.randrange(16), rnd.randrange(2)) for _ in range(ncyc + 2)]
    t1, t2 = 2 * Tc, (2 + 10) * Tc
    meas = [f".meas tran iavg AVG i(Vdd) FROM={fmt(t1)} TO={fmt(t2)}",
            f".meas tran pavg PARAM='-1.8*iavg'"]
    cir, n = bench(kind, Tc, vec, f"top_power_{kind}", meas)
    plots = [(tag, "p_vdd", ['let p_vdd = -1.8*"i(vdd)"'])] if tag else []
    m, _ = run(cir, plots, timeout=3000)
    got, exp = check(m, vec)
    return dict(Tc=Tc, pavg=-1.8 * m["iavg"] if m.get("iavg") else None, ok=got == exp, vec=vec)


def numbers():
    dff = json.load(open(os.path.join(RES, "dff.json")))
    blk = json.load(open(os.path.join(RES, "blocks.json")))
    wst = json.load(open(os.path.join(RES, "worst.json")))
    r = {}
    for kind in ("pre", "post"):
        tsu, th = dff[kind]["tsetup"], dff[kind]["thold"]
        tcq = max(dff[kind]["su_r"]["nominal"], dff[kind]["su_f"]["nominal"])
        hint = blk[f"critical_{kind}"]["tpd_max"]
        true = max(blk.get(f"worstvec_{kind}", {}).get("tpd_max", 0), wst[kind][0][0])
        r[kind] = dict(tsu=tsu, th=th, tcq=tcq, tpd_hint=hint, tpd_true=true,
                       f_hint=1 / (hint + tsu + th), f_true=1 / (true + tsu + th))
    return r


if __name__ == "__main__":
    out = {}
    path = os.path.join(RES, "top.json")
    if os.path.exists(path):
        out = json.load(open(path))
    steps = sys.argv[1:] or ["func", "clk2s", "fmax", "power"]
    for kind in ("pre", "post"):
        if "func" in steps:
            out[f"func_{kind}"] = functional(kind, 4e-9, "P1_Q6_full_pre" if kind == "pre" else "P1_Q8_full_post")
        if "clk2s" in steps:
            out[f"clk2s_{kind}"] = clk_to_sum(kind)
        json.dump(out, open(path, "w"), indent=1)
        print(kind, out.get(f"func_{kind}"), out.get(f"clk2s_{kind}"))
    if "fmax" in steps:
        nb = numbers()
        out["numbers"] = nb
        for kind in ("pre", "post"):
            n = nb[kind]
            tmin = out[f"clk2s_{kind}"]["max"] + n["tsu"]
            n["T_sim"] = round(tmin * 1e11 + 0.5) / 1e11
            n["f_sim"] = 1 / n["T_sim"]
        p = nb["post"]
        tag = "P1_Q10_fmax_verified_post"
        out["fmax_verify_post"] = functional("post", p["T_sim"], tag)
        Tt = round(1 / p["f_true"] * 1e11) / 1e11
        out["fmax_formula_true_post"] = functional("post", Tt, "P1_Q10_formula_fmax_post")
        Th = round(1 / p["f_hint"] * 1e11) / 1e11
        out["fmax_formula_hint_post"] = functional("post", Th, "P1_Q10_hintvector_fmax_post", plot=False)
        json.dump(out, open(path, "w"), indent=1)
        print("numbers", nb)
        for k in ("fmax_verify_post", "fmax_formula_true_post", "fmax_formula_hint_post"):
            print(k, out[k])
    if "power" in steps:
        nb = out["numbers"]
        for kind in ("pre", "post"):
            T = nb[kind]["T_sim"]
            tag = "P1_Q11_power_post" if kind == "post" else "P1_Q11_power_pre"
            out[f"power_{kind}"] = power(kind, T, tag=tag)
            out[f"power_{kind}"]["pdp"] = out[f"power_{kind}"]["pavg"] * nb[kind]["tpd_true"]
            print("power", kind, out[f"power_{kind}"])
        json.dump(out, open(path, "w"), indent=1)
