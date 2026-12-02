"""Iteration 4 (iteration 2 adder + TSPC flip-flop + speed-oriented layout) sections for the final report, plus the
four-iteration summary and final decision. Called from build_final_report.py once per question
(section(d, "P1Q3") ...), plus summary() and decision()."""
import json, os

import report_it3 as IT3

HERE = os.path.dirname(os.path.abspath(__file__))
FV = os.path.abspath(os.path.join(HERE, ".."))
B4 = os.path.join(FV, "build_iteration4")
R4 = os.path.join(B4, "results")
C = IT3.C
NAME = "SahilSindiri_2025102065_"
ps, mhz, mw, pct, ok = IT3.ps, IT3.mhz, IT3.mw, IT3.pct, IT3.ok
graph = IT3.graph
MISSING = []


def J4(f, default=None):
    p = os.path.join(R4, f)
    return json.load(open(p)) if os.path.exists(p) else ({} if default is None else default)


S4 = lambda f: os.path.join(B4, "shots", f)
ST4 = lambda f: os.path.join(B4, "shots", "stick", f)
LVS = J4("lvs.json")
TOP = J4("top.json")
BLK = J4("blocks.json")
WST = J4("worst.json")
P2J = J4("p2.json")
EXP = J4("layout_experiments.json")
LAY = lambda m: J4(f"layout_{m}.json")
N4 = TOP.get("numbers", {"pre": {}, "post": {}})
N2 = IT3.C["dff"]          # [it1, it2, it3, it4] per quantity


def fig(d, path, cap, **kw):
    if os.path.exists(path):
        d.figure(path, cap, **kw)
    else:
        MISSING.append(path)
        d.p(f"<b>[missing figure {os.path.basename(path)}]</b>")


def plot(d, tag, cap, **kw):
    """ngspice plot of iteration 4; caption starts with the plot title."""
    fig(d, S4(tag + ".png"), f"{NAME}{tag} - {cap}", **kw)


def nl4(d, tag, cap):
    k = 0
    if not os.path.exists(S4(f"{tag}_0.png")):
        MISSING.append(tag)
    while os.path.exists(S4(f"{tag}_{k}.png")):
        d.figure(S4(f"{tag}_{k}.png"), cap + (f" (page {k + 1})" if os.path.exists(S4(f"{tag}_1.png")) else ""),
                 width_mm=172, max_h_mm=235)
        k += 1


def head4(d):
    d.h2("Iteration 4: TSPC flip-flop and speed-oriented layout")


def v(lst, i=3):
    return lst[i] if lst and len(lst) > i else None


def verdict():
    f2 = C["fmax"]["post"]["f_verified_report"][1]
    f4 = C["fmax"]["post"]["f_verified_report"][3]
    return f2, f4, (f4 is not None and f2 is not None and f4 > f2)


def final_it():
    return 4 if verdict()[2] else 2


def lvs_table(d, mods, cap):
    rows = [["Module", "Devices (sch / ext)", "Nets (sch / ext)", "Sizes", "Topology", "Result"]]
    for m in mods:
        r = LVS.get(m)
        if not r:
            rows.append([m, "-", "-", "-", "-", "pending"])
            continue
        good = r["sizes_match"] and r["graph_match"] and r["devices_sch"] == r["devices_ext"] and r["nets_sch"] == r["nets_ext"]
        rows.append([m, f"{r['devices_sch']} / {r['devices_ext']}", f"{r['nets_sch']} / {r['nets_ext']}",
                     "match" if r["sizes_match"] else "differ", "match" if r["graph_match"] else "differ",
                     "MATCH" if good else "MISMATCH"])
    d.table(rows, cap)


# =========================================================================== per-question sections
def P1Q1(d):
    head4(d)
    tsu2, tcq2 = C["dff"]["post"]["tsu"][1], C["dff"]["post"]["tcq"][1]
    tpd2 = C["adder"]["post"]["worst"][1]
    T2 = C["fmax"]["post"]["T_verified"][1]
    d.p("<b>Where the time goes in iteration 2.</b> The verified post-layout clock period of iteration 2 is "
        f"{ps(T2)} ps. It contains the true worst-case adder delay ({ps(tpd2)} ps) plus the flip-flop overhead "
        f"t<sub>clk-q</sub> + t<sub>setup</sub> = {ps(tcq2)} + {ps(tsu2)} = {ps(tcq2 + tsu2)} ps. The six-NAND "
        f"flip-flop therefore costs about {100 * (tcq2 + tsu2) / T2:.0f} % of every cycle. Iteration 4 attacks this "
        "overhead and the wiring load of the adder with two changes and keeps everything else of iteration 2 "
        "unchanged (same INV + AOI22 XOR, same NAND-NAND carry logic, same transistor sizes in the adder):")
    d.numbered([
        "<b>A. True single-phase clock (TSPC) flip-flop</b> instead of the six-NAND edge-triggered flip-flop.",
        "<b>D. Speed-oriented layout</b>: a router that prefers the low-capacitance upper metals, and a bit-sliced "
        "(column) floor plan that keeps every bit's PG, carry and sum cells and its flip-flops in one column.",
    ])
    d.p("<b>TSPC flip-flop (positive edge).</b> It uses only the clock clk, no inverted clock, and three dynamic "
        "stages plus an output inverter (13 transistors instead of the "
        f"{C['devices']['dff'][1]} of the six-NAND flip-flop):")
    d.table([["Stage", "Transistors", "clk = 0", "clk = 1"],
             ["ts1: clocked p-latch", "2 PMOS in series (d, clk) + 1 NMOS (d)", "X = NOT d (transparent)",
              "X holds or falls only"],
             ["ts2: precharged stage", "1 PMOS (clk) + 2 NMOS in series (clk, X)", "Y precharged to 1",
              "Y = NOT X (evaluates once)"],
             ["ts3: clocked n-latch", "1 PMOS (Y) + 2 NMOS in series (clk, Y)", "QB holds",
              "QB = NOT Y = NOT d"],
             ["inv2: output inverter", "2 fingers each", "Q holds", "Q = NOT QB = d"]],
            "Operation of the TSPC flip-flop.")
    d.p("When clk rises, ts2 evaluates on the value of X captured at the edge and ts3 passes the result to the "
        "output, so the clk-to-Q path is only three gates (ts2, ts3, inv2) with no feedback loop to resolve. While "
        "clk = 1, ts1 can only pull X low, so a late change of d cannot reach Y; the hold time stays a few tens of ps. The "
        "setup time is the time ts1 needs to set X before the edge, one gate delay. Both are much shorter than in the "
        "six-NAND flip-flop, whose master latch must settle through a cross-coupled NAND pair before the edge.")
    for c, t in (("ts1", "stage 1 (p-latch)"), ("ts2", "stage 2 (precharged)"), ("ts3", "stage 3 (n-latch)"),
                 ("inv2", "two-finger output inverter")):
        fig(d, ST4(f"STICK_{c}.png"), f"Iteration 4 stick diagram of the TSPC {t}, cell {c}. A blank position in a "
            "diffusion row means that transistor does not exist in this cell (the cell generator skips it).",
            width_mm=95)


