import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import xgrab
from sim import crop, ROOT, SHOTS

MAG = os.path.join(ROOT, "magic")

# cell -> [(suffix, geometry, zoom box or None)]
VIEWS = {c: [("", "1100x900" if c in ("dao22", "dc3", "dc4", "nand5", "aoi22") else "900x900", None)]
         for c in ("inv", "invl", "nand2", "nand3", "nor2", "dand2", "dao22", "dc1", "dc2", "dc3", "dc4", "keep",
                   "invd", "invdx", "nand2c", "invc")}
VIEWS.update({"dff": [("", "1500x900", None)], "pgbit": [("", "1400x1000", None)], "gate": [("", "1100x900", None)],
              "ldinv": [("", "700x900", None)], "pulse": [("", "1400x1000", None)], "sum4": [("", "1400x1000", None)],
              "cla": [("", "1400x1100", None)]})


def zoom_views(mod, zooms):
    """zooms: (suffix, predicate on cluster name) - zoom boxes around the selected clusters."""
    import json
    info = json.load(open(os.path.join(ROOT, "results", f"layout_{mod}.json")))
    v = [("", "1200x1250", None)]
    for name, pred in zooms:
        sel = [c for c in info["clusters"] if pred(c[0])]
        x0 = min(c[1] for c in sel) - 40
        x1 = max(c[1] + c[3] for c in sel) + 40
        y0 = min(c[2] for c in sel) - 40
        y1 = max(c[2] + c[4] for c in sel) + 40
        v.append((name, "1700x1000", (x0, y0, x1, y1)))
    return v


for _m, _z in (("pg4", []), ("cla4", []),
               ("add4l", [("_zoom_sum_loads", lambda k: "_sm_" in k or k.startswith("ld"))]),
               ("top4", [("_zoom_inregs", lambda k: k in ("fa0", "fb0", "fa1", "fb1", "fci")),
                         ("_zoom_pulse_pg", lambda k: k in ("ad_pz", "ad_pg_b0", "ad_pg_b1")),
                         ("_zoom_cla", lambda k: "_cl_" in k),
                         ("_zoom_sum_outregs", lambda k: "_sm_" in k or k.startswith("ld") or k.startswith("fs") or k == "fc")]),
               ("simd8", [("_zoom_gate", lambda k: k == "g" or k.startswith("lo_sm") or k in ("ld0", "ld1", "ld2", "ld3"))]),
               ("base8", [])):
    VIEWS[_m] = zoom_views(_m, _z)


def shoot(cell, suffix, geom, box):
    title = f"MAGIC layout: {cell}{suffix}"
    cmds = [f"wm geometry .layout1 {geom}", f'wm title .layout1 "{title}"', "update",
            "select top cell", "expand" if suffix != "_blocks" else "unexpand", "view"]
    if box:
        cmds += [f"box {box[0]} {box[1]} {box[2]} {box[3]}", "findbox zoom"]
    cmds += ["select clear", "box 0 0 0 0", "update", "drc check", "drc catchup", "update"]
    p = subprocess.Popen(["magic", "-d", "X11", "-noconsole", "-T", "SCN6M_DEEP.09.tech27", cell],
                         cwd=MAG, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, text=True)
    p.stdin.write("\n".join(cmds) + "\n")
    p.stdin.flush()
    time.sleep(3)
    out = os.path.join(SHOTS, f"MAG_{cell}{suffix}.png")
    if xgrab.grab(title, out):
        crop(out)
    p.kill()
    p.wait()


if __name__ == "__main__":
    for cell in sys.argv[1:] or VIEWS:
        for suffix, geom, box in VIEWS[cell]:
            shoot(cell, suffix, geom, box)
