"""Row-based placement + channel routing of a module into a Magic layout.

Cells of the flattened module are abutted left-to-right in one row (shared
VDD/GND rails). Every pin is a metal2 via; it is lifted by a vertical metal2
stub into the routing channel above the row, where each net owns a horizontal
metal3 track (tracks are packed with the left-edge algorithm).
"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import cells, design

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MAG = os.path.join(ROOT, "magic")
TRACK0, TPITCH, TW = cells.H + 12, 9, 5


ROWS = {
    "cla4": [["pg"], ["cl"], ["sm"]],
    "add4l": [["ad_pg"], ["ad_cl"], ["ad_sm", "ld"]],
    "top4": [["fa0", "fb0", "fa1", "fb1", "fci"], ["fa2", "fb2", "fa3", "fb3"], ["ad_pg"], ["ad_cl"],
             ["ad_sm", "ld"], ["fs", "fc"]],
    "simd8": [["lo_pg"], ["lo_cl"], ["lo_sm", "ld0", "ld1", "ld2", "ld3", "mi", "gn", "gi"],
              ["hi_pg"], ["hi_cl"], ["hi_sm", "ld4", "ld5", "ld6", "ld7"]],
    "base8": [["lo_pg"], ["lo_cl"], ["lo_sm", "ld0", "ld1", "ld2", "ld3"],
              ["hi_pg"], ["hi_cl"], ["hi_sm", "ld4", "ld5", "ld6", "ld7"]],
}
COLPITCH = 12
LABEL_ALL = ("top4",)


def left_edge(iv):
    tracks, assign = [], {}
    for lo, hi, n in sorted(iv):
        for i, end in enumerate(tracks):
            if end + 6 <= lo:
                tracks[i] = hi
                assign[n] = i
                break
        else:
            tracks.append(hi)
            assign[n] = len(tracks) - 1
    return len(tracks), assign


def plan(mod):
    """Placement and routing of a module (no Magic involved)."""
    insts = list(design.flatten(mod))
    ports = design.M[mod][0]
    spec = ROWS.get(mod, [[""]])
    rows = [[] for _ in spec]
    for inst in insts:
        r = next(i for i, pre in enumerate(spec) if any(inst[1].startswith(p) for p in pre))
        rows[r].append(inst)

    place, pins = [], {}
    widths = []
    for r, row in enumerate(rows):
        x = 0
        for t, name, nets in row:
            place.append((t, x, r))
            for net, px in zip(nets, cells.pin_x(t)):
                pins.setdefault(net, []).append((x + px, r))
            x += cells.width(t)
        widths.append(x)
    rowW = max(widths)

    nets = [n for n in pins if len(pins[n]) > 1 or n in ports]
    glob = [n for n in nets if len(set(r for _, r in pins[n])) > 1]
    col, used = {}, []
    for n in sorted(glob, key=lambda n: sorted(x for x, _ in pins[n])[len(pins[n]) // 2]):
        want = sorted(x for x, _ in pins[n])[len(pins[n]) // 2]
        nrows = set(r for _, r in pins[n])
        blocked = [vx for m in pins for vx, r in pins[m] if r in nrows]
        c = min((c for c in range(0, rowW + 800) if all(abs(c - u) >= COLPITCH for u in used)
                 and all(c >= vx + 6 or c + 6 <= vx for vx in blocked)),
                key=lambda c: abs(c - want))
        col[n] = c
        used.append(c)

    span = {}
    for n in nets:
        for r in set(r for _, r in pins[n]) | ({min(r for _, r in pins[n])} if n in ports else set()):
            xs = [x for x, rr in pins[n] if rr == r]
            if n in col:
                xs = xs + [col[n]]
            span[(n, r)] = (min(xs), max(xs) + TW + (12 if n in ports and r == min(rr for _, rr in pins[n]) else 0))
    ntr, assign, ybase = [], {}, []
    y = 0
    for r in range(len(rows)):
        k, a = left_edge([(lo, hi, n) for (n, rr), (lo, hi) in span.items() if rr == r])
        for n, i in a.items():
            assign[(n, r)] = i
        ybase.append(y)
        ntr.append(k)
        y += TRACK0 + TPITCH * k + 8
    height = y - 8
    ty = lambda n, r: ybase[r] + TRACK0 + TPITCH * assign[(n, r)]
    return dict(insts=insts, ports=ports, rows=rows, place=place, pins=pins, nets=nets, col=col,
                span=span, assign=assign, ybase=ybase, ntr=ntr, height=height, rowW=rowW,
                widths=widths, ty=ty)


def build(mod):
    P = plan(mod)
    insts, ports, rows, place, pins, nets = P["insts"], P["ports"], P["rows"], P["place"], P["pins"], P["nets"]
    col, span, ybase, ntr, height, rowW, widths, ty = (P["col"], P["span"], P["ybase"], P["ntr"],
                                                        P["height"], P["rowW"], P["widths"], P["ty"])

    tcl = [f"load {mod} -force", "select top cell", "erase *", "box 0 0 0 0"]
    for t, px, r in place:
        tcl += [f"box {px} {ybase[r]} {px} {ybase[r]}", f"getcell {t}"]
    paint = []
    for (n, r), (lo, hi) in span.items():
        y0 = ty(n, r)
        paint.append(("metal3", lo, y0, hi, y0 + TW))
        for vx, rr in pins[n]:
            if rr == r:
                paint.append(("metal2", vx + 1, ybase[r] + cells.Y_PIN, vx + 4, y0 + 1))
                paint.append(("m3contact", vx, y0, vx + 5, y0 + 5))
        if n in col:
            paint.append(("m4contact", col[n], y0, col[n] + 5, y0 + 5))
    for n, c in col.items():
        ys = [ty(n, r) for r in set(r for _, r in pins[n])]
        paint.append(("metal4", c + 1, min(ys), c + 4, max(ys) + 5))
    if len(rows) > 1:
        for r in range(len(rows)):
            b = ybase[r]
            paint += [("metal1", -8, b, 4, b + 6), ("m2contact", -8, b + 1, -3, b + 6),
                      ("metal2", -30, b + 1, -3, b + 6), ("metal1", -20, b + cells.H - 6, 4, b + cells.H)]
        paint += [("metal2", -30, 1, -25, ybase[-1] + 6), ("metal1", -20, cells.H - 6, -14, ybase[-1] + cells.H)]
    for layer in ("metal1", "metal2", "m2contact", "metal3", "m3contact", "metal4", "m4contact"):
        for l, x1, y1, x2, y2 in paint:
            if l == layer:
                tcl += [f"box {x1} {y1} {x2} {y2}", f"paint {l}"]
    if mod in LABEL_ALL:
        for n in nets:
            if n in ports:
                continue
            r = min(r for _, r in pins[n])
            y0 = ty(n, r)
            lx = span[(n, r)][0] + 2
            tcl += [f"box {lx} {y0 + 2} {lx} {y0 + 2}", f"label {n} c metal3"]
    for n in ports:
        r = min(r for _, r in pins[n])
        y0 = ty(n, r)
        lx = span[(n, r)][1] - 6
        tcl += [f"box {lx} {y0 + 2} {lx} {y0 + 2}", f"label {n} c metal3", "port make"]
    tcl += [f"box 0 {cells.H - 5} 4 {cells.H - 1}", "paint metal1", f"box 2 {cells.H - 3} 2 {cells.H - 3}",
            "label vdd c metal1", "port make",
            "box 0 1 4 5", "paint metal1", "box 2 3 2 3", "label gnd c metal1", "port make"]
    tracks = ntr
    tcl += [f"save {mod}", "select top cell", "expand",
            "drc check", "drc catchup", f'puts "DRCCOUNT {mod} [drc listall count total]"',
            "extract all", "ext2spice format ngspice", "ext2spice scale off",
            "ext2spice cthresh 0", "ext2spice rthresh 0", "ext2spice hierarchy off", "ext2spice subcircuits descend off", "ext2spice", "quit -noprompt"]
    for ext in (".mag", ".ext", ".spice"):
        if os.path.exists(os.path.join(MAG, mod + ext)):
            os.remove(os.path.join(MAG, mod + ext))
    path = os.path.join(MAG, f"mk_{mod}.tcl")
    open(path, "w").write("\n".join(tcl) + "\n")
    out = subprocess.run(["magic", "-dnull", "-noconsole", "-T", "SCN6M_DEEP.09.tech27", path],
                         cwd=MAG, capture_output=True, text=True)
    drc = [l for l in out.stdout.splitlines() if "DRCCOUNT" in l]
    h = height
    print(f"{mod}: cells={len(insts)} rows={len(rows)} {rowW}L x {h}L ({rowW * .09:.1f} x {h * .09:.1f} um) "
          f"tracks/row={tracks} rowW={widths} nets={len(nets)} cols={len(col)} {drc}")
    postprocess(mod)
    portpts = {}
    for n in ports:
        if (n, min(r for _, r in pins[n])) in span:
            r0 = min(r for _, r in pins[n])
            portpts[n] = [max(x for x, rr in pins[n] if rr == r0) + 9, ty(n, r0)]
    info = dict(cells=len(insts), w=rowW, h=h, tracks=tracks, widths=widths, ybase=ybase, nets=len(nets),
                ports=portpts,
                cols=len(col), rows=[[n for _, n, _ in row] for row in rows])
    import json
    json.dump(info, open(os.path.join(ROOT, "results", f"layout_{mod}.json"), "w"))
    return info


def postprocess(mod):
    src = open(os.path.join(MAG, f"{mod}.spice")).read()
    lines = [l for l in src.splitlines() if l.strip() and not l.startswith("*")]
    txt = "\n".join(lines) + "\n"
    txt = re.sub(r" nfet ", " CMOSN ", txt)
    txt = re.sub(r" pfet ", " CMOSP ", txt)
    open(os.path.join(ROOT, "post", f"{mod}_ext.cir"), "w").write(txt)


if __name__ == "__main__":
    for m in sys.argv[1:]:
        build(m)