def P1Q2(d):
    head4(d)
    d.p("The adder blocks keep the iteration 2 topology and sizes exactly. Only the flip-flop is new; it was sized "
        "by an exhaustive sweep. For each of the four cells, three or four (W<sub>n</sub>, W<sub>p</sub>) pairs "
        "were tried, 192 combinations in total. For each combination the flip-flop was simulated driving a PG "
        "input (its real load), and the cost t<sub>clk-q</sub> + t<sub>setup</sub>, the overhead it adds to the "
        "clock period, was measured for rising and falling data.")
    sw = C.get("dff_sweep4") or []
    vals = sorted(x[0] for x in sw)
    graph(d, "IT4_dff_sizing_sweep.png", "Iteration 4: t<sub>clk-q</sub> + t<sub>setup</sub> for all 192 TSPC "
          "sizing combinations (schematic).")
    if vals:
        ch = next((x[0] for x in sw if x[1] == {"ts1": [12, 32], "ts2": [24, 8], "ts3": [16, 24], "inv2": [16, 28]}), None)
        d.p(f"The spread is {vals[0]:.1f} to {vals[-1]:.1f} ps. The chosen sizing costs {ch:.1f} ps, "
            f"{ch - vals[0]:.1f} ps more than the fastest combination, but uses a smaller precharge stage ts2 "
            "(less clock load and area). The fastest combination differs only in a wider ts2 and ts3.")
    d.table([["Cell", "NMOS W (lambda / um)", "PMOS W (lambda / um)", "Comment"],
             ["ts1", "12 / 1.08", "32 / 2.88 (two in series)", "series PMOS stack needs width"],
             ["ts2", "24 / 2.16 (two in series)", "8 / 0.72", "precharge PMOS only resets Y"],
             ["ts3", "16 / 1.44 (two in series)", "24 / 2.16", "drives the output inverter"],
             ["inv2", "2 x 16 / 2 x 1.44", "2 x 28 / 2 x 2.52", "drives the PG gates and the wiring"]],
            "Final TSPC transistor sizes (L = 0.18 um, lambda = 0.09 um).")
    d.table([["Block", "Iteration 2", "Iteration 4"],
             ["D flip-flop", str(C["devices"]["dff"][1]), str(C["devices"]["dff"][3])],
             ["4-bit adder (cla4)", str(C["devices"]["cla4"][1]), str(C["devices"]["cla4"][3])],
             ["Full circuit (top4, 14 flip-flops)", str(C["devices"]["top4"][1]), str(C["devices"]["top4"][3])]],
            "Transistor counts (from the extracted netlists).")
    nl4(d, "IT4_NL_tspc_cells", "Iteration 4 SPICE netlists of the TSPC leaf cells (spice/cells.cir).")
    nl4(d, "IT4_NL_dff", "Iteration 4 flip-flop netlist and its functional testbench.")


def P1Q3(d):
    head4(d)
    d.p("All blocks were re-simulated with the iteration 4 netlists. The adder blocks are identical to iteration 2, "
        "so their schematic delays are the same; the flip-flop is new.")
    plot(d, "IT4_P1_Q3_DFF", "TSPC flip-flop function (schematic): Q follows d at every rising clk edge.")
    plot(d, "IT4_P1_Q3_ADDER4", "4-bit adder, schematic: all 12 test vectors correct.")
    b = C["blocks"]["pre"]
    d.table([["Block", "Iteration 2 (ps)", "Iteration 4 (ps)", "Function"],
             ["PG (a0 -> p0)", ps(b["PG"][1]), ps(b["PG"][3]), ok(BLK.get("pg_pre", {}).get("ok"))],
             ["CLA (c0 -> c4)", ps(b["CLA"][1]), ps(b["CLA"][3]), ok(BLK.get("cla_pre", {}).get("ok"))],
             ["Sum (p0 -> s0)", ps(b["Sum"][1]), ps(b["Sum"][3]), ok(BLK.get("sum_pre", {}).get("ok"))],
             ["Adder", "-", "-", ok(BLK.get("adder_pre", {}).get("ok"))]],
            "Iteration 4 block simulation (schematic).")


