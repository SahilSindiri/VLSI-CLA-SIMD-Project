"""Collects the numbers of iterations 1, 2 (static CMOS) and 3 (dual-rail domino) for every question of
Parts I and II and draws the comparison graphs (comparison/graphs/*.png, data in comparison/compare_data.json).

Run:  python3 tools/compare_iterations.py
"""
import glob, json, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FV = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
R1 = os.path.join(FV, "results", "iteration1_static")
R2 = os.path.join(FV, "results", "iteration2_static")
B3 = os.path.join(FV, "build_iteration3")
R3 = os.path.join(B3, "results")
B4 = os.path.join(FV, "build_iteration4")
R4 = os.path.join(B4, "results")
OUT = os.path.join(FV, "comparison")
GR = os.path.join(OUT, "graphs")
os.makedirs(GR, exist_ok=True)

ITS = ["Iteration 1\nstatic, NAND XOR", "Iteration 2\nstatic, AOI XOR", "Iteration 3\ndual-rail domino",
       "Iteration 4\nTSPC DFF + speed layout"]
SHORT = ["It. 1", "It. 2", "It. 3", "It. 4"]
# categorical slots 1-3 of the reference palette (validated all-pairs, light mode)
COL = ["#2a78d6", "#eb6834", "#1baf7a", "#9a4fd0"]
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"


def J(*p):
    f = os.path.join(*p)
    return json.load(open(f)) if os.path.exists(f) else {}


def j3(k):
    return J(R3, "it3", k + ".json")


def _get(d, *k):
    for x in k:
        if not isinstance(d, dict) or x not in d:
            return None
        d = d[x]
    return d


def area_um2(lay):
    return lay["w"] * lay["h"] * 0.09 ** 2 if lay else None


def ndev(path):
    return sum(1 for l in open(path) if l[:1] in "Mm") if os.path.exists(path) else None


