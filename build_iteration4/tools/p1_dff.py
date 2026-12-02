import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from sim import *

RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
CLK = "Vclk clk 0 PULSE(0 1.8 2n 50p 50p 1.95n 4n)"
TC = 6.025e-9


def functional(kind):
    d = os.path.join(ROOT, "spice" if kind == "pre" else "post")
    inc = "dff.cir" if kind == "pre" else "dff_ext.cir"
    bits = [0, 1, 0, 1, 1, 0, 0, 1, 0]
    body = "\n".join(["X1 d clk q qb vdd 0 dff", "Cq q 0 10f", CLK, pwl("Vd", "d", bits, 4e-9, 0.5e-9)])
    meas = [".meas tran tcq_lh TRIG v(clk) VAL=0.9 RISE=2 TARG v(q) VAL=0.9 RISE=1",
            ".meas tran tcq_hl TRIG v(clk) VAL=0.9 RISE=3 TARG v(q) VAL=0.9 FALL=1 TD=9n"]
    cir = write(os.path.join(d, "tb_dff.cir"), "DFF functional test", inc, body, "1p 36n", meas)
    tag = "P1_Q3_DFF" if kind == "pre" else "P1_Q5_DFF_post"
    m, _ = run(cir, [(tag, stack(["clk", "d", "q"]))])
    return m


SWEEP = {"setup": list(range(400, -101, -4)), "hold": list(range(300, -201, -4))}


def sweep_netlist(kind, test):
    """One ngspice netlist that sweeps the data edge (alter + run loop), measures t_clk-q for a
    capture-1 flop (X1) and a capture-0 flop (X2), and extracts the setup or hold time."""
    d = os.path.join(ROOT, "spice" if kind == "pre" else "post")
    inc = "dff.cir" if kind == "pre" else "dff_ext.cir"
    pts = SWEEP[test]
    n = len(pts)
    if test == "setup":
        src_r = "Vdr dr 0 PULSE(0 1.8 5.7n 50p 50p 10n 20n)"
        src_f = "Vdf df 0 PULSE(1.8 0 5.7n 50p 50p 10n 20n)"
        alter = ["  let td = 6.025e-9 - $t*1e-12 - 25e-12",
                 "  alter @vdr[pulse] = [ 0 1.8 $&td 50p 50p 10n 20n ]",
                 "  alter @vdf[pulse] = [ 1.8 0 $&td 50p 50p 10n 20n ]"]
        x = "tsu_ps"
    else:
        src_r = "Vdr dr 0 PULSE(0 1.8 4.5n 50p 50p 1.5n 20n)"
        src_f = "Vdf df 0 PULSE(1.8 0 4.5n 50p 50p 1.5n 20n)"
        alter = ["  let pw = 6.025e-9 + $t*1e-12 - 25e-12 - 4.55e-9",
                 "  alter @vdr[pulse] = [ 0 1.8 4.5n 50p 50p $&pw 20n ]",
                 "  alter @vdf[pulse] = [ 1.8 0 4.5n 50p 50p $&pw 20n ]"]
        x = "th_ps"
    lines = [f"DFF {test} time characterisation", ".include TSMC_180nm.txt", f".include {inc}",
             "Vdd vdd 0 1.8", "X1 dr clk qr qbr vdd 0 dff", "X2 df clk qf qbf vdd 0 dff",
             "Cqr qr 0 10f", "Cqf qf 0 10f", CLK, src_r, src_f, ".tran 1p 9.6n", ".control",
             "let n = 0", f"let npt = {n}", f"let {x}_all = vector({n})",
             f"let tr_all = vector({n})*0 - 1", f"let tf_all = vector({n})*0 - 1",
             "foreach t " + " ".join(str(t) for t in pts)] + alter + [
             "  run",
             "  meas tran tqr trig v(clk) val=0.9 rise=2 targ v(qr) val=0.9 rise=1",
             "  meas tran tqf trig v(clk) val=0.9 rise=2 targ v(qf) val=0.9 fall=1",
             "  meas tran qr_end find v(qr) at=9.5n",
             "  meas tran qf_end find v(qf) at=9.5n",
             f"  let const.{x}_all[const.n] = $t",
             "  let const.tr_all[const.n] = tqr*1e12",
             "  let const.tf_all[const.n] = tqf*1e12",
             "  if qr_end < 0.9",
             "    let const.tr_all[const.n] = -1",
             "  end",
             "  if qf_end > 0.9",
             "    let const.tf_all[const.n] = -1",
             "  end",
             "  let const.n = const.n + 1",
             "  destroy",
             "end",
             "setplot const",
             "let nom_r = tr_all[0]",
             "let nom_f = tf_all[0]",
             f"let b_r = {x}_all[0]",
             f"let b_f = {x}_all[0]",
             "let ok_r = 1",
             "let ok_f = 1",
             "let m_r = 0",
             "let m_f = 0",
             "let i = 0",
             "while i < npt",
             "  if ok_r = 1",
             "    if tr_all[i] > 0 and tr_all[i] <= 1.1*nom_r",
             f"      let b_r = {x}_all[i]",
             "    else",
             "      let ok_r = 0",
             "    end",
             "  end",
             "  if ok_f = 1",
             "    if tf_all[i] > 0 and tf_all[i] <= 1.1*nom_f",
             f"      let b_f = {x}_all[i]",
             "    else",
             "      let ok_f = 0",
             "    end",
             "  end",
             "  if tr_all[i] > 0",
             "    let m_r = i",
             "  end",
             "  if tf_all[i] > 0",
             "    let m_f = i",
             "  end",
             "  let i = i + 1",
             "end",
             "let mm = m_r",
             "if m_f < m_r",
             "  let mm = m_f",
             "end",
             f"let {x} = {x}_all[0,$&mm]",
             "let tcq_d_rise_ps = tr_all[0,$&mm]",
             "let tcq_d_fall_ps = tf_all[0,$&mm]",
             f"print {x}_all tr_all tf_all",
             'echo "NOMINAL_RISE_PS $&nom_r"',
             'echo "NOMINAL_FALL_PS $&nom_f"',
             'echo "BOUND_RISE_PS $&b_r"',
             'echo "BOUND_FALL_PS $&b_f"',
             f"write tb_dff_{test}_sweep.raw {x} tcq_d_rise_ps tcq_d_fall_ps",
             f"plot tcq_d_rise_ps tcq_d_fall_ps vs {x} xlabel {x} ylabel tcq_ps",
             ".endc", ".end"]
    path = os.path.join(d, f"tb_dff_{test}_sweep.cir")
    open(path, "w").write("\n".join(lines) + "\n")
    return path


