import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from sim import *

RES = os.path.join(ROOT, "results")
T = 2e-9


def tb(kind, mod, inst, body, ncyc, meas, plots, name):
    d = os.path.join(ROOT, "spice" if kind == "pre" else "post")
    inc = f"{mod}.cir" if kind == "pre" else f"{mod}_ext.cir"
    cir = write(os.path.join(d, f"tb_{name}.cir"), f"{name} test", inc, inst + "\n" + body,
                f"1p {ncyc * T * 1e9:g}n", meas)
    return run(cir, plots)[0]


def samples(nets, ncyc):
    return [f".meas tran {n}_{k} FIND v({n}) AT={(k + 0.95) * T * 1e9:.4g}n" for k in range(ncyc) for n in nets]


def readback(m, nets, ncyc):
    out = []
    for k in range(ncyc):
        out.append(sum((1 << i) for i, n in enumerate(nets) if (m.get(f"{n}_{k}") or 0) > 0.9))
    return out


def tag(kind, q, blk):
    return f"P1_{'Q3' if kind == 'pre' else 'Q5'}_{blk}" + ("" if kind == "pre" else "_post")


def pg(kind):
    A = [0, 15, 0, 15, 5, 10, 3, 12]
    B = [0, 0, 15, 15, 10, 10, 6, 9]
    n = len(A)
    inst = ("Xpg " + " ".join(f"a{i}" for i in range(4)) + " " + " ".join(f"b{i}" for i in range(4)) + " " +
            " ".join(f"p{i}" for i in range(4)) + " " + " ".join(f"g{i}" for i in range(4)) + " " +
            " ".join(f"gb{i}" for i in range(4)) + " vdd 0 pg4")
    loads = "\n".join(f"C{x}{i} {x}{i} 0 5f" for x in ("p", "g") for i in range(4))
    body = bus("a", A, 4, T) + "\n" + bus("b", B, 4, T) + "\n" + loads
    nets_p, nets_g = [f"p{i}" for i in range(4)], [f"g{i}" for i in range(4)]
    meas = samples(nets_p + nets_g, n) + [
        ".meas tran tp_a0_p0 TRIG v(a0) VAL=0.9 RISE=1 TARG v(p0) VAL=0.9 RISE=1",
        ".meas tran tp_a0_g0 TRIG v(a0) VAL=0.9 RISE=2 TARG v(g0) VAL=0.9 RISE=1"]
    t = tag(kind, 3, "PG")
    m = tb(kind, "pg4", inst, body, n, meas,
           [(t + "_bit0", stack(["a0", "b0", "p0", "g0"])),
            (t + "_all", stack(nets_p[::-1] + nets_g[::-1]))], f"pg_{kind}")
    got = (readback(m, nets_p, n), readback(m, nets_g, n))
    exp = ([a ^ b for a, b in zip(A, B)], [a & b for a, b in zip(A, B)])
    return dict(A=A, B=B, p=got[0], g=got[1], ok=got == exp, tp_a0_p0=m.get("tp_a0_p0"),
                tp_a0_g0=m.get("tp_a0_g0"))


def cla(kind):
    vec = [(0b0000, 0b0000, 0), (0b1111, 0b0000, 1), (0b1111, 0b0000, 0), (0b1110, 0b0001, 0),
           (0b0000, 0b1111, 0), (0b0100, 0b0010, 0), (0b1011, 0b0000, 1), (0b0000, 0b0000, 1)]
    P, G, C0 = zip(*vec)
    n = len(vec)
    ports = ([f"p{i}" for i in range(4)] + [f"g{i}" for i in range(3)] + [f"gb{i}" for i in range(4)] +
             ["c0", "c1", "c2", "c3", "c4"])
    inst = "Xcla " + " ".join(ports) + " vdd 0 cla"
    body = [bus("p", P, 4, T), bus("g", G, 3, T)]
    body += [pwl(f"Vgb{i}", f"gb{i}", [(g >> i) & 1 for g in G], T, inv=True) for i in range(4)]
    body += [pwl("Vc0", "c0", list(C0), T)]
    body += [f"Cc{i} c{i} 0 5f" for i in range(1, 5)]
    cn = [f"c{i}" for i in range(1, 5)]
    meas = samples(cn, n) + [".meas tran tp_c0_c4 TRIG v(c0) VAL=0.9 FALL=1 TARG v(c4) VAL=0.9 FALL=1"]
    t = tag(kind, 3, "CLA")
    m = tb(kind, "cla", inst, "\n".join(body), n, meas, [(t, stack(["c0"] + cn))], f"cla_{kind}")
    exp = []
    for p, g, c in vec:
        cs, out = c, 0
        for i in range(4):
            cs = ((g >> i) & 1) | (((p >> i) & 1) & cs)
            out |= cs << i
        exp.append(out)
    got = readback(m, cn, n)
    return dict(vec=vec, c=got, exp=exp, ok=got == exp, tp_c0_c4=m.get("tp_c0_c4"))


