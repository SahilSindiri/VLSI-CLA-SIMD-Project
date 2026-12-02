import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pdfdoc import Doc
import cells

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
S = lambda f: os.path.join(ROOT, "shots", f)
J = lambda f: json.load(open(os.path.join(ROOT, "results", f)))
NAME, ROLL = "Sahil Sindiri", "2025102065"

dff, blk, wst, top, p2 = J("dff.json"), J("blocks.json"), J("worst.json"), J("top.json"), J("p2.json")
LAY = {m: J(f"layout_{m}.json") for m in ("dff", "pgbit", "xor2", "ldinv", "pg4", "cla", "sum4", "cla4", "add4l",
                                         "top4", "gate", "simd8", "base8")}
ps = lambda v: "-" if v is None else f"{v * 1e12:.1f}"
PGW = sum(cells.width(c) for c in ("inv", "inv", "aoi22", "nand2", "inv"))
SMW = sum(cells.width(c) for c in ("inv", "inv", "aoi22"))
NM = lambda m: sum(1 for l in open(os.path.join(ROOT, "post", f"{m}_ext.cir")) if l.startswith("M"))
pct = lambda a, b: f"{(a - b) / b * 100:+.1f} %"
nb = top["numbers"]


def nl(d, tag, cap):
    k = 0
    while os.path.exists(S(f"{tag}_{k}.png")):
        d.figure(S(f"{tag}_{k}.png"), cap + (f" (page {k + 1})" if os.path.exists(S(f"{tag}_1.png")) else ""),
                 width_mm=172, max_h_mm=235)
        k += 1


def shots(d, tag):
    return os.path.exists(S(tag))


d = Doc(os.path.join(ROOT, "report", f"{NAME.replace(' ', '')}_{ROLL}.pdf"),
        f"VLSI Design Course Project - {NAME} ({ROLL})")

# ---------------------------------------------------------------- title page
d.raw_heading("VLSI Design: Course Project Report", 0)
d.p("<b>4-bit Carry Look-Ahead Adder, SIMD-Reconfigurable 8-bit Adder and Verilog/FPGA Implementation</b>")
d.p(f"<b>Name:</b> {NAME}<br/><b>Roll number:</b> {ROLL}<br/><b>Course:</b> VLSI Design, Monsoon 2026, "
    "IIIT Hyderabad (Instructor: Prof. Abhishek Srivastava, CVEST)")
d.p("<b>Tools:</b> NGSPICE 45.2 with the given TSMC 180 nm model file (TSMC_180nm.txt, BSIM3v3 level 8, "
    "models CMOSN / CMOSP); MAGIC 8.3 with SCN6M_DEEP.09.tech27 (lambda = 0.09 um); Icarus Verilog 12 and "
    "GTKWave for HDL simulation; Yosys for synthesis.")
d.p("<b>Conventions used throughout:</b>")
d.bullets([
    "VDD = 1.8 V, Ln = Lp = 2 lambda = 0.18 um for every transistor.",
    "Every NGSPICE plot carries the title <b>SahilSindiri_2025102065_&lt;question&gt;</b> set with "
    "<i>set curplottitle</i>; the title appears in the window title bar of each plot. P1_Q4 means Part I, "
    "question 4. Plots keep the default NGSPICE black background.",
    "Multi-signal plots are stacked: a trace written as v(x)+4 is the node voltage shifted up by 4 V only "
    "for readability (every logic swing is 0 to 1.8 V).",
    "All delays are measured from the 50 % VDD (0.9 V) point of the input to the 50 % VDD point of the "
    "output using .meas. 'Pre' means schematic netlist simulation, 'post' means simulation of the netlist "
    "extracted from the MAGIC layout (devices + parasitic capacitances).",
    "Netlist screenshots contain no comments. Long extracted netlists are shown only for their first page "
    "(they contain hundreds of device and capacitor lines); the full files are submitted with the project.",
])
d.page()

# ---------------------------------------------------------------- Part I
d.raw_heading("PART I: 4-bit Carry Look-Ahead Adder", 0)

d.h1("Proposed structure of the adder (Q1)")
d.p("The circuit of Fig. 1(i) is built as a fully static CMOS, single-phase, edge-triggered pipeline stage: "
    "nine positive-edge D flip-flops register a[3:0], b[3:0] and the carry-in c0; a combinational 4-bit "
    "carry look-ahead adder computes the result; five more D flip-flops register sum[3:0] and cout at the "
    "next rising clock edge. The adder itself is split into the three modules of Fig. 1(ii):")
d.numbered([
    "<b>Propagate/Generate block (PG):</b> for each bit, p<sub>i</sub> = a<sub>i</sub> XOR b<sub>i</sub> and "
    "g<sub>i</sub> = a<sub>i</sub> b<sub>i</sub>. For speed the XOR is a single complex gate: "
    "p = AOI22(a, b, a', b') = NOT(a b + a' b'), preceded by two input inverters (two gate levels). "
    "gb<sub>i</sub> = NAND2(a<sub>i</sub>, b<sub>i</sub>) is used directly by the carry logic and "
    "g<sub>i</sub> = NOT(gb<sub>i</sub>).",
    "<b>Carry look-ahead block (CLA):</b> every carry is expanded fully in terms of p, g and c0 and implemented "
    "as a two-level NAND-NAND sum of products (equivalent to AND-OR), e.g. "
    "c<sub>4</sub> = g<sub>3</sub> + p<sub>3</sub>g<sub>2</sub> + p<sub>3</sub>p<sub>2</sub>g<sub>1</sub> + "
    "p<sub>3</sub>p<sub>2</sub>p<sub>1</sub>g<sub>0</sub> + p<sub>3</sub>p<sub>2</sub>p<sub>1</sub>p<sub>0</sub>c<sub>0</sub> "
    "= NAND5(gb<sub>3</sub>, NAND2(p<sub>3</sub>,g<sub>2</sub>), NAND3(p<sub>3</sub>,p<sub>2</sub>,g<sub>1</sub>), "
    "NAND4(p<sub>3</sub>,p<sub>2</sub>,p<sub>1</sub>,g<sub>0</sub>), NAND5(p<sub>3</sub>,p<sub>2</sub>,p<sub>1</sub>,p<sub>0</sub>,c<sub>0</sub>)). "
    "Hence every carry is available after exactly two gate levels from p/g/c0 - there is no ripple.",
    "<b>Sum block:</b> s<sub>i</sub> = c<sub>i</sub> XOR p<sub>i</sub> with the same AOI22-based XOR; the late "
    "carry drives the transistors next to the output. "
    "Each sum bit drives the specified load inverter Wp/Wn = 20 lambda/10 lambda (and, in the full circuit, "
    "the D input of its output flip-flop).",
])
d.p("<b>Logic style.</b> Static CMOS was chosen for every block: it is ratio-less, has no precharge "
    "phase (so the whole clock period is available for evaluation), is robust to the noise and charge sharing "
    "that a dynamic CLA would suffer from, and keeps the post-layout behaviour close to the schematic. Using "
    "a small standard-cell library (INV, NAND2...NAND5, AOI22) that is laid out once, each cell with the "
    "Euler-path method, and reused by every block.")
d.p("<b>Speed as the priority.</b> The design was iterated for speed. Iteration 1 used four-NAND2 XORs (three "
    "gate levels) and minimum-width gates. Iteration 2, reported here, replaces every XOR by INV + AOI22 (two "
    "levels) and upsizes all gates (NAND-k series NMOS k x 8 lambda up to 40 lambda for NAND5). Section 6.2 compares "
    "both iterations: the critical-path delay drops by about one third.")
d.p("<b>Flip-flop.</b> The D flip-flop is the six-NAND positive-edge-triggered flip-flop (three cross-coupled "
    "SR latches, as in the 7474). It is fully static, needs only the true clock (no clock inverter or "
    "non-overlapping phases) and is built from the same NAND2/NAND3 cells.")
d.p("<b>Timing (Fig. 1(iii)).</b> Inputs are launched by the rising edge k, the adder evaluates during the "
    "cycle and the result is captured at edge k+1. The cycle time must therefore cover "
    "t<sub>clk-q</sub> + t<sub>pd,adder</sub> + t<sub>setup</sub>, while t<sub>hold</sub> is satisfied because the "
    "shortest register-to-register path (t<sub>clk-q</sub> + fastest sum path) is much larger than the hold time.")

d.h1("Design details: topology and sizing (Q2)")
SZ = json.load(open(os.path.join(ROOT, "results", "sizing.json")))
d.h2("Inverter sizing study (Wp/Wn)")
d.p("The PMOS/NMOS width ratio of the unit inverter was chosen by simulation. Five inverters with Wn = 8 lambda "
    "and Wp/Wn = 1, 1.5, 2, 2.5 and 3 were simulated in one ngspice deck: a DC sweep gives the voltage transfer "
    "curves and the switching threshold V<sub>M</sub> (where V<sub>out</sub> = V<sub>in</sub>), and a transient "
    "run with a fan-out-of-four load of the same inverter gives t<sub>pHL</sub> and t<sub>pLH</sub>.")
d.table([["Wp/Wn", "V<sub>M</sub> (V)", "t<sub>pHL</sub> (ps)", "t<sub>pLH</sub> (ps)", "average (ps)"]] +
        [[f"{r['ratio']:.1f}", f"{r['vm']:.3f}", f"{r['tphl'] * 1e12:.1f}", f"{r['tplh'] * 1e12:.1f}",
          f"{r['tavg'] * 1e12:.1f}"] for r in SZ],
        "Unit-inverter sizing: switching threshold and FO4 delay versus Wp/Wn.")
