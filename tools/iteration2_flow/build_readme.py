"""Writes mid_submission/README.txt with the folder layout, how to run, and every key result."""
import json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
J = lambda f: json.load(open(os.path.join(ROOT, "results", f)))
dff, blk, top, p2, sz, cj, wst = (J("dff.json"), J("blocks.json"), J("top.json"), J("p2.json"), J("sizing.json"),
                                  J("cells.json"), J("worst.json"))
ps = lambda v: f"{v * 1e12:.1f} ps"
nb = top["numbers"]

L = []
w = L.append
w("VLSI Design Course Project - Mid Submission (Part I, Part II, Verilog)")
w("Sahil Sindiri, 2025102065 - IIIT Hyderabad, Monsoon 2026")
w("=" * 74)
w("")
w("Technology : TSMC 180 nm (TSMC_180nm.txt, models CMOSN / CMOSP), VDD = 1.8 V,")
w("             lambda = 0.09 um, L = 2 lambda; MAGIC with SCN6M_DEEP.09.tech27")
w("Logic style: static CMOS, speed first - XOR = INV + INV + AOI22 (two gate levels),")
w("             NAND-NAND carry look-ahead, six-NAND positive-edge D flip-flop")
w("")
w("Folder layout")
w("-------------")
w("SahilSindiri_2025102065_MidSubmission.pdf   everything below collected in one document")
w("Part1_CLA/     4-bit carry look-ahead adder and the registered circuit of Fig. 1")
w("Part2_SIMD/    SIMD-reconfigurable 8-bit adder, carry-gating cell, baseline 8-bit CLA")
w("  each part contains:")
w("  ngspice/prelayout/            subcircuit netlists (<block>.cir), one testbench per question (tb_*.cir), logs/, run_all.sh")
w("  ngspice/postlayout/           MAGIC-extracted netlists (*_ext.cir), the same testbenches, logs/, run_all.sh")
w("  ngspice/plots/                every ngspice plot (title SahilSindiri_2025102065_<question>)")
w("  ngspice/netlist_screenshots/  netlists shown without comments")
w("  magic/layout_files/           .mag files + SCN6M_DEEP.09.tech27;  magic/screenshots/ (DRC = 0)")
w("  stick_diagrams/               Euler graphs + stick diagram of every cell/block used")
w("  verilog/                      RTL, self-checking testbenches, .vcd dumps (open in GTKWave), waveforms/")
w("FPGA_Boolean/  Boolean-board top level, constraints, Vivado build/program scripts")
w("")
w("How to run")
w("----------")
w("ngspice, one deck:     cd Part1_CLA/ngspice/prelayout && ngspice tb_critical.cir")
w("ngspice, every deck:   bash Part1_CLA/ngspice/prelayout/run_all.sh   (results in logs/)")
w("Verilog (Icarus):      cd Part1_CLA/verilog && iverilog -o tb tb_cla4.v cla4.v && vvp tb")
w("                       cd Part2_SIMD/verilog && iverilog -o tb tb_simd8.v simd8.v base8.v cla4.v && vvp tb")
w("GTKWave (VCD files):  gtkwave Part1_CLA/verilog/tb_cla4.vcd   (also tb_reg_cla4.vcd, Part2_SIMD/verilog/tb_simd8.vcd)")
w("MAGIC:                 cd Part1_CLA/magic/layout_files && magic -T SCN6M_DEEP.09.tech27 top4")
w("")
w("Results (pre-layout / post-layout)")
w("----------------------------------")
w("Part I")
w("  Q2  inverter sizing, Wp/Wn sweep (FO4 load):")
for r in sz:
    w(f"        Wp/Wn = {r['ratio']:.1f}: VM = {r['vm']:.3f} V, tpHL = {ps(r['tphl'])}, tpLH = {ps(r['tplh'])}, "
      f"average = {ps(r['tavg'])}")
w("      chosen Wp/Wn = 2 (Wn = 8 lambda, Wp = 16 lambda): near-minimum average delay with balanced edges")
w("  Q2  every cell size with FO4 load, tpHL / tpLH:")
for c in ("inv", "invl", "nand2", "nand3", "nand4", "nand5", "aoi22"):
    w(f"        {c:6s} {ps(cj[c + '_pre']['tphl'])} / {ps(cj[c + '_pre']['tplh'])}   (post "
      f"{ps(cj[c + '_post']['tphl'])} / {ps(cj[c + '_post']['tplh'])})")
