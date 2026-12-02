"""Iteration 3 (full domino) simulations for every question of Parts I and II, schematic (pre) and
extracted layout (post). Plot titles: SahilSindiri_2025102065_IT3_<question>.

Timing convention of the domino design: the clock edge that matters for a domino gate is the rising
edge of CK (start of evaluation). Delays of the domino logic are measured from CK rising (50 %) to
the 50 % point of the slowest rising output. Every output of a domino gate is reset to 0 during
precharge and can only rise during evaluation, so a logic transition is always a 0 -> 1 edge.
"""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from sim import *
import re

_run_plain = run


FALLBACK_OPTS = (".options method=gear",
                 ".options method=gear rshunt=1e12 gmin=1e-11",
                 ".options rshunt=1e12 reltol=2e-3 abstol=1e-11 vntol=1e-5 itl4=50")


def _aborted(log):
    return "aborted" in (log or "") or "Timestep too small" in (log or "")


def run(cir, plots=(), timeout=600, **kw):
    """sim.run with retries when ngspice aborts on a numerical 'timestep too small' (a solver problem,
    not a circuit failure): clock shifted by 0.5 ps, then Gear integration, then Gear with a shunt
    resistance and 2 ps maximum step, then relaxed tolerances."""
    m, log = _run_plain(cir, plots, timeout=timeout, **kw)
    if not _aborted(log):
        return m, log
    base = "\n".join(l for l in open(cir).read().split("\n") if not l.startswith(".options"))
    # the usual cause: a clock PULSE edge (td + k*per, accumulated in floating point) lands within ~1e-24 s
    # of an input PWL breakpoint; moving the clock 0.5 ps later separates the breakpoints
    shifted = re.sub(r"^(Vclk \S+ \S+ PULSE\(\S+ \S+ )([0-9.]+)p", lambda mm: f"{mm.group(1)}{float(mm.group(2)) + 0.5:g}p",
                     base, count=1, flags=re.M)
    for opt in ("",) + FALLBACK_OPTS:
        txt = (shifted if opt == "" else base).replace(".control", opt + "\n.control", 1) if opt else shifted
        if "rshunt" in opt and "gear" in opt:
            txt = re.sub(r"^(\.tran \S+ \S+)\s*$", r"\1 0 2p", txt, flags=re.M)
        open(cir, "w").write(txt)
        print(f"   (numerical abort in {os.path.basename(cir)}, retrying with '{opt or 'clock shifted by 0.5 ps'}')", flush=True)
        m, log = _run_plain(cir, plots, timeout=timeout, **kw)
        if not _aborted(log):
            break
    return m, log

RES = os.path.join(ROOT, "results")
TB = 2e-9           # block-test period
PRE_W = 0.4e-9      # ideal-CK precharge width used in the block tests


def CKN(kind, inst="xadd"):
    """CK node of the adder instance: hierarchical in the schematic, renamed net 'ck' in the flat extraction."""
    return f"{inst}.xad.ck" if kind == "pre" else f"{inst}.ck"


def CKT(kind):
    return "xtop.xad.ck" if kind == "pre" else "xtop.ad_ck"


def d_inc(kind, mod):
    d = os.path.join(ROOT, "spice" if kind == "pre" else "post")
    return d, (f"{mod}.cir" if kind == "pre" else f"{mod}_ext.cir")


def tagq(kind, pre_q, post_q, name):
    return f"IT3_P1_{pre_q if kind == 'pre' else post_q}_{name}" + ("" if kind == "pre" else "_post")


def rail(prefix, vals, width, T, t0, inv=False, src="V"):
    return "\n".join(pwl(f"{src}{prefix}{i}", f"{prefix}{i}", [((v >> i) & 1) ^ inv for v in vals], T, t0)
                     for i in range(width))


def ck_src(T):
    return f"Vck ck 0 PULSE(0 1.8 {fmt(PRE_W)} 50p 50p {fmt(T - PRE_W - 100e-12)} {fmt(T)})"


def sample(nets, n, T, back=0.1e-9):
    return [f".meas tran {x}_{k} FIND v({x}) AT={fmt(k * T + T - back)}" for k in range(n) for x in nets]


def readback(m, nets, n):
    return [sum((1 << i) for i, x in enumerate(nets) if (m.get(f"{x}_{k}") or 0) > 0.9) for k in range(n)]


def evdelay(nets, n, T, ref="ck", t_ref=PRE_W + 25e-12):
    """CK rising -> output rising, per cycle and output (only outputs that rise)."""
    out = []
    for k in range(n):
        for x in nets:
            out.append(f".meas tran dl_{x}_{k} TRIG v({ref}) VAL=0.9 RISE=1 TD={fmt(k * T + t_ref - 0.2e-9)} "
                       f"TARG v({x}) VAL=0.9 RISE=1 TD={fmt(k * T + t_ref - 0.05e-9)}")
    return out


def maxdelay(m, nets, n, T):
    best = (0, None, None)
    for k in range(n):
        for x in nets:
            v = m.get(f"dl_{x}_{k}")
            if v and 0 < v < T * 0.9 and v > best[0]:
                best = (v, k, x)
    return best


# ------------------------------------------------------------------ blocks (Q3 pre / Q5 post)
PGA = [0, 15, 0, 15, 5, 10, 3, 12, 0]
PGB = [0, 0, 15, 15, 10, 10, 6, 9, 0]