def collect():
    t1, t2, t4 = J(R1, "top.json"), J(R2, "top.json"), J(R4, "top.json")
    b1, b2, b4 = J(R1, "blocks.json"), J(R2, "blocks.json"), J(R4, "blocks.json")
    p1, p2, p4 = J(R1, "p2.json"), J(R2, "p2.json"), J(R4, "p2.json")
    it3old = J(R3, "it3.json")
    g3 = lambda k: j3(k) or it3old.get(k, {})
    n1, n2 = t1["numbers"], t2["numbers"]
    n4 = t4.get("numbers", {"pre": {}, "post": {}})
    g4 = lambda d, *k: _get(d, *k)
    D = {"its": SHORT}
    # ------------------------------------------------ devices and area (Q1/Q2, Q5, Q7, P2 Q1)
    dev = {}
    i1m = os.path.expanduser("~/VLSI_project/iteration1/magic")
    i2p = os.path.join(FV, "build_compare", "iteration2", "post_ext")
    for m in ("pg4", "cla", "sum4", "cla4", "dff", "top4", "gate", "simd8", "base8"):
        dev[m] = [ndev(os.path.join(i1m, f"{m}.spice")), ndev(os.path.join(i2p, f"{m}_ext.cir")),
                  ndev(os.path.join(B3, "post", f"{m}_ext.cir")), ndev(os.path.join(B4, "post", f"{m}_ext.cir"))]
    D["devices"] = dev
    D["devices_pulse"] = ndev(os.path.join(B3, "post", "pulse_ext.cir"))
    area = {}
    for m in ("dff", "pg4", "cla", "sum4", "cla4", "add4l", "top4", "gate", "simd8", "base8"):
        area[m] = [area_um2(J(R1, f"layout_{m}.json")), area_um2(J(R2, f"layout_{m}.json")),
                   area_um2(J(R3, f"layout_{m}.json")), area_um2(J(R4, f"layout_{m}.json"))]
    D["area_um2"] = area
    D["dims_um"] = {m: [[J(r, f"layout_{m}.json").get("w", 0) * .09, J(r, f"layout_{m}.json").get("h", 0) * .09]
                        for r in (R1, R2, R3, R4)] for m in ("top4", "simd8", "base8", "cla4", "add4l")}
    # ------------------------------------------------ Q3 / Q5 block delays
    blk = {}
    for kind in ("pre", "post"):
        blk[kind] = {
            "PG": [b1[f"pg_{kind}"]["tp_a0_p0"], b2[f"pg_{kind}"]["tp_a0_p0"], g3(f"pg_{kind}").get("tpd_ck"), g4(b4, f"pg_{kind}", "tp_a0_p0")],
            "CLA": [b1[f"cla_{kind}"]["tp_c0_c4"], b2[f"cla_{kind}"]["tp_c0_c4"], g3(f"cla_{kind}").get("tpd_ck"), g4(b4, f"cla_{kind}", "tp_c0_c4")],
            "Sum": [b1[f"sum_{kind}"]["tp_p0_s0"], b2[f"sum_{kind}"]["tp_p0_s0"], g3(f"sum_{kind}").get("tpd_ck"), g4(b4, f"sum_{kind}", "tp_p0_s0")],
        }
    D["blocks"] = blk
    D["blocks_ok"] = {k: [all(b[f"{x}_{k}"]["ok"] for x in ("pg", "cla", "sum", "adder")) for b in (b1, b2)] +
                      [all(g3(f"{x}_{k}").get("ok") for x in ("pg", "cla", "sum", "adder"))] +
                      [all(g4(b4, f"{x}_{k}", "ok") for x in ("pg", "cla", "sum", "adder"))] for k in ("pre", "post")}
    # ------------------------------------------------ Q4 DFF (iteration 3 uses the iteration 2 flip-flop unchanged)
    dff = {}
    for kind in ("pre", "post"):
        n1k, n2k, n4k = n1[kind], n2[kind], n4.get(kind, {})
        dff[kind] = {q: [n1k[q], n2k[q], n2k[q], n4k.get(q)] for q in ("tsu", "th", "tcq")}
    D["dff"] = dff
    # ------------------------------------------------ Q6/Q9 adder delays
    adder = {}
    for kind in ("pre", "post"):
        cr, se = g3(f"critical_{kind}"), g3(f"search_{kind}")
        eval_worst = se["top"][0][0] if se.get("top") else None
        clk_ck = cr.get("clk_ck")
        adder[kind] = {
            "hint": [b1[f"critical_{kind}"]["tpd_max"], b2[f"critical_{kind}"]["tpd_max"], cr.get("tpd_eval"),
                     g4(b4, f"critical_{kind}", "tpd_max")],
            "worst": [n1[kind]["tpd_true"], n2[kind]["tpd_true"], eval_worst, n4.get(kind, {}).get("tpd_true")],
            "clk_ck": clk_ck,
            "worst_vec3": se["top"][0][1:] if se.get("top") else None,
            "hint_from_clk3": (clk_ck + cr["tpd_eval"]) if cr else None,
            "worst_from_clk3": (clk_ck + eval_worst) if (clk_ck and eval_worst) else None,
            "search_hist3": se.get("all_delays"),
        }
    D["adder"] = adder
    # ------------------------------------------------ Q6/Q8 full circuit
    full = {}
    for kind in ("pre", "post"):
        c3 = g3(f"clk2out_{kind}")
        full[kind] = {"clk2s": [t1[f"clk2s_{kind}"]["max"] if f"clk2s_{kind}" in t1 else None, t2[f"clk2s_{kind}"]["max"],
                                c3.get("max"), g4(t4, f"clk2s_{kind}", "max")],
                      "func_ok": [t1[f"func_{kind}"]["ok"], t2[f"func_{kind}"]["ok"], g3(f"func_{kind}").get("ok"),
                                  g4(t4, f"func_{kind}", "ok")]}
    D["full"] = full
    # ------------------------------------------------ Q10 fmax
    sw2 = {k: J(FV, "build_compare", "iteration2", "results", f"fmax_sweep_{k}.json") for k in ("pre", "post")}
    fm = {}
    for kind in ("pre", "post"):
        s3 = g3(f"fmax_sweep_{kind}")
        tsu, th = n2[kind]["tsu"], n2[kind]["th"]
        tw3 = adder[kind]["worst_from_clk3"]
        th3 = adder[kind]["hint_from_clk3"]
        n4k = n4.get(kind, {})
        fm[kind] = {
            "f_formula_hint": [n1[kind]["f_hint"], n2[kind]["f_hint"], 1 / (th3 + tsu + th) if th3 else None, n4k.get("f_hint")],
            "f_formula_true": [n1[kind]["f_true"], n2[kind]["f_true"], 1 / (tw3 + tsu + th) if tw3 else None, n4k.get("f_true")],
            "f_verified_report": [n1[kind]["f_sim"], n2[kind]["f_sim"], g3(f"fmax_req_{kind}").get("f"), n4k.get("f_sim")],
            "T_verified": [n1[kind]["T_sim"], n2[kind]["T_sim"], g3(f"fmax_req_{kind}").get("T"), n4k.get("T_sim")],
            "verified_ok3": g3(f"fmax_req_{kind}").get("ok"),
            "f_bisection": [None, sw2[kind].get("f_max"), s3.get("f_max"), None],
            "T_bisection": [None, sw2[kind].get("T_min"), s3.get("T_min"), None],
            "tried": [None, sw2[kind].get("tried"), s3.get("tried"), None],
        }
    D["fmax"] = fm
    # ------------------------------------------------ Q11 power
    pw = {}
    for kind in ("pre", "post"):
        p3 = g3(f"power_{kind}")
        pw[kind] = {"P": [t1[f"power_{kind}"]["pavg"], t2[f"power_{kind}"]["pavg"], p3.get("pavg"),
                          g4(t4, f"power_{kind}", "pavg")],
                    "Tc": [t1[f"power_{kind}"]["Tc"], t2[f"power_{kind}"]["Tc"], p3.get("Tc"), g4(t4, f"power_{kind}", "Tc")],
                    "tpd": [n1[kind]["tpd_true"], n2[kind]["tpd_true"], adder[kind]["worst_from_clk3"],
                            n4.get(kind, {}).get("tpd_true")]}
        pw[kind]["E_cycle"] = [p * t if p and t else None for p, t in zip(pw[kind]["P"], pw[kind]["Tc"])]
        pw[kind]["PDP"] = [p * t if p and t else None for p, t in zip(pw[kind]["P"], pw[kind]["tpd"])]
    D["power"] = pw
    # ------------------------------------------------ Part II
    P = {}
    for kind in ("pre", "post"):
        gt = g3(f"gate_{kind}")
        P[kind] = {
            "gate_tplh": [p1[f"gate_{kind}"]["tplh"], p2[f"gate_{kind}"]["tplh"],
                          max(gt.get("tplh_t") or 0, gt.get("tplh_f") or 0) or None, g4(p4, f"gate_{kind}", "tplh")],
            "tpd_m0": [p1[f"tpd_simd8_m0_{kind}"]["tpd_max"], p2[f"tpd_simd8_m0_{kind}"]["tpd_max"],
                       g3(f"tpd_simd8_m0_{kind}").get("tpd_max"), g4(p4, f"tpd_simd8_m0_{kind}", "tpd_max")],
            "tpd_m1": [p1[f"tpd_simd8_m1_{kind}"]["tpd_max"], p2[f"tpd_simd8_m1_{kind}"]["tpd_max"],
                       g3(f"tpd_simd8_m1_{kind}").get("tpd_max"), g4(p4, f"tpd_simd8_m1_{kind}", "tpd_max")],
            "tpd_base": [p1[f"tpd_base8_{kind}"]["tpd_s7"], p2[f"tpd_base8_{kind}"]["tpd_s7"],
                         g3(f"tpd_base8_{kind}").get("tpd_max"), g4(p4, f"tpd_base8_{kind}", "tpd_s7")],
            "tpd_s7_simd": [p1[f"tpd_simd8_m0_{kind}"]["tpd_s7"], p2[f"tpd_simd8_m0_{kind}"]["tpd_s7"],
                            g3(f"tpd_simd8_m0_{kind}").get("tpd_max"), g4(p4, f"tpd_simd8_m0_{kind}", "tpd_s7")],
            "clk_ck3": g3(f"tpd_simd8_m0_{kind}").get("clk_ck"),
            "func_ok": [p1[f"func_simd8_{kind}"]["ok"] and p1[f"func_base8_{kind}"]["ok"],
                        p2[f"func_simd8_{kind}"]["ok"] and p2[f"func_base8_{kind}"]["ok"],
                        g3(f"func_simd8_{kind}").get("ok") and g3(f"func_base8_{kind}").get("ok"),
                        g4(p4, f"func_simd8_{kind}", "ok") and g4(p4, f"func_base8_{kind}", "ok")],
        }
    # search-based worst cases (static iterations) for the post-layout delay used in f8
    s4 = lambda k: p4[k][0][0] if p4.get(k) else None
    P["post"]["search_m0"] = [p1["search_simd8_m0_post"][0][0], p2["search_simd8_m0_post"][0][0], None, s4("search_simd8_m0_post")]
    P["post"]["search_m1"] = [p1["search_simd8_m1_post"][0][0], p2["search_simd8_m1_post"][0][0], None, s4("search_simd8_m1_post")]
    P["post"]["search_base"] = [p1["search_base8_post"][0][0], p2["search_base8_post"][0][0], None, s4("search_base8_post")]
    f83 = g3("f8_post")
    P["f8"] = {k: [p1["f8"][k], p2["f8"][k], f83.get(k), g4(p4, "f8", k)] for k in ("f", "Tc", "tpd8")}
    P["power"] = {k: [p1.get(f"pow_{k}_post", {}).get("pavg"), p2.get(f"pow_{k}_post", {}).get("pavg"),
                      (g3(f"pow_{k}_post") or g3(f"pow_{k}_m0_post") or {}).get("pavg"),
                      g4(p4, f"pow_{k}_post", "pavg")] for k in ("base8", "simd8_m0", "simd8_m1")}
    pen = {"delay_pct": [], "power_pct": [], "edp_base": [], "edp_simd": []}
    for i in range(4):
        tb, ts = P["post"]["tpd_base"][i], P["post"]["tpd_s7_simd"][i]
        pb, ps_ = P["power"]["base8"][i], P["power"]["simd8_m0"][i]
        pen["delay_pct"].append((ts - tb) / tb * 100 if tb and ts else None)
        pen["power_pct"].append((ps_ - pb) / pb * 100 if pb and ps_ else None)
        pen["edp_base"].append(pb * tb ** 2 if pb and tb else None)
        pen["edp_simd"].append(ps_ * ts ** 2 if ps_ and ts else None)
    P["penalty"] = pen
    D["p2"] = P
    D["lvs3"] = J(R3, "lvs.json")
    D["lvs4"] = J(R4, "lvs.json")
    D["dff4"] = J(R4, "dff.json")
    D["layout_exp4"] = J(R4, "layout_experiments.json")
    D["dff_sweep4"] = J(R4, "dff_sizing_sweep.json")
    json.dump(D, open(os.path.join(OUT, "compare_data.json"), "w"), indent=1)
    return D