d.p("The average FO4 delay is flat and minimal between Wp/Wn = 1.5 and 2 (about 69 ps); 2.5 equalises rise and "
    "fall but is slower on average, and 1.5 has a rise delay 54 % larger than the fall delay. <b>Wp/Wn = 2</b> "
    "(Wn = 8 lambda, Wp = 16 lambda) is therefore used: it is within 0.2 ps of the fastest average delay, keeps "
    "the edges reasonably balanced (75.8 / 62.5 ps) and puts V<sub>M</sub> at 0.85 V, close to VDD/2. All other "
    "gates are scaled from this unit inverter.")
nl(d, "NL_inv_sizing", "ngspice deck of the sizing study (spice/tb_inv_sizing.cir).")
d.figure(S("P1_Q2_inverter_VTC.png"), "SahilSindiri_2025102065_P1_Q2_inverter_VTC - voltage transfer curves for Wp/Wn = 1 (o10) to 3 (o30).")
d.figure(S("P1_Q2_inverter_FO4.png"), "SahilSindiri_2025102065_P1_Q2_inverter_FO4 - FO4 transient of the five inverters.")
d.h2("Standard cells")
d.p("All gates follow logical-effort sizing relative to a unit inverter of Wn = 8 lambda, Wp = 16 lambda "
    "(mobility ratio about 2). In a NANDk the k series NMOS are widened k times (16, 24, 32, 40 lambda) so that "
    "the pull-down resistance matches the inverter, while the parallel PMOS keep Wp = 16 lambda. The AOI22 has "
    "two-high stacks in both networks, so Wn = 16 lambda and Wp = 32 lambda. Inside a stack the latest-arriving "
    "signal is connected to the transistor nearest the output. Each cell is drawn with the Euler-path method: "
    "the gate order is a common Euler path of the pull-down and pull-up graphs (stick diagrams in section 5).")
rows = [["Cell", "Function", "NMOS W/L (lambda)", "PMOS W/L (lambda)", "NMOS W (um)", "PMOS W (um)",
         "Cell width (lambda)"]]
fn = cells.FUNC
for c, (cols_, nseq_, pseq_, wn, wp) in cells.CELLS.items():
    rows.append([c, fn[c], f"{wn}/2", f"{wp}/2", f"{wn * .09:.2f}", f"{wp * .09:.2f}", f"{cells.width(c)}"])
d.table(rows, f"Standard cell sizes (L = 2 lambda = 0.18 um for every device, cell height {cells.H} lambda).")
nl(d, "NL_cells", "Schematic SPICE subcircuits of the standard cells (spice/*.cir).")

d.h2("D flip-flop")
d.p("Gates (nets n1...n4 are internal): n1 = NAND(n4, n2); n2 = NAND(n1, clk); n3 = NAND(n2, n4, clk); "
    "n4 = NAND(n3, d); q = NAND(qb, n2); qb = NAND(q, n3). While clk = 0, n2 = n3 = 1 and the output latch "
    "holds; n4 = NOT d and n1 = d track the input. On the rising edge either n2 (d = 1) or n3 (d = 0) is "
    "pulled low, which sets or resets the output latch, and the feedback n2 -> n1/n3 and n3 -> n4 locks the "
    "two input latches so that later changes of d are ignored until the next rising edge. 26 transistors, "
    "all from the NAND2/NAND3 cells of Table 1.")
d.h2("Adder modules")
d.bullets([
    f"<b>PG block:</b> 4 x (INV + INV + AOI22 for p, NAND2 for gb, INV for g) = 20 cells, {NM('pg4')} transistors.",
    f"<b>CLA block:</b> 14 NAND gates (product terms NAND2...NAND5 followed by one NANDk per carry), {NM('cla')} "
    "transistors. Two gate levels from p/g/c0 to every carry.",
    f"<b>Sum block:</b> 4 x XOR2 (INV, INV, AOI22) = 12 cells, {NM('sum4')} transistors.",
    "<b>Output load:</b> each s<sub>i</sub> drives an inverter Wp/Wn = 20 lambda/10 lambda (1.8 um/0.9 um), "
    "L = 0.18 um, as specified.",
    f"Total 4-bit adder: {LAY['cla4']['cells']} cells / {NM('cla4')} transistors (+8 for the four load inverters). "
    f"Full Fig. 1(i) circuit with 14 flip-flops: {LAY['top4']['cells']} cells / {NM('top4')} transistors.",
])

d.h1("Block-level simulation and verification (Q3)")
d.p("Every block was simulated with piece-wise-linear input vectors (50 ps edges, 2 ns per vector). The "
    "outputs were sampled with .meas FIND at the end of every vector and compared automatically with the "
    "expected values; the results are listed with each block below.")
d.h2("D flip-flop")
nl(d, "NL_dff", "DFF subcircuit and functional testbench (pre-layout).")
d.figure(S("P1_Q3_DFF.png"), "SahilSindiri_2025102065_P1_Q3_DFF - DFF functional simulation: clk (+4 V), d (+2 V), q.")
f = dff["pre"]["func"]
d.p(f"<b>Observation:</b> q copies d only at the rising edges of clk (6, 14, 30 ns ...) and ignores the d "
    f"changes in between, i.e. positive-edge-triggered behaviour. Measured clk-to-q: "
    f"t<sub>cq,LH</sub> = {ps(f['tcq_lh'])} ps, t<sub>cq,HL</sub> = {ps(f['tcq_hl'])} ps (10 fF load).")
d.h2("Propagate / generate block")
nl(d, "NL_pg", "XOR2 and PG subcircuits and testbench (pre-layout).")
d.figure(S("P1_Q3_PG_bit0.png"), "SahilSindiri_2025102065_P1_Q3_PG_bit0 - bit 0 of the PG block: a0, b0, p0 = a0 XOR b0, g0 = a0 b0.")
d.figure(S("P1_Q3_PG_all.png"), "SahilSindiri_2025102065_P1_Q3_PG_all - all four p (top) and g (bottom) outputs.")
r = blk["pg_pre"]
d.p(f"<b>Observation:</b> a = {r['A']}, b = {r['B']} produced p = {r['p']} and g = {r['g']} (decimal), "
    f"identical to a XOR b and a AND b. Small glitches appear on p when a and b switch together (XOR "
    f"hazard); they settle well within the cycle. t<sub>a0-&gt;p0</sub> = {ps(r['tp_a0_p0'])} ps, "
    f"t<sub>a0-&gt;g0</sub> = {ps(r['tp_a0_g0'])} ps.")
d.h2("Carry look-ahead block")
nl(d, "NL_cla", "CLA subcircuit and testbench (pre-layout).")
d.figure(S("P1_Q3_CLA.png"), "SahilSindiri_2025102065_P1_Q3_CLA - c0 and the generated carries c4...c1.")
r = blk["cla_pre"]
d.table([["Vector", "P (p3..p0)", "G (g3..g0)", "c0", "expected c4..c1", "simulated c4..c1"]] +
        [[str(i), f"{v[0]:04b}", f"{v[1]:04b}", str(v[2]), f"{e:04b}", f"{g:04b}"]
         for i, (v, e, g) in enumerate(zip(r["vec"], r["exp"], r["c"]))],
        "CLA block test vectors and results (pre-layout).")
d.p(f"<b>Observation:</b> all eight vectors give the expected carries, including full propagation "
    f"(P = 1111, c0 = 1), generate-and-propagate from bit 0 (P = 1110, G = 0001) and kill cases. "
    f"Delay c0 -&gt; c4 (falling) = {ps(r['tp_c0_c4'])} ps.")
d.h2("Sum block")
nl(d, "NL_sum", "Sum subcircuit and testbench (pre-layout).")
d.figure(S("P1_Q3_SUM_bit0.png"), "SahilSindiri_2025102065_P1_Q3_SUM_bit0 - p0, c0 and s0 = p0 XOR c0.")
d.figure(S("P1_Q3_SUM_all.png"), "SahilSindiri_2025102065_P1_Q3_SUM_all - s3...s0.")
r = blk["sum_pre"]
d.p(f"<b>Observation:</b> p = {r['P']}, c = {r['C']} produced s = {r['s']} = p XOR c in every vector. "
    f"t<sub>p0-&gt;s0</sub> = {ps(r['tp_p0_s0'])} ps.")
d.h2("Complete 4-bit adder (PG + CLA + Sum, with load inverters)")
nl(d, "NL_adder", "4-bit CLA and adder-with-loads subcircuits and testbench (pre-layout).")
d.figure(S("P1_Q3_ADDER4.png"), "SahilSindiri_2025102065_P1_Q3_ADDER4 - c4 and s3...s0 for the 12 test vectors of Table 3.")
r = blk["adder_pre"]
d.table([["Vector", "a", "b", "c0", "expected {c4,s}", "simulated {c4,s}"]] +
        [[str(i), str(v[0]), str(v[1]), str(v[2]), str(e), str(g)]
         for i, (v, e, g) in enumerate(zip(r["vec"], r["exp"], r["out"]))],
        "4-bit adder test vectors (decimal) and simulated results (pre-layout).")
d.p("<b>Observation:</b> every vector (including 15+15+1 = 31 and the full carry-propagate case 15+0+1) "
    "produces the correct 5-bit result.")

d.h1("D flip-flop setup time, hold time and clock-to-Q delay (Q4)")
d.p("<b>Method.</b> The flip-flop (10 fF load) is clocked at 250 MHz and the data edge is swept relative "
    "to the rising clock edge at 6 ns in a series of NGSPICE runs (coarse 20 ps steps, then 2 ps steps near "
    "the boundary). For every run t<sub>clk-q</sub> is measured with .meas and the stored value is checked. "
    "Both data polarities are characterised (capturing a 1 and capturing a 0).")
