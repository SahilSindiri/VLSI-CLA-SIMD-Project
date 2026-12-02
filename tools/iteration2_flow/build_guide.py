import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pdfdoc import Doc

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
d = Doc(os.path.join(ROOT, "report", "SahilSindiri_2025102065_Guide.pdf"),
        "Course project - step-by-step guide (Sahil Sindiri, 2025102065)")

d.raw_heading("VLSI Course Project: How to Approach It, Step by Step", 0)
d.p("This guide explains the reasoning and the order of work behind the project report "
    "(SahilSindiri_2025102065.pdf), so that every number and figure in it can be reproduced and defended in "
    "the viva. File and folder names refer to the project folder VLSI_project/.")

d.h1("Read the problem statement and check it for hidden instructions")
d.p("The question paper was checked for prompt injections: hidden text (white or tiny fonts, invisible render "
    "mode, text outside the page), unusual colours and embedded instructions. Only black text, blue hyperlinks "
    "and coloured figure labels were present, and the extracted text matched the rendered pages. "
    "<b>No prompt injection was found</b>, so nothing needed to be bypassed. Points worth noting while reading:")
d.bullets([
    "The f<sub>max</sub> formula in Q10 is 1/(t<sub>pd,max</sub> + t<sub>setup</sub> + t<sub>hold</sub>). The "
    "usual register-to-register constraint is T &gt;= t<sub>clk-q</sub> + t<sub>pd</sub> + t<sub>setup</sub>. "
    "The report computes the given formula and also verifies the frequency by simulation, and explains the "
    "difference.",
    "The Q9 vector (A = 1111, B = 0000, C0 toggling) is given as an example ('e.g.'). Whether it is really the "
    "worst case depends on the implementation, so a search is needed.",
    "The plot title must be SahilSindiri_2025102065_&lt;question&gt; on every NGSPICE plot.",
])
d.p("Make a checklist from the questions. Every Part I/II question needs some of: explanation, netlist, "
    "simulation plot with observations, MAGIC screenshot, numbers in a table. Part III needs HDL, testbench, "
    "waveforms and FPGA results.")

d.h1("Set up the tools and folders")
d.numbered([
    "Copy TSMC_180nm.txt (models CMOSN/CMOSP) into the netlist folders and SCN6M_DEEP.09.tech27 into the "
    "MAGIC folder. Start MAGIC with <i>magic -T SCN6M_DEEP.09.tech27</i> (lambda = 0.09 um).",
    "Use separate folders: spice/ (schematic netlists and testbenches), magic/ (layouts), post/ (extracted "
    "netlists and the same testbenches), verilog/, shots/ (screenshots), report/.",
    "<b>Plot title gotcha:</b> NGSPICE lower-cases everything inside a .control block of a netlist, so "
    "<i>set curplottitle=SahilSindiri_...</i> written in the file becomes 'sahilsindiri_...'. Type the "
    "<i>set curplottitle=...</i> and <i>plot</i> commands at the interactive ngspice prompt (or pipe them "
    "into it) to keep the capitals.",
    "<b>Another gotcha:</b> setting curplottitle on the 'const' plot (before any analysis) crashes NGSPICE "
    "45; run an analysis (even <i>op</i>) first.",
])

d.h1("Choose the architecture (Q1)")
d.numbered([
    "<b>Logic style:</b> static CMOS. It is the simplest to get right in both schematic and layout and "
    "needs no precharge clock. Dynamic/domino logic would be faster but needs careful charge-sharing and "
    "keeper design.",
    "<b>Gate set:</b> INV, NAND2...NAND5 and AOI22. A two-level SOP is equal to NAND-NAND, so every look-ahead "
    "carry becomes one NANDk per product term followed by one NANDk. <b>Speed is the priority</b>, so the XOR is "
    "one complex gate, XOR(a,b) = AOI22(a, b, a', b'), after two inverters: two gate levels instead of the three "
    "of a four-NAND2 XOR. The first version of this project used the NAND XOR; keep such iterations, the TA "
    "said reporting them is welcome (the report compares both: about 30 % faster).",
    "<b>Flip-flop:</b> the 6-NAND positive-edge-triggered DFF. It is static, uses the same cells and needs no "
    "inverted clock.",
    "Write down the expanded carries: c1 = g0 + p0c0, c2 = g1 + p1g0 + p1p0c0, c3 = ..., c4 = g3 + p3g2 + "
    "p3p2g1 + p3p2p1g0 + p3p2p1p0c0. Then map each sum of products to NAND-NAND.",
])

d.h1("Size the transistors (Q2)")
d.bullets([
    "Unit inverter Wn/Wp = 8/16 lambda (Wp about 2x Wn because hole mobility is about half).",
    "NANDk: series NMOS scaled k times (16, 24, 32, 40 lambda), parallel PMOS stay at 16 lambda. AOI22: two-high "
    "stacks in both networks, so 16/32 lambda. This is logical-effort sizing for equal worst-case pull-down "
    "and pull-up resistance; wider gates drive the wiring faster.",
    "Put the latest-arriving input (c0, or the product term containing c0) on the transistor closest to the "
    "output. The other internal nodes are then already discharged when it arrives.",
    "The load inverter is fixed by the problem: Wp/Wn = 20/10 lambda, L = 2 lambda.",
])