# ------------------------------------------------------------------ drawing helpers
def style(ax, ylabel):
    ax.set_ylabel(ylabel, color=INK2, fontsize=9)
    ax.tick_params(colors=INK2, labelsize=8.5, length=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def grouped(fname, title, cats, series, ylabel, scale=1.0, fmt="{:.0f}", note=None, figsize=(7.2, 3.6),
            names=ITS, colors=COL):
    """cats: list of group names; series: list (one per iteration) of values per category."""
    fig, ax = plt.subplots(figsize=figsize)
    n = len(series)
    w = 0.8 / n
    for i, vals in enumerate(series):
        xs = [c + (i - (n - 1) / 2) * w for c in range(len(cats))]
        for x, v in zip(xs, vals):
            if v is None:
                ax.text(x, 0, "n/a", ha="center", va="bottom", fontsize=7, color=INK2)
                continue
            ax.bar(x, v * scale, w * 0.92, color=colors[i], label=None)
            ax.text(x, v * scale, fmt.format(v * scale), ha="center", va="bottom", fontsize=7.5, color=INK)
    ax.set_xticks(range(len(cats)))
    ax.set_xticklabels(cats, fontsize=8.5)
    style(ax, ylabel)
    ax.set_title(title, fontsize=10.5, color=INK, loc="left", fontweight="bold")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=colors[i], label=names[i].replace("\n", ": ")) for i in range(n)],
              frameon=False, fontsize=8, ncol=n, loc="upper left", bbox_to_anchor=(0, -0.13))
    ymax = max((v * scale for s in series for v in s if v is not None), default=1)
    ax.set_ylim(0, ymax * 1.18)
    if note:
        fig.text(0.01, 0.005, note, fontsize=7.2, color=INK2, ha="left", va="bottom", wrap=True)
    fig.tight_layout(rect=(0, 0.05 if note else 0, 1, 1))
    p = os.path.join(GR, fname)
    fig.savefig(p, dpi=170)
    plt.close(fig)
    return p


