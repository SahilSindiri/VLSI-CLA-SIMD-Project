"""Makes the submitted testbenches plot on screen when run (ngspice file.cir) instead of writing .raw files."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from sim import NAME, stack

FUNC = stack(["clk", "cin", "a3", "b3", "cq4", "sq3", "sq2", "sq1", "sq0"])
P2SIG = lambda mod, m: (["c0"] + (["c8"] if m == 0 else []) + [f"s{i}" for i in range(7, -1, -1)])


def plots(name, kind, txt):
    """[(tag, plot args, commands before the plot)] for one testbench."""
    q = "Q3" if kind == "pre" else "Q5"
    blk = lambda b: f"P1_{q}_{b}" + ("" if kind == "pre" else "_post")
    m = re.match(r"tb_cell_(inv|invl)$", name)
    if m:
        return [(f"P1_Q5_cell_{m[1]}_{kind}", "v(in) v(y)", [])]
    if name == "tb_dff":
        return [("P1_Q3_DFF" if kind == "pre" else "P1_Q5_DFF_post", stack(["clk", "d", "q"]), [])]
    m = re.match(r"tb_dff_(setup|hold)_sweep$", name)
    if m:
        x = "tsu_ps" if m[1] == "setup" else "th_ps"
        return [(f"P1_{'Q4' if kind == 'pre' else 'Q5'}_DFF_{m[1]}_{kind}",
                 f"tcq_d_rise_ps tcq_d_fall_ps vs {x} xlabel {x} ylabel tcq_ps", [])]
    if name == "tb_dff_setupwave":
        return [(f"P1_{'Q4' if kind == 'pre' else 'Q5'}_DFF_setup_wave_{kind}",
                 stack(["clk", "d", "q", "d2", "q2", "d3", "q3"]) + " xlimit 5.5n 7n", [])]
    if name.startswith("tb_pg_"):
        return [(blk("PG") + "_bit0", stack(["a0", "b0", "p0", "g0"]), []),
                (blk("PG") + "_all", stack([f"p{i}" for i in range(3, -1, -1)] + [f"g{i}" for i in range(3, -1, -1)]), [])]
    if name.startswith("tb_cla_"):
        return [(blk("CLA"), stack(["c0", "c1", "c2", "c3", "c4"]), [])]
    if name.startswith("tb_sum_"):
        return [(blk("SUM") + "_bit0", stack(["p0", "c0", "s0"]), []),
                (blk("SUM") + "_all", stack(["s3", "s2", "s1", "s0"]), [])]
    if name.startswith("tb_adder_"):
        return [(blk("ADDER4"), stack(["c4", "s3", "s2", "s1", "s0"]), [])]
    if name == "tb_critical":
        return [(f"P1_Q9_critical_{kind}", stack(["c0", "c4", "s3", "s2", "s1", "s0"]), [])]
    if name == "tb_worstvec":
        return [(f"P1_Q9_worstvec_{kind}", stack(["a3", "b3", "c4", "s3", "s2", "s1", "s0"]) + " xlimit 1.5n 6n", [])]
    m = re.match(r"tb_top_(P1_Q\d+_\w+)$", name)
    if m and "hintvector" not in name:
        return [(m[1], FUNC, [])]
    if name.startswith("tb_top_clk2s_"):
        return [(f"P1_Q6_clk_to_sum_pre" if kind == "pre" else "P1_Q8_clk_to_sum_post",
                 "v(clk)+8 v(xtop.s3)+6 v(xtop.s2)+4 v(xtop.s1)+2 v(xtop.s0) xlimit 9.725n 12.025n", [])]
    if name.startswith("tb_top_power_"):
        return [(f"P1_Q11_power_{kind}", "p_vdd", ["let p_vdd = -1.8*i(vdd)"])]
    if name == "tb_gate":
        return [(f"P2_Q2_gate_{kind}", stack(["mode", "c4", "cin1"]), [])]
    m = re.match(r"tb_(simd8|base8)_func$", name)
    if m:
        sig = (["mode"] if m[1] == "simd8" else []) + ["c0", "c8"] + [f"s{i}" for i in range(7, -1, -1)]
        return [(f"P2_Q1_{m[1]}_func_{kind}", stack(sig), [])]
    m = re.match(r"tb_(simd8|base8)_tpd_m(\d)$", name)
    if m:
        mod, md = m[1], int(m[2])
        tag = f"P2_Q3_simd8_mode{md}_{kind}" if mod == "simd8" else f"P2_Q4_base8_{kind}"
        return [(tag, stack(P2SIG(mod, md)) + " xlimit 0.5n 5.5n", [])]
    m = re.match(r"tb_(simd8|base8)_pow_m(\d)$", name)
    if m:
        t1, t2 = re.search(r"AVG i\(Vdd\) FROM=(\S+) TO=(\S+)", txt).groups()
        return [(f"P2_Q4_power_{m[1]}_m{m[2]}_{kind}", f"p_vdd xlimit {t1} {t2}", ["let p_vdd = -1.8*i(vdd)"])]
    return []


def lines(ps):
    out = []
    for tag, args, pre in ps:
        out += pre + [f"plot {args} title '{NAME}_{tag}'"]
    return out


def fix(path, kind):
    name = os.path.basename(path)[:-4]
    txt = open(path).read()
    if name == "tb_inv_sizing":
        o = " ".join(f"v(o{r})" for r in (10, 15, 20, 25, 30))
        txt = re.sub(r"^write tb_inv_sizing_vtc\.raw .*$", f"plot {o} title '{NAME}_P1_Q2_inverter_VTC'", txt, flags=re.M)
        txt = re.sub(r"^write tb_inv_sizing_tran\.raw .*$",
                     f"plot v(in) {o} xlimit 0.3n 3.3n title '{NAME}_P1_Q2_inverter_FO4'", txt, flags=re.M)
    else:
        txt = re.sub(r"^plot .*\n", "", txt, flags=re.M)
        new = "\n".join(lines(plots(name, kind, txt)))
        txt = re.sub(r"^write \S+\.raw.*$\n?", new + "\n" if new else "", txt, count=1, flags=re.M)
    open(path, "w").write(txt)


def run(root):
    for d in glob.glob(os.path.join(root, "*", "ngspice", "*layout")):
        kind = "pre" if d.endswith("prelayout") else "post"
        for f in glob.glob(os.path.join(d, "tb_*.cir")):
            fix(f, kind)


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "mid_submission"))