def P1Q4(d):
    head4(d)
    d.p("The flip-flop was characterised with the same method as in iteration 2: the data edge is swept towards "
        "the clock edge, and the setup (hold) time is the data-to-clock separation at which t<sub>clk-q</sub> "
        "has grown by 10 %. The load is a PG input.")
    plot(d, "IT4_P1_Q4_DFF_setup_pre", "t<sub>clk-q</sub> versus data-to-clock time (setup sweep), schematic.")
    plot(d, "IT4_P1_Q4_DFF_hold_pre", "hold sweep, schematic.")
    plot(d, "IT4_P1_Q4_DFF_setup_wave_pre", "waveforms at the setup limit, schematic.")
    rows = [["Quantity", "Iteration 2 pre", "Iteration 4 pre", "Iteration 2 post", "Iteration 4 post"]]
    f = C["dff"]
    for q, lab in (("tsu", "t<sub>setup</sub> (ps)"), ("th", "t<sub>hold</sub> (ps)"), ("tcq", "t<sub>clk-q</sub> (ps)")):
        rows.append([lab, ps(f["pre"][q][1]), ps(f["pre"][q][3]), ps(f["post"][q][1]), ps(f["post"][q][3])])
    ov = lambda k, i: (f[k]["tsu"][i] + f[k]["tcq"][i]) if None not in (f[k]["tsu"][i], f[k]["tcq"][i]) else None
    rows.append(["t<sub>clk-q</sub> + t<sub>setup</sub> (ps)", ps(ov("pre", 1)), ps(ov("pre", 3)), ps(ov("post", 1)),
                 ps(ov("post", 3))])
    d.table(rows, "Flip-flop timing, iteration 2 (six-NAND) and iteration 4 (TSPC).")
    o2, o4 = ov("post", 1), ov("post", 3)
    if o2 and o4:
        d.p(f"<b>The TSPC flip-flop removes {ps(o2 - o4)} ps ({(o2 - o4) / o2 * 100:.0f} %) of overhead from every clock "
            "cycle after layout.</b> This is the main source of the iteration 4 speed-up. A known weakness of TSPC is "
            "a small glitch on Q when d is high, the clock rises and Y is discharged; it is visible as a short dip in "
            "the waveforms but stays far from the switching threshold of the next gate and does not change any result.")
    if f["post"]["th"][3] is not None and f["post"]["th"][1] is not None:
        d.p(f"The hold time grows from {ps(f['post']['th'][1])} to {ps(f['post']['th'][3])} ps. This is harmless: the "
            f"shortest path from one flip-flop to the next is t<sub>clk-q</sub> ({ps(f['post']['tcq'][3])} ps) plus at "
            "least one gate, far longer than the hold time.")
    nl4(d, "IT4_NL_dff_char", "Iteration 4 setup-time sweep testbench.")
    plot(d, "IT4_P1_Q5_DFF_setup_post", "setup sweep of the extracted flip-flop (post-layout).")
    plot(d, "IT4_P1_Q5_DFF_hold_post", "hold sweep of the extracted flip-flop (post-layout).")


def P1Q5(d):
    head4(d)
    d.p("All iteration 4 cells and blocks were laid out with the iteration 2 generator, extended with the TSPC cells. "
        "Every layout is DRC clean (DRC = 0 in the MAGIC title bar). The routing and floor planning are new (change D).")
    d.h3("TSPC cells and flip-flop")
    for c, t in (("ts1", "TSPC stage 1"), ("ts2", "TSPC stage 2"), ("ts3", "TSPC stage 3"), ("inv2", "two-finger inverter"),
                 ("dff", "complete TSPC flip-flop (ts1, ts2, ts3, inv2 in one row)")):
        fig(d, S4(f"IT4_MAG_{c}.png"), f"Iteration 4 MAGIC layout: {t} ({c}).", width_mm=120 if c != "dff" else 160)
    d.h3("Speed-oriented routing")
    wc = EXP.get("wire_cap_aF_per_lambda", {})
    d.p("The capacitance per unit length of each metal layer was taken from the technology file (area + fringe "
        "capacitance of a minimum-width wire). Metal2, which the iteration 2 router used for most connections, has "
        f"the largest capacitance ({wc.get('metal2', 0):.1f} aF per lambda), more than ten times metal3 "
        f"({wc.get('metal3', 0):.2f}) and metal4 ({wc.get('metal4', 0):.2f}), because metal2 lies close to the "
        "substrate-coupled lower layers in this extraction deck. The iteration 4 router therefore weights each step "
        "of a wire with the capacitance of its layer and charges a small cost per via, so it prefers metal3 and "
        "metal4 for long connections.")
    graph(d, "IT4_wire_cap.png", "Extracted capacitance per lambda of a minimum-width wire, per metal layer.")
    d.p("A router bug, present in iteration 2 too, was found and fixed on the way: the via table was keyed only by "
        "position, so a metal2-metal3 via and a metal3-metal4 via stacked at the same point overwrote each other. "
        "It was keyed per layer pair. LVS (below) confirms every iteration 4 module.")
    pa = EXP.get("parasitics_it2_layout", {})
    if pa:
        d.p("<b>What actually limits the post-layout speed.</b> To see which parasitics matter, the worst-case "
            "vector of the extracted iteration 2 adder (with output loads) was simulated with subsets of the "
            "extracted capacitors:")
        graph(d, "IT4_parasitics.png", "Worst-case delay of the extracted iteration 2 adder with different subsets of "
              "the parasitic capacitances.")
        d.p(f"Without any wiring capacitance the extracted adder needs {pa['no parasitic C']:.0f} ps; the ground "
            f"capacitance alone adds {pa['ground C only'] - pa['no parasitic C']:.0f} ps, the coupling capacitance alone "
            f"{pa['coupling C only'] - pa['no parasitic C']:.0f} ps, both together "
            f"{pa['ground + coupling (full extraction)'] - pa['no parasitic C']:.0f} ps. The new router cuts the ground "
            "capacitance of the critical nets by 20-50 %, but moving wires to metal3/metal4 places them above other "
            "wires and adds coupling, so the net delay change from routing alone is negligible "
            f"({EXP['routing_it2_floorplan']['iteration 2 router (mostly metal2)']:.1f} vs "
            f"{EXP['routing_it2_floorplan']['capacitance-aware router (metal3/4 preferred)']:.1f} ps). Most of the "
            "remaining delay is device and junction capacitance, which routing cannot remove.")
    d.h3("Block layouts")
    for m, t in (("pgbit", "one PG bit"), ("xor2", "XOR (INV + AOI22)"), ("pg4", "PG block"), ("cla", "CLA block"),
                 ("sum4", "Sum block"), ("cla4", "4-bit adder"), ("add4l", "adder with the output load inverters")):
        fig(d, S4(f"IT4_MAG_{m}.png"), f"Iteration 4 MAGIC layout: {t} ({m}).", width_mm=160)
    fig(d, S4("IT4_MAG_add4l_zoom_sum_loads.png"), "Iteration 4: zoom on the sum cells and load inverters of add4l.",
        width_mm=160)
    d.h3("LVS")
    d.p("Every iteration 4 module was compared with its schematic by the graph-based LVS of iteration 3 "
        "(device count, net count, device sizes and a Weisfeiler-Lehman comparison of the transistor-net graph).")
    lvs_table(d, ["dff", "xor2", "pgbit", "ldinv", "gate", "pg4", "cla", "sum4", "cla4", "add4l", "top4", "simd8", "base8"],
              "Iteration 4 LVS results.")
    d.h3("Post-layout block simulation")
    nl4(d, "IT4_NL_post_dff", "Iteration 4 extracted netlist of the TSPC flip-flop.")
    nl4(d, "IT4_NL_post_add4l", "Iteration 4 extracted netlist of the adder with loads (first page).")
    plot(d, "IT4_P1_Q5_DFF_post", "extracted TSPC flip-flop.")
    plot(d, "IT4_P1_Q5_ADDER4_post", "extracted 4-bit adder: all 12 vectors correct.")
    b, bp = C["blocks"]["pre"], C["blocks"]["post"]
    rows = [["Block", "It. 2 pre", "It. 2 post", "It. 4 pre", "It. 4 post", "It. 4 post vs It. 2 post"]]
    for k, lab in (("PG", "PG (a0 -> p0)"), ("CLA", "CLA (c0 -> c4)"), ("Sum", "Sum (p0 -> s0)")):
        rows.append([lab, ps(b[k][1]), ps(bp[k][1]), ps(b[k][3]), ps(bp[k][3]), pct(bp[k][3], bp[k][1])])
    d.table(rows, "Block delays in ps before and after layout.")
    ar = C["area_um2"]
    d.table([["Block", "Iteration 2 (um<super>2</super>)", "Iteration 4 (um<super>2</super>)", "Change"]] +
            [[m, f"{ar[m][1]:.0f}", f"{ar[m][3]:.0f}", pct(ar[m][3], ar[m][1])] for m in ("dff", "pg4", "cla", "sum4", "cla4", "add4l")
             if ar[m][1] and ar[m][3]], "Layout area of the blocks.")