def pg(kind):
    n = len(PGA)
    d, inc = d_inc(kind, "pg4")
    ports = ([f"at{i}" for i in range(4)] + [f"af{i}" for i in range(4)] + [f"bt{i}" for i in range(4)] +
             [f"bf{i}" for i in range(4)] + ["ck"] + [f"{x}{i}" for x in ("g", "k", "pt", "pf") for i in range(4)])
    body = ["Xpg " + " ".join(ports) + " vdd 0 pg4", ck_src(TB),
            rail("at", PGA, 4, TB, 0.1e-9), rail("af", PGA, 4, TB, 0.1e-9, True),
            rail("bt", PGB, 4, TB, 0.1e-9), rail("bf", PGB, 4, TB, 0.1e-9, True)]
    body += [f"C{x}{i} {x}{i} 0 5f" for x in ("g", "k", "pt", "pf") for i in range(4)]
    outs = {x: [f"{x}{i}" for i in range(4)] for x in ("g", "k", "pt", "pf")}
    allo = sum(outs.values(), [])
    meas = sample(allo, n, TB) + evdelay(allo, n, TB)
    cir = write(os.path.join(d, f"tb_pg_{kind}.cir"), f"domino PG {kind}", inc, "\n".join(body),
                f"1p {fmt(n * TB)}", meas)
    t = tagq(kind, "Q3", "Q5", "PG")
    m, _ = run(cir, [(t + "_bit0", stack(["ck", "at0", "bt0", "g0", "k0", "pt0", "pf0"])),
                     (t + "_all", stack(["ck"] + [f"pt{i}" for i in range(3, -1, -1)] + [f"g{i}" for i in range(3, -1, -1)]))])
    got = {x: readback(m, outs[x], n) for x in outs}
    exp = {"g": [a & b for a, b in zip(PGA, PGB)], "k": [(~a & ~b) & 15 for a, b in zip(PGA, PGB)],
           "pt": [a ^ b for a, b in zip(PGA, PGB)], "pf": [(~(a ^ b)) & 15 for a, b in zip(PGA, PGB)]}
    dl = maxdelay(m, allo, n, TB)
    return dict(A=PGA, B=PGB, got=got, exp=exp, ok=got == exp, tpd_ck=dl[0], worst_out=dl[2])


CLAV = [(0b0000, 0b0000, 0b1111, 0), (0b1111, 0b0000, 0b0000, 1), (0b1111, 0b0000, 0b0000, 0),
        (0b1110, 0b0001, 0b0000, 0), (0b0000, 0b1111, 0b0000, 0), (0b0100, 0b0010, 0b1001, 0),
        (0b1011, 0b0000, 0b0100, 1), (0b0000, 0b0000, 0b1111, 1), (0b0110, 0b1001, 0b0000, 1)]


def cla(kind):
    n = len(CLAV)
    P, G, K, C0 = zip(*CLAV)
    d, inc = d_inc(kind, "cla")
    ports = ([f"pt{i}" for i in range(4)] + [f"g{i}" for i in range(4)] + [f"k{i}" for i in range(4)] +
             ["c0t", "c0f", "ck"] + [f"c{i}t" for i in range(1, 5)] + [f"c{i}f" for i in range(1, 5)])
    body = ["Xcla " + " ".join(ports) + " vdd 0 cla", ck_src(TB), rail("pt", P, 4, TB, 0.1e-9),
            rail("g", G, 4, TB, 0.1e-9), rail("k", K, 4, TB, 0.1e-9),
            pwl("Vc0t", "c0t", list(C0), TB, 0.1e-9), pwl("Vc0f", "c0f", [1 - c for c in C0], TB, 0.1e-9)]
    ct, cf = [f"c{i}t" for i in range(1, 5)], [f"c{i}f" for i in range(1, 5)]
    body += [f"C{x} {x} 0 5f" for x in ct + cf]
    meas = sample(ct + cf, n, TB) + evdelay(ct + cf, n, TB)
    cir = write(os.path.join(d, f"tb_cla_{kind}.cir"), f"domino carry look-ahead {kind}", inc, "\n".join(body),
                f"1p {fmt(n * TB)}", meas)
    t = tagq(kind, "Q3", "Q5", "CLA")
    m, _ = run(cir, [(t, stack(["ck", "c0t"] + ct[::-1] + cf[::-1]))])
    exp_t, exp_f = [], []
    for p, g, k, c in CLAV:
        cs, out = c, 0
        for i in range(4):
            cs = ((g >> i) & 1) | (((p >> i) & 1) & cs)
            out |= cs << i
        exp_t.append(out)
        cs, out = 1 - c, 0
        for i in range(4):
            cs = ((k >> i) & 1) | (((p >> i) & 1) & cs)
            out |= cs << i
        exp_f.append(out)
    got_t, got_f = readback(m, ct, n), readback(m, cf, n)
    dl = maxdelay(m, ct + cf, n, TB)
    return dict(vec=CLAV, ct=got_t, cf=got_f, exp_t=exp_t, exp_f=exp_f, ok=(got_t, got_f) == (exp_t, exp_f),
                tpd_ck=dl[0], worst_out=dl[2])


