import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import xgrab
from sim import crop, ROOT, SHOTS

MAG = os.path.join(ROOT, "magic")

# cell -> [(suffix, geometry, zoom box or None)]
# iteration 4: the new TSPC cells, the flip-flop and every re-routed block (iteration 2 leaf cells are unchanged)
VIEWS = {
    "ts1": [("", "900x900", None)], "ts2": [("", "900x900", None)], "ts3": [("", "900x900", None)],
    "inv2": [("", "1000x900", None)],
    "dff": [("", "1500x900", None)], "pgbit": [("", "1400x1000", None)], "xor2": [("", "1200x900", None)],
    "gate": [("", "1100x900", None)], "ldinv": [("", "700x900", None)],
}


def band_views(mod, zooms):
    """zooms: (suffix, list of band indices) - zoom boxes around those bands of clusters."""
    import json
    info = json.load(open(os.path.join(ROOT, "results", f"layout_{mod}.json")))
    ys = sorted(set(c[2] for c in info["clusters"]))
    v = [("", "1200x1250", None)]
    for name, idx in zooms:
        sel = [c for c in info["clusters"] if ys.index(c[2]) in idx]
        x0 = min(c[1] for c in sel) - 40
        x1 = max(c[1] + c[3] for c in sel) + 40
        y0 = min(c[2] for c in sel) - 40
        y1 = max(c[2] + c[4] for c in sel) + 40
        v.append((name, "1700x1000", (x0, y0, x1, y1)))
    return v


for _m, _z in (("cla", []), ("pg4", []), ("sum4", []), ("cla4", []), ("add4l", [("_zoom_sum_loads", [2])]),
               ("top4", [("_zoom_inregs", [0, 1]), ("_zoom_pg_cla", [2, 3]), ("_zoom_sum_outregs", [4, 5])]),
               ("simd8", [("_zoom_gate", [2, 3])]), ("base8", [])):
    VIEWS[_m] = band_views(_m, _z)


def shoot(cell, suffix, geom, box):
    title = f"MAGIC layout (iteration 4): {cell}{suffix}"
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
    out = os.path.join(SHOTS, f"IT4_MAG_{cell}{suffix}.png")
    if xgrab.grab(title, out):
        crop(out)
    p.kill()
    p.wait()


if __name__ == "__main__":
    for cell in sys.argv[1:] or VIEWS:
        for suffix, geom, box in VIEWS[cell]:
            shoot(cell, suffix, geom, box)