def sm(kind):
    P = [0, 15, 0, 15, 5, 10, 3, 12]
    C = [0, 0, 15, 15, 10, 10, 6, 9]
    n = len(P)
    inst = ("Xs " + " ".join(f"p{i}" for i in range(4)) + " " + " ".join(f"c{i}" for i in range(4)) + " " +
            " ".join(f"s{i}" for i in range(4)) + " vdd 0 sum4")
    body = bus("p", P, 4, T) + "\n" + bus("c", C, 4, T) + "\n" + "\n".join(f"Cs{i} s{i} 0 5f" for i in range(4))
    sn = [f"s{i}" for i in range(4)]
    meas = samples(sn, n) + [".meas tran tp_p0_s0 TRIG v(p0) VAL=0.9 RISE=1 TARG v(s0) VAL=0.9 RISE=1"]
    t = tag(kind, 3, "SUM")
    m = tb(kind, "sum4", inst, body, n, meas,
           [(t + "_bit0", stack(["p0", "c0", "s0"])), (t + "_all", stack(sn[::-1]))], f"sum_{kind}")
    got = readback(m, sn, n)
    exp = [p ^ c for p, c in zip(P, C)]
    return dict(P=P, C=C, s=got, exp=exp, ok=got == exp, tp_p0_s0=m.get("tp_p0_s0"))


ADDVEC = [(0, 0, 0), (1, 1, 0), (15, 1, 0), (5, 10, 1), (7, 8, 0), (15, 15, 1), (9, 6, 1),
          (3, 12, 0), (15, 0, 1), (6, 9, 0), (11, 13, 1), (8, 8, 0)]


def adder(kind):
    A, B, C = zip(*ADDVEC)
    n = len(ADDVEC)
    ports = [f"a{i}" for i in range(4)] + [f"b{i}" for i in range(4)] + ["c0"] + [f"s{i}" for i in range(4)] + ["c4"]
    inst = "Xadd " + " ".join(ports) + " vdd 0 add4l"
    body = bus("a", A, 4, T) + "\n" + bus("b", B, 4, T) + "\n" + pwl("Vc0", "c0", list(C), T)
    on = [f"s{i}" for i in range(4)] + ["c4"]
    m = tb(kind, "add4l", inst, body, n, samples(on, n),
           [(tag(kind, 3, "ADDER4"), stack(["c4", "s3", "s2", "s1", "s0"]))], f"adder_{kind}")
    got = readback(m, on, n)
    exp = [a + b + c for a, b, c in ADDVEC]
    return dict(vec=ADDVEC, out=got, exp=exp, ok=got == exp)