d.bullets([
    "<b>Setup time:</b> data changes t<sub>su</sub> before the clock edge. The setup time is the smallest "
    "t<sub>su</sub> for which the correct value is captured and t<sub>clk-q</sub> has degraded by no more than "
    "10 % of its nominal (large-margin) value.",
    "<b>Hold time:</b> data is stable before the edge and changes to the opposite value t<sub>h</sub> after "
    "the edge. The hold time is the smallest t<sub>h</sub> for which the correct value is still captured "
    "with at most 10 % t<sub>clk-q</sub> degradation (negative values mean the data may change before the edge).",
    "<b>Clock-to-Q:</b> nominal t<sub>clk-q</sub> with ample setup and hold margin.",
])
nl(d, "NL_dff_char", "Characterisation testbenches (setup sweep point, hold sweep point).")
d.figure(S("P1_Q4_DFF_setup_pre.png"), "SahilSindiri_2025102065_P1_Q4_DFF_setup_pre - t<sub>clk-q</sub> (ps) versus data-to-clock time t<sub>su</sub> (ps) for d rising and d falling.")
d.figure(S("P1_Q4_DFF_hold_pre.png"), "SahilSindiri_2025102065_P1_Q4_DFF_hold_pre - t<sub>clk-q</sub> (ps) versus clock-to-data-change time t<sub>h</sub> (ps).")
d.figure(S("P1_Q4_DFF_setup_wave_pre.png"), "SahilSindiri_2025102065_P1_Q4_DFF_setup_wave_pre - three flip-flops with data arriving 275 ps before the edge (d, q), at the setup time (d2, q2) and too late (d3, q3: capture fails).")


def dffrow(k):
    x = dff[k]
    return [k, ps(x["su_r"]["nominal"]), ps(x["su_f"]["nominal"]), ps(x["su_r"]["bound"]), ps(x["su_f"]["bound"]),
            ps(x["tsetup"]), ps(x["ho_r"]["bound"]), ps(x["ho_f"]["bound"]), ps(x["thold"])]


d.table([["", "t<sub>cq</sub> (q rise)", "t<sub>cq</sub> (q fall)", "t<sub>su</sub> (d rise)", "t<sub>su</sub> (d fall)",
          "t<sub>setup</sub>", "t<sub>h</sub> (capture 1)", "t<sub>h</sub> (capture 0)", "t<sub>hold</sub>"],
         dffrow("pre"), dffrow("post")],
        "D flip-flop timing in ps (pre-layout and post-layout). t<sub>setup</sub> and t<sub>hold</sub> are the worst of the two polarities.")
x = dff["pre"]
d.p(f"<b>Result (schematic):</b> t<sub>setup</sub> = {ps(x['tsetup'])} ps, t<sub>hold</sub> = {ps(x['thold'])} ps, "
    f"t<sub>clk-q</sub> = {ps(x['su_r']['nominal'])} ps (q rising) / {ps(x['su_f']['nominal'])} ps (q falling). "
    "<b>Observation:</b> when the data arrives later than the setup time the internal latch (n2/n3) is still "
    "resolving at the clock edge, so t<sub>clk-q</sub> rises sharply and finally the wrong value is stored. "
    "The hold time is close to zero because the feedback from n2/n3 locks the input latches within one "
    "NAND delay after the edge; for capturing a 1 it is even negative.")

d.h1("Layout of each block, extraction and comparison (Q5)")
d.h2("Layout methodology")
d.p("All cells were drawn on a common template in lambda units of SCN6M_DEEP.09.tech27 so that they abut "
    "in a row: 6-lambda metal1 GND rail at the bottom with substrate contacts, 6-lambda metal1 VDD rail at "
    "the top with n-well contacts, NMOS diffusion at the bottom, PMOS diffusion in the n-well at the top, one "
    "vertical poly column per input in the Euler-path order, input poly contacts and the output bus in the "
    "middle. Internal nodes that occur twice in a diffusion strip (node X of the AOI22 pull-up, node n1 of its "
    "pull-down) are joined in metal1 above the PMOS strip and in metal2 below the NMOS strip. Each pin (inputs A1...Ak and output Y) is a metal1-metal2 via at the same height.")
d.p("Every pin sits on a 10-lambda grid. The cells of one function (a flip-flop, one PG bit, the logic of "
    "one carry, one sum bit) are placed as a small group of one or two short rows on shared VDD/GND rails, and "
    "the groups are arranged along the data flow with free space between them. All connections - signals and "
    "the VDD/GND connections between rows - are then drawn point to point as Manhattan wires on the 10-lambda "
    "grid: metal1 in the spaces between cells, metal2 (mostly vertical) and metal3 (mostly horizontal) over "
    "the cells, metal4 only where the lower layers are already used. Every layout is DRC clean (DRC = 0 is "
    "visible in the MAGIC tool bar).")
d.p("Extraction commands used in MAGIC: <i>extract all; ext2spice format ngspice; ext2spice scale off; "
    "ext2spice cthresh 0; ext2spice rthresh 0; ext2spice hierarchy off; ext2spice subcircuits descend off; "
    "ext2spice</i>. In the extracted file the device names nfet/pfet are mapped to the model names "
    "CMOSN/CMOSP. Port order of every extracted subcircuit matches the schematic subcircuit, so the identical "
    "testbench is used for the post-layout run (only the .include line changes).")
d.h2("Stick diagrams (Euler-path method)")
d.p("For every gate the pull-down and pull-up networks are drawn as graphs (diffusion nodes = vertices, "
    "transistors = edges labelled with their gate). An input order that is an Euler path of both graphs is "
    "chosen, so each network becomes one unbroken diffusion strip crossed by the poly gates in that order. "
    "Contacts are placed on VDD, GND, the output and repeated internal nodes. The stick diagrams below fix "
    "the topology of the MAGIC layouts that follow.")
SD = lambda f: os.path.join(ROOT, "shots", "stick", f)
for c in cells.CELLS:
    d.figure(SD(f"STICK_{c}.png"), f"Stick diagram of {c} ({fn[c]}); gate order = Euler path {' -> '.join(cells.CELLS[c][0])}.", width_mm=70 if cells.nin(c) < 3 else 95)
d.p("Blocks (XOR, flip-flop, PG bit, carry logic, gating cell) are built only from these cells, so their stick diagrams are the cell stick diagrams above placed side by side; the block wiring is shown in the MAGIC layouts.")
d.h2("Standard cell layouts")
for c in cells.CELLS:
    wn, wp = cells.CELLS[c][3], cells.CELLS[c][4]
    d.figure(S(f"MAG_{c}.png"), f"MAGIC layout of {c} ({fn[c]}, Wn = {wn} lambda, Wp = {wp} lambda): GND rail bottom, "
             f"VDD rail top, n-well (dotted green), poly (red), metal1 (blue), metal1-metal2 pin vias (purple).",
             width_mm=95 if cells.nin(c) < 3 else 115)
CJ = J("cells.json")
rows = [["Cell", "Function", "Wn/Wp (lambda)", "t<sub>pHL</sub> pre", "t<sub>pHL</sub> post", "t<sub>pLH</sub> pre",
         "t<sub>pLH</sub> post"]]
for c in cells.CELLS:
    rows.append([c, fn[c], f"{cells.CELLS[c][3]}/{cells.CELLS[c][4]}", ps(CJ[c + "_pre"]["tphl"]),
                 ps(CJ[c + "_post"]["tphl"]), ps(CJ[c + "_pre"]["tplh"]), ps(CJ[c + "_post"]["tplh"])])
d.table(rows, "Every cell size characterised separately (ps): input to output with a fan-out of four logic "
        "inverters, schematic versus extracted layout. The inverter is used in two sizes (logic and the "
        "specified 20/10 lambda load) and the NAND gate in four.")
d.figure(S("P1_Q5_cell_inv_post.png"), "SahilSindiri_2025102065_P1_Q5_cell_inv_post - logic inverter (8/16 lambda), extracted, FO4 load.")
d.figure(S("P1_Q5_cell_invl_post.png"), "SahilSindiri_2025102065_P1_Q5_cell_invl_post - load inverter (10/20 lambda), extracted, FO4 load.")
d.h2("D flip-flop layout and post-layout results")
d.figure(S("MAG_dff.png"), f"MAGIC layout of the D flip-flop: six NAND cells in two rows of three ({LAY['dff']['w']} x "
         f"{LAY['dff']['h']} lambda = {LAY['dff']['w'] * .09:.1f} x {LAY['dff']['h'] * .09:.1f} um), wired point to point.")
nl(d, "NL_post_dff", "Extracted DFF netlist (post/dff_ext.cir).")
d.figure(S("P1_Q5_DFF_post.png"), "SahilSindiri_2025102065_P1_Q5_DFF_post - post-layout functional simulation of the DFF.")
d.figure(S("P1_Q5_DFF_setup_post.png"), "SahilSindiri_2025102065_P1_Q5_DFF_setup_post - post-layout t<sub>clk-q</sub> versus t<sub>su</sub>.")
d.figure(S("P1_Q5_DFF_hold_post.png"), "SahilSindiri_2025102065_P1_Q5_DFF_hold_post - post-layout t<sub>clk-q</sub> versus t<sub>h</sub>.")
d.figure(S("P1_Q5_DFF_setup_wave_post.png"), "SahilSindiri_2025102065_P1_Q5_DFF_setup_wave_post - post-layout setup waveforms.")
d.h2("PG, CLA and Sum block layouts and post-layout results")
d.figure(S("MAG_pgbit.png"), f"MAGIC layout of one PG bit (pgbit): INV, INV and AOI22 (p = a XOR b), NAND2 (gb) "
         f"and INV (g); {LAY['pgbit']['w']} x {LAY['pgbit']['h']} lambda.")
