import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pdfdoc import Doc
import cells

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MID = os.path.join(ROOT, "mid_submission")
S = lambda f: os.path.join(ROOT, "shots", f)
ST = lambda f: os.path.join(ROOT, "shots", "stick", f)
V = os.path.join(ROOT, "verilog")
J = lambda p: json.load(open(p))
ps = lambda v: f"{v * 1e12:.1f}"

v1 = J(os.path.join(ROOT, "iteration1", "results", "blocks.json"))
v2 = J(os.path.join(ROOT, "results", "blocks.json"))

d = Doc(os.path.join(MID, "SahilSindiri_2025102065_MidSubmission.pdf"),
        "VLSI Design Course Project - Mid Submission - Sahil Sindiri (2025102065)")
d.raw_heading("VLSI Design: Course Project - Mid Submission", 0)
d.p("<b>Stick diagrams (Euler method), MAGIC layouts and Verilog</b>")
d.p("<b>Name:</b> Sahil Sindiri<br/><b>Roll number:</b> 2025102065<br/><b>Course:</b> VLSI Design, Monsoon 2026, "
    "IIIT Hyderabad (Instructor: Prof. Abhishek Srivastava)")
d.p("<b>Contents of this folder:</b> stick_diagrams/ (one sheet per cell and per block), magic/layout_files/ "
    "(all .mag files and the SCN6M_DEEP.09.tech27 technology file), magic/screenshots/, verilog/ (RTL, "
    "testbenches, Boolean-board constraints, waveforms).")

d.h1("Design approach: speed first")
d.p("Speed is the stated priority, so every block is static CMOS built from single-stage complex gates sized "
    "for low delay. The logic is the carry look-ahead structure of the problem statement:")
d.bullets([
    "<b>Propagate/generate:</b> p<sub>i</sub> = a<sub>i</sub> XOR b<sub>i</sub>, gb<sub>i</sub> = NAND(a<sub>i</sub>, b<sub>i</sub>), "
    "g<sub>i</sub> = NOT(gb<sub>i</sub>).",
    "<b>XOR gate:</b> XOR(a, b) = AOI22(a, b, a', b') = NOT(a b + a' b'), i.e. two input inverters and one "
    "complex AOI22 gate, two gate levels instead of the three levels of a four-NAND2 XOR.",
    "<b>Carries:</b> each carry is a two-level NAND-NAND sum of products in p, g and c0 "
    "(c<sub>4</sub> = NAND5(gb<sub>3</sub>, NAND2(p<sub>3</sub>,g<sub>2</sub>), NAND3(...), NAND4(...), NAND5(p<sub>3</sub>,p<sub>2</sub>,p<sub>1</sub>,p<sub>0</sub>,c<sub>0</sub>))), "
    "so no carry ripples. The latest-arriving input of every stack is placed next to the output.",
    "<b>Sum:</b> s<sub>i</sub> = XOR(c<sub>i</sub>, p<sub>i</sub>) with the same AOI22 XOR; c<sub>i</sub> drives the "
    "transistors next to the output.",
    "<b>Sizing for speed:</b> NAND-k NMOS widened k times (NAND5 40 lambda), AOI22 16/32 lambda, every sum bit "
    "drives the specified 20/10 lambda load inverter.",
    "<b>D flip-flop:</b> six-NAND positive-edge-triggered flip-flop built from the same cells.",
])
d.table([["Delay (ps)", "Iteration 1 (4-NAND XOR, small gates)", "Iteration 2 (AOI22 XOR, sized for speed)", "Change"],
         ["c0 -&gt; slowest output, A=1111 B=0000 (schematic)", ps(v1["critical_pre"]["tpd_max"]),
          ps(v2["critical_pre"]["tpd_max"]), f"{(v2['critical_pre']['tpd_max'] / v1['critical_pre']['tpd_max'] - 1) * 100:+.0f} %"],
         ["same, post-layout", ps(v1["critical_post"]["tpd_max"]), ps(v2["critical_post"]["tpd_max"]),
          f"{(v2['critical_post']['tpd_max'] / v1['critical_post']['tpd_max'] - 1) * 100:+.0f} %"],
         ["worst operand transition (15,5,0) -&gt; (6,11,0), schematic", ps(v1["worstvec_pre"]["tpd_max"]),
          ps(v2["worstvec_pre"]["tpd_max"]), f"{(v2['worstvec_pre']['tpd_max'] / v1['worstvec_pre']['tpd_max'] - 1) * 100:+.0f} %"],
         ["same, post-layout", ps(v1["worstvec_post"]["tpd_max"]), ps(v2["worstvec_post"]["tpd_max"]),
          f"{(v2['worstvec_post']['tpd_max'] / v1['worstvec_post']['tpd_max'] - 1) * 100:+.0f} %"]],
        "Design iterations: effect of the speed-oriented redesign on the 4-bit adder (ngspice, TSMC 180 nm).")