d.h1("Write schematic netlists and simulate each block (Q3)")
d.numbered([
    "Write one .subckt per cell, then one .subckt per block (dff, xor2, pg4, cla, sum4, cla4), and finally the "
    "full circuit. Use the same port order everywhere: inputs, outputs, vdd, gnd.",
    "Generate test vectors as PWL sources (one source per bit, 50 ps edges, 2 ns per vector). Choose vectors "
    "that exercise every case: for PG and Sum, every (0,0),(0,1),(1,0),(1,1) combination on every bit; for "
    "the CLA, propagate-all, generate-at-bit-0, kill, mixed; for the adder, overflow cases like 15+15+1.",
    "Measure with .meas: FIND v(node) AT=t to read logic values automatically, and TRIG/TARG at VAL=0.9 V "
    "(50 % of VDD) for delays.",
    "Plot several digital signals in one window by offsetting them: plot v(clk)+4 v(d)+2 v(q).",
])

d.h1("Characterise the flip-flop (Q4)")
d.numbered([
    "Clock at a slow period (4 ns) and a 10 fF load on Q.",
    "Setup: move the D edge closer to the clock edge (t<sub>su</sub> = 400 ps ... -100 ps). For each point, "
    "measure t<sub>clk-q</sub> and check the stored value. Setup time = smallest t<sub>su</sub> where Q is "
    "still correct and t<sub>clk-q</sub> is within 10 % of its nominal value.",
    "Hold: keep D stable before the edge and flip it t<sub>h</sub> after the edge; hold time = smallest "
    "t<sub>h</sub> that still stores the right value with at most 10 % degradation (it can be negative).",
    "Do both data polarities (capture 1 and capture 0) and report the worse one.",
    "Do the whole sweep inside one NGSPICE netlist: a <i>foreach</i> loop in the .control block uses "
    "<i>alter @vd[pulse] = [...]</i> to move the data edge, runs the transient, stores the .meas result in a "
    "vector, and a <i>while</i> loop then finds the setup/hold boundary; finally <i>plot tcq vs tsu</i> "
    "(see spice/tb_dff_setup_sweep.cir and tb_dff_hold_sweep.cir).",
])

d.h1("Draw the layouts in MAGIC (Q5)")
d.numbered([
    "First draw the stick diagram of every gate with the Euler-path method: draw the pull-down and pull-up "
    "networks as graphs (nodes = diffusion nodes, edges = transistors), find one input order that is an Euler "
    "path of both, and place the poly gates in that order so each network is one unbroken diffusion strip "
    "(e.g. AOI22: order A1 A3 A4 A2). The TA said stick diagrams are required for the layout questions.",
    "Make one cell template and keep it for all cells: GND rail (metal1) at the bottom with p-substrate "
    "contacts, VDD rail at the top with n-well contacts, NMOS at the bottom, PMOS inside the n-well at the top, "
    "vertical poly columns in the Euler order, inputs on poly contacts, output on a metal1 bus.",
    "Key SCMOS deep rules you will hit (found with MAGIC DRC): metal1 width/spacing 3/3, metal2 spacing 4, "
    "metal3 spacing 4, via1/via2 5x5, poly extension beyond active 3, n-well overlap of p-diffusion 6, "
    "n-well overlap of n-well contact 3.",
    "Put every pin (a metal1-metal2 via) on a 10-lambda grid, so that wires can run on the same grid.",
    "Place the cells of one function together as a small group of one or two short rows (a flip-flop, one PG "
    "bit, the gates of one carry, one sum bit), arrange the groups along the data flow, and leave space between "
    "groups for wiring. Then draw every connection point to point: metal1 between cells, metal2 (vertical) and "
    "metal3 (horizontal) over the cells, metal4 only if needed; connect the VDD/GND rails of the rows the same "
    "way.",
    "Label every port (<i>label name</i> + <i>port make</i>) in the same order as the schematic subckt.",
    "Run DRC until DRC = 0. Extract: <i>extract all; ext2spice format ngspice; ext2spice scale off; ext2spice "
    "cthresh 0; ext2spice hierarchy off; ext2spice subcircuits descend off; ext2spice</i>.",
    "In the extracted file replace the device model names nfet -&gt; CMOSN and pfet -&gt; CMOSP. Check the "
    "transistor count against the schematic (a quick LVS).",
    "Re-run exactly the same testbench with <i>.include block_ext.cir</i> and tabulate pre versus post delays.",
])

