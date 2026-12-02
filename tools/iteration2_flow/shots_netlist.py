import os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import xgrab
from sim import ROOT, SHOTS, crop

LINES = 56
TMP = os.path.join(ROOT, "scratch", "nl")
os.makedirs(TMP, exist_ok=True)


def subckt(path, name):
    txt = open(path).read()
    m = re.search(rf"^\.subckt {name} .*?^\.ends\s*$", txt, re.S | re.M)
    return m.group(0).rstrip()


def tb(path):
    return open(path).read().rstrip()


S = lambda *p: os.path.join(ROOT, "spice", *p)
P = lambda *p: os.path.join(ROOT, "post", *p)

JOBS = [
    ("NL_cells", "spice/cells (leaf subcircuits)", lambda: "\n\n".join(
        subckt(S("cells.cir"), c) for c in ("inv", "invl", "nand2", "nand3", "nand4", "nand5", "aoi22"))),
    ("NL_inv_sizing", "spice/tb_inv_sizing.cir", lambda: tb(S("tb_inv_sizing.cir"))),
    ("NL_dff", "spice/dff.cir + tb_dff.cir", lambda: subckt(S("dff.cir"), "dff") + "\n\n" + tb(S("tb_dff.cir"))),
    ("NL_dff_char", "spice/tb_dff_su_r.cir", lambda: tb(S("tb_dff_su_r.cir")) + "\n\n" + tb(S("tb_dff_ho_r.cir"))),
    ("NL_pg", "spice/pg4.cir + tb_pg_pre.cir", lambda: subckt(S("pg4.cir"), "pgbit") + "\n\n" +
     subckt(S("pg4.cir"), "pg4") + "\n\n" + tb(S("tb_pg_pre.cir"))),
    ("NL_cla", "spice/cla.cir + tb_cla_pre.cir", lambda: subckt(S("cla.cir"), "cla") + "\n\n" + tb(S("tb_cla_pre.cir"))),
    ("NL_sum", "spice/sum4.cir + tb_sum_pre.cir", lambda: subckt(S("sum4.cir"), "xor2") + "\n\n" +
     subckt(S("sum4.cir"), "sum4") + "\n\n" + tb(S("tb_sum_pre.cir"))),
    ("NL_adder", "spice/add4l.cir + tb_adder_pre.cir", lambda: subckt(S("add4l.cir"), "cla4") + "\n\n" + subckt(S("add4l.cir"), "ldinv") + "\n\n" +
     subckt(S("add4l.cir"), "add4l") + "\n\n" + tb(S("tb_adder_pre.cir"))),
    ("NL_critical", "spice/tb_critical.cir", lambda: tb(S("tb_critical.cir"))),
    ("NL_top4", "spice/top4.cir", lambda: subckt(S("top4.cir"), "top4")),
    ("NL_top4_tb", "spice/tb_top_P1_Q6_full_pre.cir", lambda: tb(S("tb_top_P1_Q6_full_pre.cir"))),
    ("NL_gate", "spice/gate.cir + tb_gate.cir", lambda: subckt(S("gate.cir"), "gate") + "\n\n" + tb(S("tb_gate.cir"))),
    ("NL_simd8", "spice/simd8.cir + base8.cir", lambda: subckt(S("simd8.cir"), "simd8") + "\n\n" +
     subckt(S("base8.cir"), "base8")),
    ("NL_simd8_tb", "spice/tb_simd8_tpd_m0.cir + tb_simd8_pow_m0.cir",
     lambda: tb(S("tb_simd8_tpd_m0.cir")) + "\n\n" + tb(S("tb_simd8_pow_m0.cir"))),
    ("NL_post_dff", "post/dff_ext.cir (extracted)", lambda: tb(P("dff_ext.cir"))),
    ("NL_post_tb", "post/tb_critical.cir", lambda: tb(P("tb_critical.cir"))),
    ("NL_post_add4l", "post/add4l_ext.cir (extracted, first page)", lambda: tb(P("add4l_ext.cir"))),
    ("NL_post_top4", "post/top4_ext.cir (extracted, first page)", lambda: tb(P("top4_ext.cir"))),
    ("NL_post_simd8", "post/simd8_ext.cir (extracted, first page)", lambda: tb(P("simd8_ext.cir"))),
    ("NL_post_gate", "post/gate_ext.cir (extracted)", lambda: tb(P("gate_ext.cir"))),
]
MAXPAGES = {"NL_post_add4l": 1, "NL_post_top4": 1, "NL_post_simd8": 1, "NL_post_dff": 2}


def wrap(text, width=128):
    out = []
    for l in text.splitlines():
        while len(l) > width:
            cut = l.rfind(" ", 0, width)
            cut = cut if cut > 20 else width
            out.append(l[:cut])
            l = "+" + l[cut:]
        out.append(l)
    return out


def shoot(tag, title, lines):
    pages = [lines[i:i + LINES] for i in range(0, len(lines), LINES)]
    pages = pages[:MAXPAGES.get(tag, 99)]
    files = []
    for k, page in enumerate(pages):
        f = os.path.join(TMP, f"{tag}_{k}.txt")
        open(f, "w").write("\n".join(page) + "\n")
        wt = f"{title}  [page {k + 1}/{len(pages)}]" if len(pages) > 1 else title
        p = subprocess.Popen(["xterm", "-T", wt, "-geometry", f"130x{LINES + 1}", "-fa", "DejaVu Sans Mono",
                              "-fs", "9", "-bg", "white", "-fg", "black", "-e",
                              f"cat '{f}'; printf '\\033[?25l'; sleep 30"])
        time.sleep(1.5)
        out = os.path.join(SHOTS, f"{tag}_{k}.png")
        if xgrab.grab(wt, out):
            crop(out)
            files.append(out)
        p.kill()
        p.wait()
    return files


if __name__ == "__main__":
    sel = sys.argv[1:]
    for tag, title, fn in JOBS:
        if sel and tag not in sel:
            continue
        try:
            shoot(tag, title, wrap(fn()))
        except FileNotFoundError as e:
            print("missing", tag, e)