SMP = [0, 15, 0, 15, 5, 10, 3, 12]
SMC = [0, 0, 15, 15, 10, 10, 6, 9]


def sm(kind):
    n = len(SMP)
    d, inc = d_inc(kind, "sum4")
    ports = ([f"pt{i}" for i in range(4)] + [f"pf{i}" for i in range(4)] + [f"ct{i}" for i in range(4)] +
             [f"cf{i}" for i in range(4)] + ["ck"] + [f"s{i}" for i in range(4)])
    body = ["Xs " + " ".join(ports) + " vdd 0 sum4", ck_src(TB), rail("pt", SMP, 4, TB, 0.1e-9),
            rail("pf", SMP, 4, TB, 0.1e-9, True), rail("ct", SMC, 4, TB, 0.1e-9), rail("cf", SMC, 4, TB, 0.1e-9, True)]
    sn = [f"s{i}" for i in range(4)]
    body += [f"C{x} {x} 0 5f" for x in sn]
    meas = sample(sn, n, TB) + evdelay(sn, n, TB)
    cir = write(os.path.join(d, f"tb_sum_{kind}.cir"), f"domino sum {kind}", inc, "\n".join(body),
                f"1p {fmt(n * TB)}", meas)
    t = tagq(kind, "Q3", "Q5", "SUM")
    m, _ = run(cir, [(t + "_bit0", stack(["ck", "pt0", "ct0", "s0"])), (t + "_all", stack(["ck"] + sn[::-1]))])
    got, exp = readback(m, sn, n), [p ^ c for p, c in zip(SMP, SMC)]
    dl = maxdelay(m, sn, n, TB)
    return dict(P=SMP, C=SMC, s=got, exp=exp, ok=got == exp, tpd_ck=dl[0], worst_out=dl[2])


# ------------------------------------------------------------------ 4-bit adder with loads (add4l)
ADDP = ["at", "af", "bt", "bf"]


def add_ports():
    return ([f"at{i}" for i in range(4)] + [f"af{i}" for i in range(4)] + [f"bt{i}" for i in range(4)] +
            [f"bf{i}" for i in range(4)] + ["c0t", "c0f", "clk"] + [f"s{i}" for i in range(4)] + ["c4t", "c4f"])


def add_body(vec, T, t_in=0.25e-9):
    """Clock rises at T/2 + kT; vector k is applied t_in after that edge (inside the precharge window)."""
    A, B, C = zip(*vec)
    t0 = T / 2 + t_in - T
    body = ["Xadd " + " ".join(add_ports()) + " vdd 0 add4l",
            f"Vclk clk 0 PULSE(0 1.8 {fmt(T / 2)} 50p 50p {fmt(T / 2 - 50e-12)} {fmt(T)})",
            rail("at", A, 4, T, t0 + T), rail("af", A, 4, T, t0 + T, True),
            rail("bt", B, 4, T, t0 + T), rail("bf", B, 4, T, t0 + T, True),
            pwl("Vc0t", "c0t", list(C), T, t0 + T), pwl("Vc0f", "c0f", [1 - c for c in C], T, t0 + T)]
    return body


ADDVEC = [(0, 0, 0), (1, 1, 0), (15, 1, 0), (5, 10, 1), (7, 8, 0), (15, 15, 1), (9, 6, 1),
          (3, 12, 0), (15, 0, 1), (6, 9, 0), (11, 13, 1), (8, 8, 0)]
OUT5 = [f"s{i}" for i in range(4)] + ["c4t"]


def adder(kind, T=2e-9):
    d, inc = d_inc(kind, "add4l")
    vec = ADDVEC
    n = len(vec)
    body = add_body(vec, T)
    # vector k evaluates in [T/2 + kT + window, T/2 + (k+1)T): sample just before the next edge
    meas = [f".meas tran {x}_{k} FIND v({x}) AT={fmt(T / 2 + (k + 1) * T - 40e-12)}" for k in range(n) for x in OUT5]
    cir = write(os.path.join(d, f"tb_adder_{kind}.cir"), f"domino adder {kind}", inc, "\n".join(body),
                f"1p {fmt(T / 2 + n * T + 0.2e-9)}", meas)
    t = tagq(kind, "Q3", "Q5", "ADDER4")
    m, _ = run(cir, [(t, stack(["clk", CKN(kind), "c4t", "s3", "s2", "s1", "s0"]))])
    got = readback({f"{x}_{k}": m.get(f"{x}_{k}") for k in range(n) for x in OUT5}, OUT5, n)
    exp = [a + b + c for a, b, c in vec]
    return dict(vec=vec, out=got, exp=exp, ok=got == exp)