d.figure(S("MAG_pg4.png"), f"MAGIC layout of the PG block: four bit groups ({LAY['pg4']['w'] * .09:.1f} x {LAY['pg4']['h'] * .09:.1f} um).")
d.figure(S("P1_Q5_PG_post_bit0.png"), "SahilSindiri_2025102065_P1_Q5_PG_post_bit0 - post-layout PG bit 0.")
d.figure(S("P1_Q5_PG_post_all.png"), "SahilSindiri_2025102065_P1_Q5_PG_post_all - post-layout p3..p0, g3..g0.")
d.figure(S("MAG_cla.png"), f"MAGIC layout of the CLA block ({LAY['cla']['w'] * .09:.1f} x {LAY['cla']['h'] * .09:.1f} um).")
d.figure(S("MAG_cla_zoom.png"), "Zoom on the c4 logic: NAND4 and NAND5 product terms and the final NAND5.")
d.figure(S("P1_Q5_CLA_post.png"), "SahilSindiri_2025102065_P1_Q5_CLA_post - post-layout CLA block.")
d.figure(S("MAG_xor2.png"), f"MAGIC layout of one sum bit (xor2): INV, INV and AOI22; {LAY['xor2']['w']} x {LAY['xor2']['h']} lambda.")
d.figure(S("MAG_sum4.png"), f"MAGIC layout of the Sum block: four sum-bit groups ({LAY['sum4']['w'] * .09:.1f} x {LAY['sum4']['h'] * .09:.1f} um).")
d.figure(S("P1_Q5_SUM_post_bit0.png"), "SahilSindiri_2025102065_P1_Q5_SUM_post_bit0 - post-layout sum bit 0.")
d.figure(S("P1_Q5_SUM_post_all.png"), "SahilSindiri_2025102065_P1_Q5_SUM_post_all - post-layout s3..s0.")
d.h2("4-bit adder layout (with load inverters)")
L = LAY["add4l"]
d.figure(S("MAG_add4l.png"), f"MAGIC layout of the 4-bit CLA adder with the four 20/10 load inverters: PG bit groups "
         f"(bottom), carry groups c1...c4 (middle), sum bits and load inverters (top); {L['w'] * .09:.1f} x "
         f"{L['h'] * .09:.1f} um, {L['nets']} routed nets.")
d.figure(S("MAG_add4l_zoom_sum_loads.png"), "Zoom on the sum bits and the four load inverters.")
nl(d, "NL_post_add4l", "Extracted adder netlist post/add4l_ext.cir (first page of the file).")
d.figure(S("P1_Q5_ADDER4_post.png"), "SahilSindiri_2025102065_P1_Q5_ADDER4_post - post-layout 4-bit adder, same vectors as Table 3.")
d.h2("Comparison of schematic and post-layout results")
rows = [["Block / quantity", "Pre-layout", "Post-layout", "Change"]]
pairs = [("DFF t<sub>clk-q</sub> (q rise)", dff["pre"]["su_r"]["nominal"], dff["post"]["su_r"]["nominal"]),
         ("DFF t<sub>clk-q</sub> (q fall)", dff["pre"]["su_f"]["nominal"], dff["post"]["su_f"]["nominal"]),
         ("DFF t<sub>setup</sub>", dff["pre"]["tsetup"], dff["post"]["tsetup"]),
         ("DFF t<sub>hold</sub>", dff["pre"]["thold"], dff["post"]["thold"]),
         ("PG: a0 -&gt; p0", blk["pg_pre"]["tp_a0_p0"], blk["pg_post"]["tp_a0_p0"]),
         ("PG: a0 -&gt; g0", blk["pg_pre"]["tp_a0_g0"], blk["pg_post"]["tp_a0_g0"]),
         ("CLA: c0 -&gt; c4", blk["cla_pre"]["tp_c0_c4"], blk["cla_post"]["tp_c0_c4"]),
         ("Sum: p0 -&gt; s0", blk["sum_pre"]["tp_p0_s0"], blk["sum_post"]["tp_p0_s0"]),
         ("Adder: c0 -&gt; s3 (worst of hint vector)", blk["critical_pre"]["tpd_max"], blk["critical_post"]["tpd_max"])]
for n_, a, b in pairs:
    rows.append([n_ + " (ps)", ps(a), ps(b), pct(b, a) if a and abs(a) > 2e-11 else f"{(b - a) * 1e12:+.1f} ps"])
rows.append(["Functional checks (DFF, PG, CLA, Sum, adder)", "all pass", "all pass" if all(
    blk[f"{k}_post"]["ok"] for k in ("pg", "cla", "sum", "adder")) else "FAIL", "-"])
d.table(rows, "Schematic versus post-layout simulation of the individual blocks.")
d.p("<b>Observation:</b> every block remains functionally identical after layout. The delays increase by "
    "only a few percent (see the last column) because the extracted netlist adds the capacitance of the short "
    "point-to-point wires, the poly gate extensions and the real drain/source junction areas; the compact "
    "grouping of the cells keeps the wires short. The flip-flop changes most because its internal nodes "
    "(n1...n4) each fan out to two or three gates in both rows of the group.")

d.h1("Integration of the full circuit of Fig. 1(i) (Q6)")
nl(d, "NL_top4", "Netlist of the complete circuit (top4): 9 input DFFs, 4-bit CLA, 4 load inverters, 5 output DFFs.")
nl(d, "NL_top4_tb", "Testbench of the complete circuit (clock period 4 ns, inputs change half a period before the rising edge).")
d.figure(S("P1_Q6_full_pre.png"), "SahilSindiri_2025102065_P1_Q6_full_pre - complete registered adder: clk, cin, a3, b3 and the registered outputs cq4, sq3...sq0.")
r = top["func_pre"]
fv = [(a, b, c) for a, b, c in __import__("p1_top").FUNCVEC][:len(r["exp"])]
d.table([["Cycle k", "a", "b", "cin", "expected", "registered output (2 edges later)"]] +
        [[str(k), str(v[0]), str(v[1]), str(v[2]), str(e), str(g)] for k, (v, e, g) in enumerate(zip(fv, r["exp"], r["got"]))],
        "Full circuit: applied vectors and registered results (pre-layout, T<sub>clk</sub> = 4 ns).")
d.p("<b>Observation:</b> the vector applied in cycle k is captured by the input flip-flops at edge k, "
    "evaluated by the adder and captured by the output flip-flops at edge k+1; the result is therefore seen "
    "on sq/cq4 one clock period after it is computed, exactly as required by Fig. 1(iii). All results are correct.")
d.h2("Worst-case delay of the adder")
d.p("The hint vector of Q9 (A = 1111, B = 0000, c0 toggling) exercises the carry chain from c0, but in this "
    "implementation c0 enters the CLA directly while a and b must first pass the XOR of the PG block (INV and AOI22) "
    "before reaching the same carry logic. A search over 300 random input vectors applied back to back "
    "(all inputs switching simultaneously; 235 of the transitions changed an output; last 50 % crossing of any output after the input change) was therefore run on "
    "the adder with its loads. The five slowest transitions are listed in Table 7.")
rows = [["Rank", "From (a, b, c0)", "To (a, b, c0)", "Slowest output", "Pre-layout settling (ps)"]]
for i, rr in enumerate(wst["pre"][:5]):
    rows.append([str(i + 1), str(tuple(rr[1])), str(tuple(rr[2])), rr[3], ps(rr[0])])
d.table(rows, "Slowest input transitions of the 4-bit adder found by the random search (pre-layout).")
w = blk["worstvec_pre"]
W0, W1 = tuple(wst["post"][0][1]), tuple(wst["post"][0][2])
d.p(f"The worst transition, {W0} -&gt; {W1}, changes several operand bits and the carry-in at the same time, so "
    f"p, g and the carries switch together; s3 glitches and settles last. Its directly measured settling time is "
    f"{ps(w['tpd_max'])} ps pre-layout, compared with {ps(blk['critical_pre']['tpd_max'])} ps for the c0 "
    f"hint vector. <b>The worst-case adder delay is therefore t<sub>pd,max</sub> = {ps(nb['pre']['tpd_true'])} ps "
    f"(pre-layout).</b>")
d.figure(S("P1_Q6_clk_to_sum_pre.png"), "SahilSindiri_2025102065_P1_Q6_clk_to_sum_pre - inside the full circuit: clock edge to the internal sum nodes s3..s0 for the worst vector pair.")
c2 = top["clk2s_pre"]
d.p(f"In the complete circuit the register-to-register path is clock edge -&gt; input DFF -&gt; adder -&gt; "
    f"sum node: measured worst value {ps(c2['max'])} ps. Adding the setup time of the output flip-flop gives "
    f"T<sub>min</sub> = {ps(c2['max'])} + {ps(nb['pre']['tsu'])} = {ps(c2['max'] + nb['pre']['tsu'])} ps, i.e. a "
    f"<b>maximum clock frequency of about {1e-6 / (c2['max'] + nb['pre']['tsu']):.0f} MHz (pre-layout)</b>.")

d.h2("Design iterations for speed")
I1 = lambda f: json.load(open(os.path.join(ROOT, "iteration1", "results", f)))
b1, t1, f1 = I1("blocks.json"), I1("top.json"), I1("dff.json")
rows = [["Quantity", "Iteration 1", "Iteration 2 (final)", "Change"]]
for lab, a_, b_ in (("Adder c0 hint vector, schematic (ps)", b1["critical_pre"]["tpd_max"], blk["critical_pre"]["tpd_max"]),
                    ("Adder c0 hint vector, post-layout (ps)", b1["critical_post"]["tpd_max"], blk["critical_post"]["tpd_max"]),
                    ("Adder worst case, schematic (ps)", t1["numbers"]["pre"]["tpd_true"], nb["pre"]["tpd_true"]),
                    ("Adder worst case, post-layout (ps)", t1["numbers"]["post"]["tpd_true"], nb["post"]["tpd_true"]),
                    ("DFF t<sub>clk-q</sub>, post-layout (ps)", t1["numbers"]["post"]["tcq"], nb["post"]["tcq"]),
                    ("DFF t<sub>setup</sub>, post-layout (ps)", f1["post"]["tsetup"], dff["post"]["tsetup"])):
    rows.append([lab, ps(a_), ps(b_), pct(b_, a_)])
