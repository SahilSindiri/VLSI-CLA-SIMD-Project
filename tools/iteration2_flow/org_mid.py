"""Lays out mid_submission/ per part: Part1_CLA and Part2_SIMD, each with ngspice/ magic/ stick_diagrams/ verilog/."""
import glob, os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MID = os.path.join(ROOT, "mid_submission")
J = lambda *p: os.path.join(ROOT, *p)
P2 = ("gate", "simd8", "base8")


def is_p2(name):
    return any(k in name for k in P2)


def cp(src, dst):
    os.makedirs(dst, exist_ok=True)
    shutil.copy2(src, dst)


RUN = ('#!/bin/bash\ncd "$(dirname "$0")"\nmkdir -p logs\nfor f in ${1:-tb_*.cir}; do echo "$f"; '
       'ngspice -b "$f" > "logs/${f%.cir}.log" 2>&1; done\nrm -f *.raw\n')

MAGICRC = ("tech load SCN6M_DEEP.09.tech27\n"
           "after 1000 {after idle {catch {select top cell; expand; select clear; view; box 0 0 0 0}}}\n")

keep = {e for e in os.listdir(MID) if e.endswith(".pdf")}
for e in os.listdir(MID):
    if e not in keep:
        p = os.path.join(MID, e)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)

for part, sel in (("Part1_CLA", lambda n: not is_p2(n)), ("Part2_SIMD", is_p2)):
    base = os.path.join(MID, part)
    for kind, src in (("prelayout", "spice"), ("postlayout", "post")):
        d = os.path.join(base, "ngspice", kind)
        cp(J(src, "TSMC_180nm.txt"), d)
        for f in glob.glob(J(src, "*.cir")):
            if sel(os.path.basename(f)) or os.path.basename(f).startswith("cells"):
                cp(f, d)
                if os.path.exists(f + ".log"):
                    os.makedirs(os.path.join(d, "logs"), exist_ok=True)
                    shutil.copy2(f + ".log", os.path.join(d, "logs", os.path.basename(f)[:-4] + ".log"))
        open(os.path.join(d, "run_all.sh"), "w").write(RUN)
        os.chmod(os.path.join(d, "run_all.sh"), 0o755)
    for f in glob.glob(J("shots", "P1_*.png" if part == "Part1_CLA" else "P2_*.png")):
        cp(f, os.path.join(base, "ngspice", "plots"))
    for f in glob.glob(J("shots", "NL_*.png")):
        if sel(os.path.basename(f)):
            cp(f, os.path.join(base, "ngspice", "netlist_screenshots"))
    mags = (["inv", "invl", "nand2", "nand3", "nand4", "nand5", "aoi22", "dff", "pgbit", "xor2", "cla", "ldinv", "pg4",
             "sum4", "cla4", "add4l", "top4"] if part == "Part1_CLA" else
            ["inv", "invl", "nand2", "nand3", "nand4", "nand5", "aoi22", "pgbit", "xor2", "cla", "ldinv", "gate",
             "simd8", "base8"])
    for m in mags:
        cp(J("magic", m + ".mag"), os.path.join(base, "magic", "layout_files"))
    cp(J("magic", "SCN6M_DEEP.09.tech27"), os.path.join(base, "magic", "layout_files"))
    open(os.path.join(base, "magic", "layout_files", ".magicrc"), "w").write(MAGICRC)
    for f in glob.glob(J("shots", "MAG_*.png")) + glob.glob(J("shots", "FP_*.png")):
        n = os.path.basename(f)
        if sel(n) and not (part == "Part1_CLA" and "simd" in n):
            cp(f, os.path.join(base, "magic", "screenshots"))
    sticks = (["inv", "invl", "nand2", "nand3", "nand4", "nand5", "aoi22"]
              if part == "Part1_CLA" else ["inv", "nand2", "invl"])
    for s in sticks:
        cp(J("shots", "stick", f"STICK_{s}.png"), os.path.join(base, "stick_diagrams"))
    vfiles = (["cla4.v", "reg_cla4.v", "tb_cla4.v", "tb_reg_cla4.v", "tb_cla4.vcd", "tb_reg_cla4.vcd",
               "blocks.v", "top4.v", "tb_top4.v", "tb_top4.vcd"]
              if part == "Part1_CLA" else ["cla4.v", "simd8.v", "base8.v", "tb_simd8.v", "tb_simd8.vcd",
                                                           "blocks.v", "simd8_top.v", "tb_simd8_top.v", "tb_simd8_top.vcd"])
    for v in vfiles:
        cp(J("verilog", v), os.path.join(base, "verilog"))
    for f in glob.glob(J("shots", "P3_*.png")):
        n = os.path.basename(f)
        if ("simd8" in n) == (part == "Part2_SIMD"):
            cp(f, os.path.join(base, "verilog", "waveforms"))

fp = os.path.join(MID, "FPGA_Boolean")
for v in ("cla4.v", "simd8.v", "reg_cla4.v", "fpga_top.v", "boolean_top.v", "tb_fpga_top.v", "tb_fpga_top.vcd",
          "tb_boolean_top.v",
          "boolean_top.xdc", "build_boolean.tcl", "program_boolean.tcl"):
    cp(J("verilog", v), fp)
for root, _, files in os.walk(MID):
    if files:
        print(os.path.relpath(root, MID), len(files))

sys.path.insert(0, os.path.dirname(__file__))
import plotify
plotify.run(MID)