def T(v):  # transpose per-category lists [it1,it2,it3] -> per-iteration lists
    return [list(x) for x in zip(*v)]


def draw(D):
    out = []
    dv, ar = D["devices"], D["area_um2"]
    # P1 Q1/Q2: transistor count per block
    cats = ["PG block", "CLA block", "Sum block", "4-bit adder", "DFF"]
    out.append(grouped("P1_Q2_devices.png", "P1 Q1/Q2: transistors per block",
                       cats, T([dv["pg4"], dv["cla"], dv["sum4"], dv["cla4"], dv["dff"]]), "transistors",
                       note="Iteration 3 adder count includes the 38-transistor CK pulse generator; the DFF is "
                            "the same six-NAND flip-flop in iterations 1-3; iteration 4 uses the 13-transistor TSPC flip-flop."))
    # P1 Q3 pre-layout block delays
    for kind, q in (("pre", "Q3"), ("post", "Q5")):
        b = D["blocks"][kind]
        out.append(grouped(f"P1_{q}_block_delay_{kind}.png",
                           f"P1 {q}: block delays, {'schematic' if kind == 'pre' else 'post-layout'} (ps)",
                           ["PG (a0 -> p0)", "CLA (c0 -> c4)", "Sum (p0 -> s0)"], T([b["PG"], b["CLA"], b["Sum"]]),
                           "delay (ps)", 1e12,
                           note="Iteration 3: domino evaluation delay from CK rising to the slowest rising output "
                                "of the block (worst over all test vectors)."))
    # P1 Q4 DFF
    for kind in ("pre", "post"):
        f = D["dff"][kind]
        out.append(grouped(f"P1_Q4_dff_{kind}.png", f"P1 Q4: D flip-flop timing, {kind}-layout (ps)",
                           ["t_setup", "t_hold", "t_clk-q"], T([f["tsu"], f["th"], f["tcq"]]), "time (ps)", 1e12,
                           note="Iteration 3 keeps the iteration 2 flip-flop (identical values); iteration 4 uses the TSPC flip-flop."))
    # P1 Q5 area
    cats = ["PG", "CLA", "Sum", "adder + loads", "full circuit (top4)"]
    out.append(grouped("P1_Q5_Q7_area.png", "P1 Q5/Q7: layout area (x1000 um^2)", cats,
                       T([ar["pg4"], ar["cla"], ar["sum4"], ar["add4l"], ar["top4"]]), "area (x1000 um^2)", 1e-3,
                       "{:.1f}"))
    # P1 Q6/Q9 adder delays
    for kind in ("pre", "post"):
        a = D["adder"][kind]
        out.append(grouped(f"P1_Q6_Q9_adder_delay_{kind}.png",
                           f"P1 Q6/Q9: adder critical-path delay, {kind}-layout (ps)",
                           ["hint vector (A=1111, B=0000)", "true worst case"], T([a["hint"], a["worst"]]),
                           "delay (ps)", 1e12,
                           note="It. 1/2: input edge to slowest output (worst vector pair from the search). "
                                "It. 3: CK rising to slowest output (exhaustive 512 vectors); add clk->CK "
                                f"= {a['clk_ck'] * 1e12 if a['clk_ck'] else float('nan'):.0f} ps for the delay from the clock edge."))
    # Q6/Q8 clock-edge-to-sum in the registered circuit
    cats = ["schematic", "post-layout"]
    vals = T([D["full"]["pre"]["clk2s"], D["full"]["post"]["clk2s"]])
    out.append(grouped("P1_Q8_clk_to_sum.png", "P1 Q6/Q8: clock edge -> sum settled in the full circuit (ps)", cats,
                       vals, "delay (ps)", 1e12))
    # Q10 fmax
    for kind in ("pre", "post"):
        f = D["fmax"][kind]
        out.append(grouped(f"P1_Q10_fmax_{kind}.png", f"P1 Q10: maximum clock frequency, {kind}-layout (MHz)",
                           ["formula, hint vector", "formula, true worst", "verified by simulation"],
                           T([f["f_formula_hint"], f["f_formula_true"], f["f_verified_report"]]), "MHz", 1e-6,
                           note="Formula f = 1/(tpd + tsu + th). Verified = shortest period at which the complete "
                                "registered circuit gives correct results for all test vectors."))
    # Q11 power
    p = D["power"]
    for key, lab, sc, unit, fm_ in (("P", "average power (mW)", 1e3, "mW", "{:.2f}"),
                                    ("E_cycle", "energy per clock cycle (pJ)", 1e12, "pJ", "{:.2f}"),
                                    ("PDP", "power-delay product P x tpd (pJ)", 1e12, "pJ", "{:.2f}")):
        out.append(grouped(f"P1_Q11_{key}.png", f"P1 Q11: {lab}", ["schematic", "post-layout"],
                           T([p["pre"][key], p["post"][key]]), unit, sc, fm_,
                           note="Each design measured at its own verified f_max, 10 random vectors."))
    # Part II
    P = D["p2"]
    out.append(grouped("P2_Q1_area_devices.png", "P2 Q1: SIMD and baseline 8-bit adders - transistors",
                       ["SIMD adder", "baseline 8-bit"], T([dv["simd8"], dv["base8"]]), "transistors"))
    out.append(grouped("P2_Q1_area.png", "P2 Q1: SIMD and baseline 8-bit adders - layout area (x1000 um^2)",
                       ["SIMD adder", "baseline 8-bit"], T([ar["simd8"], ar["base8"]]), "area (x1000 um^2)", 1e-3, "{:.1f}"))
    out.append(grouped("P2_Q2_gate.png", "P2 Q2: carry-gating cell delay c4 -> cin1 (ps)", ["schematic", "post-layout"],
                       T([P["pre"]["gate_tplh"], P["post"]["gate_tplh"]]), "delay (ps)", 1e12,
                       note="It. 3: dual-rail gate (NAND2+INV on the true rail, NOR2+INV on the false rail); worst rail shown."))
    for kind in ("pre", "post"):
        out.append(grouped(f"P2_Q3_tpd_{kind}.png", f"P2 Q3: worst-case delay in both modes, {kind}-layout (ps)",
                           ["SIMD, mode 0 (8-bit)", "SIMD, mode 1 (2 x 4-bit)", "baseline 8-bit"],
                           T([P[kind]["tpd_m0"], P[kind]["tpd_m1"], P[kind]["tpd_base"]]), "delay (ps)", 1e12,
                           note="A = 0xFF, B = 0x00, c0 toggled (full carry chain). It. 3 from CK rising."))
    pen = P["penalty"]
    out.append(grouped("P2_Q4_penalties.png", "P2 Q4: cost of reconfigurability (SIMD mode 0 vs baseline, post-layout)",
                       ["delay penalty (%)", "power penalty (%)"], T([pen["delay_pct"], pen["power_pct"]]), "%", 1, "{:.1f}"))
    out.append(grouped("P2_Q4_power.png", "P2 Q4: average power at f8, post-layout (mW)",
                       ["baseline 8-bit", "SIMD mode 0", "SIMD mode 1"],
                       T([P["power"]["base8"], P["power"]["simd8_m0"], P["power"]["simd8_m1"]]), "mW", 1e3, "{:.2f}"))
    out.append(grouped("P2_Q4_edp.png", "P2 Q4: energy-delay product P x tpd^2 (x10^-24 J s)",
                       ["baseline 8-bit", "SIMD mode 0"], T([pen["edp_base"], pen["edp_simd"]]), "EDP (x1e-24 J s)",
                       1e24, "{:.2f}"))
    out.append(summary(D))
    return out