rows.append(["Verified f<sub>max</sub> of the complete circuit, post-layout (MHz)",
             f"{t1['numbers']['post']['f_sim'] / 1e6:.0f}", f"{nb['post']['f_sim'] / 1e6:.0f}",
             pct(nb["post"]["f_sim"], t1["numbers"]["post"]["f_sim"])])
d.table(rows, "Effect of the speed-oriented redesign (iteration 1: four-NAND2 XOR and minimum-size gates; "
        "iteration 2: INV + AOI22 XOR and gates sized for speed).")
d.p("The XOR sits twice on the critical path (in the PG block and in the Sum block), so replacing the "
    "three-level NAND XOR by a two-level complex-gate XOR, together with wider transistors in every stack, "
    "gives the largest gain. The layout grows slightly because the cells are taller, which is the accepted "
    "trade-off since speed is the priority.")

d.h1("Floor plan of the complete circuit (Q7)")
L = LAY["top4"]
d.figure(S("FP_top4.png"), "Floor plan of the complete registered adder (dimensions in lambda).", width_mm=165)
d.p("The design is organised in six bands that follow the data flow from bottom to top: two bands of input "
    "flip-flops (a, b, cin), the PG band (four identical bit groups), the carry band (one group per carry "
    "c1...c4, growing with the carry index), the Sum band (four identical sum-bit groups plus the four load "
    "inverters) and the band of output flip-flops. Each group is one or two short cell rows on shared rails; "
    "the space between groups and bands carries the point-to-point wiring, including the VDD and GND "
    "connections between the rows.")
CL = {c[0]: c for c in L["clusters"]}
pitch_h = lambda a, b: CL[b][1] - CL[a][1]
rows = [["Regular structure", "Direction", "Pitch (lambda)", "Pitch (um)"],
        ["Poly gate / contact column inside every cell", "horizontal", "10", "0.90"],
        ["Routing grid (all wires and pins)", "horizontal and vertical", "10", "0.90"],
        ["Flip-flop groups in the register bands", "horizontal", str(pitch_h("fa0", "fb0")), f"{pitch_h('fa0', 'fb0') * .09:.2f}"],
        ["PG bit groups", "horizontal", str(pitch_h("ad_pg_b0", "ad_pg_b1")), f"{pitch_h('ad_pg_b0', 'ad_pg_b1') * .09:.2f}"],
        ["Sum bit groups", "horizontal", str(pitch_h("ad_sm_x0", "ad_sm_x1")), f"{pitch_h('ad_sm_x0', 'ad_sm_x1') * .09:.2f}"],
        ["Cell row height (rail to rail)", "vertical", str(cells.H), f"{cells.H * .09:.2f}"],
        ["Row pitch inside a group (cell row + wiring gap)", "vertical", "170", "15.30"],
        ["Register band pitch", "vertical", str(CL["fa2"][2] - CL["fa0"][2]), f"{(CL['fa2'][2] - CL['fa0'][2]) * .09:.2f}"]]
d.table(rows, "Horizontal and vertical pitches of the regular structures.")
d.p(f"Overall size: {L['w']} x {L['h']} lambda = {L['w'] * .09:.1f} x {L['h'] * .09:.1f} um "
    f"(about {L['w'] * .09 * L['h'] * .09 / 1e3:.1f} x 10<super>3</super> um<super>2</super>), {len(L['clusters'])} groups, "
    f"{L['cells']} cells, {L['nets']} routed signal nets plus VDD and GND, wire segments per layer: "
    f"{', '.join(f'{k} {v}' for k, v in L['wire_segments'].items())}.")

d.h1("Layout of the complete circuit and post-layout simulation (Q8)")
d.figure(S("MAG_top4.png"), "MAGIC layout of the complete circuit of Fig. 1(i) (DRC = 0): input flip-flops (bottom two "
         "bands), PG bits, carry logic, sum bits with load inverters, output flip-flops (top).", width_mm=150)
d.figure(S("MAG_top4_zoom_inregs.png"), "Zoom on the first band of input flip-flops (a0, b0, a1, b1, cin).")
d.figure(S("MAG_top4_zoom_pg_cla.png"), "Zoom on the PG bits and the carry groups c1...c4 with their wiring.")
d.figure(S("MAG_top4_zoom_sum_outregs.png"), "Zoom on the sum bits, load inverters and output flip-flops.")
nl(d, "NL_post_top4", "Extracted netlist of the complete circuit post/top4_ext.cir (first page).")
d.figure(S("P1_Q8_full_post.png"), "SahilSindiri_2025102065_P1_Q8_full_post - post-layout simulation of the complete circuit, same vectors as Table 6.")
d.figure(S("P1_Q8_clk_to_sum_post.png"), "SahilSindiri_2025102065_P1_Q8_clk_to_sum_post - post-layout clock edge to internal sum nodes for the worst vector pair.")
c2p = top["clk2s_post"]
rows = [["Quantity", "Schematic", "Post-layout", "Change"],
        ["Functional test of complete circuit (12 vectors)", "pass" if top["func_pre"]["ok"] else "fail",
         "pass" if top["func_post"]["ok"] else "fail", "-"],
        ["DFF t<sub>clk-q</sub> max (ps)", ps(nb["pre"]["tcq"]), ps(nb["post"]["tcq"]), pct(nb["post"]["tcq"], nb["pre"]["tcq"])],
        ["DFF t<sub>setup</sub> (ps)", ps(nb["pre"]["tsu"]), ps(nb["post"]["tsu"]), pct(nb["post"]["tsu"], nb["pre"]["tsu"])],
        ["DFF t<sub>hold</sub> (ps)", ps(nb["pre"]["th"]), ps(nb["post"]["th"]), "-"],
        ["Adder c0 -&gt; slowest output, hint vector (ps)", ps(nb["pre"]["tpd_hint"]), ps(nb["post"]["tpd_hint"]),
         pct(nb["post"]["tpd_hint"], nb["pre"]["tpd_hint"])],
        ["Adder worst-case settling t<sub>pd,max</sub> (ps)", ps(nb["pre"]["tpd_true"]), ps(nb["post"]["tpd_true"]),
         pct(nb["post"]["tpd_true"], nb["pre"]["tpd_true"])],
        ["Clock edge -&gt; sum settled in full circuit (ps)", ps(c2["max"]), ps(c2p["max"]), pct(c2p["max"], c2["max"])],
        ["Minimum clock period T = t<sub>clk-&gt;sum</sub> + t<sub>setup</sub> (ps)", ps(nb["pre"]["T_sim"]),
         ps(nb["post"]["T_sim"]), pct(nb["post"]["T_sim"], nb["pre"]["T_sim"])],
        ["Maximum clock frequency (MHz)", f"{nb['pre']['f_sim'] / 1e6:.0f}", f"{nb['post']['f_sim'] / 1e6:.0f}",
         pct(nb["post"]["f_sim"], nb["pre"]["f_sim"])]]
if "power_pre" in top and "power_post" in top:
    rows.append(["Average power at the respective f<sub>max</sub> (uW)", f"{top['power_pre']['pavg'] * 1e6:.1f}",
                 f"{top['power_post']['pavg'] * 1e6:.1f}", pct(top["power_post"]["pavg"], top["power_pre"]["pavg"])])
d.table(rows, "Schematic versus post-layout results of the complete circuit.")

d.h1("Critical path delay, post-layout (Q9)")
nl(d, "NL_critical", "Critical-path testbench (A = 1111, B = 0000, c0 pulsed 0 -&gt; 1 -&gt; 0).")
nl(d, "NL_post_tb", "The same testbench for the extracted netlist (post/tb_critical.cir).")
d.figure(S("P1_Q9_critical_post.png"), "SahilSindiri_2025102065_P1_Q9_critical_post - c0 rising at 1 ns flips S from 1111 to 0000 and c4 to 1; c0 falling at 3 ns restores them.")
d.figure(S("P1_Q9_critical_pre.png"), "SahilSindiri_2025102065_P1_Q9_critical_pre - same experiment on the schematic netlist.")
cp, cq = blk["critical_pre"], blk["critical_post"]
rows = [["Output", "t<sub>pHL</sub> pre", "t<sub>pLH</sub> pre", "t<sub>pHL</sub> post", "t<sub>pLH</sub> post"]]
for o in ("s0", "s1", "s2", "s3", "c4"):
    rows.append([o, ps(cp.get(f"tphl_{o}")), ps(cp.get(f"tplh_{o}")), ps(cq.get(f"tphl_{o}")), ps(cq.get(f"tplh_{o}"))])
d.table(rows, "Delays (ps) from the 50 % point of c0 to the 50 % point of every output for A = 1111, B = 0000.")
d.p(f"<b>Hint vector result:</b> the slowest output is s3 ({cq['worst'].replace('tplh', 'tpLH').replace('tphl', 'tpHL').replace('_', ', ')}), "
    f"t<sub>pd,max</sub> = <b>{ps(cq['tpd_max'])} ps post-layout</b> ({ps(cp['tpd_max'])} ps schematic). c4 is "
    f"faster ({ps(cq['tplh_c4'])} ps) because it is produced directly by the two-level CLA, while s3 needs c3 "
    f"plus a two-level XOR. s1...s3 are almost equal, confirming that the carries are computed in parallel "
    f"and do not ripple.")