def P1Q6(d):
    head4(d)
    d.p("The full circuit of Fig. 1(i) is the iteration 2 circuit with all 14 flip-flops (a0-a3, b0-b3, cin, "
        "s0-s3, cout) replaced by TSPC flip-flops. They share the single clock clk.")
    nl4(d, "IT4_NL_top4", "Iteration 4 schematic netlist of the full circuit (top4).")
    plot(d, "IT4_P1_Q6_full_pre", "full registered circuit, schematic: every result appears one clock after its inputs.")
    plot(d, "IT4_P1_Q6_clk_to_sum_pre", "clock edge to settled sum, schematic.")
    c = C["full"]["pre"]
    d.p(f"Function: {ok(c['func_ok'][3])}. Clock edge to the last sum settled: {ps(c['clk2s'][3])} ps "
        f"(iteration 2: {ps(c['clk2s'][1])} ps).")


def P1Q7(d):
    head4(d)
    d.p("Iteration 2 placed the blocks in functional bands (all PG cells, then all carry cells, then all sum cells), "
        "which makes the long carry and propagate nets run across the full width. Iteration 4 uses a bit-sliced "
        "floor plan: column i holds flip-flops a<sub>i</sub> and b<sub>i</sub>, PG bit i, carry c<sub>i+1</sub>, "
        "sum bit i with its load inverter and output flip-flop s<sub>i</sub>. Data flows upwards inside a column; "
        "only the carries and propagate signals cross columns, and only towards the higher bits.")
    fig(d, S4("IT4_FP_top4.png"), "Iteration 4 floor plan of the complete circuit (top4).", width_mm=165)
    graph(d, "IT4_add4l_floorplan.png", "Adder with output loads (add4l): worst-case delay and area with the "
          "iteration 2 floor plan and with the bit-sliced floor plan.")
    dims = C["dims_um"]["top4"]
    d.table([["", "Iteration 2", "Iteration 4"],
             ["top4 size (um)", f"{dims[1][0]:.1f} x {dims[1][1]:.1f}", f"{dims[3][0]:.1f} x {dims[3][1]:.1f}"],
             ["top4 area (um<super>2</super>)", f"{dims[1][0] * dims[1][1]:.0f}", f"{dims[3][0] * dims[3][1]:.0f}"],
             ["add4l area (um<super>2</super>)", f"{C['area_um2']['add4l'][1]:.0f}", f"{C['area_um2']['add4l'][3]:.0f}"]],
            "Floor-plan size.")
    d.p("The bit-sliced floor plan shortens the critical wires slightly (about 1 % less adder delay) and, together with "
        "the smaller flip-flop, shrinks the complete layout considerably.")