def summary(D):
    """Small multiples of the headline numbers, each normalised to iteration 2 (the reference)."""
    items = [("verified f_max\n(MHz, post)", D["fmax"]["post"]["f_verified_report"], 1e-6, "{:.0f}", True),
             ("worst tpd from clock\n(ps, post)", [D["power"]["post"]["tpd"][0], D["power"]["post"]["tpd"][1],
                                                  D["power"]["post"]["tpd"][2], D["power"]["post"]["tpd"][3]], 1e12, "{:.0f}", False),
             ("power at f_max\n(mW, post)", D["power"]["post"]["P"], 1e3, "{:.2f}", False),
             ("energy / cycle\n(pJ, post)", D["power"]["post"]["E_cycle"], 1e12, "{:.2f}", False),
             ("full-circuit area\n(x1000 um^2)", D["area_um2"]["top4"], 1e-3, "{:.1f}", False),
             ("transistors\n(full circuit)", D["devices"]["top4"], 1, "{:.0f}", False)]
    fig, axs = plt.subplots(1, len(items), figsize=(12, 3.2))
    for ax, (lab, vals, sc, fm_, hib) in zip(axs, items):
        for i, v in enumerate(vals):
            if v is None:
                continue
            ax.bar(i, v * sc, 0.7, color=COL[i])
            ax.text(i, v * sc, fm_.format(v * sc), ha="center", va="bottom", fontsize=7.5, color=INK)
        ax.set_xticks(range(4))
        ax.set_xticklabels(SHORT, fontsize=8)
        style(ax, "")
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_title(lab + ("\nhigher is better" if hib else "\nlower is better"), fontsize=8.5, color=INK)
        ym = max((v * sc for v in vals if v is not None), default=1)
        ax.set_ylim(0, ym * 1.2)
    fig.suptitle("Four iterations at a glance (post-layout)", fontsize=11, fontweight="bold", x=0.01, ha="left",
                 color=INK)
    fig.tight_layout()
    p = os.path.join(GR, "SUMMARY_four_iterations.png")
    fig.savefig(p, dpi=170)
    plt.close(fig)
    return p




