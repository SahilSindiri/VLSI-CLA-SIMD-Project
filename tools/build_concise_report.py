"""Concise final report (under 50 pages): the final design (iteration 4) answers every question, with short
comparisons to iterations 1-3, and Part III. The long report with every iteration in full is kept as
final_report/SahilSindiri_2025102065_FullReport_Supplement.pdf (tools/build_final_report.py).

Run from final_vlsi:  python3 tools/build_concise_report.py"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "iteration2_flow"))
sys.path.insert(0, HERE)
from pdfdoc import Doc
import cells
import report_it3 as IT3
import report_it4 as IT4
import report_p3 as P3

FV = os.path.abspath(os.path.join(HERE, ".."))
ROOT2 = os.path.join(FV, "build_compare", "iteration2")
S2 = lambda f: os.path.join(ROOT2, "shots", f)
S4, ST4 = IT4.S4, IT4.ST4
G = lambda f: os.path.join(FV, "comparison", "graphs", f)
C, P2J, BLK, WST, EXP = IT4.C, IT4.P2J, IT4.BLK, IT4.WST, IT4.EXP
ps, mhz, mw, pct, ok = IT4.ps, IT4.mhz, IT4.mw, IT4.pct, IT4.ok
NAME, ROLL = "Sahil Sindiri", "2025102065"
TITLE = "SahilSindiri_2025102065_"
TG = os.path.join(FV, "build_iteration4", "scratch", "tg_gate", "tg_results.json")


def plot(d, tag, cap, w=125, h=95):
    """iteration 4 ngspice plot; the caption starts with the plot title."""
    d.figure(S4(tag + ".png"), f"{TITLE}{tag} - {cap}", width_mm=w, max_h_mm=h)


def graph(d, f, cap, w=150, h=95):
    d.figure(G(f), cap, width_mm=w, max_h_mm=h)


def fig(d, path, cap, w=150, h=110):
    d.figure(path, cap, width_mm=w, max_h_mm=h)


def o(k, i):
    f = C["dff"][k]
    return f["tsu"][i] + f["tcq"][i]


os.makedirs(os.path.join(FV, "final_report"), exist_ok=True)
d = Doc(os.path.join(FV, "final_report", f"{NAME.replace(' ', '')}_{ROLL}_FinalReport.pdf"),
        f"VLSI Design Course Project - {NAME} ({ROLL})")

# ======================================================================== title page and summary
fmx, pw, ad, P = C["fmax"], C["power"], C["adder"], C["p2"]
d.raw_heading("VLSI Design: Course Project - Final Report", 0)
d.p("<b>4-bit Carry Look-Ahead Adder, SIMD-Reconfigurable 8-bit Adder and Verilog/FPGA Implementation</b>")
d.p(f"<b>Name:</b> {NAME}<br/><b>Roll number:</b> {ROLL}<br/><b>Course:</b> VLSI Design, Monsoon 2026, IIIT Hyderabad")
REPO = os.path.join(FV, "final_report", "REPO_URL.txt")
if os.path.exists(REPO) and open(REPO).read().strip():
    url = open(REPO).read().strip()
    d.p(f'<b>Project files (GitHub):</b> <link href="{url}" color="blue"><u>{url}</u></link>')
d.p("<b>Tools:</b> NGSPICE 45.2 with the given TSMC 180 nm models (BSIM3v3, CMOSN / CMOSP); MAGIC 8.3 "
    "(SCN6M_DEEP, lambda = 0.09 um); Icarus Verilog, GTKWave, Yosys and Vivado for Part III.")
d.bullets([
    "VDD = 1.8 V, L = 0.18 um for every transistor. Delays are measured 50 % to 50 % of VDD with .meas. 'Pre' = "
    "schematic netlist, 'post' = netlist extracted from the MAGIC layout (devices + parasitic capacitances).",
    "Every NGSPICE plot carries the title <b>SahilSindiri_2025102065_&lt;question&gt;</b> (set with set "
    "curplottitle). Plots of the final design carry the prefix IT4, e.g. SahilSindiri_2025102065_IT4_P1_Q9_critical_post.",
    "This report presents the <b>final design (iteration 4)</b> for every question, with a short comparison to "
    "iterations 1 to 3. Every plot, netlist and layout of all four iterations is in the supplementary full report "
    "(SahilSindiri_2025102065_FullReport_Supplement.pdf) and in the final_vlsi folder.",
])
d.h1("Summary")
d.p("The design was developed in four iterations, each taken through schematic, MAGIC layout, DRC, extraction, "
    "LVS and post-layout simulation. A later iteration replaced the previous best only if its verified "
    "post-layout maximum clock frequency was higher (speed is the design priority).")
d.table([["", "Iteration 1", "Iteration 2", "Iteration 3", "Iteration 4 (final)"],
         ["Logic", "static CMOS, minimum size", "static CMOS, sized for speed", "dual-rail footed domino",
          "static CMOS (iteration 2 adder)"],
         ["XOR in PG / Sum", "four NAND2 (3 levels)", "INV + AOI22 (2 levels)", "domino AO22 pair", "INV + AOI22"],
         ["Flip-flop", "six-NAND", "six-NAND", "six-NAND", "TSPC (13 transistors)"],
         ["Layout", "functional bands", "functional bands", "functional bands",
          "bit-sliced columns, capacitance-aware router"],
         ["Verified f<sub>max</sub>, post-layout (MHz)"] + [mhz(x) for x in fmx["post"]["f_verified_report"]]],
        "The four iterations.")
d.table([["Result (post-layout)", "Final design"],
         ["Verified maximum clock frequency (Part I, Q10)", f"<b>{mhz(fmx['post']['f_verified_report'][3])} MHz</b> "
          f"(T = {ps(fmx['post']['T_verified'][3])} ps)"],
         ["True worst-case adder delay (Q9)", f"{ps(ad['post']['worst'][3])} ps"],
         ["Flip-flop t<sub>setup</sub> / t<sub>hold</sub> / t<sub>clk-q</sub> (Q4)",
          f"{ps(C['dff']['post']['tsu'][3])} / {ps(C['dff']['post']['th'][3])} / {ps(C['dff']['post']['tcq'][3])} ps"],
         ["Average power at f<sub>max</sub> / energy per cycle (Q11)",
          f"{mw(pw['post']['P'][3])} mW / {pw['post']['E_cycle'][3] * 1e12:.2f} pJ"],
         ["Full circuit: transistors / layout area (Q7, Q8)",
          f"{C['devices']['top4'][3]} / {C['area_um2']['top4'][3]:.0f} um<super>2</super>"],
         ["SIMD adder worst delay, mode 0 / mode 1 (Part II, Q3)",
          f"{ps(P['post']['tpd_m0'][3])} / {ps(P['post']['tpd_m1'][3])} ps"],
         ["SIMD delay / power penalty (Part II, Q4)",
          f"{P['penalty']['delay_pct'][3]:+.1f} % / {P['penalty']['power_pct'][3]:+.1f} %"],
         ["Verilog and FPGA (Part III)", "exhaustive simulation 0 errors; Boolean board results correct"]],
        "Headline results of the final design.")
d.page()

# ======================================================================== PART I
d.raw_heading("PART I: 4-bit Carry Look-Ahead Adder", 0)
d.h1("Q1. Proposed structure of the adder")
d.p("Fig. 1(i) is built as a single-phase, edge-triggered pipeline stage: nine positive-edge D flip-flops register "
    "a[3:0], b[3:0] and c0, a combinational 4-bit CLA computes the result and five flip-flops register sum[3:0] and "
    "cout at the next rising edge. The adder has the three modules of Fig. 1(ii), all in static CMOS:")
d.numbered([
    "<b>PG block:</b> p<sub>i</sub> = a<sub>i</sub> XOR b<sub>i</sub> as one complex gate, p = AOI22(a, b, a', b'), "
    "after two input inverters (two gate levels); gb<sub>i</sub> = NAND2(a<sub>i</sub>, b<sub>i</sub>) and "
    "g<sub>i</sub> = NOT gb<sub>i</sub>.",
    "<b>CLA block:</b> every carry is fully expanded in p, g, c0 and built as two-level NAND-NAND logic, e.g. "
    "c<sub>4</sub> = NAND5(gb<sub>3</sub>, NAND2(p<sub>3</sub>, g<sub>2</sub>), NAND3(p<sub>3</sub>, p<sub>2</sub>, "
    "g<sub>1</sub>), NAND4(p<sub>3</sub>..p<sub>1</sub>, g<sub>0</sub>), NAND5(p<sub>3</sub>..p<sub>0</sub>, c<sub>0</sub>)). "
    "Every carry is ready two gate levels after p/g/c0; there is no ripple.",
    "<b>Sum block:</b> s<sub>i</sub> = c<sub>i</sub> XOR p<sub>i</sub> with the same AOI22 XOR (late carry next to "
    "the output). Each s<sub>i</sub> drives the specified load inverter Wp/Wn = 20/10 lambda.",
])
d.p("<b>Why static CMOS.</b> It has no precharge phase (the whole period is available for evaluation), no charge "
    "sharing, and post-layout behaviour close to the schematic. Iteration 3 tested dual-rail domino and was slower "
    f"after layout ({mhz(fmx['post']['f_verified_report'][2])} vs {mhz(fmx['post']['f_verified_report'][1])} MHz) "
    "because of its precharge window and larger wiring.")
d.p("<b>TSPC flip-flop (final design).</b> Iteration 2 lost "
    f"{ps(o('post', 1))} ps of every {ps(fmx['post']['T_verified'][1])} ps cycle in its six-NAND flip-flops. "
    "Iteration 4 keeps the iteration 2 adder and uses a true single-phase clock flip-flop, which needs only clk "
    "(no inverted clock) and 13 transistors:")
d.table([["Stage", "Transistors", "clk = 0", "clk = 1"],
         ["ts1: clocked p-latch", "2 PMOS in series (d, clk) + 1 NMOS (d)", "X = NOT d", "X holds or can only fall"],
         ["ts2: precharged stage", "1 PMOS (clk) + 2 NMOS in series (clk, X)", "Y precharged to 1", "Y = NOT X (once)"],
         ["ts3: clocked n-latch", "1 PMOS (Y) + 2 NMOS in series (clk, Y)", "QB holds", "QB = NOT Y"],
         ["inv2: output inverter", "2 fingers each", "Q holds", "Q = NOT QB = d"]],
        "Operation of the TSPC flip-flop.")
d.p("The clk-to-Q path is three gates (ts2, ts3, inv2) with no feedback loop, and the setup time is one gate "
    "delay (ts1 setting X). <b>Timing (Fig. 1(iii)):</b> the period must cover t<sub>clk-q</sub> + "
    "t<sub>pd,adder</sub> + t<sub>setup</sub>; hold is met because the shortest path (t<sub>clk-q</sub> + one "
    "sum path) is far longer than t<sub>hold</sub>.")

d.h1("Q2. Topology and transistor sizing")
SZ = json.load(open(os.path.join(ROOT2, "results", "sizing.json")))
d.p("<b>Unit inverter.</b> Five inverters (Wn = 8 lambda, Wp/Wn = 1 to 3) were simulated: a DC sweep for the "
    "switching threshold V<sub>M</sub> and a fan-out-of-4 transient for the delays.")
d.table([["Wp/Wn", "V<sub>M</sub> (V)", "t<sub>pHL</sub> (ps)", "t<sub>pLH</sub> (ps)", "average (ps)"]] +
        [[f"{r['ratio']:.1f}", f"{r['vm']:.3f}", f"{r['tphl'] * 1e12:.1f}", f"{r['tplh'] * 1e12:.1f}",
          f"{r['tavg'] * 1e12:.1f}"] for r in SZ], "Unit-inverter sizing (FO4).")
d.p("<b>Wp/Wn = 2</b> (Wn = 8, Wp = 16 lambda) is within 0.2 ps of the fastest average delay, keeps the edges "
    "balanced and puts V<sub>M</sub> at 0.85 V. All gates are scaled from it by logical effort: the k series NMOS "
    "of a NANDk are k times wider; the AOI22 has two-high stacks in both networks. The latest-arriving input "
    "drives the transistor next to the output.")
fig(d, S2("P1_Q2_inverter_FO4.png"), "SahilSindiri_2025102065_P1_Q2_inverter_FO4 - FO4 transient of the five "
    "inverters used for the Wp/Wn choice.", w=120, h=80)
rows = [["Cell", "NMOS W (lambda / um)", "PMOS W (lambda / um)"]]
for c, (_, _, _, wn, wp) in cells.CELLS.items():
    rows.append([cells.FUNC[c], f"{wn} / {wn * .09:.2f}", f"{wp} / {wp * .09:.2f}"])
rows += [["TSPC ts1", "12 / 1.08", "32 / 2.88 (two in series)"], ["TSPC ts2", "24 / 2.16 (two in series)", "8 / 0.72"],
         ["TSPC ts3", "16 / 1.44 (two in series)", "24 / 2.16"], ["TSPC inv2", "2 x 16 / 2 x 1.44", "2 x 28 / 2 x 2.52"]]
d.table(rows, "Transistor sizes of the final design (L = 2 lambda = 0.18 um).")
sw = sorted(x[0] for x in C.get("dff_sweep4") or [])
d.p("The TSPC sizes were chosen by an exhaustive sweep of 192 size combinations, each simulated with the flip-flop "
    "driving a PG input and scored by t<sub>clk-q</sub> + t<sub>setup</sub>"
    + (f" ({sw[0]:.0f} to {sw[-1]:.0f} ps)" if sw else "") + ". The chosen set is within a few ps of the "
    "fastest and has a smaller precharge stage (less clock load).")
d.table([["Block", "Cells", "Transistors (final design)"],
         ["PG block", "4 x (INV, INV, AOI22, NAND2, INV)", str(C["devices"]["pg4"][3])],
         ["CLA block", "14 NAND gates (NAND2 to NAND5)", str(C["devices"]["cla"][3])],
         ["Sum block", "4 x (INV, INV, AOI22)", str(C["devices"]["sum4"][3])],
         ["4-bit adder", "PG + CLA + Sum", str(C["devices"]["cla4"][3])],
         ["D flip-flop", "TSPC", str(C["devices"]["dff"][3])],
         ["Full circuit (14 flip-flops, 4 load inverters)", "", str(C["devices"]["top4"][3])]],
        "Transistor counts.")
fig(d, ST4("STICK_aoi22.png"), "Stick diagram of the AOI22 cell (XOR core of the PG and Sum blocks), drawn on a "
    "common Euler path of the pull-down and pull-up networks.", w=85, h=70)
fig(d, ST4("STICK_ts2.png"), "Stick diagram of the TSPC precharged stage ts2.", w=70, h=60)

d.h1("Q3. Block-level simulation")
d.p("Each block was simulated with piece-wise-linear vectors (50 ps edges); the outputs were sampled with .meas "
    "and compared automatically with the expected values.")
plot(d, "IT4_P1_Q3_DFF", "TSPC flip-flop: Q follows d only at rising clk edges.")
plot(d, "IT4_P1_Q3_PG_all", "PG block: p = a XOR b (top) and g = a AND b (bottom) for all four bits.")
plot(d, "IT4_P1_Q3_CLA", "CLA block: c0 and the carries c1 to c4.")
plot(d, "IT4_P1_Q3_SUM_all", "Sum block: s = p XOR c for all four bits.")
plot(d, "IT4_P1_Q3_ADDER4", "4-bit adder with load inverters: all 12 test vectors correct (incl. 15 + 15 + 1).")
b = C["blocks"]["pre"]
d.table([["Block", "Delay (ps)", "Vectors"],
         ["PG (a0 -> p0)", ps(b["PG"][3]), ok(BLK.get("pg_pre", {}).get("ok"))],
         ["CLA (c0 -> c4)", ps(b["CLA"][3]), ok(BLK.get("cla_pre", {}).get("ok"))],
         ["Sum (p0 -> s0)", ps(b["Sum"][3]), ok(BLK.get("sum_pre", {}).get("ok"))],
         ["4-bit adder (12 vectors)", "-", ok(BLK.get("adder_pre", {}).get("ok"))]],
        "Block simulation, schematic.")

d.h1("Q4. Flip-flop setup time, hold time and clock-to-Q delay")
d.p("The data edge is swept towards the rising clock edge (load: a PG input). The setup (hold) time is the "
    "data-to-clock separation at which t<sub>clk-q</sub> has grown by 10 % over its nominal value; both data "
    "polarities are measured and the worse one is reported.")
plot(d, "IT4_P1_Q4_DFF_setup_pre", "t<sub>clk-q</sub> versus data-to-clock time (setup sweep), schematic.")
plot(d, "IT4_P1_Q5_DFF_hold_post", "hold sweep of the extracted flip-flop.")
f = C["dff"]
rows = [["Quantity", "Schematic", "Post-layout", "Iteration 2 post (six-NAND)"]]
for q, lab in (("tsu", "t<sub>setup</sub> (ps)"), ("th", "t<sub>hold</sub> (ps)"), ("tcq", "t<sub>clk-q</sub> (ps)")):
    rows.append([lab, ps(f["pre"][q][3]), ps(f["post"][q][3]), ps(f["post"][q][1])])
rows.append(["t<sub>clk-q</sub> + t<sub>setup</sub> (ps)", ps(o("pre", 3)), ps(o("post", 3)), ps(o("post", 1))])
d.table(rows, "Flip-flop timing.")
d.p(f"The TSPC flip-flop removes {ps(o('post', 1) - o('post', 3))} ps "
    f"({(o('post', 1) - o('post', 3)) / o('post', 1) * 100:.0f} %) of overhead from every clock cycle compared with "
    "the six-NAND flip-flop; this is the main source of the final design's speed. Its hold time is longer but "
    f"still far below the shortest path (t<sub>clk-q</sub> = {ps(f['post']['tcq'][3])} ps plus at least one gate).")
graph(d, "P1_Q4_dff_overhead_post.png", "Flip-flop overhead per cycle of the four iterations, post-layout.", w=120, h=75)

d.h1("Q5. Layout of each block, extraction and post-layout comparison")
d.p("Every cell and block was laid out in MAGIC (each cell on an Euler path, DRC = 0), extracted with parasitic "
    "capacitances and checked by LVS against its schematic (device count, net count, sizes and graph comparison).")
for m, t, w in (("dff", "TSPC flip-flop (ts1, ts2, ts3, inv2 in one row)", 120), ("pg4", "PG block", 150),
                ("cla", "CLA block", 150), ("sum4", "Sum block", 150), ("cla4", "complete 4-bit adder", 150)):
    fig(d, S4(f"IT4_MAG_{m}.png"), f"MAGIC layout of the {t} ({m}), DRC = 0.", w=w, h=70)
IT4.lvs_table(d, ["dff", "pg4", "cla", "sum4", "cla4", "add4l", "top4", "simd8", "base8"], "LVS results.")
plot(d, "IT4_P1_Q5_ADDER4_post", "extracted 4-bit adder: all 12 vectors correct.")
bp = C["blocks"]["post"]
ar = C["area_um2"]
rows = [["Block", "Pre (ps)", "Post (ps)", "Change", "Area (um<super>2</super>)"]]
for k, lab, m in (("PG", "PG (a0 -> p0)", "pg4"), ("CLA", "CLA (c0 -> c4)", "cla"), ("Sum", "Sum (p0 -> s0)", "sum4")):
    rows.append([lab, ps(b[k][3]), ps(bp[k][3]), pct(bp[k][3], b[k][3]), f"{ar[m][3]:.0f}"])
rows.append(["D flip-flop t<sub>clk-q</sub>", ps(f["pre"]["tcq"][3]), ps(f["post"]["tcq"][3]),
             pct(f["post"]["tcq"][3], f["pre"]["tcq"][3]), f"{ar['dff'][3]:.0f}"])
d.table(rows, "Block delays before and after layout, and layout area.")
d.p("Every block slows by roughly 5 to 15 % after layout because of the wiring and junction capacitance. The "
    "router of the final design weights each wire step with the capacitance of its metal layer, so long nets use "
    "metal3/metal4 (about 0.8 to 0.9 aF per lambda) instead of metal2 (10.9 aF per lambda).")

d.h1("Q6. Integration of the full circuit of Fig. 1(i)")
d.p("The full circuit connects 9 input flip-flops, the adder with its 4 load inverters and 5 output flip-flops, "
    "all on one clock.")
plot(d, "IT4_P1_Q6_full_pre", "full registered circuit, schematic: every result appears one clock after its inputs.")
c = C["full"]
d.p(f"Function: {ok(c['pre']['func_ok'][3])}. Clock edge to the last settled sum bit: {ps(c['pre']['clk2s'][3])} ps "
    "(schematic).")

d.h1("Q7. Floor plan of the complete circuit")
d.p("Bit-sliced floor plan: column i holds the flip-flops of a<sub>i</sub> and b<sub>i</sub>, PG bit i, carry "
    "c<sub>i+1</sub>, sum bit i with its load inverter and output flip-flop s<sub>i</sub>. Data flows upwards inside a "
    "column; only carries and propagate signals cross columns, and only towards higher bits. Iterations 1 to 3 used "
    "functional bands (all PG cells, then all carry cells, then all sum cells), which makes the long carry nets run "
    "across the full width.")
fig(d, S4("IT4_FP_top4.png"), "Floor plan of the complete circuit (top4).", w=140, h=95)
dims = C["dims_um"]["top4"]
d.table([["", "Iteration 2", "Final design"],
         ["Full circuit size (um)", f"{dims[1][0]:.1f} x {dims[1][1]:.1f}", f"{dims[3][0]:.1f} x {dims[3][1]:.1f}"],
         ["Full circuit area (um<super>2</super>)", f"{ar['top4'][1]:.0f}", f"{ar['top4'][3]:.0f}"],
         ["Transistors", str(C["devices"]["top4"][1]), str(C["devices"]["top4"][3])]],
        "Floor-plan size.")

d.h1("Q8. Layout of the complete circuit and post-layout simulation")
fig(d, S4("IT4_MAG_top4.png"), "MAGIC layout of the complete circuit (top4), DRC = 0, LVS match.", w=160, h=120)
plot(d, "IT4_P1_Q8_full_post", "full registered circuit after extraction: all results correct.")
d.p(f"Post-layout function: {ok(c['post']['func_ok'][3])}. Clock edge to the last settled sum bit: "
    f"{ps(c['post']['clk2s'][3])} ps ({ps(c['pre']['clk2s'][3])} ps schematic).")

d.h1("Q9. Critical path delay, post-layout")
d.p("The hint vector (A = 1111, B = 0000, c0 toggling) exercises the full carry chain, but it is not the slowest "
    "case for this adder. An exhaustive search over input transitions on the extracted adder found the true worst "
    "case:")
plot(d, "IT4_P1_Q9_critical_post", "hint vector A = 1111, B = 0000, c0 toggled, post-layout.")
plot(d, "IT4_P1_Q9_worstvec_post", "true worst-case vector pair, post-layout.")
rows = [["Rank", "Vector pair (a, b, c0)", "Slowest output", "Delay (ps)"]]
for i, w in enumerate(WST.get("post", [])[:3]):
    rows.append([str(i + 1), f"{tuple(w[1])} -> {tuple(w[2])}", w[3], ps(w[0])])
d.table(rows, "Slowest transitions of the exhaustive search (extracted adder with load inverters).")
d.p(f"Critical path delay: hint vector {ps(ad['post']['hint'][3])} ps, <b>true worst case "
    f"{ps(ad['post']['worst'][3])} ps</b> (schematic {ps(ad['pre']['worst'][3])} ps). The slow case has a "
    "propagate that rises and a generate that falls at the same time, so the sum XOR sees a glitch before it settles.")

d.h1("Q10. Maximum clock frequency, post-layout")
d.p("Two values are reported: the formula f = 1 / (t<sub>pd</sub> + t<sub>setup</sub> + t<sub>hold</sub>), and the "
    "verified f<sub>max</sub>: the shortest period at which the complete extracted circuit, flip-flops included, gives "
    "correct results for every test vector, with the worst-case vector pair in the sequence.")
plot(d, "IT4_P1_Q10_fmax_verified_post", "complete circuit at the verified period: every result correct.")
d.table([["", "Iteration 1", "Iteration 2", "Iteration 3", "Final design"],
         ["Formula, true worst t<sub>pd</sub> (MHz)"] + [mhz(x) for x in fmx["post"]["f_formula_true"]],
         ["Verified period (ps)"] + [ps(x) for x in fmx["post"]["T_verified"]],
         ["<b>Verified f<sub>max</sub> (MHz)</b>"] + [mhz(x) for x in fmx["post"]["f_verified_report"]]],
        "Maximum clock frequency, post-layout.")
d.p(f"<b>The final design runs at {mhz(fmx['post']['f_verified_report'][3])} MHz after layout</b> "
    f"({pct(fmx['post']['f_verified_report'][3], fmx['post']['f_verified_report'][1])} against iteration 2). "
    "The formula value is higher because it ignores the clock-to-Q delay of the launching flip-flop; the verified "
    "value is the one the circuit actually achieves.")

d.h1("Q11. Power analysis, post-layout")
d.p("Ten random input vectors were applied, one per clock period, at the design's own verified f<sub>max</sub>; "
    "the average power is the mean of VDD x I<sub>VDD</sub> over the ten cycles.")
plot(d, "IT4_P1_Q11_power_post", "supply current and average power at f<sub>max</sub>, post-layout.")
d.table([["", "Iteration 1", "Iteration 2", "Iteration 3", "Final design"],
         ["Clock period (ps)"] + [ps(x) for x in pw["post"]["Tc"]],
         ["Average power (mW)"] + [mw(x) for x in pw["post"]["P"]],
         ["Energy per cycle (pJ)"] + [f"{x * 1e12:.2f}" for x in pw["post"]["E_cycle"]],
         ["Power-delay product (pJ)"] + [f"{x * 1e12:.2f}" for x in pw["post"]["PDP"]]],
        "Power at each design's own f<sub>max</sub>, post-layout.")
d.p(f"The final design dissipates {mw(pw['post']['P'][3])} mW at {mhz(fmx['post']['f_verified_report'][3])} MHz. "
    "Energy per cycle is the fair comparison across clock rates: the TSPC flip-flop has half the transistors and a "
    "smaller clock load than the six-NAND flip-flop, which outweighs the precharge of its stage ts2 in every cycle.")

# ======================================================================== PART II
d.page()
d.raw_heading("PART II: SIMD-Reconfigurable 8-bit Adder", 0)
d.h1("Q1. Architecture, netlist and layout")
d.p("Two 4-bit CLAs of Part I (CLA<sub>0</sub> for bits 3:0, CLA<sub>1</sub> for bits 7:4) are joined by a "
    "carry-gating cell: c<sub>in,1</sub> = c<sub>out,0</sub> AND NOT(SIMD_MODE). In mode 0 they form one 8-bit "
    "adder; in mode 1 c<sub>in,1</sub> = 0 and the two nibbles are independent 4-bit adders (c<sub>out,0</sub> is "
    "the low-lane carry, c8 the high-lane carry). All eight sum bits drive 20/10 lambda load inverters. The baseline "
    "8-bit CLA is the same circuit with c<sub>out,0</sub> wired directly to c<sub>in,1</sub>.")
fig(d, S4("IT4_MAG_simd8.png"), "MAGIC layout of the SIMD adder (simd8), DRC = 0, LVS match. Bit-sliced columns; "
    "the gating cell sits between the two nibbles.", w=140, h=110)
plot(d, "IT4_P2_Q1_simd8_func_post", "SIMD adder, both modes, post-layout: all vectors correct.")
fu = P2J.get("func_simd8_post", {})
dv = C["devices"]
d.p(f"Function, post-layout: {ok(fu.get('ok', all(C['p2']['post']['func_ok'])))}. For example 0x0F + 0x01 gives "
    "0x010 in mode 0 and 0x000 in mode 1, and 0xFF + 0x00 + 1 gives 0x100 and 0x0F0. SIMD adder "
    f"{dv['simd8'][3]} transistors / {ar['simd8'][3]:.0f} um<super>2</super>; baseline {dv['base8'][3]} / "
    f"{ar['base8'][3]:.0f} um<super>2</super>.")

d.h1("Q2. Carry-gating cell")
d.p("The cell is a static CMOS AND: an inverter makes NOT(SIMD_MODE) (constant during operation, off the critical "
    "path), a NAND2 combines it with c<sub>out,0</sub> (on the transistor next to the output) and an inverter restores "
    "the polarity: 8 transistors, two gate delays in the inter-nibble carry path.")
fig(d, S4("IT4_MAG_simd8_zoom_gate.png"), "SIMD adder layout, zoom on the carry-gating cell (INV, NAND2, INV).",
    w=120, h=80)
plot(d, "IT4_P2_Q2_gate_post", "gating cell post-layout: cin1 follows c4 in mode 0 and stays at 0 in mode 1.")
g = P2J.get("gate_post", {})
d.p(f"c4 -&gt; cin1: t<sub>pLH</sub> = {ps(g.get('tplh'))} ps, t<sub>pHL</sub> = {ps(g.get('tphl'))} ps "
    f"(post-layout). In mode 1 cin1 stays below {g.get('vmax_mode1', 0) * 1e3:.1f} mV while c4 toggles.")

d.h1("Q3. Worst-case propagation delay in both modes, post-layout")
d.p("Vector A = 0xFF, B = 0x00 with c0 toggling: the carry runs through all eight bits in mode 0 and through the "
    "low nibble only in mode 1.")
plot(d, "IT4_P2_Q3_simd8_mode0_post", "mode 0 (8-bit): c0 -&gt; s7 through CLA<sub>0</sub>, gate, CLA<sub>1</sub>.")
plot(d, "IT4_P2_Q3_simd8_mode1_post", "mode 1 (2 x 4-bit): s4 to s7 stay constant.")
t0, t1 = P2J.get("tpd_simd8_m0_post", {}), P2J.get("tpd_simd8_m1_post", {})
d.table([["Mode", "Slowest output", "Worst-case delay (ps)"],
         ["SIMD_MODE = 0 (8-bit)", "s7", ps(P["post"]["tpd_m0"][3])],
         ["SIMD_MODE = 1 (dual 4-bit)", "s3", ps(P["post"]["tpd_m1"][3])],
         ["Baseline 8-bit CLA", "s7", ps(P["post"]["tpd_base"][3])]],
        "Worst-case delay, post-layout.")
if t1:
    d.p(f"In mode 1 s4 to s7 do not move (minimum {min(t1[f'min_s{i}'] for i in range(4, 8)):.3f} V), so the delay "
        "is that of one 4-bit adder, less than half of mode 0.")

d.h1("Q4. Power and delay penalty of the reconfigurability")
f8 = P["f8"]
d.p(f"Delay penalty = (t<sub>SIMD, mode 0</sub> - t<sub>baseline</sub>) / t<sub>baseline</sub> with the Q3 vector "
    f"(c0 -&gt; s7). Power penalty: all three configurations run the same 10 random vectors at "
    f"f<sub>8</sub> = {mhz(f8['f'][3])} MHz (T = {ps(f8['Tc'][3])} ps), the maximum frequency of the slower adder.")
plot(d, "IT4_P2_Q4_power_simd8_m0_post", "supply power of the SIMD adder in mode 0 over the 10 cycles.")
pe = P["penalty"]
d.table([["", "Baseline 8-bit CLA", "SIMD, mode 0", "SIMD, mode 1"],
         ["Worst-case delay (ps)", ps(P["post"]["tpd_base"][3]), ps(P["post"]["tpd_m0"][3]), ps(P["post"]["tpd_m1"][3])],
         ["Average power (mW)", mw(P["power"]["base8"][3]), mw(P["power"]["simd8_m0"][3]), mw(P["power"]["simd8_m1"][3])],
         ["Penalty vs baseline", "-", f"delay {pe['delay_pct'][3]:+.1f} %, power {pe['power_pct'][3]:+.1f} %",
          pct(P["power"]["simd8_m1"][3], P["power"]["base8"][3]) + " power"]],
        "Part II penalties, post-layout.")
d.p(f"<b>Delay penalty {pe['delay_pct'][3]:+.1f} %</b>: the two gates of the gating cell in the inter-nibble carry "
    f"path plus the extra wiring on c4. <b>Power penalty {pe['power_pct'][3]:+.1f} %</b>: the NAND2 and the inverter "
    "switch with c<sub>out,0</sub>, and c4 has more wire. In mode 1 no carry crosses into the high nibble, so it "
    "switches less and the power is below the baseline.")
d.h2("Alternative: transmission-gate carry-gating cell")
if os.path.exists(TG):
    T = json.load(open(TG))
    cm = T["cmos_and"]
    tgs = [k for k in ("tg1", "tg2") if k in T]
    d.p("The carry-gating cell can also be built from a transmission gate: a TG from c<sub>out,0</sub> to "
        "c<sub>in,1</sub> (NMOS gate = NOT mode, PMOS gate = mode) and one NMOS that pulls c<sub>in,1</sub> to 0 when "
        "mode = 1: 5 transistors with the mode inverter, against 8 for the static AND). To measure what this costs, "
        "the NAND2 and output inverter were removed from the extracted SIMD netlist and the TG cell was inserted in "
        "their place. All other layout parasitics were kept, so the numbers are post-layout except for the new cell. "
        "The Q3 and Q4 testbenches were re-run unchanged, and the functional test passes in both modes.")
    rows = [["Gating cell", "Mode 0: c0 -&gt; s7 (ps)", "Delay penalty", "Power, mode 0 (mW)", "Power penalty",
             "Mode 1: worst delay (ps)", "Power, mode 1 (mW)"]]
    rows.append(["Static CMOS AND, 8 T (final design)", ps(cm["tpd_s7"]), f"{cm['delay_pct']:+.1f} %",
                 mw(cm["pavg_m0"]), f"{cm['power_pct']:+.1f} %", ps(P["post"]["tpd_m1"][3]),
                 mw(P["power"]["simd8_m1"][3])])
    for k in tgs:
        r = T[k]
        rows.append([f"TG, 5 T (TG W<sub>n</sub>/W<sub>p</sub> = {r['w_tg_n']}/{r['w_tg_p']} um)", ps(r["tpd_s7"]),
                     f"{r['delay_pct']:+.1f} %", mw(r["pavg_m0"]), f"{r['power_pct']:+.1f} %", ps(r["tpd_max_m1"]),
                     mw(r["pavg_m1"])])
    d.table(rows, f"Carry-gating cell: static CMOS AND versus transmission gate. Penalties are against the baseline "
            f"8-bit CLA ({ps(T['base8']['tpd_s7'])} ps, {mw(T['base8']['pavg'])} mW); power uses the same 10 vectors "
            f"at T = {ps(T['Tc'])} ps. Pull-down NMOS {T[tgs[0]]['w_pd']} um.")
    r = T["tg1"]
    d.p(f"<b>Power penalty with the transmission gate: {r['power_pct']:+.1f} %</b> "
        f"({T['tg2']['power_pct']:+.1f} % with the double-width TG), against {cm['power_pct']:+.1f} % for the static "
        "AND. The NAND2 and output inverter, whose nodes switch with every carry, are gone; the TG only adds its "
        "junction capacitance to c4, and a wider TG adds more. <b>Delay penalty:</b> "
        f"{r['delay_pct']:+.1f} % against {cm['delay_pct']:+.1f} %. This is only "
        f"{(cm['tpd_s7'] - r['tpd_s7']) * 1e12:.0f} ps better, although two gate delays were removed: the NAND5 that "
        "makes c4 now drives the whole carry-input load of CLA<sub>1</sub> through the TG, instead of one NAND2 input. "
        f"In mode 1 the worst delay grows from {ps(P['post']['tpd_m1'][3])} to {ps(r['tpd_max_m1'])} ps.")
    d.p("<b>Why the final design keeps the static AND.</b> The TG saves power, but it is not a restoring gate: "
        "c<sub>in,1</sub> is driven through a series switch, the two nibbles are no longer isolated, and the cell "
        "needs both mode polarities. The static AND buffers the carry, so CLA<sub>1</sub> always sees a full-swing "
        "edge from a gate of known drive strength. The TG cell was simulated only and was not laid out, so its own "
        "wiring is not included in these numbers.")
else:
    d.p("<i>Transmission-gate comparison pending (build_iteration4/scratch/tg_gate/run_tg.py).</i>")

# ======================================================================== comparison of the iterations
d.page()
d.h1("Comparison of the four iterations and choice of the final design")
graph(d, "SUMMARY_four_iterations.png", "Headline post-layout numbers of the four iterations.", w=170, h=120)
IT = ["Iteration 1", "Iteration 2", "Iteration 3", "Iteration 4"]
rows = [["Quantity (post-layout)", "It. 1", "It. 2", "It. 3", "It. 4", "Best"]]


def add(lab, vals, fm, high=False):
    i = (max if high else min)(range(4), key=lambda k: vals[k])
    rows.append([lab] + [fm(x) for x in vals] + [IT[i]])


tcq = C["dff"]["post"]["tcq"]
add("Verified f<sub>max</sub> (MHz)", fmx["post"]["f_verified_report"], lambda x: f"{x / 1e6:.0f}", True)
add("Flip-flop t<sub>clk-q</sub> + t<sub>setup</sub> (ps)", [o("post", i) for i in range(4)], ps)
add("Worst adder delay (ps)", ad["post"]["worst"], ps)
add("Energy per cycle (pJ)", pw["post"]["E_cycle"], lambda x: f"{x * 1e12:.2f}")
add("Transistors, full circuit", C["devices"]["top4"], lambda x: f"{x:.0f}")
add("Area, full circuit (um<super>2</super>)", C["area_um2"]["top4"], lambda x: f"{x:.0f}")
add("SIMD worst delay, mode 0 (ps)", P["post"]["tpd_m0"], ps)
add("SIMD delay penalty (%)", P["penalty"]["delay_pct"], lambda x: f"{x:+.1f}")
add("SIMD power penalty (%)", P["penalty"]["power_pct"], lambda x: f"{x:+.1f}")
d.table(rows, "Four-iteration comparison. Iteration 3's worst adder delay excludes its clk -&gt; CK precharge "
        "window, which is included in its f<sub>max</sub>.")
d.bullets([
    "<b>Iteration 1 to 2:</b> the two-level AOI22 XOR and speed sizing cut the worst adder delay by a third.",
    f"<b>Iteration 3 (domino):</b> {mhz(fmx['post']['f_verified_report'][2])} MHz, slower than iteration 2 after "
    "layout: the precharge window, two rails (twice the wiring) and keeper contention cost more than the faster "
    "evaluation saves. Rejected.",
    f"<b>Iteration 4 (final):</b> the TSPC flip-flop removes {ps(o('post', 1) - o('post', 3))} ps of overhead per "
    f"cycle and the bit-sliced floor plan shrinks the full layout by {pct(ar['top4'][3], ar['top4'][1])} "
    f"(worst adder delay {pct(ad['post']['worst'][3], ad['post']['worst'][1])}). Verified "
    f"{mhz(fmx['post']['f_verified_report'][3])} MHz against {mhz(fmx['post']['f_verified_report'][1])} MHz.",
    "<b>Iteration 3 has the lowest SIMD penalties</b> only because its 8-bit adder is so slow that the gating cell "
    "is a smaller fraction of the delay.",
    "<b>Caveat of the final design:</b> the TSPC flip-flop is dynamic, so it needs a running clock with sharp edges.",
])

# ======================================================================== PART III
d.page()
d.raw_heading("PART III: Verilog and FPGA Implementation", 0)
d.h1("Q1. Behavioural Verilog and simulation")
d.p("<b>blocks.v</b> holds the PG, CLA and Sum modules with the same equations as the transistor-level design; "
    "<b>cla4.v</b> joins them; <b>simd8.v</b> instantiates two cla4 and the gating expression; <b>reg_cla4.v</b> adds "
    "the input and output registers of Fig. 1(i). The two key modules:")
VDIR = os.path.join(FV, "Part3_Verilog_FPGA", "verilog")
for fn in ("cla4.v", "simd8.v"):
    d.mono(open(os.path.join(VDIR, fn)).read().rstrip())
d.bullets([
    "<b>CLA4:</b> exhaustive test of all 2<super>9</super> = 512 {cin, a, b} combinations against a + b + cin: 0 errors.",
    "<b>SIMD8:</b> 11 directed vectors in both modes plus all 2<super>18</super> = 262 144 combinations of a, b, cin "
    "and mode (mode 1 checks the two lanes separately; mode 0 is also compared with a direct 8-bit CLA): 0 errors.",
    "<b>Registered adder:</b> results appear two rising edges after the inputs, as in Fig. 1(i).",
])
fig(d, os.path.join(FV, "Part3_Verilog_FPGA", "waveforms", "P3_Q1_cla4_wave.png"),
    "GTKWave: CLA4 exhaustive test, first vectors, with internal p, g and carries; error counter 0.", w=165, h=85)
fig(d, os.path.join(FV, "Part3_Verilog_FPGA", "waveforms", "P3_Q1_simd8_wave.png"),
    "GTKWave: SIMD8 directed vectors. a = 15, b = 1 gives 16 in mode 0 and 0 in mode 1; a = 255, b = 0, cin = 1 "
    "gives 0 with cout = 1 in mode 0 and 240 in mode 1.", w=165, h=85)

P3.part3_q2_short(d)

d.build()
print("written", d.path)