w = blk["worstvec_post"]
d.figure(S("P1_Q9_worstvec_post.png"), f"SahilSindiri_2025102065_P1_Q9_worstvec_post - worst vector found by the search, {W0} -&gt; {W1} at 2 ns and back at 4 ns.")
d.p(f"<b>True worst case:</b> as explained in section 6, transitions of the operands are slower than the c0 "
    f"transition in this design. The worst vector pair {W0} -&gt; {W1} settles after "
    f"<b>{ps(w['tpd_max'])} ps post-layout</b> (output {w['worst'].split('_')[1]}); the random search over the same 300 "
    f"vectors on the extracted netlist found {ps(wst['post'][0][0])} ps for the same pair. This value, "
    f"t<sub>pd,max</sub> = {ps(nb['post']['tpd_true'])} ps, is used for f<sub>max</sub> below.")

d.h1("Maximum clock frequency, post-layout (Q10)")
p_ = nb["post"]
d.p("Using the expression given in the problem statement, f<sub>max</sub> = 1 / (t<sub>pd,max</sub> + "
    "t<sub>setup</sub> + t<sub>hold</sub>), with the post-layout values:")
d.table([["t<sub>pd,max</sub> used", "t<sub>pd,max</sub> (ps)", "t<sub>setup</sub> (ps)", "t<sub>hold</sub> (ps)",
          "f<sub>max</sub> (MHz)", "Full-circuit simulation at this f"],
         ["c0 hint vector (Q9)", ps(p_["tpd_hint"]), ps(p_["tsu"]), ps(p_["th"]), f"{p_['f_hint'] / 1e6:.0f}",
          "pass" if top.get("fmax_formula_hint_post", {}).get("ok") else "fails"],
         ["true worst case (search)", ps(p_["tpd_true"]), ps(p_["tsu"]), ps(p_["th"]), f"{p_['f_true'] / 1e6:.0f}",
          "pass" if top.get("fmax_formula_true_post", {}).get("ok") else "fails"],
         ["register-to-register (t<sub>clk-&gt;sum</sub> + t<sub>setup</sub>)", ps(c2p["max"]), ps(p_["tsu"]), "-",
          f"{p_['f_sim'] / 1e6:.0f}", "pass" if top.get("fmax_verify_post", {}).get("ok") else "fails"]],
        "Maximum clock frequency from the formula and verification of the complete post-layout circuit.")
d.p(f"<b>Discussion.</b> The given formula does not contain the clock-to-Q delay of the launching flip-flop "
    f"(t<sub>clk-q</sub> = {ps(p_['tcq'])} ps). Since the inputs of the adder only change t<sub>clk-q</sub> "
    f"after the clock edge, the circuit can only be clocked reliably when T &gt;= t<sub>clk-q</sub> + "
    f"t<sub>pd,max</sub> + t<sub>setup</sub>; the hold time limits the shortest path, not the clock period. "
    f"The full post-layout circuit was simulated at each frequency with the 12 test vectors (which contain the "
    f"worst vector pair). <b>The circuit operates reliably up to f<sub>max</sub> = {p_['f_sim'] / 1e6:.0f} MHz "
    f"(T = {ps(p_['T_sim'])} ps)</b>; the formula value with the true worst-case delay "
    f"({p_['f_true'] / 1e6:.0f} MHz) is optimistic by the missing t<sub>clk-q</sub>.")
d.figure(S("P1_Q10_fmax_verified_post.png"), f"SahilSindiri_2025102065_P1_Q10_fmax_verified_post - complete post-layout circuit at f<sub>max</sub> = {p_['f_sim'] / 1e6:.0f} MHz: all registered outputs correct.")
d.figure(S("P1_Q10_formula_fmax_post.png"), f"SahilSindiri_2025102065_P1_Q10_formula_fmax_post - the same circuit at the formula frequency {p_['f_true'] / 1e6:.0f} MHz.")
fv = top.get("fmax_verify_post", {})
ft = top.get("fmax_formula_true_post", {})
d.table([["Cycle", "expected", f"at {p_['f_sim'] / 1e6:.0f} MHz", f"at {p_['f_true'] / 1e6:.0f} MHz"]] +
        [[str(k), str(e), str(a), str(b)] for k, (e, a, b) in enumerate(zip(fv.get("exp", []), fv.get("got", []), ft.get("got", [])))],
        "Registered results of the post-layout circuit at the two frequencies.")

d.h1("Power analysis, post-layout (Q11)")
if "power_post" in top:
    pw = top["power_post"]
    d.p(f"The complete extracted circuit was clocked at f<sub>max</sub> = {p_['f_sim'] / 1e6:.0f} MHz "
        f"(T = {ps(pw['Tc'])} ps) with a new random input vector every cycle (the same switching activity as "
        f"a normal workload, every output bit toggling with probability about 0.5). The supply current was "
        f"averaged over 10 complete clock cycles with .meas tran iavg AVG i(Vdd) and P<sub>avg</sub> = "
        f"VDD x I<sub>avg</sub> = (VDD/T) integral of I<sub>VDD</sub>(t) dt.")
    d.figure(S("P1_Q11_power_post.png"), "SahilSindiri_2025102065_P1_Q11_power_post - instantaneous supply power VDD x I<sub>VDD</sub>(t) of the complete post-layout circuit at f<sub>max</sub>.")
    d.table([["Quantity", "Schematic", "Post-layout"],
             ["Clock frequency (MHz)", f"{1e-6 / top['power_pre']['Tc']:.0f}", f"{1e-6 / pw['Tc']:.0f}"],
             ["Average power P<sub>avg</sub> (uW)", f"{top['power_pre']['pavg'] * 1e6:.1f}", f"{pw['pavg'] * 1e6:.1f}"],
             ["t<sub>pd,max</sub> (ps)", ps(nb["pre"]["tpd_true"]), ps(nb["post"]["tpd_true"])],
             ["PDP = P<sub>avg</sub> x t<sub>pd,max</sub> (fJ)", f"{top['power_pre']['pdp'] * 1e15:.1f}", f"{pw['pdp'] * 1e15:.1f}"],
             ["PDP with the hint-vector delay (fJ)", f"{top['power_pre']['pavg'] * nb['pre']['tpd_hint'] * 1e15:.1f}",
              f"{pw['pavg'] * nb['post']['tpd_hint'] * 1e15:.1f}"]],
            "Average dynamic power and power-delay product.")
    d.p(f"<b>Result:</b> P<sub>avg</sub> = {pw['pavg'] * 1e6:.1f} uW at {1e-6 / pw['Tc']:.0f} MHz and "
        f"PDP = {pw['pdp'] * 1e15:.1f} fJ (post-layout). The 14 flip-flops, which switch on every clock edge, "
        f"contribute a large part of the power. The schematic and post-layout powers are measured at their own "
        f"(different) f<sub>max</sub>; the energy per clock cycle, P<sub>avg</sub> x T, is "
        f"{top['power_pre']['pavg'] * top['power_pre']['Tc'] * 1e12:.2f} pJ for the schematic and "
        f"{pw['pavg'] * pw['Tc'] * 1e12:.2f} pJ post-layout, i.e. the extracted wiring capacitance raises the "
        f"switched energy by {(pw['pavg'] * pw['Tc'] / (top['power_pre']['pavg'] * top['power_pre']['Tc']) - 1) * 100:.0f} %.")

# ---------------------------------------------------------------- Part II
d.page()
d.raw_heading("PART II: SIMD-Reconfigurable 8-bit Adder", 0)
d.h1("Architecture, netlist and layout of the 8-bit SIMD adder (Q1)")
d.p("Two instances of the 4-bit CLA module of Part I (CLA<sub>0</sub> for bits 3:0, CLA<sub>1</sub> for bits "
    "7:4) are chained through a carry-gating cell: c<sub>in,1</sub> = c<sub>out,0</sub> AND NOT(SIMD_MODE).")
d.bullets(["<b>SIMD_MODE = 0 (8-bit mode):</b> c<sub>in,1</sub> = c<sub>out,0</sub>, the two blocks form one 8-bit adder "
           "(carry look-ahead inside each nibble, look-ahead carry passed between nibbles).",
           "<b>SIMD_MODE = 1 (dual 4-bit mode):</b> c<sub>in,1</sub> = 0, the two nibbles are independent 4-bit adders "
           "(c<sub>out,0</sub> remains available as the carry of the low lane, c8 is the carry of the high lane).",
           "All eight sum bits drive the 20/10 lambda load inverters as required. The baseline 8-bit CLA is the "
           "same circuit with c<sub>out,0</sub> wired directly to c<sub>in,1</sub>."])