import json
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
d.figure(S("P1_Q2_inverter_VTC.png"), "SahilSindiri_2025102065_P1_Q2_inverter_VTC - voltage transfer curves for Wp/Wn = 1 (o10) to 3 (o30).")
d.figure(S("P1_Q2_inverter_FO4.png"), "SahilSindiri_2025102065_P1_Q2_inverter_FO4 - FO4 transient of the five inverters.")
d.h2("Clarifications from the course group")
d.bullets([
    "<b>Stick diagrams:</b> required for the layout questions, so a stick diagram (with its Euler graphs) is given "
    "for every cell and every block.",
    "<b>Same block in two sizes:</b> the inverter is used in two sizes (8/16 lambda logic inverter and the specified "
    "20/10 lambda load inverter) and the NAND gate in four (NAND2...NAND5); every size has its own stick diagram and "
    "layout and is characterised separately in the final report.",
    "<b>SIMD_MODE = 1:</b> the problem statement specifies that the inter-block carry (c<sub>out</sub> of CLA<sub>0</sub>) is "
    "forced to 0, so the carry-in of CLA<sub>1</sub> is 0 in dual 4-bit mode (no second external carry input).",
])

d.h1("Stick diagrams by the Euler-path method")
d.p("Method used for every gate (the procedure shown in the two reference videos):")
d.numbered([
    "Draw the pull-down (NMOS) network as a graph: diffusion nodes are vertices, each transistor is an edge "
    "labelled with its gate input. Do the same for the pull-up (PMOS) network.",
    "Find an ordering of the inputs that is an Euler path in <b>both</b> graphs (every edge used exactly once). "
    "Placing the poly gates in this order lets each network be drawn as one unbroken diffusion strip.",
    "Draw the n-diffusion (green) and p-diffusion (yellow, inside the dashed n-well) strips, cross them with the "
    "poly gates (red) in the Euler order, and write the node met between consecutive gates.",
    "Put contacts (X) on nodes that connect to VDD, GND, the output Y, or to another occurrence of the same node, "
    "and wire them in metal1 (blue); a second NMOS-side connection uses metal2 (purple) under the cell.",
])
for c in cells.CELLS:
    d.figure(ST(f"STICK_{c}.png"), f"Stick diagram of {c} ({cells.FUNC[c]}); gate order = Euler path {' -> '.join(cells.CELLS[c][0])}.", width_mm=70 if cells.nin(c) < 3 else 95)
d.p("Blocks (XOR, flip-flop, PG bit, carry logic, gating cell) use only these cells, so no separate block stick diagrams are needed; their wiring is shown in the MAGIC layouts.")

d.h1("MAGIC layouts (SCN6M_DEEP.09.tech27, lambda = 0.09 um)")
d.p("Every layout below is DRC clean (DRC = 0 in the MAGIC tool bar). The .mag files are in magic/layout_files.")
d.h2("Standard cells")
for c in cells.CELLS:
    k, wn, wp = cells.CELLS[c][0], cells.CELLS[c][3], cells.CELLS[c][4]
    d.figure(S(f"MAG_{c}.png"), f"MAGIC layout of {c} ({cells.FUNC[c]}, Wn = {wn} lambda, Wp = {wp} lambda).",
             width_mm=100 if len(k) < 3 else 120)
