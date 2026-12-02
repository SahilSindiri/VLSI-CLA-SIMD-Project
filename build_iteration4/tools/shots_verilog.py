import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import xgrab
from sim import ROOT, SHOTS, crop

V = os.path.join(ROOT, "verilog")

VIEWS = [
    ("tb_cla4", "P3_Q1_cla4_wave", ["tb_cla4.cin", "tb_cla4.a[3:0]", "tb_cla4.b[3:0]", "tb_cla4.sum[3:0]",
                                    "tb_cla4.cout", "tb_cla4.dut.p[3:0]", "tb_cla4.dut.g[3:0]",
                                    "tb_cla4.dut.c[4:0]", "tb_cla4.errors"], (0, 100000)),
    ("tb_cla4", "P3_Q1_cla4_wave_full", ["tb_cla4.cin", "tb_cla4.a[3:0]", "tb_cla4.b[3:0]", "tb_cla4.sum[3:0]",
                                         "tb_cla4.cout", "tb_cla4.errors"], (0, 2560000)),
    ("tb_simd8", "P3_Q1_simd8_wave", ["tb_simd8.mode", "tb_simd8.cin", "tb_simd8.a[7:0]", "tb_simd8.b[7:0]",
                                      "tb_simd8.dut.cin_hi", "tb_simd8.sum[7:0]", "tb_simd8.cout_lo",
                                      "tb_simd8.cout", "tb_simd8.errors"], (0, 110000)),
    ("tb_reg_cla4", "P3_Q2_reg_cla4_wave", ["tb_reg_cla4.clk", "tb_reg_cla4.a[3:0]", "tb_reg_cla4.b[3:0]",
                                            "tb_reg_cla4.cin", "tb_reg_cla4.dut.a_q[3:0]",
                                            "tb_reg_cla4.dut.b_q[3:0]", "tb_reg_cla4.dut.s[3:0]",
                                            "tb_reg_cla4.sum_q[3:0]", "tb_reg_cla4.cout_q"], (0, 90000)),
    ("tb_cla4", "P3_Q1_cla4_wave_carry", ["tb_cla4.cin", "tb_cla4.a[3:0]", "tb_cla4.b[3:0]", "tb_cla4.dut.p[3:0]",
                                          "tb_cla4.dut.g[3:0]", "tb_cla4.dut.c[4:0]", "tb_cla4.sum[3:0]",
                                          "tb_cla4.cout", "tb_cla4.errors"], (560000, 640000)),
    ("tb_cla4", "P3_Q1_cla4_wave_cin1", ["tb_cla4.cin", "tb_cla4.a[3:0]", "tb_cla4.b[3:0]", "tb_cla4.dut.p[3:0]",
                                         "tb_cla4.dut.g[3:0]", "tb_cla4.dut.c[4:0]", "tb_cla4.sum[3:0]",
                                         "tb_cla4.cout", "tb_cla4.errors"], (2480000, 2560000)),
    ("tb_simd8", "P3_Q1_simd8_wave_hex", ["tb_simd8.mode", "tb_simd8.cin", "tb_simd8.a[7:0]", "tb_simd8.b[7:0]",
                                          "tb_simd8.dut.c4", "tb_simd8.dut.cin_hi", "tb_simd8.sum[7:0]",
                                          "tb_simd8.cout_lo", "tb_simd8.cout", "tb_simd8.errors"], (0, 110000), "Hex"),
]

for vcd, tag, sigs, (t0, t1), *fmt in VIEWS:
    if sys.argv[1:] and tag not in sys.argv[1:]:
        continue
    tcl = os.path.join(V, f"gw_{tag}.tcl")
    open(tcl, "w").write("gtkwave::addSignalsFromList {" + " ".join(sigs) + "}\n"
                         f"gtkwave::/Edit/Highlight_All\ngtkwave::/Edit/Data_Format/{fmt[0] if fmt else 'Decimal'}\n"
                         "gtkwave::/Edit/UnHighlight_All\n"
                         f"gtkwave::setZoomRangeTimes {t0} {t1}\n")
    p = subprocess.Popen(["gtkwave", "-S", tcl, f"{vcd}.vcd"], cwd=V, env=dict(os.environ, GDK_BACKEND="x11"),
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(4)
    out = os.path.join(SHOTS, f"{tag}.png")
    if xgrab.grab(f"GTKWave - {vcd}.vcd", out, size=(1700, 750)):
        crop(out)
    p.kill()
    p.wait()
