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
    ("IT4_NL_tspc_cells", "iteration 4: spice/cells.cir (TSPC stages + two-finger inverter)", lambda: "\n\n".join(
        subckt(S("cells.cir"), c) for c in ("ts1", "ts2", "ts3", "inv2"))),
    ("IT4_NL_dff", "iteration 4: spice/dff.cir + tb_dff.cir", lambda: subckt(S("dff.cir"), "dff") + "\n\n" + tb(S("tb_dff.cir"))),
    ("IT4_NL_dff_char", "iteration 4: spice/tb_dff_setup_sweep.cir", lambda: tb(S("tb_dff_setup_sweep.cir"))),
    ("IT4_NL_top4", "iteration 4: spice/top4.cir", lambda: subckt(S("top4.cir"), "top4")),
    ("IT4_NL_top4_tb", "iteration 4: spice/tb_top_P1_Q6_full_pre.cir", lambda: tb(S("tb_top_P1_Q6_full_pre.cir"))),
    ("IT4_NL_post_dff", "iteration 4: post/dff_ext.cir (extracted)", lambda: tb(P("dff_ext.cir"))),
    ("IT4_NL_post_top4", "iteration 4: post/top4_ext.cir (extracted, first page)", lambda: tb(P("top4_ext.cir"))),
    ("IT4_NL_post_add4l", "iteration 4: post/add4l_ext.cir (extracted, first page)", lambda: tb(P("add4l_ext.cir"))),
]
MAXPAGES = {"IT4_NL_post_add4l": 1, "IT4_NL_post_top4": 1, "IT4_NL_post_dff": 2, "IT4_NL_dff_char": 1}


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