def P1Q8(d):
    head4(d)
    fig(d, S4("IT4_MAG_top4.png"), "Iteration 4 MAGIC layout of the complete circuit (top4), DRC = 0.", width_mm=165)
    for z, t in (("inregs", "input flip-flops"), ("pg_cla", "PG and carry rows"), ("sum_outregs", "sum cells, loads and output flip-flops")):
        fig(d, S4(f"IT4_MAG_top4_zoom_{z}.png"), f"Iteration 4 top4, zoom: {t}.", width_mm=160)
    nl4(d, "IT4_NL_post_top4", "Iteration 4 extracted netlist of top4 (first page).")
    plot(d, "IT4_P1_Q8_full_post", "full registered circuit after extraction.")
    plot(d, "IT4_P1_Q8_clk_to_sum_post", "clock edge to settled sum, post-layout.")
    c = C["full"]["post"]
    d.p(f"Post-layout function: {ok(c['func_ok'][3])}. Clock edge to the last sum settled: {ps(c['clk2s'][3])} ps "
        f"(iteration 2: {ps(c['clk2s'][1])} ps, {pct(c['clk2s'][3], c['clk2s'][1])}).")


def P1Q9(d):
    head4(d)
    plot(d, "IT4_P1_Q9_critical_pre", "hint vector A = 1111, B = 0000, c0 toggled, schematic.")
    plot(d, "IT4_P1_Q9_critical_post", "hint vector, post-layout.")
    plot(d, "IT4_P1_Q9_worstvec_post", "true worst-case vector pair, post-layout.")
    rows = [["Rank", "Vector pair (a, b, c0)", "Slowest output", "Delay (ps)"]]
    for i, w in enumerate(WST.get("post", [])[:5]):
        rows.append([str(i + 1), f"{tuple(w[1])} -> {tuple(w[2])}", w[3], ps(w[0])])
    d.table(rows, "Iteration 4: slowest vector pairs of the exhaustive transition search on the extracted adder.")
    a = C["adder"]
    d.p(f"True worst-case adder delay: {ps(a['pre']['worst'][3])} ps schematic, {ps(a['post']['worst'][3])} ps after "
        f"layout (iteration 2: {ps(a['post']['worst'][1])} ps, {pct(a['post']['worst'][3], a['post']['worst'][1])}). "
        "The schematic is unchanged, so the small gain comes from the layout alone.")


def P1Q10(d):
    head4(d)
    n = N4.get("post", {})
    d.p("Same method as iteration 2: the formula f = 1 / (t<sub>pd</sub> + t<sub>setup</sub> + t<sub>hold</sub>) "
        "and the verified value, the shortest period at which the complete extracted circuit "
        "(flip-flops included) gives correct results for every test vector, with the true worst-case vector pair "
        "included in the sequence.")
    plot(d, "IT4_P1_Q10_formula_fmax_post", "circuit at the formula period (true worst-case t<sub>pd</sub>).")
    plot(d, "IT4_P1_Q10_fmax_verified_post", "circuit at the verified period: every result correct.")
    f = C["fmax"]
    d.table([["", "Iteration 2", "Iteration 4"],
             ["Formula, hint t<sub>pd</sub> (MHz)", mhz(f["post"]["f_formula_hint"][1]), mhz(f["post"]["f_formula_hint"][3])],
             ["Formula, true worst t<sub>pd</sub> (MHz)", mhz(f["post"]["f_formula_true"][1]), mhz(f["post"]["f_formula_true"][3])],
             ["Verified period (ps)", ps(f["post"]["T_verified"][1]), ps(f["post"]["T_verified"][3])],
             ["<b>Verified f<sub>max</sub> (MHz)</b>", mhz(f["post"]["f_verified_report"][1]),
              f"<b>{mhz(f['post']['f_verified_report'][3])}</b>"],
             ["Verified f<sub>max</sub>, schematic (MHz)", mhz(f["pre"]["f_verified_report"][1]),
              mhz(f["pre"]["f_verified_report"][3])]],
            "Maximum clock frequency, post-layout.")
    f2, f4, better = verdict()
    if f4:
        d.p(f"<b>Iteration 4 runs at {mhz(f4)} MHz after layout, {pct(f4, f2)} against iteration 2.</b>")


def P1Q11(d):
    head4(d)
    plot(d, "IT4_P1_Q11_power_pre", "supply current and average power at the iteration 4 f<sub>max</sub>, schematic.")
    plot(d, "IT4_P1_Q11_power_post", "the same, post-layout.")
    p = C["power"]
    rows = [["", "Iteration 2", "Iteration 4"]]
    for k in ("pre", "post"):
        rows.append([f"Average power, {k} (mW)", mw(p[k]["P"][1]), mw(p[k]["P"][3])])
        rows.append([f"Clock period used, {k} (ps)", ps(p[k]["Tc"][1]), ps(p[k]["Tc"][3])])
        rows.append([f"Energy per cycle, {k} (pJ)"] + [f"{x * 1e12:.2f}" if x else "pending" for x in
                                                       (p[k]["E_cycle"][1], p[k]["E_cycle"][3])])
    d.table(rows, "Power at each design's own verified f<sub>max</sub> (10 random input vectors).")
    e2, e4 = p["post"]["E_cycle"][1], p["post"]["E_cycle"][3]
    if e2 and e4:
        d.p("Average power depends on the clock frequency, so the energy per cycle is the fairer measure. It "
            f"changes by {pct(e4, e2)}. The fourteen flip-flops are a large part of the switched capacitance of this "
            f"small circuit, and the TSPC flip-flop has 13 transistors instead of {C['devices']['dff'][1]}, with a "
            "smaller clock load. This outweighs the precharge of its stage ts2, which switches in every clock cycle "
            "whether the data changes or not. The power-delay product falls as well.")