def characterise(kind):
    r = {}
    for test, (mr, mf), lab in (("setup", ("su_r", "su_f"), "tsu_ps"), ("hold", ("ho_r", "ho_f"), "th_ps")):
        cir = sweep_netlist(kind, test)
        suf = "P1_Q4" if kind == "pre" else "P1_Q5"
        _, log = run(cir, [(f"{suf}_DFF_{test}_{kind}", f"tcq_d_rise_ps tcq_d_fall_ps vs {lab}")], timeout=6000)
        val = lambda key: float(re.search(key + r"\s+([-0-9.e+]+)", log).group(1)) * 1e-12
        rows = re.findall(r"^\d+\t([-0-9.e+]+)\t([-0-9.e+]+)\t([-0-9.e+]+)", log, re.M)
        data_r = [(float(a) * 1e-12, float(b) * 1e-12 if float(b) > 0 else None) for a, b, _ in rows]
        data_f = [(float(a) * 1e-12, float(c) * 1e-12 if float(c) > 0 else None) for a, _, c in rows]
        r[mr] = dict(nominal=val("NOMINAL_RISE_PS"), bound=val("BOUND_RISE_PS"), data=data_r)
        r[mf] = dict(nominal=val("NOMINAL_FALL_PS"), bound=val("BOUND_FALL_PS"), data=data_f)
    r["tsetup"] = max(r["su_r"]["bound"], r["su_f"]["bound"])
    r["thold"] = max(r["ho_r"]["bound"], r["ho_f"]["bound"])
    return r


def waveforms(kind, r):
    """Transient views at the setup boundary: passing and failing data arrival."""
    d = os.path.join(ROOT, "spice" if kind == "pre" else "post")
    inc = "dff.cir" if kind == "pre" else "dff_ext.cir"
    su = r["su_r"]
    fail = max(t for t, c in su["data"] if c is None)
    body = "\n".join(["X1 d clk q qb vdd 0 dff", "X2 d2 clk q2 qb2 vdd 0 dff", "X3 d3 clk q3 qb3 vdd 0 dff",
                      "Cq q 0 10f", "Cq2 q2 0 10f", "Cq3 q3 0 10f", CLK,
                      f"Vd d 0 PWL(0 0 {fmt(TC - 300e-12)} 0 {fmt(TC - 250e-12)} 1.8)",
                      f"Vd2 d2 0 PWL(0 0 {fmt(TC - su['bound'] - 25e-12)} 0 {fmt(TC - su['bound'] + 25e-12)} 1.8)",
                      f"Vd3 d3 0 PWL(0 0 {fmt(TC - fail - 25e-12)} 0 {fmt(TC - fail + 25e-12)} 1.8)"])
    cir = write(os.path.join(d, "tb_dff_setupwave.cir"), "DFF setup waveforms", inc, body, "1p 8n")
    suf = "P1_Q4" if kind == "pre" else "P1_Q5"
    run(cir, [(f"{suf}_DFF_setup_wave_{kind}", stack(["clk", "d", "q", "d2", "q2", "d3", "q3"]) + " xlimit 5.5n 7n")])
    return fail


if __name__ == "__main__":
    out = {}
    for kind in ("pre", "post"):
        f = functional(kind)
        cache = os.path.join(RES, f"dff_char_{kind}.json")
        if os.path.exists(cache):
            r = json.load(open(cache))
        else:
            r = characterise(kind)
            json.dump(r, open(cache, "w"))
        r["fail_su_r"] = waveforms(kind, r)
        r.update(func=f)
        out[kind] = r
        print(kind, "tcq(func)", f, "tsetup", r["tsetup"], "thold", r["thold"],
              {k: (r[k]["nominal"], r[k]["bound"]) for k in ("su_r", "su_f", "ho_r", "ho_f")})
    json.dump(out, open(os.path.join(RES, "dff.json"), "w"), indent=1)