def critical(kind, T=2e-9):
    """Hint vector of Q9: A = 1111, B = 0000, C0: 0 -> 1 (and back). Delays from the CK rising
    edge of the evaluation that follows the C0 change, and from the C0 edge itself."""
    d, inc = d_inc(kind, "add4l")
    vec = [(15, 0, 0), (15, 0, 0), (15, 0, 1), (15, 0, 0), (15, 0, 1)]
    body = add_body(vec, T)
    ck = CKN(kind)
    meas = []
    # cycle 2 (C0 = 1): c4 rises, sums stay 0 ; cycle 3 (C0 = 0): sums rise, c4 stays 0
    e2, e3 = T / 2 + 2 * T, T / 2 + 3 * T
    for o in ("c4t",):
        meas.append(f".meas tran ck_{o} TRIG v({ck}) VAL=0.9 RISE=1 TD={fmt(e2)} TARG v({o}) VAL=0.9 RISE=1 TD={fmt(e2)}")
        meas.append(f".meas tran c0_{o} TRIG v(c0t) VAL=0.9 RISE=1 TD={fmt(e2)} TARG v({o}) VAL=0.9 RISE=1 TD={fmt(e2)}")
    for o in ("s0", "s1", "s2", "s3"):
        meas.append(f".meas tran ck_{o} TRIG v({ck}) VAL=0.9 RISE=1 TD={fmt(e3)} TARG v({o}) VAL=0.9 RISE=1 TD={fmt(e3)}")
        meas.append(f".meas tran c0_{o} TRIG v(c0t) VAL=0.9 FALL=1 TD={fmt(e3)} TARG v({o}) VAL=0.9 RISE=1 TD={fmt(e3)}")
        # precharge reset of the sums after the C0 = 1 edge (the 1 -> 0 'tpHL' of a domino output)
        meas.append(f".meas tran rst_{o} TRIG v(clk) VAL=0.9 RISE=1 TD={fmt(e2 - 0.1e-9)} TARG v({o}) VAL=0.9 FALL=1 TD={fmt(e2 - 0.1e-9)}")
    meas.append(f".meas tran rst_c4t TRIG v(clk) VAL=0.9 RISE=1 TD={fmt(e3 - 0.1e-9)} TARG v(c4t) VAL=0.9 FALL=1 TD={fmt(e3 - 0.1e-9)}")
    meas.append(f".meas tran pre_win TRIG v({ck}) VAL=0.9 FALL=1 TD={fmt(e2)} TARG v({ck}) VAL=0.9 RISE=1 TD={fmt(e2)}")
    meas.append(f".meas tran clk_ck TRIG v(clk) VAL=0.9 RISE=1 TD={fmt(e2 - 0.1e-9)} TARG v({ck}) VAL=0.9 RISE=1 TD={fmt(e2)}")
    meas.append(f".meas tran clk_ckf TRIG v(clk) VAL=0.9 RISE=1 TD={fmt(e2 - 0.1e-9)} TARG v({ck}) VAL=0.9 FALL=1 TD={fmt(e2 - 0.1e-9)}")
    cir = write(os.path.join(d, "tb_critical.cir"), "domino CLA critical path (hint vector)", inc, "\n".join(body),
                f"1p {fmt(T / 2 + 5 * T)}", meas)
    t = f"IT3_P1_Q9_critical_{kind}"
    m, _ = run(cir, [(t, stack(["clk", ck, "c0t", "c4t", "s3", "s2", "s1", "s0"]) +
                      f" xlimit {fmt(e2 - 0.3e-9)} {fmt(e3 + T)}")])
    r = {k: v for k, v in m.items() if k[:3] in ("ck_", "c0_", "rst", "pre", "clk")}
    ev = {k: v for k, v in r.items() if k.startswith("ck_") and v}
    r["tpd_eval"] = max(ev.values())
    r["worst"] = max((v, k) for k, v in ev.items())[1][3:]
    r["tpd_from_c0"] = max(v for k, v in r.items() if k.startswith("c0_") and v)
    return r


def search(kind, T=1.6e-9):
    """Exhaustive worst case: all 512 (A, B, C0) vectors, one per cycle; slowest rising output
    after CK rises. (The previous vector does not matter for a domino gate: it is precharged.)"""
    d, inc = d_inc(kind, "add4l")
    vec = [(a, b, c) for c in (0, 1) for a in range(16) for b in range(16)]
    rnd = random.Random(1)
    rnd.shuffle(vec)
    n = len(vec)
    body = add_body(vec, T)
    ck = CKN(kind)
    outs = OUT5 + ["c4f"]
    c = ["run", f"let nvec = {n}", f"let dly_ps = vector({n})*0", f"let who = vector({n})*0", "let k = 0",
         "while k < nvec", f"  let t0 = {T / 2:g} + k*{T:g}", f"  let t1 = t0 + {T:g} - 1e-12",
         f"  meas tran tck when v({ck})=0.9 rise=1 from=$&t0 to=$&t1", "  let j = 0",
         "  foreach o " + " ".join(outs),
         "    let tl = -1",
         "    meas tran tl when v($o)=0.9 rise=1 from=$&tck to=$&t1",
         "    if tl > 0",
         "      let dd = (tl - tck)*1e12",
         "      if dd > dly_ps[k]",
         "        let dly_ps[k] = dd",
         "        let who[k] = j",
         "      end",
         "    end",
         "    let j = j + 1",
         "  end",
         "  let k = k + 1",
         "end",
         "print dly_ps who",
         "echo SEARCH_DONE"]
    txt = ["domino adder exhaustive worst case", ".include TSMC_180nm.txt", f".include {inc}", "Vdd vdd 0 1.8"]
    txt += body + [f".tran 2p {fmt(T / 2 + n * T + 0.1e-9)}", ".control"] + c + [".endc", ".end"]
    cir = os.path.join(d, "tb_worst.cir")
    open(cir, "w").write("\n".join(txt) + "\n")
    _, log = run(cir, timeout=20000)
    import re
    sect = log[log.index("dly_ps"):log.index("SEARCH_DONE")]
    return parse_search(sect, vec, outs, n)