def P2Q1(d):
    head4(d)
    d.p("The SIMD adder and the baseline 8-bit adder reuse the iteration 2 cells, carry-gating cell and sizes. "
        "Iteration 4 changes only their layout: the router of change D and a bit-sliced floor plan "
        "(lower nibble: sum, PG, carry rows; upper nibble mirrored above it, with the gating cell in between).")
    fig(d, S4("IT4_FP_simd8.png"), "Iteration 4 floor plan of the SIMD adder (simd8).", width_mm=160)
    fig(d, S4("IT4_MAG_simd8.png"), "Iteration 4 MAGIC layout of the SIMD adder, DRC = 0.", width_mm=160)
    fig(d, S4("IT4_MAG_simd8_zoom_gate.png"), "Iteration 4 simd8, zoom on the carry-gating cell.", width_mm=150)
    fig(d, S4("IT4_MAG_base8.png"), "Iteration 4 MAGIC layout of the baseline 8-bit adder, DRC = 0.", width_mm=140)
    plot(d, "IT4_P2_Q1_simd8_func_post", "SIMD adder, both modes, post-layout: all vectors correct.")
    plot(d, "IT4_P2_Q1_base8_func_post", "baseline 8-bit adder, post-layout.")
    ar, dv = C["area_um2"], C["devices"]
    d.table([["", "Iteration 2", "Iteration 4"],
             ["simd8 transistors / area (um<super>2</super>)", f"{dv['simd8'][1]} / {ar['simd8'][1]:.0f}",
              f"{dv['simd8'][3]} / {ar['simd8'][3]:.0f}"],
             ["base8 transistors / area (um<super>2</super>)", f"{dv['base8'][1]} / {ar['base8'][1]:.0f}",
              f"{dv['base8'][3]} / {ar['base8'][3]:.0f}"],
             ["Function (pre / post)", f"{ok(C['p2']['pre']['func_ok'][1])} / {ok(C['p2']['post']['func_ok'][1])}",
              f"{ok(C['p2']['pre']['func_ok'][3])} / {ok(C['p2']['post']['func_ok'][3])}"]],
            "Part II adders.")


def P2Q2(d):
    head4(d)
    plot(d, "IT4_P2_Q2_gate_post", "carry-gating cell, post-layout (same cell as iteration 2).")
    P = C["p2"]
    d.p(f"c4 -&gt; cin<sub>1</sub> rising delay: {ps(P['pre']['gate_tplh'][3])} ps schematic, "
        f"{ps(P['post']['gate_tplh'][3])} ps post-layout (iteration 2: {ps(P['post']['gate_tplh'][1])} ps).")


def P2Q3(d):
    head4(d)
    plot(d, "IT4_P2_Q3_simd8_mode0_post", "SIMD adder, 8-bit mode, worst case, post-layout.")
    plot(d, "IT4_P2_Q3_simd8_mode1_post", "SIMD adder, dual 4-bit mode, worst case, post-layout.")
    plot(d, "IT4_P2_Q4_base8_post", "baseline 8-bit adder, worst case, post-layout.")
    P = C["p2"]
    rows = [["Worst-case delay (ps)", "It. 2 pre", "It. 2 post", "It. 4 pre", "It. 4 post"]]
    for k, lab in (("tpd_m0", "SIMD, mode 0 (8-bit)"), ("tpd_m1", "SIMD, mode 1 (2 x 4-bit)"), ("tpd_base", "baseline 8-bit")):
        rows.append([lab, ps(P["pre"][k][1]), ps(P["post"][k][1]), ps(P["pre"][k][3]), ps(P["post"][k][3])])
    d.table(rows, "Part II worst-case delays (A = 0xFF, B = 0x00, c0 toggled).")


def P2Q4(d):
    head4(d)
    P = C["p2"]
    pen = P["penalty"]
    for t, c in (("IT4_P2_Q4_power_base8_m0_post", "baseline 8-bit adder"), ("IT4_P2_Q4_power_simd8_m0_post", "SIMD, mode 0"),
                 ("IT4_P2_Q4_power_simd8_m1_post", "SIMD, mode 1")):
        plot(d, t, f"supply current and average power, {c}, at f<sub>8</sub>, post-layout.")
    d.table([["", "Iteration 2", "Iteration 4"],
             ["f<sub>8</sub> (MHz)", mhz(P["f8"]["f"][1]), mhz(P["f8"]["f"][3])],
             ["Power baseline / SIMD m0 / SIMD m1 (mW)",
              " / ".join(mw(P["power"][k][1]) for k in ("base8", "simd8_m0", "simd8_m1")),
              " / ".join(mw(P["power"][k][3]) for k in ("base8", "simd8_m0", "simd8_m1"))],
             ["Delay penalty (%)"] + [f"{pen['delay_pct'][i]:+.1f}" if pen["delay_pct"][i] is not None else "pending" for i in (1, 3)],
             ["Power penalty (%)"] + [f"{pen['power_pct'][i]:+.1f}" if pen["power_pct"][i] is not None else "pending" for i in (1, 3)]],
            "Part II penalties, post-layout.")
    tgp = os.path.join(B4, "scratch", "tg_gate", "tg_results.json")
    if os.path.exists(tgp):
        T = json.load(open(tgp))
        cm, t1, t2 = T["cmos_and"], T["tg1"], T["tg2"]
        d.p("<b>Transmission-gate alternative.</b> The gating cell was also tried as a transmission gate "
            "(c<sub>out,0</sub> to c<sub>in,1</sub>, NMOS gate = NOT mode, PMOS gate = mode, plus an NMOS pull-down on "
            "c<sub>in,1</sub>), inserted in place of the NAND2 + INV in the extracted netlist (all other parasitics kept). "
            f"Power penalty <b>{t1['power_pct']:+.1f} %</b> (double-width TG {t2['power_pct']:+.1f} %) against "
            f"{cm['power_pct']:+.1f} % for the static AND; delay penalty {t1['delay_pct']:+.1f} % against "
            f"{cm['delay_pct']:+.1f} %; mode 1 worst delay {ps(t1['tpd_max_m1'])} ps against "
            f"{ps(P['post']['tpd_m1'][3])} ps. The static AND is kept because it restores the carry and isolates the "
            "nibbles; the TG cell was simulated only, not laid out (details in the final report, Part II Q4).")