def extra_graphs(D):
    """Iteration 3 specific: sizing exploration and the 512-vector delay distribution."""
    out = []
    ex = os.path.join(B3, "results", "exploration")
    data = {}
    for v in "ABCD":
        f = os.path.join(ex, f"v{v}.log")
        if os.path.exists(f):
            for l in open(f):
                p = l.split()
                if len(p) == 4 and p[2] == "bad":
                    data.setdefault(p[1], {})[v] = int(p[3])
    if data:
        per = sorted(data, key=lambda t: -float(t[2:]))
        seq = ["#9ec5f4", "#4a90e2", "#1c4f91"]          # one hue, light -> dark = longer -> shorter period
        out.append(grouped("IT3_exploration.png", "Iteration 3 sizing variants: wrong results out of 12 (pre-layout)",
                           ["A", "B", "C", "D (final)"], [[data[t].get(v) for v in "ABCD"] for t in per],
                           "wrong registered results", 1, "{:.0f}",
                           names=[f"T = {t[2:]} ns" for t in per], colors=seq[:len(per)]))
    hs = {k: D["adder"][k]["search_hist3"] for k in ("pre", "post") if D["adder"][k]["search_hist3"]}
    if hs:
        fig, ax = plt.subplots(figsize=(7.2, 3.4))
        lo = min(min(v) for v in hs.values()) * 1e12
        hi = max(max(v) for v in hs.values()) * 1e12
        bins = [lo - 5 + i * 10 for i in range(int((hi - lo) / 10) + 3)]
        for (k, v), c in zip(sorted(hs.items(), key=lambda x: x[0] != "pre"), ["#9ec5f4", COL[2]]):
            ax.hist([x * 1e12 for x in v], bins=bins, color=c, alpha=0.85 if k == "pre" else 0.75,
                    label=f"{'schematic' if k == 'pre' else 'post-layout'} (worst {max(v) * 1e12:.0f} ps)",
                    edgecolor="white", linewidth=0.6)
        style(ax, "number of input vectors")
        ax.set_xlabel("CK rising -> slowest output (ps)", color=INK2, fontsize=9)
        ax.set_title("Iteration 3: evaluation delay of all 512 input vectors", fontsize=10.5, color=INK, loc="left",
                     fontweight="bold")
        ax.legend(frameon=False, fontsize=8)
        fig.tight_layout()
        p = os.path.join(GR, "IT3_search_hist.png")
        fig.savefig(p, dpi=170)
        plt.close(fig)
        out.append(p)
    return out