nl(d, "NL_simd8", "Netlists of the SIMD-reconfigurable adder (simd8) and of the baseline 8-bit CLA (base8).")
L = LAY["simd8"]
d.figure(S("FP_simd8.png"), "Floor plan of the SIMD adder: three bands per nibble (PG, carry, sum + loads); the gating cell sits at the end of the low-nibble sum band, next to c<sub>out,0</sub>.", width_mm=140)
d.figure(S("MAG_simd8.png"), f"MAGIC layout of the SIMD-reconfigurable 8-bit adder ({L['w'] * .09:.1f} x {L['h'] * .09:.1f} um, DRC = 0).", width_mm=150)
d.figure(S("MAG_simd8_zoom_gate.png"), "Zoom on the low-nibble sum band with the carry-gating cell (INV for SIMD_MODE, NAND2, INV) at its right end.")
L = LAY["base8"]
d.figure(S("MAG_base8.png"), f"MAGIC layout of the baseline direct 8-bit CLA ({L['w'] * .09:.1f} x {L['h'] * .09:.1f} um, DRC = 0).", width_mm=150)
nl(d, "NL_post_simd8", "Extracted netlist post/simd8_ext.cir (first page).")
d.figure(S("P2_Q1_simd8_func_pre.png"), "SahilSindiri_2025102065_P2_Q1_simd8_func_pre - SIMD adder functional test: mode, c0, c8, s7...s0.")
d.figure(S("P2_Q1_simd8_func_post.png"), "SahilSindiri_2025102065_P2_Q1_simd8_func_post - same test on the extracted netlist.")
d.figure(S("P2_Q1_base8_func_post.png"), "SahilSindiri_2025102065_P2_Q1_base8_func_post - baseline 8-bit CLA, same vectors (mode ignored).")
from p2 import VEC8, expected
r0, r1 = p2["func_simd8_pre"], p2["func_simd8_post"]
d.table([["Vector", "A", "B", "c0", "SIMD_MODE", "expected {c8,S}", "pre", "post"]] +
        [[str(k), f"0x{a:02X}", f"0x{b:02X}", str(c), str(m), f"0x{e:03X}", f"0x{g0:03X}", f"0x{g1:03X}"]
         for k, ((a, b, c, m), e, g0, g1) in enumerate(zip(VEC8, r0["exp"], r0["got"], r1["got"]))],
        "SIMD adder test vectors. In mode 1 the expected value is {c8, high-nibble sum, low-nibble sum} with the inter-nibble carry suppressed.")
d.p("<b>Observation:</b> e.g. 0x0F + 0x01 gives 0x010 in 8-bit mode but 0x000 in dual 4-bit mode (the "
    "low-lane carry is not passed to the high lane); 0xFF + 0x00 + 1 gives 0x100 and 0x0F0 respectively. "
    "All vectors are correct before and after layout.")

d.h1("Carry-gating cell (Q2)")
d.p("The gating cell computes c<sub>in,1</sub> = c<sub>out,0</sub> AND NOT(SIMD_MODE) with static CMOS: an "
    "inverter generates NOT(SIMD_MODE) (static, off the critical path), a NAND2 combines it with "
    "c<sub>out,0</sub> (c<sub>out,0</sub> on the transistor next to the output) and an inverter restores the "
    "polarity. This is the AND-type 2:1 multiplexer between c<sub>out,0</sub> and 0. Two gate delays are "
    "added to the inter-nibble carry path; NOT(SIMD_MODE) is constant during operation and does not switch.")
nl(d, "NL_gate", "Netlist and testbench of the carry-gating cell.")
d.figure(S("MAG_gate.png"), "MAGIC layout of the stand-alone carry-gating cell (INV, NAND2, INV).", width_mm=110)
nl(d, "NL_post_gate", "Extracted netlist of the gating cell.")
d.figure(S("P2_Q2_gate_pre.png"), "SahilSindiri_2025102065_P2_Q2_gate_pre - gating cell: mode, c4 (= c<sub>out,0</sub>), cin1.")
d.figure(S("P2_Q2_gate_post.png"), "SahilSindiri_2025102065_P2_Q2_gate_post - post-layout gating cell.")
g0, g1 = p2["gate_pre"], p2["gate_post"]
d.p(f"<b>Observation:</b> with SIMD_MODE = 0 cin1 follows c4 (t<sub>pLH</sub> = {ps(g0['tplh'])} / "
    f"{ps(g1['tplh'])} ps, t<sub>pHL</sub> = {ps(g0['tphl'])} / {ps(g1['tphl'])} ps pre / post, 10 fF load); "
    f"with SIMD_MODE = 1 cin1 stays at 0 V (maximum {g1['vmax_mode1'] * 1e3:.1f} mV) while c4 toggles.")

d.h1("Worst-case propagation delay in both modes, post-layout (Q3)")
nl(d, "NL_simd8_tb", "Delay and power testbenches of the 8-bit adders.")
for m in (0, 1):
    d.figure(S(f"P2_Q3_simd8_mode{m}_post.png"), f"SahilSindiri_2025102065_P2_Q3_simd8_mode{m}_post - A = 0xFF, B = 0x00, c0 pulsed 0 -&gt; 1 -&gt; 0, SIMD_MODE = {m}.")
t0, t1 = p2["tpd_simd8_m0_post"], p2["tpd_simd8_m1_post"]
rows = [["Output", "mode 0: c0 rise", "mode 0: c0 fall", "mode 1: c0 rise", "mode 1: c0 fall"]]
for i in range(8):
    o = f"s{i}"
    rows.append([o, ps(t0.get(f"r_{o}")), ps(t0.get(f"f_{o}")), ps(t1.get(f"r_{o}")) if i < 4 else "no change",
                 ps(t1.get(f"f_{o}")) if i < 4 else "no change"])
rows.append(["c8", ps(t0.get("r_c8")), ps(t0.get("f_c8")), "-", "-"])
d.table(rows, "Post-layout delays (ps) from c0 for A = 0xFF, B = 0x00 while driving the 20/10 load inverters.")
s0_, s1_ = p2.get("search_simd8_m0_post"), p2.get("search_simd8_m1_post")
d.p(f"<b>Mode 0:</b> the carry passes CLA<sub>0</sub>, the gating cell and CLA<sub>1</sub>; the slowest output "
    f"is s7 with t<sub>pd</sub> = <b>{ps(t0['tpd_max'])} ps</b>. <b>Mode 1:</b> s4...s7 do not move at all "
    f"(minimum voltage {min(t1[f'min_s{i}'] for i in range(4, 8)):.3f} V), so only the low lane switches and "
    f"t<sub>pd</sub> = <b>{ps(t1['tpd_max'])} ps</b> (s3), i.e. the delay of a single 4-bit CLA.")
if s0_ and s1_:
    d.p(f"A random search over 200 operand transitions (as in Part I) gives worst settling times of "
        f"{ps(s0_[0][0])} ps in mode 0 ({tuple(s0_[0][1])} -&gt; {tuple(s0_[0][2])}, output {s0_[0][3]}) and "
        f"{ps(s1_[0][0])} ps in mode 1 ({s1_[0][3]}); in mode 1 the two lanes are independent so the worst "
        f"case equals the 4-bit adder worst case.")
    d.table([["Mode", "c0 vector (A=0xFF, B=0x00)", "Random-search worst case"],
             ["SIMD_MODE = 0", ps(t0["tpd_max"]), ps(s0_[0][0])],
             ["SIMD_MODE = 1", ps(t1["tpd_max"]), ps(s1_[0][0])]],
            "Worst-case propagation delay (ps) in both modes, post-layout.")

d.h1("Power and delay penalty of the reconfigurability (Q4)")
d.h2("Delay penalty")
tb_, ts_ = p2["tpd_base8_post"], p2["tpd_simd8_m0_post"]
d.figure(S("P2_Q4_base8_post.png"), "SahilSindiri_2025102065_P2_Q4_base8_post - baseline direct 8-bit CLA, A = 0xFF, B = 0x00, c0 pulsed.")
dt = ts_["tpd_s7"] - tb_["tpd_s7"]
d.table([["Adder", "t<sub>pd</sub> c0 -&gt; S7 pre (ps)", "t<sub>pd</sub> c0 -&gt; S7 post (ps)"],
         ["Baseline direct 8-bit CLA", ps(p2["tpd_base8_pre"]["tpd_s7"]), ps(tb_["tpd_s7"])],
         ["SIMD adder, SIMD_MODE = 0", ps(p2["tpd_simd8_m0_pre"]["tpd_s7"]), ps(ts_["tpd_s7"])],
         ["Delay penalty dt<sub>pd</sub>", ps(p2["tpd_simd8_m0_pre"]["tpd_s7"] - p2["tpd_base8_pre"]["tpd_s7"]), ps(dt)],
         ["Delay penalty (%)", pct(p2["tpd_simd8_m0_pre"]["tpd_s7"], p2["tpd_base8_pre"]["tpd_s7"]), pct(ts_["tpd_s7"], tb_["tpd_s7"])]],
        "Delay penalty of the gating cell for the worst-case carry vector (worst of c0 rising and falling).")
sb, ss = p2.get("search_base8_post"), p2.get("search_simd8_m0_post")
if sb and ss:
    d.p(f"For completeness, the random operand search (200 transitions, identical for both adders) gives a "
        f"worst settling time of {ps(sb[0][0])} ps for the baseline and {ps(ss[0][0])} ps for the SIMD adder "
        f"in mode 0, both for the transition {tuple(ss[0][1])} -&gt; {tuple(ss[0][2])} (output {ss[0][3]}): "
        f"a penalty of {(ss[0][0] - sb[0][0]) * 1e12:.1f} ps ({pct(ss[0][0], sb[0][0])}). The relative "
        f"penalty is smaller here because the gating cell is a fixed delay added to a longer path.")
d.p(f"<b>Result:</b> dt<sub>pd</sub> = {dt * 1e12:.1f} ps, i.e. a delay penalty of "
    f"{(ts_['tpd_s7'] - tb_['tpd_s7']) / tb_['tpd_s7'] * 100:.1f} % (post-layout). It corresponds to the two "
    f"extra gates (NAND2 + INV) in the inter-nibble carry path plus the additional wiring capacitance of the "
    f"c4 net, which now also routes to the gating cell.")