def parse_search(sect, vec, outs, n):
    import re
    rows = re.findall(r"^(\d+)\t[-0-9.e+]+\t([-0-9.e+]+)\t([-0-9.e+]+)", sect, re.M)
    rows = {int(k): (dd, w) for k, dd, w in rows if int(k) < n}
    res = sorted(((float(dd) * 1e-12, vec[k], outs[int(float(w))]) for k, (dd, w) in rows.items()), reverse=True)
    hist = [r[0] for r in res]
    return dict(top=res[:10], all_delays=hist, n=n)


# ------------------------------------------------------------------ full registered circuit (top4)
PORTS = [f"a{i}" for i in range(4)] + [f"b{i}" for i in range(4)] + ["cin", "clk"] + [f"sq{i}" for i in range(4)] + ["cq4"]
OUTS = [f"sq{i}" for i in range(4)] + ["cq4"]
FUNCVEC = [(0, 0, 0), (15, 0, 0), (15, 0, 1), (15, 0, 1), (15, 0, 0), (7, 8, 1), (9, 9, 0), (3, 12, 1),
           (10, 5, 0), (15, 15, 1), (1, 14, 0), (0, 0, 0)]


def top_bench(kind, Tc, vec, name, extra_meas=()):
    d, inc = d_inc(kind, "top4")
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
    return write(os.path.join(d, f"tb_{name}.cir"), f"{name} registered domino CLA adder", inc, "\n".join(body),
                 f"2p {fmt(n * Tc)}", meas), n


def top_check(m, vec):
    got, exp = [], []
    for k in range(len(vec) - 2):
        got.append(sum((1 << i) for i, o in enumerate(OUTS) if (m.get(f"{o}_{k}") or 0) > 0.9))
        exp.append(sum(vec[k]))
    return got, exp


def functional(kind, Tc, tag, vec=FUNCVEC, plot=True):
    cir, n = top_bench(kind, Tc, vec, f"top_{tag}")
    plots = [(tag, stack(["clk", CKT(kind), "cin", "a3", "b3", "cq4", "sq3", "sq2", "sq1", "sq0"]))] if plot else []
    m, log = run(cir, plots, timeout=6000)
    got, exp = top_check(m, vec)
    return dict(Tc=Tc, got=got, exp=exp, ok=got == exp)


def clk_to_out(kind, Tc=3e-9):
    """Registered circuit: clk edge -> CK rise (precharge overhead) and clk edge -> last internal
    sum/carry rise for the hint vector (C0 = 0 makes S rise through the false-carry chain, C0 = 1
    makes C4 rise through the true-carry chain)."""
    vec = [(15, 0, 0), (15, 0, 0), (15, 0, 1), (15, 0, 0), (15, 0, 1), (15, 0, 0), (0, 0, 0)]
    cir, n = top_bench(kind, Tc, vec, f"top_clk2out_{kind}", [])
    meas = []
    # vector k is captured at the edge (k + 0.5) Tc and evaluated after it
    for k, outs in ((2, ["c4"]), (3, ["s0", "s1", "s2", "s3"])):
        e = (k + 0.5) * Tc
        for o in outs:
            meas.append(f".meas tran e{k}_{o} TRIG v(clk) VAL=0.9 RISE=1 TD={fmt(e - 0.1e-9)} "
                        f"TARG v(xtop.{o}) VAL=0.9 RISE=1 TD={fmt(e)}")
        meas.append(f".meas tran e{k}_ck TRIG v(clk) VAL=0.9 RISE=1 TD={fmt(e - 0.1e-9)} "
                    f"TARG v({CKT(kind)}) VAL=0.9 RISE=1 TD={fmt(e)}")
        meas.append(f".meas tran e{k}_tcq TRIG v(clk) VAL=0.9 RISE=1 TD={fmt(e - 0.1e-9)} "
                    f"TARG v(xtop.rc0) VAL=0.9 CROSS=1 TD={fmt(e)}")
    txt = open(cir).read().replace(".control", "\n".join(meas) + "\n.control")
    open(cir, "w").write(txt)
    tag = "IT3_P1_Q6_clk_to_out_pre" if kind == "pre" else "IT3_P1_Q8_clk_to_out_post"
    e = 2.5 * Tc
    m, _ = run(cir, [(tag, stack(["clk", CKT(kind), "xtop.rc0", "xtop.c4", "xtop.s3", "xtop.s2", "xtop.s1", "xtop.s0"]) +
                      f" xlimit {fmt(e - 0.3e-9)} {fmt(e + 2 * Tc)}")], timeout=6000)
    r = {k: v for k, v in m.items() if k.startswith("e2_") or k.startswith("e3_")}
    r["max"] = max(v for k, v in r.items() if v and not k.endswith("_ck") and not k.endswith("_tcq"))
    r["clk_ck"] = max(r.get("e2_ck") or 0, r.get("e3_ck") or 0)
    return r