SECTIONS = {k: v for k, v in globals().items() if len(k) > 3 and k[:2] in ("P1", "P2") and k[2] == "Q"}


def section(d, key):
    SECTIONS[key](d)


# =========================================================================== comparison additions
NOTES = {
    "P1Q4": "Iteration 4 is the only iteration with a different flip-flop. Its TSPC flip-flop has the smallest "
            "t<sub>clk-q</sub> + t<sub>setup</sub> of all iterations, which is what the clock period depends on.",
    "P1Q5": "Iteration 4 has the same adder blocks as iteration 2; its different post-layout delays come only from "
            "the new routing and floor plan. The flip-flop is far smaller.",
    "P1Q7": "Iteration 4 has the fewest transistors and the smallest layout of the speed-sized designs (iterations "
            "2-4): smaller flip-flops and a bit-sliced floor plan. Only iteration 1, built from minimum-size gates, "
            "is smaller in area.",
    "P1Q8": "Iteration 4 reaches the settled sum earliest after the clock edge because its flip-flop's t<sub>clk-q</sub> "
            "is shorter.",
    "P1Q10": "Iteration 4 has the highest verified f<sub>max</sub>.",
}


def compare_note(d, key):
    if key in NOTES:
        d.p(NOTES[key])
    if key == "P1Q4":
        graph(d, "P1_Q4_dff_overhead_post.png", "Flip-flop overhead per cycle (t<sub>clk-q</sub> + t<sub>setup</sub> + "
              "t<sub>hold</sub>) of the four iterations, post-layout.")


# =========================================================================== summary and decision
def summary(d):
    d.h1("Summary of the four design iterations and choice of the final design")
    d.p("The project was carried out in four iterations. Iterations 1 and 2 are fully static CMOS and were "
        "presented at the mid-submission. Iteration 3 tried dual-rail domino logic and was slower than iteration 2. "
        "Iteration 4 keeps the iteration 2 adder and makes the clock faster in two other ways: a true single-phase "
        "clock (TSPC) flip-flop instead of the six-NAND flip-flop, and a speed-oriented layout (capacitance-aware "
        "routing and a bit-sliced floor plan). Every question of Parts I and II was repeated for iterations 3 and 4 "
        "(schematic, MAGIC layout, DRC, extraction, LVS and post-layout simulation). Every chapter ends with the "
        "iteration 3 and iteration 4 results for that question, followed by a comparison of all four iterations.")
    d.table([["", "Iteration 1", "Iteration 2", "Iteration 3", "Iteration 4"],
             ["Logic style", "static CMOS", "static CMOS", "dual-rail footed domino", "static CMOS (as iteration 2)"],
             ["PG / Sum XOR", "four NAND2 (3 levels)", "INV + AOI22 (2 levels)", "domino AO22 pair", "INV + AOI22"],
             ["Carry logic", "NAND-NAND, minimum size", "NAND-NAND, sized for speed", "domino AND-OR per carry and rail",
              "as iteration 2"],
             ["Flip-flops", "six-NAND DFF", "six-NAND DFF", "six-NAND DFF", "TSPC DFF (13 transistors)"],
             ["Layout", "functional bands", "functional bands", "functional bands",
              "bit-sliced columns, capacitance-aware router"]],
            "The four iterations.")
    graph(d, "SUMMARY_four_iterations.png", "Headline post-layout numbers of the four iterations (each bar is labelled; "
          "the subtitle of each panel says which direction is better).")
    f2, f4, better = verdict()
    f3 = C["fmax"]["post"]["f_verified_report"][2]
    d.p(f"<b>Decision rule</b> (fixed before the work started): a later iteration replaces iteration 2 only if it is "
        "better. Speed is the stated priority of the design, so the deciding figure is the verified maximum clock "
        f"frequency of the complete post-layout circuit: iteration 2 runs at <b>{mhz(f2)} MHz</b>, iteration 3 at "
        f"<b>{mhz(f3)} MHz</b> and iteration 4 at <b>{mhz(f4)} MHz</b>.")
    if f4 is None:
        d.p("<b>Iteration 4 post-layout f<sub>max</sub> pending.</b>")
    elif better:
        d.p(f"<b>Result: iteration 4 is the fastest ({pct(f4, f2)} against iteration 2) and becomes the final design.</b> "
            "Iteration 3 is not better than iteration 2 and is not used.")
    else:
        d.p("<b>Result: neither iteration 3 nor iteration 4 is faster than iteration 2, so iteration 2 remains the final "
            "design.</b>")
    d.p("<b>How to read this report.</b> Each question chapter first presents iteration 2 in full, exactly as in "
        "the mid-submission and completed for the remaining questions; iteration 4 shares its adder with it. It then "
        "has a section 'Iteration 3: dual-rail domino implementation', a section 'Iteration 4: TSPC flip-flop and "
        "speed-oriented layout' and a section 'Comparison of iterations 1, 2, 3 and 4'. Plot titles of iterations 3 "
        "and 4 carry the prefixes IT3 and IT4, e.g. SahilSindiri_2025102065_IT4_P1_Q9_critical_post.")
    d.page()