if "pow_base8_post" in p2:
    f8 = p2["f8"]
    d.h2("Power penalty")
    d.p(f"All three configurations were simulated post-layout with the identical sequence of 10 random "
        f"operand vectors (c0 toggling every cycle), one vector per clock period, at the maximum operating "
        f"frequency of the slower (SIMD) adder: f<sub>max</sub> = 1/(t<sub>pd</sub> + t<sub>setup</sub> + "
        f"t<sub>hold</sub>) = 1/({ps(f8['tpd8'])} + {ps(f8['tsu'])} + {ps(f8['th'])}) ps = "
        f"{f8['f'] / 1e6:.0f} MHz (T = {ps(f8['Tc'])} ps). P<sub>avg</sub> is the average of VDD x I<sub>VDD</sub> over the 10 cycles.")
    for k, cap in (("base8_m0", "baseline 8-bit CLA"), ("simd8_m0", "SIMD adder, mode 0"), ("simd8_m1", "SIMD adder, mode 1")):
        d.figure(S(f"P2_Q4_power_{k}_post.png"), f"SahilSindiri_2025102065_P2_Q4_power_{k}_post - supply power of the {cap} over the 10 cycles.")
    pb, pm0, pm1 = (p2[k]["pavg"] for k in ("pow_base8_post", "pow_simd8_m0_post", "pow_simd8_m1_post"))
    d.table([["Configuration", "P<sub>avg</sub> (uW)", "vs. baseline"],
             ["Baseline 8-bit CLA", f"{pb * 1e6:.1f}", "-"],
             ["SIMD adder, SIMD_MODE = 0", f"{pm0 * 1e6:.1f}", pct(pm0, pb)],
             ["SIMD adder, SIMD_MODE = 1", f"{pm1 * 1e6:.1f}", pct(pm1, pb)]],
            f"Average power over 10 cycles at {f8['f'] / 1e6:.0f} MHz (post-layout).")
    d.p(f"<b>Power penalty (8-bit mode)</b> = (P<sub>SIMD,mode0</sub> - P<sub>baseline</sub>) / P<sub>baseline</sub> "
        f"= <b>{(pm0 - pb) / pb * 100:+.1f} %</b>. The extra power comes from the switching of the gating cell "
        f"(NAND2 + INV, whose inputs and output toggle with c<sub>out,0</sub>) and from the larger c4 net. In "
        f"dual 4-bit mode the high nibble no longer sees carries from the low nibble, so fewer high-nibble "
        f"carries and sums toggle and the power is {'lower' if pm1 < pm0 else 'higher'} than in mode 0.")
    d.h2("Energy-delay product")
    tbase, tsimd = tb_["tpd_s7"], ts_["tpd_s7"]
    edp_b, edp_s = pb * tbase ** 2, pm0 * tsimd ** 2
    d.table([["Adder", "P<sub>avg</sub> (uW)", "t<sub>pd</sub> (ps)", "EDP = P<sub>avg</sub> t<sub>pd</sub><super>2</super> (10<super>-24</super> J s)"],
             ["Baseline 8-bit CLA", f"{pb * 1e6:.1f}", ps(tbase), f"{edp_b * 1e24:.3f}"],
             ["SIMD adder (mode 0)", f"{pm0 * 1e6:.1f}", ps(tsimd), f"{edp_s * 1e24:.3f}"],
             ["SIMD adder (mode 1, 4-bit lanes)", f"{pm1 * 1e6:.1f}", ps(t1["tpd_max"]), f"{pm1 * t1['tpd_max'] ** 2 * 1e24:.3f}"]],
            "Energy-delay product comparison (post-layout).")
    d.p(f"<b>Trade-off:</b> in 8-bit mode the reconfigurable adder has an EDP that is "
        f"{(edp_s - edp_b) / edp_b * 100:+.1f} % relative to the baseline, dominated by the squared delay "
        f"penalty. In return the same hardware delivers two independent 4-bit additions per cycle in mode 1 at "
        f"a delay of only {ps(t1['tpd_max'])} ps, which is the operating point of interest for INT4 SIMD "
        f"workloads; the cost of reconfigurability is the {(ts_['tpd_s7'] - tb_['tpd_s7']) / tb_['tpd_s7'] * 100:.0f} % "
        f"slower 8-bit mode and a small area overhead of three cells.")

# ---------------------------------------------------------------- Part III
d.page()
d.raw_heading("PART III: Verilog and FPGA Implementation", 0)
d.h1("Behavioural Verilog and simulation (Q1)")
d.p("<b>cla4.v</b> describes the 4-bit CLA with the same propagate/generate and look-ahead carry equations "
    "as the transistor-level design. <b>simd8.v</b> instantiates two cla4 modules and the gating expression "
    "cin_hi = c4 &amp; ~simd_mode. <b>reg_cla4.v</b> adds the input and output registers of Fig. 1(i).")
V = os.path.join(ROOT, "verilog")
for fname in ("cla4.v", "simd8.v", "reg_cla4.v"):
    d.p(f"<b>{fname}</b>")
    d.mono(open(os.path.join(V, fname)).read().rstrip())
d.h2("Test vectors")
d.bullets([
    "<b>CLA4 (tb_cla4.v):</b> exhaustive test of all 2<super>9</super> = 512 combinations of {cin, a, b}; each "
    "result is compared with the behavioural sum a + b + cin. This covers every propagate/generate/kill pattern "
    "of every bit, the full carry-propagate case and the maximum 15 + 15 + 1.",
    "<b>SIMD8 (tb_simd8.v):</b> 11 directed vectors chosen to separate the two modes (0x0F + 0x01, 0xFF + 0x00 + 1, "
    "0x88 + 0x88 + 1, 0xA5 + 0x5A + 1 ... each applied with SIMD_MODE = 0 and 1) followed by an exhaustive test of "
    "all 2<super>18</super> = 262144 combinations of a, b, cin and SIMD_MODE. The checker compares {cout, sum} with "
    "a + b + cin in mode 0, the two lanes independently with a[3:0] + b[3:0] + cin and a[7:4] + b[7:4] in mode 1, "
    "and in mode 0 also against a separate baseline 8-bit CLA (base8.v, two cla4 chained directly).",
    "<b>Registered adder (tb_reg_cla4.v):</b> vectors applied at the falling clock edge, results expected two "
    "rising edges later (input and output registers).",
])
d.p("<b>Simulation result (Icarus Verilog):</b> CLA4: 512 vectors, 0 errors; SIMD8: 11 directed + 262144 exhaustive vectors, 0 errors; "
    "FPGA top-level self-check: 600 checks, 0 errors.")
d.figure(S("P3_Q1_cla4_wave.png"), "GTKWave: CLA4 exhaustive test, first 20 vectors (decimal), with internal p, g and carries; errors stays 0.")
d.figure(S("P3_Q1_cla4_wave_full.png"), "GTKWave: complete 512-vector CLA4 run; error counter remains 0.")
d.figure(S("P3_Q1_simd8_wave.png"), "GTKWave: SIMD8 directed vectors. Example: a = 15, b = 1 gives sum = 16 in mode 0 and 0 in mode 1 (cin_hi forced to 0); a = 255, b = 0, cin = 1 gives 0 with cout = 1 in mode 0 and 240 in mode 1.")
d.figure(S("P3_Q2_reg_cla4_wave.png"), "GTKWave: registered 4-bit adder (Fig. 1(i)); sum_q follows a_q + b_q one clock later.")

d.h1("Synthesis and FPGA implementation (Q2)")
d.p("<b>fpga_top.v</b> wraps both circuits for the board: a clock divider produces a slow clock that is "
    "also brought to a header pin for the oscilloscope; a 9-bit counter (automatic mode) or the slide "
    "switches (manual mode) drive a, b and cin of the registered 4-bit CLA (Part I), and a 16-bit LFSR drives "
    "the registered SIMD adder (Part II) whose SIMD_MODE comes from a switch. Results go to LEDs and to header "
    "pins; pmod_trig marks the start of the 512-vector sequence for oscilloscope triggering.")
d.mono(open(os.path.join(V, "fpga_top.v")).read().rstrip())
d.p("<b>Synthesis.</b> The design was synthesised with Yosys (synth_xilinx, 7-series) to check that it is "
    "synthesisable and to obtain the resource count below. The same RTL is to be implemented with the vendor "
    "tool flow of the allocated board, with the pin constraints of that board.")
st = open(os.path.join(V, "synth_fpga_top.txt")).read()
cells_ = [l.strip() for l in st.splitlines() if l.strip()[:1].isdigit() and any(
    k in l for k in ("LUT", "FD", "CARRY", "BUF", "INV"))]
d.table([["Primitive", "Count"]] + [[c.split()[1], c.split()[0]] for c in cells_[:12]],
        "Yosys synth_xilinx resource usage of fpga_top (both circuits).")
d.h2("Hardware test scenarios")
d.numbered([
    "<b>Manual, Part I:</b> sel_auto = 0, set a, b, cin on the switches (e.g. 1111 + 0000 + 1, 0111 + 1000 + 1, "
    "1111 + 1111 + 1) and check led_sum4/led_cout4 after two clock edges.",
    "<b>Automatic, Part I:</b> sel_auto = 1, the counter sweeps all 512 input combinations. Oscilloscope: "
    "channel 1 pmod_clk, channel 2 pmod_trig, channels 3/4 sum bits; sum0 must toggle every input change in "
    "which exactly one of a0, b0, cin changes, and the pattern repeats every 512 clocks.",
    "<b>Part II, 8-bit mode:</b> SIMD_MODE = 0, LFSR operands; observe pmod_cout_lo and pmod_sum8[4]: whenever "
    "cout_lo = 1 the high nibble is incremented.",
    "<b>Part II, dual 4-bit mode:</b> switch SIMD_MODE to 1 while observing pmod_sum8[4] together with "
    "pmod_cout_lo: the carry no longer affects the high nibble.",
])
d.h2("Hardware results (oscilloscope captures)")
d.p("<b>[To be inserted after the hardware run on the allocated FPGA board:]</b> oscilloscope screenshots "
    "for each of the scenarios above (pmod_clk, pmod_trig and the observed sum/carry pins), each labelled "
    "with the scenario number and the expected waveform. The hardware run could not be performed as part "
    "of preparing this report, so no measured waveforms are included here.")

d.build()
print("written", d.path)
