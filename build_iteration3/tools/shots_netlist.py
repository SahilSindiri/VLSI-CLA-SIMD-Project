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
    ("IT3_NL_cells", "iteration 3 domino cells (spice/pg4.cir, cla.cir)", lambda: "\n\n".join(
        [subckt(S("pg4.cir"), c) for c in ("dand2", "dao22", "keep", "invd", "invdx")] + [subckt(S("cla.cir"), "dc4")])),
    ("IT3_NL_pulse", "spice/pulse.cir (CK pulse generator)", lambda: "\n\n".join(
        subckt(S("pulse.cir"), c) for c in ("nand2c", "invc", "pulse"))),
    ("IT3_NL_pg", "spice/pg4.cir + tb_pg_pre.cir", lambda: subckt(S("pg4.cir"), "pgbit") + "\n\n" +
     subckt(S("pg4.cir"), "pg4") + "\n\n" + tb(S("tb_pg_pre.cir"))),
    ("IT3_NL_cla", "spice/cla.cir + tb_cla_pre.cir", lambda: subckt(S("cla.cir"), "cla") + "\n\n" + tb(S("tb_cla_pre.cir"))),
    ("IT3_NL_sum", "spice/sum4.cir + tb_sum_pre.cir", lambda: subckt(S("sum4.cir"), "sum4") + "\n\n" + tb(S("tb_sum_pre.cir"))),
    ("IT3_NL_adder", "spice/add4l.cir + tb_adder_pre.cir", lambda: subckt(S("add4l.cir"), "cla4") + "\n\n" +
     subckt(S("add4l.cir"), "add4l") + "\n\n" + tb(S("tb_adder_pre.cir"))),
    ("IT3_NL_critical", "spice/tb_critical.cir", lambda: tb(S("tb_critical.cir"))),
    ("IT3_NL_top4", "spice/top4.cir", lambda: subckt(S("top4.cir"), "top4")),
    ("IT3_NL_gate", "spice/gate.cir + tb_gate.cir", lambda: subckt(S("gate.cir"), "gate") + "\n\n" + tb(S("tb_gate.cir"))),
    ("IT3_NL_simd8", "spice/simd8.cir + base8.cir", lambda: subckt(S("simd8.cir"), "simd8") + "\n\n" +
     subckt(S("base8.cir"), "base8")),
    ("IT3_NL_post_add4l", "post/add4l_ext.cir (extracted, first page)", lambda: tb(P("add4l_ext.cir"))),
    ("IT3_NL_post_top4", "post/top4_ext.cir (extracted, first page)", lambda: tb(P("top4_ext.cir"))),
    ("IT3_NL_post_simd8", "post/simd8_ext.cir (extracted, first page)", lambda: tb(P("simd8_ext.cir"))),
]
MAXPAGES = {"IT3_NL_post_add4l": 1, "IT3_NL_post_top4": 1, "IT3_NL_post_simd8": 1, "IT3_NL_top4": 2, "IT3_NL_simd8": 2}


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