def fmax_sweep(kind, lo=0.8e-9, hi=2.0e-9, step=10e-12, seed=3, nrand=30):
    """Shortest clock period at which the registered circuit produces correct results for the
    worst vectors and random vectors (bisection on a 10 ps grid)."""
    rnd = random.Random(seed)
    vec = [(0, 0, 0), (15, 0, 0), (15, 0, 1), (0, 15, 0), (15, 0, 1), (15, 15, 1), (15, 0, 0), (5, 10, 1),
           (10, 5, 0), (15, 0, 1), (0, 15, 0)]
    vec += [(rnd.randrange(16), rnd.randrange(16), rnd.randrange(2)) for _ in range(nrand)]
    vec += worst_vectors(kind)
    tried = {}

    def ok(T):
        T = round(T / step) * step
        if T not in tried:
            cir, n = top_bench(kind, T, vec, f"top_fsweep_{kind}")
            m, log = run(cir, timeout=6000)
            got, exp = top_check(m, vec)
            tried[T] = got == exp
            print(f"   fmax sweep {kind}: T={T * 1e12:.0f} ps -> {'PASS' if tried[T] else 'FAIL'}", flush=True)
        return tried[T]

    assert ok(hi), "fails at the upper bound"
    a, b = lo, hi
    if ok(a):
        b = a
    while b - a > step * 1.01:
        mid = round((a + b) / 2 / step) * step
        if ok(mid):
            b = mid
        else:
            a = mid
    return dict(T_min=b, f_max=1 / b, tried={f"{k * 1e12:.0f}": v for k, v in sorted(tried.items())})


def worst_vectors(kind, n=8):
    """Slowest single vectors of the exhaustive search, each preceded by (0, 0, 0)."""
    f = os.path.join(RES, "it3", f"search_{kind}.json")
    if not os.path.exists(f):
        return []
    out = []
    for t in json.load(open(f))["top"][:n]:
        out += [(0, 0, 0), tuple(t[1])]
    return out