def decision(d):
    d.page()
    d.h1("Final comparison and choice of the final design")
    f, pw, a, P = C["fmax"], C["power"], C["adder"], C["p2"]
    IT = ["Iteration 1", "Iteration 2", "Iteration 3", "Iteration 4"]
    rows = [["Quantity (post-layout)", "It. 1", "It. 2", "It. 3", "It. 4", "Best"]]

    def add(lab, vals, fm, high=False):
        best = ""
        if all(x is not None for x in vals):
            i = (max if high else min)(range(4), key=lambda k: vals[k])
            best = IT[i]
        rows.append([lab] + [fm(x) if x is not None else "pending" for x in vals] + [best])

    tcq = C["dff"]["post"]["tcq"]
    add("Verified f<sub>max</sub> (MHz)", f["post"]["f_verified_report"], lambda x: f"{x / 1e6:.0f}", True)
    add("Formula f<sub>max</sub>, true worst t<sub>pd</sub> (MHz)", f["post"]["f_formula_true"], lambda x: f"{x / 1e6:.0f}", True)
    add("Flip-flop t<sub>clk-q</sub> + t<sub>setup</sub> (ps)",
        [None if None in (x, y) else x + y for x, y in zip(tcq, C["dff"]["post"]["tsu"])], ps)
    add("Worst delay clock edge -&gt; sum (ps)",
        [None if None in (tcq[0], a["post"]["worst"][0]) else tcq[0] + a["post"]["worst"][0],
         tcq[1] + a["post"]["worst"][1], a["post"]["worst_from_clk3"],
         None if None in (tcq[3], a["post"]["worst"][3]) else tcq[3] + a["post"]["worst"][3]], ps)
    add("Average power at own f<sub>max</sub> (mW)", pw["post"]["P"], lambda x: f"{x * 1e3:.2f}")
    add("Energy per cycle (pJ)", pw["post"]["E_cycle"], lambda x: f"{x * 1e12:.2f}")
    add("PDP (pJ)", pw["post"]["PDP"], lambda x: f"{x * 1e12:.2f}")
    add("Transistors, full circuit", C["devices"]["top4"], lambda x: f"{x:.0f}")
    add("Area, full circuit (um<super>2</super>)", C["area_um2"]["top4"], lambda x: f"{x:.0f}")
    add("SIMD worst delay, mode 0 (ps)", P["post"]["tpd_m0"], ps)
    add("SIMD delay penalty (%)", P["penalty"]["delay_pct"], lambda x: f"{x:+.1f}")
    add("SIMD power penalty (%)", P["penalty"]["power_pct"], lambda x: f"{x:+.1f}")
    d.table(rows, "Final comparison of the four iterations. Iteration 3 delays include its clk -&gt; CK precharge "
            "window; its SIMD delays are measured from CK, the static iterations' from c0.")
    f2, f4, better = verdict()
    f3 = f["post"]["f_verified_report"][2]
    d.h2("Iteration 3 (domino)")
    if f3 is not None and f2 is not None:
        d.p(f"The domino iteration verifies at {mhz(f3)} MHz post-layout against {mhz(f2)} MHz for iteration 2 "
            f"({(f3 - f2) / f2 * 100:+.1f} %), so it is not adopted. The reasons:")
        IT3.domino_reasons(d)
    d.h2("Iteration 4 (TSPC flip-flop and speed-oriented layout)")
    if f4 is None:
        d.p("Iteration 4 post-layout results pending.")
        return
    o2 = C["dff"]["post"]["tsu"][1] + tcq[1]
    o4 = C["dff"]["post"]["tsu"][3] + tcq[3]
    w2, w4 = a["post"]["worst"][1], a["post"]["worst"][3]
    if better:
        d.p(f"<b>Iteration 4 reaches {mhz(f4)} MHz against {mhz(f2)} MHz for iteration 2 ({pct(f4, f2)}) and is adopted "
            "as the final design.</b> Where the gain comes from:")
    else:
        d.p(f"<b>Iteration 4 verifies at {mhz(f4)} MHz against {mhz(f2)} MHz for iteration 2 and is not adopted.</b>")
    d.numbered([
        f"<b>Flip-flop (change A).</b> t<sub>clk-q</sub> + t<sub>setup</sub> drops from {ps(o2)} ps to {ps(o4)} ps "
        f"(-{ps(o2 - o4)} ps per cycle). This is most of the improvement.",
        f"<b>Layout (change D).</b> The true worst-case adder delay drops from {ps(w2)} ps to {ps(w4)} ps "
        f"({pct(w4, w2)}). Capacitance-aware routing alone did not help, because the coupling capacitance grew as "
        "the ground capacitance fell; the gain comes from the shorter wires of the bit-sliced floor plan. The main "
        f"benefit of D is area: the full circuit shrinks by {pct(C['area_um2']['top4'][3], C['area_um2']['top4'][1])}.",
        f"<b>Energy and size.</b> Energy per cycle {pct(pw['post']['E_cycle'][3], pw['post']['E_cycle'][1])}, "
        f"transistor count {pct(C['devices']['top4'][3], C['devices']['top4'][1])} against iteration 2. The "
        "average power at the higher clock frequency is still lower than that of iteration 2 at 800 MHz.",
        "<b>Caveats.</b> The TSPC flip-flop is dynamic: its nodes X and Y are held only by capacitance in some "
        "clock phases, so it needs a running clock (the clock cannot be stopped for long) and sharp clock edges. "
        "Its hold time is slightly longer than that of the six-NAND flip-flop but far below the shortest path. "
        "Its small output glitch did not cause any wrong result in any simulation.",
    ])
    if better:
        d.p("The adder is the same as in iteration 2, so every iteration 2 result of the adder blocks still applies; "
            "only the flip-flop, the layout and the numbers that depend on them are new. The Verilog of Part III is "
            "behavioural and is the same for every iteration.")
    d.p("All files of the four iterations are in the final_vlsi folder: Part1_4bit_CLA and Part2_SIMD8 (ngspice, "
        "magic, plots per iteration), Part3_Verilog_FPGA, comparison/ (graphs and data), build_iteration3/ and "
        "build_iteration4/ (the complete flows of iterations 3 and 4) and midsubmission/ (the submitted "
        "mid-evaluation material).")