d.h2("Blocks")
for f, cap in (("MAG_dff.png", "D flip-flop (six NAND cells, two rows)."), ("MAG_pgbit.png", "One PG bit (pgbit)."),
               ("MAG_xor2.png", "One sum bit (xor2)."), ("MAG_cla.png", "Carry look-ahead logic, one group per carry."),
               ("MAG_cla_zoom.png", "Carry look-ahead logic, detail."), ("MAG_gate.png", "SIMD carry-gating cell."),
               ("MAG_pg4.png", "PG block: four PG-bit groups."), ("MAG_sum4.png", "Sum block: four sum-bit groups."),
               ("MAG_add4l.png", "4-bit CLA adder with load inverters."),
               ("MAG_top4.png", "Complete circuit of Fig. 1(i)."),
               ("MAG_simd8.png", "SIMD-reconfigurable 8-bit adder."),
               ("MAG_base8.png", "Baseline 8-bit CLA.")):
    d.figure(S(f), "MAGIC layout: " + cap, width_mm=150 if "top4" in f or "8" in f or "add4l" in f else 150)

d.h1("NGSPICE simulations (summary)")
d.p("All ngspice decks are in ngspice/prelayout (schematic netlists) and ngspice/postlayout (netlists extracted "
    "from the MAGIC layouts, identical testbenches), with the full output of every run in logs/ and a screenshot "
    "of every plot in ngspice/plots. The key results are:")
txt = open(os.path.join(MID, "README.txt")).read()
d.mono(txt[txt.index("Results (pre-layout / post-layout)"):txt.index("Verilog\n  CLA4")].rstrip())
for f, cap in (("P1_Q4_DFF_setup_pre.png", "SahilSindiri_2025102065_P1_Q4_DFF_setup_pre - DFF t<sub>clk-q</sub> versus data-to-clock time."),
               ("P1_Q9_critical_post.png", "SahilSindiri_2025102065_P1_Q9_critical_post - post-layout critical path, A = 1111, B = 0000, C0 toggling."),
               ("P1_Q10_fmax_verified_post.png", "SahilSindiri_2025102065_P1_Q10_fmax_verified_post - complete post-layout circuit at the verified f<sub>max</sub>."),
               ("P2_Q3_simd8_mode0_post.png", "SahilSindiri_2025102065_P2_Q3_simd8_mode0_post - SIMD adder, mode 0, C0 to S7.")):
    d.figure(S(f), cap)

d.h1("Verilog")
d.p("Behavioural descriptions of the 4-bit CLA and the SIMD-reconfigurable 8-bit adder, the registered adder of "
    "Fig. 1(i), and the Boolean-board top level. Simulated with Icarus Verilog: CLA4 exhaustive test 512 vectors, "
    "0 errors; SIMD8 11 directed vectors plus an exhaustive test of all 262144 combinations of a, b, cin and "
    "SIMD_MODE (also compared with a baseline 8-bit CLA in mode 0), 0 errors.")
for f in ("cla4.v", "simd8.v", "reg_cla4.v"):
    d.p(f"<b>{f}</b>")
    d.mono(open(os.path.join(V, f)).read().rstrip())
d.h2("Testbenches and waveforms")
for f in ("base8.v", "tb_cla4.v", "tb_simd8.v"):
    d.p(f"<b>{f}</b>")
    d.mono(open(os.path.join(V, f)).read().rstrip())
d.figure(S("P3_Q1_cla4_wave.png"), "CLA4 exhaustive test, first vectors (decimal) with internal p, g, c.")
d.figure(S("P3_Q1_simd8_wave.png"), "SIMD8 directed vectors in both modes (cin_hi forced to 0 in mode 1).")
d.figure(S("P3_Q2_reg_cla4_wave.png"), "Registered 4-bit adder of Fig. 1(i).")
d.build()
print("written", d.path)