def critical(kind):
    ports = [f"a{i}" for i in range(4)] + [f"b{i}" for i in range(4)] + ["c0"] + [f"s{i}" for i in range(4)] + ["c4"]
    inst = "Xadd " + " ".join(ports) + " vdd 0 add4l"
    body = "\n".join([f"Va{i} a{i} 0 1.8" for i in range(4)] + [f"Vb{i} b{i} 0 0" for i in range(4)] +
                     ["Vc0 c0 0 PULSE(0 1.8 1n 50p 50p 1.95n 4n)"])
    meas = []
    for o in ("s0", "s1", "s2", "s3"):
        meas.append(f".meas tran tphl_{o} TRIG v(c0) VAL=0.9 RISE=1 TARG v({o}) VAL=0.9 FALL=1")
        meas.append(f".meas tran tplh_{o} TRIG v(c0) VAL=0.9 FALL=1 TARG v({o}) VAL=0.9 RISE=1")
    meas.append(".meas tran tplh_c4 TRIG v(c0) VAL=0.9 RISE=1 TARG v(c4) VAL=0.9 RISE=1")
    meas.append(".meas tran tphl_c4 TRIG v(c0) VAL=0.9 FALL=1 TARG v(c4) VAL=0.9 FALL=1")
    d = os.path.join(ROOT, "spice" if kind == "pre" else "post")
    inc = "add4l.cir" if kind == "pre" else "add4l_ext.cir"
    cir = write(os.path.join(d, "tb_critical.cir"), "CLA critical path", inc, inst + "\n" + body, "1p 5n", meas)
    t = f"P1_Q9_critical_{kind}"
    m, _ = run(cir, [(t, stack(["c0", "c4", "s3", "s2", "s1", "s0"]))])
    m = {k: v for k, v in m.items() if k.startswith("tp")}
    m["tpd_max"] = max(v for v in m.values() if v)
    m["worst"] = max((v, k) for k, v in m.items() if k != "tpd_max" and v)[1]
    return m


def WORST():
    w = json.load(open(os.path.join(RES, "worst.json")))["post"][0]
    return tuple(w[1]), tuple(w[2])


def worstvec(kind):
    """Worst transition found by the post-layout random search (results/worst.json)."""
    ports = [f"a{i}" for i in range(4)] + [f"b{i}" for i in range(4)] + ["c0"] + [f"s{i}" for i in range(4)] + ["c4"]
    inst = "Xadd " + " ".join(ports) + " vdd 0 add4l"
    w0, w1 = WORST()
    vec = [w0, w1, w0]
    A, B, C = zip(*vec)
    body = bus("a", A, 4, T) + "\n" + bus("b", B, 4, T) + "\n" + pwl("Vc0", "c0", list(C), T)
    meas = []
    for o in ("s0", "s1", "s2", "s3", "c4"):
        meas.append(f".meas tran set1_{o} WHEN v({o})=0.9 CROSS=LAST FROM=2.0n TO=4.0n")
        meas.append(f".meas tran set2_{o} WHEN v({o})=0.9 CROSS=LAST FROM=4.0n TO=6.0n")
    d = os.path.join(ROOT, "spice" if kind == "pre" else "post")
    inc = "add4l.cir" if kind == "pre" else "add4l_ext.cir"
    cir = write(os.path.join(d, "tb_worstvec.cir"), "CLA worst vector", inc, inst + "\n" + body, "1p 6n", meas)
    m, _ = run(cir, [(f"P1_Q9_worstvec_{kind}", stack(["a3", "b3", "c4", "s3", "s2", "s1", "s0"]) +
                      " xlimit 1.5n 6n")])
    r = {}
    for k, v in m.items():
        if v and k.startswith("set1_"):
            r["fwd_" + k[5:]] = v - (2e-9 + TR / 2)
        if v and k.startswith("set2_"):
            r["rev_" + k[5:]] = v - (4e-9 + TR / 2)
    r["tpd_max"] = max(r.values())
    r["worst"] = max((v, k) for k, v in r.items() if k != "tpd_max")[1]
    return r


if __name__ == "__main__":
    what = sys.argv[1:] or ["pg", "cla", "sum", "adder", "critical"]
    fn = dict(pg=pg, cla=cla, sum=sm, adder=adder, critical=critical, worstvec=worstvec)
    path = os.path.join(RES, "blocks.json")
    out = json.load(open(path)) if os.path.exists(path) else {}
    for w in what:
        for kind in ("pre", "post"):
            out[f"{w}_{kind}"] = r = fn[w](kind)
            print(w, kind, {k: v for k, v in r.items() if k not in ("vec",)})
    json.dump(out, open(path, "w"), indent=1)