_draw_main = draw


def draw(D):
    return _draw_main(D) + extra_graphs(D)


CHOSEN4 = {"ts1": [12, 32], "ts2": [24, 8], "ts3": [16, 24], "inv2": [16, 28]}


def extra_graphs4(D):
    """Iteration 4 specific: TSPC sizing sweep, flip-flop overhead, layout experiments."""
    out = []
    sw = D.get("dff_sweep4") or []
    if sw:
        vals = sorted(x[0] for x in sw)
        ch = next((x[0] for x in sw if x[1] == CHOSEN4), None)
        fig, ax = plt.subplots(figsize=(7.2, 3.3))
        ax.plot(range(1, len(vals) + 1), vals, color=COL[3], lw=2)
        if ch is not None:
            r = vals.index(ch) + 1
            ax.plot([r], [ch], "o", ms=8, color=COL[3], mec="white", mew=2)
            ax.annotate(f"chosen sizing: {ch:.1f} ps (rank {r} of {len(vals)})", (r, ch), (r + 25, ch + 8),
                        fontsize=8, color=INK, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
        style(ax, "t_clk-q + t_setup (ps)")
        ax.set_xlabel("sizing combination, sorted from fastest to slowest", color=INK2, fontsize=9)
        ax.set_title(f"Iteration 4: TSPC flip-flop sizing sweep ({len(vals)} combinations, schematic)",
                     fontsize=10.5, color=INK, loc="left", fontweight="bold")
        fig.tight_layout()
        p = os.path.join(GR, "IT4_dff_sizing_sweep.png")
        fig.savefig(p, dpi=170)
        plt.close(fig)
        out.append(p)
    # flip-flop timing overhead per cycle (tcq + tsu + th)
    for kind in ("pre", "post"):
        f = D["dff"][kind]
        ov = [None if None in (a, b, c) else a + b + c for a, b, c in zip(f["tcq"], f["tsu"], f["th"])]
        out.append(grouped(f"P1_Q4_dff_overhead_{kind}.png",
                           f"P1 Q4: flip-flop overhead per cycle t_clk-q + t_setup + t_hold, {kind}-layout (ps)",
                           ["overhead per clock cycle"], [[v] for v in ov], "time (ps)", 1e12, figsize=(7.2, 3.2)))
    ex = D.get("layout_exp4") or {}
    if ex:
        pa = ex["parasitics_it2_layout"]
        labs = list(pa)
        fig, ax = plt.subplots(figsize=(7.2, 3.0))
        ys = range(len(labs))[::-1]
        for y, k in zip(ys, labs):
            ax.barh(y, pa[k], 0.6, color=COL[1] if "full" in k else "#f4b08f")
            ax.text(pa[k] + 4, y, f"{pa[k]:.0f} ps", va="center", fontsize=8, color=INK)
        ax.set_yticks(list(ys))
        ax.set_yticklabels(labs, fontsize=8.5)
        style(ax, "")
        ax.yaxis.grid(False)
        ax.xaxis.grid(True, color=GRID, lw=0.8)
        ax.set_xlim(600, 820)
        ax.set_xlabel("worst-case delay of the extracted adder + loads (ps)", color=INK2, fontsize=9)
        ax.set_title("Which layout parasitics slow the extracted adder",
                     fontsize=10.5, color=INK, loc="left", fontweight="bold")
        fig.tight_layout()
        p = os.path.join(GR, "IT4_parasitics.png")
        fig.savefig(p, dpi=170)
        plt.close(fig)
        out.append(p)
        wc = ex["wire_cap_aF_per_lambda"]
        out.append(grouped("IT4_wire_cap.png", "Wire capacitance per lambda (3-lambda wide)",
                           list(wc), [list(wc.values())], "aF per lambda of length", 1, "{:.2f}",
                           names=["TSMC 180 nm technology file"], colors=["#4a90e2"], figsize=(7.2, 3.0)))
        sz = ex["add4l_size_lambda"]
        names = ["Iteration 2 floor plan\n(functional bands)", "Iteration 4 floor plan\n(bit-sliced columns)"]
        dl = [ex["floorplan"]["iteration 2 floorplan"], ex["floorplan"]["column (bit-sliced) floorplan, iteration 4"]]
        aa = [sz["iteration 2"][0] * sz["iteration 2"][1] * .0081, sz["iteration 4"][0] * sz["iteration 4"][1] * .0081]
        fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.2))
        for ax, vals, lab, fm_ in ((axs[0], dl, "worst-case delay (ps)", "{:.0f} ps"),
                                   (axs[1], aa, "layout area (um^2)", "{:.0f} um^2")):
            for i, v_ in enumerate(vals):
                ax.bar(i, v_, 0.6, color=[COL[1], COL[3]][i])
                ax.text(i, v_, fm_.format(v_), ha="center", va="bottom", fontsize=8, color=INK)
            ax.set_xticks([0, 1])
            ax.set_xticklabels(names, fontsize=8)
            style(ax, "")
            ax.set_title(lab, fontsize=9.5, color=INK)
            ax.set_ylim(0, max(vals) * 1.18)
        fig.suptitle("Adder + output loads (add4l) with the two floor plans", fontsize=10.5, fontweight="bold",
                     x=0.01, ha="left", color=INK)
        fig.tight_layout()
        p = os.path.join(GR, "IT4_add4l_floorplan.png")
        fig.savefig(p, dpi=170)
        plt.close(fig)
        out.append(p)
    return out


def draw(D):
    return _draw_main(D) + extra_graphs(D) + extra_graphs4(D)


if __name__ == "__main__":
    D = collect()
    for p in draw(D):
        print("graph", os.path.relpath(p, FV))
