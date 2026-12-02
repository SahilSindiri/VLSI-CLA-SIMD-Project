"""Hierarchical assembly: adders and the full circuit are built from copies of the
small blocks (pgbit, xor2, dff, cla, gate, ldinv), each laid out once by mkblock.

A block exposes every port on its own metal3 channel track. At this level each port
is lifted by a metal4 stub to a metal5 track in a channel above the row of blocks;
nets between rows use metal6 verticals. Blocks in a row are 14 lambda apart and their
VDD/GND rails are bridged in metal1.
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import cells, design, mkblock

ROOT = mkblock.ROOT
MAG = mkblock.MAG
BLOCKS = ("dff", "pgbit", "xor2", "cla", "gate", "ldinv")
GAP = 14
T5W, T5P = 5, 12
COL6 = 16
ROWS = {
    "pg4": [["b"]],
    "sum4": [["x"]],
    "cla4": [["pg"], ["cl"], ["sm"]],
    "add4l": [["ad_pg"], ["ad_cl"], ["ad_sm", "ld"]],
    "top4": [["fa0", "fb0", "fa1", "fb1", "fci"], ["fa2", "fb2", "fa3", "fb3"], ["ad_pg"], ["ad_cl"],
             ["ad_sm", "ld"], ["fs", "fc"]],
    "simd8": [["lo_pg"], ["lo_cl"], ["lo_sm", "ld0", "ld1", "ld2", "ld3", "g"],
              ["hi_pg"], ["hi_cl"], ["hi_sm", "ld4", "ld5", "ld6", "ld7"]],
    "base8": [["lo_pg"], ["lo_cl"], ["lo_sm", "ld0", "ld1", "ld2", "ld3"],
              ["hi_pg"], ["hi_cl"], ["hi_sm", "ld4", "ld5", "ld6", "ld7"]],
}
LABEL_ALL = ("top4",)


def flatten_blocks(mod, prefix="", netmap=None):
    ps, insts = design.M[mod]
    netmap = netmap or {p: p for p in ps}
    for t, name, nets in insts:
        full = [netmap.get(n, f"{prefix}{n}") for n in nets]
        if t in BLOCKS:
            yield t, prefix + name, full
        else:
            yield from flatten_blocks(t, f"{prefix}{name}_", dict(zip(design.M[t][0], full)))


def info(b):
    return json.load(open(os.path.join(ROOT, "results", f"layout_{b}.json")))


def plan(mod):
    insts = list(flatten_blocks(mod))
    ports = design.M[mod][0]
    spec = ROWS[mod]
    rows = [[] for _ in spec]
    for inst in insts:
        r = next(i for i, pre in enumerate(spec) if any(inst[1].startswith(p) for p in pre))
        rows[r].append(inst)
    I = {b: info(b) for b in BLOCKS}

    place, pins, widths, rowh = [], {}, [], []
    for r, row in enumerate(rows):
        x = 0
        for t, name, nets in row:
            place.append((t, name, x, r))
            for p, net in zip(design.M[t][0], nets):
                if p in I[t]["ports"]:
                    px, py = I[t]["ports"][p]
                    pins.setdefault(net, []).append((x + px, py, r))
            x += I[t]["w"] + GAP
        widths.append(x - GAP)
        rowh.append(max(I[t]["h"] for t, _, _ in row))
    rowW = max(widths)

    nets = [n for n in pins if len(pins[n]) > 1 or n in ports]
    glob = [n for n in nets if len(set(r for _, _, r in pins[n])) > 1]
    col, used = {}, []
    for n in sorted(glob, key=lambda n: sorted(x for x, _, _ in pins[n])[len(pins[n]) // 2]):
        want = sorted(x for x, _, _ in pins[n])[len(pins[n]) // 2]
        nrows = set(r for _, _, r in pins[n])
        blocked = [x for m in pins for x, _, r in pins[m] if r in nrows]
        c = min((c for c in range(0, rowW + 1200) if all(abs(c - u) >= COL6 for u in used)
                 and all(c >= x + 10 or c + 12 <= x for x in blocked)),
                key=lambda c: abs(c - want))
        col[n] = c
        used.append(c)

    span = {}
    for n in nets:
        rs = set(r for _, _, r in pins[n])
        for r in rs:
            xs = [x for x, _, rr in pins[n] if rr == r] + ([col[n] - 1] if n in col else [])
            xe = max(xs) + (8 if n in col and col[n] - 1 == max(xs) else T5W)
            span[(n, r)] = (min(xs), xe + (12 if n in ports and r == min(rs) else 0))
    ybase, assign, ntr = [], {}, []
    y = 0
    for r in range(len(rows)):
        k, a = mkblock.left_edge([(lo, hi, n) for (n, rr), (lo, hi) in span.items() if rr == r])
        for n, i in a.items():
            assign[(n, r)] = i
        ybase.append(y)
        ntr.append(k)
        y += rowh[r] + 10 + T5P * k + 10
    height = y - 10
    ty = lambda n, r: ybase[r] + rowh[r] + 10 + T5P * assign[(n, r)]
    return dict(insts=insts, ports=ports, rows=rows, place=place, pins=pins, nets=nets, col=col, span=span,
                ybase=ybase, ntr=ntr, rowh=rowh, height=height, rowW=rowW, widths=widths, ty=ty)


def build(mod):
    P = plan(mod)
    place, pins, nets, col, span, ybase, ty = (P["place"], P["pins"], P["nets"], P["col"], P["span"],
                                               P["ybase"], P["ty"])
    ports = P["ports"]
    I = {b: info(b) for b in BLOCKS}
    tcl = [f"load {mod} -force", "select top cell", "erase *", "box 0 0 0 0"]
    for t, name, x, r in place:
        tcl += [f"box {x} {ybase[r]} {x} {ybase[r]}", f"getcell {t}"]
    paint = []
    for r, row in enumerate(P["rows"]):
        x = 0
        for t, name, nets_ in row[:-1]:
            x += I[t]["w"]
            b = ybase[r]
            paint += [("metal1", x, b, x + GAP, b + 6), ("metal1", x, b + cells.H - 6, x + GAP, b + cells.H)]
            x += GAP
    for (n, r), (lo, hi) in span.items():
        y0 = ty(n, r)
        paint.append(("metal5", lo, y0, hi, y0 + T5W))
        for px, py, rr in pins[n]:
            if rr == r:
                yb = ybase[r] + py
                paint.append(("m4contact", px, yb, px + 5, yb + 5))
                paint.append(("metal4", px + 1, yb, px + 4, y0 + 1))
                paint.append(("m5contact", px, y0, px + 5, y0 + 5))
        if n in col:
            c = col[n]
            paint.append(("m6contact", c - 1, y0 - 2, c + 7, y0 + 6))
    for n, c in col.items():
        ys = [ty(n, r) for r in set(r for _, _, r in pins[n])]
        paint.append(("metal6", c, min(ys) - 2, c + 6, max(ys) + 6))
    if len(P["rows"]) > 1:
        for r in range(len(P["rows"])):
            b = ybase[r]
            paint += [("metal1", -8, b, 4, b + 6), ("m2contact", -8, b + 1, -3, b + 6),
                      ("metal2", -30, b + 1, -3, b + 6), ("metal1", -20, b + cells.H - 6, 4, b + cells.H)]
        paint += [("metal2", -30, 1, -25, ybase[-1] + 6), ("metal1", -20, cells.H - 6, -14, ybase[-1] + cells.H)]
    for layer in ("metal1", "metal2", "m2contact", "metal4", "m4contact", "metal5", "m5contact",
                  "metal6", "m6contact"):
        for l, x1, y1, x2, y2 in paint:
            if l == layer:
                tcl += [f"box {x1} {y1} {x2} {y2}", f"paint {l}"]
    if mod in LABEL_ALL:
        for n in nets:
            if n not in ports:
                r = min(r for _, _, r in pins[n])
                lx = span[(n, r)][0] + 2
                tcl += [f"box {lx} {ty(n, r) + 2} {lx} {ty(n, r) + 2}", f"label {n} c metal5"]
    for n in ports:
        r = min(r for _, _, r in pins[n])
        lx = span[(n, r)][1] - 6
        tcl += [f"box {lx} {ty(n, r) + 2} {lx} {ty(n, r) + 2}", f"label {n} c metal5", "port make"]
    tcl += [f"box 0 {cells.H - 5} 4 {cells.H - 1}", "paint metal1", f"box 2 {cells.H - 3} 2 {cells.H - 3}",
            "label vdd c metal1", "port make",
            "box 0 1 4 5", "paint metal1", "box 2 3 2 3", "label gnd c metal1", "port make"]
    tcl += [f"save {mod}", "select top cell", "expand",
            "drc check", "drc catchup", f'puts "DRCCOUNT {mod} [drc listall count total]"',
            "extract all", "ext2spice format ngspice", "ext2spice scale off",
            "ext2spice cthresh 0", "ext2spice rthresh 0", "ext2spice hierarchy off",
            "ext2spice subcircuits descend off", "ext2spice", "quit -noprompt"]
    for ext in (".mag", ".ext", ".spice"):
        if os.path.exists(os.path.join(MAG, mod + ext)):
            os.remove(os.path.join(MAG, mod + ext))
    path = os.path.join(MAG, f"mk_{mod}.tcl")
    open(path, "w").write("\n".join(tcl) + "\n")
    out = subprocess.run(["magic", "-dnull", "-noconsole", "-T", "SCN6M_DEEP.09.tech27", path],
                         cwd=MAG, capture_output=True, text=True)
    drc = [l for l in out.stdout.splitlines() if "DRCCOUNT" in l]
    mkblock.postprocess(mod)
    w = P["rowW"]
    print(f"{mod}: blocks={len(place)} rows={len(P['rows'])} {w}L x {P['height']}L "
          f"({w * .09:.1f} x {P['height'] * .09:.1f} um) tracks/row={P['ntr']} nets={len(nets)} "
          f"m6cols={len(col)} {drc}")
    js = dict(cells=len(list(design.flatten(mod))), blocks=len(place), w=w, h=P["height"], tracks=P["ntr"],
              widths=P["widths"], ybase=ybase, rowh=P["rowh"], nets=len(nets), cols=len(col),
              rows=[[name for _, name, _ in row] for row in P["rows"]],
              place=[[t, name, x, r] for t, name, x, r in place])
    json.dump(js, open(os.path.join(ROOT, "results", f"layout_{mod}.json"), "w"))
    return js


if __name__ == "__main__":
    for m in sys.argv[1:]:
        build(m)