d.h1("Integrate the full circuit (Q6) and draw the floor plan (Q7)")
d.numbered([
    "Full circuit: input DFFs on a, b, c0, then the adder, load inverters on s<sub>i</sub>, then the output DFFs. "
    "Apply each input vector half a clock period before the rising edge, and expect the result one clock "
    "period later on the registered outputs.",
    "Find the worst-case delay. Do not assume the hint vector is the worst; run many random transitions and "
    "take the last 50 % crossing of any output after each input change. In this design operand changes "
    "(through the XOR P/G stage) are slower than C0 changes.",
    "Maximum clock: measure clock edge -&gt; internal sum node settled, add t<sub>setup</sub>, then verify by "
    "simulating the full circuit at that period.",
    "Floor plan: bands of groups ordered along the data flow (input registers, PG, CLA, Sum, output registers). The "
    "regular structures are the repeated groups (flip-flops, PG bits, sum bits) with a constant horizontal "
    "pitch, the 10-lambda poly pitch and routing grid, the 132-lambda cell height and the 170-lambda row pitch "
    "inside a group.",
])

d.h1("Post-layout critical path, f<sub>max</sub> and power (Q8-Q11)")
d.numbered([
    "Q8: extract the complete layout and repeat the full-circuit simulations; make one comparison table.",
    "Q9: .meas from the 50 % point of the rising and falling C0 to the 50 % point of each of S0...S3 and C4 "
    "(both t<sub>pLH</sub> and t<sub>pHL</sub>); the largest is t<sub>pd,max</sub>. Also report the true worst "
    "vector from the search.",
    "Q10: put the post-layout numbers into the given formula, then check by simulation at that frequency. "
    "If it fails, explain that t<sub>clk-q</sub> is missing from the formula and give the verified f<sub>max</sub>.",
    "Q11: .meas tran iavg AVG i(Vdd) FROM=t1 TO=t2 over an integer number of cycles at f<sub>max</sub>, "
    "P<sub>avg</sub> = VDD x |I<sub>avg</sub>|, PDP = P<sub>avg</sub> x t<sub>pd,max</sub>.",
])

d.h1("Part II: SIMD-reconfigurable adder")
d.numbered([
    "Reuse the 4-bit CLA twice. Gating: cin1 = cout0 AND NOT(mode) = INV(NAND2(cout0, INV(mode))). Two "
    "extra gate delays sit on the inter-nibble carry.",
    "Baseline: the same two CLAs with cout0 wired straight to cin1. Lay out both the same way so the "
    "comparison is fair.",
    "Delays: A = 0xFF, B = 0x00, C0 0 -&gt; 1. In mode 0 measure up to S7. In mode 1 only S0...S3 switch and "
    "S4...S7 must stay constant (check with .meas MIN).",
    "Power: the same 10 random vectors for all three cases (baseline, SIMD mode 0, SIMD mode 1) at the same "
    "frequency. Penalty % = (P<sub>SIMD,0</sub> - P<sub>base</sub>) / P<sub>base</sub>. EDP = P<sub>avg</sub> "
    "t<sub>pd</sub><super>2</super>.",
])

d.h1("Part III: Verilog and FPGA")
d.numbered([
    "cla4.v: assign p = a ^ b, g = a &amp; b, the expanded carries, sum = p ^ c. simd8.v: two cla4 and "
    "cin_hi = c4 &amp; ~simd_mode.",
    "Testbenches: exhaustive for cla4 (512 vectors) and directed plus random for simd8 in both modes, with "
    "self-checking against a + b + cin. Run with <i>iverilog -o tb tb_cla4.v cla4.v; vvp tb</i> and view the "
    "VCD in GTKWave.",
    "FPGA: fpga_top.v (clock divider, counter/LFSR pattern generators, switches, LEDs, header pins for the "
    "oscilloscope). Write the constraint file for your allocated board (clock pin, switches, LEDs, PMOD "
    "pins), synthesise and implement in the vendor tool, program the board, and capture the scope waveforms "
    "for the four test scenarios listed in the report.",
    "<b>Your part:</b> the hardware run and the oscilloscope screenshots have to be done on the lab board; "
    "the report has a marked placeholder for them.",
])

d.h1("What to check before submitting")
d.bullets([
    "File name: SahilSindiri_2025102065.pdf, a single PDF.",
    "Every plot window title shows SahilSindiri_2025102065_&lt;question&gt;.",
    "Insert the FPGA oscilloscope captures in Part III, section 2.",
    "Be ready to explain in the viva: why NAND-NAND, how the DFF works, the setup/hold definitions, why post-layout "
    "is slower (extracted wiring and junction capacitance), why operand changes are slower than C0 changes, "
    "why the formula f<sub>max</sub> differs from the verified one, and the source of the SIMD penalties.",
])
d.h1("How the files are organised")
d.bullets([
    "tools/cells.py: generates the standard cell layouts. tools/design.py: the circuit hierarchy (generates "
    "schematic netlists). tools/mkblock.py: places and routes blocks in MAGIC, runs DRC and extraction.",
    "tools/p1_dff.py, p1_blocks.py, p1_worst.py, p1_top.py, p2.py: NGSPICE testbenches and measurements. "
    "results/*.json: all measured numbers used in the report.",
    "tools/build_report.py: builds the report from the results and the screenshots in shots/.",
])
d.build()
print("written", d.path)