w("  Q3  DFF, PG, CLA, Sum, 4-bit adder: all test vectors correct (pre and post)")
for k in ("pre", "post"):
    x = dff[k]
    w(f"  Q4  DFF {k:4s}: tcq = {ps(x['su_r']['nominal'])} (q rise) / {ps(x['su_f']['nominal'])} (q fall), "
      f"tsetup = {ps(x['tsetup'])}, thold = {ps(x['thold'])}")
w(f"  Q9  critical path, A = 1111, B = 0000, C0 toggling: tpd,max = {ps(blk['critical_pre']['tpd_max'])} / "
  f"{ps(blk['critical_post']['tpd_max'])} (S3)")
w(f"      true worst transition {tuple(wst['post'][0][1])} -> {tuple(wst['post'][0][2])}: "
  f"{ps(nb['pre']['tpd_true'])} / {ps(nb['post']['tpd_true'])}")
w(f"  Q10 fmax, formula 1/(tpd+tsu+th): {nb['post']['f_true'] / 1e6:.0f} MHz post-layout - fails in simulation "
  f"(formula omits tclk-q)")
w(f"      verified by simulating the full registered circuit: {nb['pre']['f_sim'] / 1e6:.0f} MHz / "
  f"{nb['post']['f_sim'] / 1e6:.0f} MHz")
pw = top["power_post"]
w(f"  Q11 average power at fmax / PDP: {top['power_pre']['pavg'] * 1e3:.2f} mW, "
  f"{top['power_pre']['pdp'] * 1e12:.2f} pJ / {pw['pavg'] * 1e3:.2f} mW, {pw['pdp'] * 1e12:.2f} pJ")
w("Part II (post-layout)")
t0, t1, tb = p2["tpd_simd8_m0_post"], p2["tpd_simd8_m1_post"], p2["tpd_base8_post"]
w("  Q1  SIMD adder functional test, both modes: correct (pre and post)")
w(f"  Q2  carry-gating cell c4 -> cin1: tpLH {ps(p2['gate_post']['tplh'])}, tpHL {ps(p2['gate_post']['tphl'])}; "
  f"SIMD_MODE = 1 holds cin1 at {p2['gate_post']['vmax_mode1'] * 1e3:.1f} mV max")
w(f"  Q3  A = 0xFF, B = 0x00, C0 toggling: mode 0 {ps(t0['tpd_max'])} (S7), mode 1 {ps(t1['tpd_max'])} (S3), "
  f"baseline {ps(tb['tpd_max'])} (S7)")
d = t0["tpd_s7"] - tb["tpd_s7"]
w(f"  Q4a delay penalty (mode 0 vs baseline): {d * 1e12:.1f} ps = {d / tb['tpd_s7'] * 100:.1f} %")
pb, pm0, pm1 = (p2[k]["pavg"] for k in ("pow_base8_post", "pow_simd8_m0_post", "pow_simd8_m1_post"))
w(f"  Q4b average power, 10 cycles at {p2['f8']['f'] / 1e6:.0f} MHz: baseline {pb * 1e3:.3f} mW, mode 0 "
  f"{pm0 * 1e3:.3f} mW, mode 1 {pm1 * 1e3:.3f} mW; power penalty {(pm0 - pb) / pb * 100:.1f} %")
w(f"  Q4c EDP = Pavg x tpd^2: baseline {pb * tb['tpd_s7'] ** 2:.3e} J.s, mode 0 {pm0 * t0['tpd_s7'] ** 2:.3e} J.s, "
  f"mode 1 {pm1 * t1['tpd_max'] ** 2:.3e} J.s")
w("Verilog")
w("  CLA4 exhaustive 512 vectors: 0 errors")
w("  SIMD8: 11 directed + exhaustive 262144 vectors (all a, b, cin, mode; baseline 8-bit CLA compared")
w("  in mode 0): 0 errors")
w("")
w("Notes")
w("-----")
w("* 'measure ... failed' lines in the sweep logs are expected: they are the sweep points where the data edge")
w("  is too late (setup) or too early (hold), and the upper half of the SIMD adder in mode 1, which correctly")
w("  does not respond to C0.")
w("* The setup/hold sweeps step the data edge in 4 ps inside one ngspice .control loop (foreach + alter).")
w("* SIMD_MODE = 1 forces the carry into CLA1 to 0, as specified in the problem statement.")
open(os.path.join(ROOT, "mid_submission", "README.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