def fmax_required(kind):
    """Same rule as iterations 1 and 2: T = (clock edge -> slowest sum) + t_setup, on a 10 ps grid, then
    verified by simulating the complete circuit with the worst vectors at that period."""
    tsu = 156e-12 if kind == "pre" else 164e-12
    ck = json.load(open(os.path.join(RES, "it3", f"clk2out_{kind}.json")))["clk_ck"]
    ev = json.load(open(os.path.join(RES, "it3", f"search_{kind}.json")))["top"][0][0]
    T = round(-(-(ck + ev + tsu) // 10e-12) * 10e-12, 13)
    vec = FUNCVEC[:-1] + worst_vectors(kind) + [(0, 0, 0)]
    r = functional(kind, T, f"IT3_P1_Q10_fmax_verified_{kind}", vec=vec)
    return dict(T=T, f=1 / T, clk_ck=ck, eval_worst=ev, tsu=tsu, ok=r["ok"], got=r["got"], exp=r["exp"], vec=vec)


def power(kind, Tc, ncyc=10, seed=3, tag=None):
    rnd = random.Random(seed)
    vec = [(rnd.randrange(16), rnd.randrange(16), rnd.randrange(2)) for _ in range(ncyc + 2)]
    t1, t2 = 2 * Tc, (2 + ncyc) * Tc
    meas = [f".meas tran iavg AVG i(Vdd) FROM={fmt(t1)} TO={fmt(t2)}", ".meas tran pavg PARAM='-1.8*iavg'"]
    cir, n = top_bench(kind, Tc, vec, f"top_power_{kind}", meas)
    plots = [(tag, f"p_vdd xlimit {fmt(t1)} {fmt(t2)}", ['let p_vdd = -1.8*"i(vdd)"'])] if tag else []
    m, _ = run(cir, plots, timeout=6000)
    got, exp = top_check(m, vec)
    return dict(Tc=Tc, pavg=-1.8 * m["iavg"] if m.get("iavg") else None, ok=got == exp, vec=vec)


# ------------------------------------------------------------------ Part II
def p2ports(mod):
    p = [f"a{i}" for i in range(8)] + [f"b{i}" for i in range(8)] + ["c0"]
    p += ["mode"] if mod == "simd8" else []
    return p + ["clk"] + [f"s{i}" for i in range(8)] + ["c8"]


def gate(kind):
    d, inc = d_inc(kind, "gate")
    # the gate sees domino rails: both 0 in precharge, one of them rises in evaluation
    T = 2e-9
    body = ["Xg c4t c4f mode cin1t cin1f vdd 0 gate", "Ccin1t cin1t 0 10f", "Ccin1f cin1f 0 10f",
            pwl("Vc4t", "c4t", [0, 1, 0, 0, 0, 1, 0, 0], T / 2), pwl("Vc4f", "c4f", [0, 0, 0, 1, 0, 0, 0, 1], T / 2),
            pwl("Vmode", "mode", [0, 0, 0, 0, 1, 1, 1, 1], T / 2)]
    meas = [".meas tran tplh_t TRIG v(c4t) VAL=0.9 RISE=1 TARG v(cin1t) VAL=0.9 RISE=1",
            ".meas tran tplh_f TRIG v(c4f) VAL=0.9 RISE=1 TARG v(cin1f) VAL=0.9 RISE=1",
            ".meas tran tphl_t TRIG v(c4t) VAL=0.9 FALL=1 TARG v(cin1t) VAL=0.9 FALL=1",
            ".meas tran vmax_t_mode1 MAX v(cin1t) FROM=4.3n TO=8n",
            ".meas tran vmin_f_mode1 MIN v(cin1f) FROM=4.3n TO=8n"]
    cir = write(os.path.join(d, "tb_gate.cir"), "dual-rail carry gating cell", inc, "\n".join(body), "1p 8n", meas)
    tag = "IT3_P2_Q2_gate_pre" if kind == "pre" else "IT3_P2_Q2_gate_post"
    m, _ = run(cir, [(tag, stack(["mode", "c4t", "c4f", "cin1t", "cin1f"]))])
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


def p2_body(mod, vec, T, mode=None, t_in=0.25e-9):
    A, B, C = [v[0] for v in vec], [v[1] for v in vec], [v[2] for v in vec]
    t0 = T / 2 + t_in
    body = ["X1 " + " ".join(p2ports(mod)) + f" vdd 0 {mod}",
            f"Vclk clk 0 PULSE(0 1.8 {fmt(T / 2)} 50p 50p {fmt(T / 2 - 50e-12)} {fmt(T)})",
            "\n".join(pwl(f"Va{i}", f"a{i}", [(a >> i) & 1 for a in A], T, t0) for i in range(8)),
            "\n".join(pwl(f"Vb{i}", f"b{i}", [(b >> i) & 1 for b in B], T, t0) for i in range(8)),
            pwl("Vc0", "c0", C, T, t0)]
    if mod == "simd8":
        if mode is None:
            body.append(pwl("Vmode", "mode", [v[3] for v in vec], T, t0))
        else:
            body.append(f"Vmode mode 0 {1.8 if mode else 0}")
    return body


def p2_functional(kind, mod, T=3e-9):
    d, inc = d_inc(kind, mod)
    vec = VEC8
    n = len(vec)
    body = p2_body(mod, vec, T)
    outs = [f"s{i}" for i in range(8)] + ["c8"]
    meas = [f".meas tran {o}_{k} FIND v({o}) AT={fmt(T / 2 + (k + 1) * T - 40e-12)}" for k in range(n) for o in outs]
    cir = write(os.path.join(d, f"tb_{mod}_func.cir"), f"{mod} functional (domino)", inc, "\n".join(body),
                f"1p {fmt(T / 2 + n * T + 0.1e-9)}", meas)
    tag = f"IT3_P2_Q1_{mod}_func_{kind}"
    sig = (["mode"] if mod == "simd8" else []) + ["clk", "c0", "c8"] + [f"s{i}" for i in range(7, -1, -1)]
    m, _ = run(cir, [(tag, stack(sig))], timeout=6000)
    got = [sum((1 << i) for i, o in enumerate(outs) if (m.get(f"{o}_{k}") or 0) > 0.9) for k in range(n)]
    exp = [expected(a, b, c, mo if mod == "simd8" else 0) for a, b, c, mo in vec]
    return dict(got=got, exp=exp, ok=got == exp)


def p2_tpd(kind, mod, mode, T=3e-9):
    """Worst-case carry vector A = 0xFF, B = 0x00. C0 = 1: C8 rises through both carry chains
    (true rail); C0 = 0: S7 rises through both false-rail chains. Delays from the CK rising edge of
    the lower CLA (evaluation start) to the output."""
    d, inc = d_inc(kind, mod)
    vec = [(0xFF, 0x00, 0), (0xFF, 0x00, 0), (0xFF, 0x00, 1), (0xFF, 0x00, 0), (0xFF, 0x00, 1)]
    body = p2_body(mod, vec, T, mode)
    ck = "x1.xlo.ck" if kind == "pre" else "x1.ck_lo"
    e2, e3 = T / 2 + 2 * T, T / 2 + 3 * T
    meas = []
    outs1 = ["c8"] if mode == 0 else ["s4", "s5", "s6", "s7"]
    outs0 = [f"s{i}" for i in range(8)]
    for o in outs1:
        meas.append(f".meas tran r1_{o} TRIG v({ck}) VAL=0.9 RISE=1 TD={fmt(e2)} TARG v({o}) VAL=0.9 RISE=1 TD={fmt(e2)}")
    for o in outs0:
        meas.append(f".meas tran r0_{o} TRIG v({ck}) VAL=0.9 RISE=1 TD={fmt(e3)} TARG v({o}) VAL=0.9 RISE=1 TD={fmt(e3)}")
    meas.append(f".meas tran clk_ck TRIG v(clk) VAL=0.9 RISE=1 TD={fmt(e2 - 0.1e-9)} TARG v({ck}) VAL=0.9 RISE=1 TD={fmt(e2)}")
    if mode == 1:
        meas.append(f".meas tran c8max MAX v(c8) FROM={fmt(e2)} TO={fmt(e3)}")
    name = f"tb_{mod}_tpd_m{mode}"
    cir = write(os.path.join(d, name + ".cir"), f"{mod} worst carry (domino)", inc, "\n".join(body),
                f"1p {fmt(T / 2 + 5 * T)}", meas)
    tag = f"IT3_P2_Q3_{mod}_mode{mode}_{kind}" if mod == "simd8" else f"IT3_P2_Q4_{mod}_{kind}"
    sig = ["clk", ck, "c0", "c8", "s7", "s6", "s5", "s4", "s3", "s0"]
    m, _ = run(cir, [(tag, stack(sig) + f" xlimit {fmt(e2 - 0.3e-9)} {fmt(e3 + T)}")], timeout=6000)
    r = {k: v for k, v in m.items() if k[:3] in ("r1_", "r0_", "clk", "c8m")}
    dl = {k: v for k, v in r.items() if k[:3] in ("r1_", "r0_") and v}
    r["tpd_max"] = max(dl.values())
    r["worst"] = max((v, k) for k, v in dl.items())[1]
    r["tpd_s7"] = r.get("r0_s7")
    r["tpd_c8"] = r.get("r1_c8")
    return r


def p2_power(kind, mod, mode, Tc, ncyc=10, seed=11):
    rnd = random.Random(seed)
    vec = [(rnd.randrange(256), rnd.randrange(256), k % 2, mode) for k in range(ncyc + 2)]
    d, inc = d_inc(kind, mod)
    body = p2_body(mod, vec, Tc, mode)
    t1, t2 = Tc / 2 + Tc, Tc / 2 + (ncyc + 1) * Tc
    outs = [f"s{i}" for i in range(8)] + ["c8"]
    meas = [f".meas tran iavg AVG i(Vdd) FROM={fmt(t1)} TO={fmt(t2)}", ".meas tran pavg PARAM='-1.8*iavg'"]
    meas += [f".meas tran {o}_{k} FIND v({o}) AT={fmt(Tc / 2 + (k + 1) * Tc - 30e-12)}" for k in range(len(vec)) for o in outs]
    name = f"tb_{mod}_pow_m{mode}"
    cir = write(os.path.join(d, name + ".cir"), f"{mod} power (domino)", inc, "\n".join(body), f"1p {fmt(t2)}", meas)
    tag = f"IT3_P2_Q4_power_{mod}_m{mode}_{kind}"
    m, _ = run(cir, [(tag, f"p_vdd xlimit {fmt(t1)} {fmt(t2)}", ['let p_vdd = -1.8*"i(vdd)"'])], timeout=6000)
    got = [sum((1 << i) for i, o in enumerate(outs) if (m.get(f"{o}_{k}") or 0) > 0.9) for k in range(len(vec) - 1)]
    exp = [expected(a, b, c, mo if mod == "simd8" else 0) for a, b, c, mo in vec[:-1]]
    return dict(pavg=-1.8 * m["iavg"] if m.get("iavg") else None, Tc=Tc, ok=got == exp)


def save(key, val, f="it3.json"):
    os.makedirs(os.path.join(RES, "it3"), exist_ok=True)
    json.dump(val, open(os.path.join(RES, "it3", key + ".json"), "w"), indent=1)
    print(key, json.dumps(val)[:400], flush=True)


if __name__ == "__main__":
    what = sys.argv[1]
    kinds = sys.argv[2:] or ["pre", "post"]
    for kind in kinds:
        if what == "blocks":
            save(f"pg_{kind}", pg(kind))
            save(f"cla_{kind}", cla(kind))
            save(f"sum_{kind}", sm(kind))
            save(f"adder_{kind}", adder(kind))
        elif what == "critical":
            save(f"critical_{kind}", critical(kind))
        elif what == "search":
            save(f"search_{kind}", search(kind))
        elif what == "top":
            save(f"func_{kind}", functional(kind, 4e-9, "IT3_P1_Q6_full_pre" if kind == "pre" else "IT3_P1_Q8_full_post"))
            save(f"clk2out_{kind}", clk_to_out(kind))
        elif what == "fmax":
            save(f"fmax_sweep_{kind}", fmax_sweep(kind))
        elif what == "power":
            fr = fmax_required(kind)
            save(f"fmax_req_{kind}", fr)
            r = power(kind, fr["T"], tag=f"IT3_P1_Q11_power_{kind}")
            r["pdp"] = r["pavg"] * fr["T"] if r.get("pavg") is not None else None
            save(f"power_{kind}", r)
        elif what == "p2power":
            # f8 from the worst-case carry delays (CK-relative) plus clk->CK and the DFF tsu + th
            tsu, th = (156e-12, 8e-12) if kind == "pre" else (164e-12, 8e-12)
            t = [json.load(open(os.path.join(RES, "it3", f"tpd_{m}_{kind}.json"))) for m in ("simd8_m0", "base8")]
            tpd8 = max(x["clk_ck"] + x["tpd_max"] for x in t)
            Tc = -(-(tpd8 + tsu + th) // 10e-12) * 10e-12
            Tc = round(Tc, 13)
            save(f"f8_{kind}", dict(tpd8=tpd8, tsu=tsu, th=th, Tc=Tc, f=1 / Tc))
            for mod, mode in (("base8", 0), ("simd8", 0), ("simd8", 1)):
                save(f"pow_{mod}_m{mode}_{kind}", p2_power(kind, mod, mode, Tc))
        elif what == "p2":
            save(f"gate_{kind}", gate(kind))
            for mod in ("simd8", "base8"):
                save(f"func_{mod}_{kind}", p2_functional(kind, mod))
            save(f"tpd_simd8_m0_{kind}", p2_tpd(kind, "simd8", 0))
            save(f"tpd_simd8_m1_{kind}", p2_tpd(kind, "simd8", 1))
            save(f"tpd_base8_{kind}", p2_tpd(kind, "base8", 0))
