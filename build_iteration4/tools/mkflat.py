"""Cluster placement + point-to-point maze routing (hand-layout style).

Cells of one function (a flip-flop, one PG bit, the carry of one bit, ...) are grouped in a
small cluster of short rows; clusters are arranged in bands along the data flow. Every net,
VDD and GND included, is then drawn as a direct Manhattan wire on a 10-lambda grid:
metal1 between cells, metal2/metal3 over them, metal4 only where the others are full.
"""
import heapq, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import cells, design

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MAG = os.path.join(ROOT, "magic")
P = 10
OFF = 8
ROWGAP = 38
CGAP, BGAP = 60, 60
MAXW = 270
SP = {1: 3, 2: 4, 3: 4, 4: 4}
LAYER = {1: "metal1", 2: "metal2", 3: "metal3", 4: "metal4"}
VIA = {1: "m2contact", 2: "m3contact", 3: "m4contact"}
HPREF = {1: True, 2: False, 3: True, 4: False}

# Iteration 4 (speed-oriented layout): the routing cost of a 10-lambda step on each layer is proportional
# to the capacitance per unit length that MAGIC extracts for a 3-lambda wire (SCN6M_DEEP.09 extraction
# rules, aF/lambda: areacap*3 + perimc*2):  metal1 0.3159*3 + 1.002*2 = 2.95, metal2 0.1539*3 + 5.22*2 =
# 10.9, metal3 0.1053*3 + 0.231*2 = 0.78, metal4 0.0648*3 + 0.361*2 = 0.92.  Normalised to metal3 = 1.
# Iteration 2 used cost 1 (preferred direction) / 3 (other direction) on every layer.
CAPW = {1: 3.8, 2: 14.0, 3: 1.0, 4: 1.2}
SPEED = os.environ.get("IT4_SPEED", "1") == "1"
VIACOST = 2 if SPEED else 4

BANDS = {
    "top4": [["fa0", "fb0", "fa1", "fb1", "fci"], ["fa2", "fb2", "fa3", "fb3"], ["ad_pg"], ["ad_cl"],
             ["ad_sm", "ld"], ["fs", "fc"]],
    "cla4": [["pg"], ["cl"], ["sm"]],
    "add4l": [["ad_pg"], ["ad_cl"], ["ad_sm", "ld"]],
    "simd8": [["lo_pg"], ["lo_cl"], ["lo_sm", "ld0", "ld1", "ld2", "ld3", "g"],
              ["hi_pg"], ["hi_cl"], ["hi_sm", "ld4", "ld5", "ld6", "ld7"]],
    "base8": [["lo_pg"], ["lo_cl"], ["lo_sm", "ld0", "ld1", "ld2", "ld3"],
              ["hi_pg"], ["hi_cl"], ["hi_sm", "ld4", "ld5", "ld6", "ld7"]],
}
CLUSTER_DEPTH = {"dff": 0, "pgbit": 0, "xor2": 0, "cla": 1, "gate": 0, "ldinv": 0, "pg4": 1, "sum4": 1}


def up(v, m=P):
    return -(-v // m) * m


def cluster_key(mod, path):
    parts = path.split("_")
    if mod in ("cla",):
        return {"t1": "c1", "o1": "c1", "t2": "c2", "o2": "c2", "t3": "c3", "o3": "c3"}.get(parts[0][:2], "c4")
    if mod in BANDS:
        if "cl" in parts:
            i = parts.index("cl")
            tail = parts[i + 1]
            return "_".join(parts[:i + 1]) + "_" + {"t1": "c1", "o1": "c1", "t2": "c2", "o2": "c2", "t3": "c3",
                                                    "o3": "c3"}.get(tail[:2], "c4")
        return "_".join(parts[:-1])
    return "_".join(parts[:CLUSTER_DEPTH.get(mod, 0)]) or mod


ONE_ROW = ("ts1", "ts2", "ts3", "inv2")      # the TSPC flip-flop stays one row high (iteration 4)


def split_rows(items, maxw=None):
    maxw = maxw or MAXW
    if all(t in ONE_ROW for t, _, _ in items):
        return [items]
    rows, cur, w = [], [], 0
    for it in items:
        cw = up(cells.width(it[0]))
        if cur and w + cw > maxw:
            rows.append(cur)
            cur, w = [], 0
        cur.append(it)
        w += cw
    if cur:
        rows.append(cur)
    if maxw == MAXW and len(rows) == 1 and len(items) >= 4 and sum(up(cells.width(t)) for t, _, _ in items) > 150:
        h = (len(items) + 1) // 2
        rows = [items[:h], items[h:]]
    return rows


# Iteration 4 floorplans: bands of column-aligned slots (bit slices). A slot lists the clusters placed
# side by side; column j has the width of its widest slot, so bit i of every band sits in one column.
FP = {}
FP_MAXW = {}


def place_columns(mod, clusters, spec, maxw):
    lay = {}
    for band in spec:
        for slot in band:
            for k in slot:
                lay[k] = split_rows(clusters[k], maxw.get(k.split("_")[-1][:1], maxw.get("*")))
    cw = lambda k: max(sum(up(cells.width(t)) for t, _, _ in row) for row in lay[k])
    chh = lambda k: len(lay[k]) * cells.H + (len(lay[k]) - 1) * ROWGAP
    ncol = max(len(b) for b in spec)
    colw = [max((sum(cw(k) for k in b[j]) + CGAP * (len(b[j]) - 1)) if j < len(b) and b[j] else 0 for b in spec)
            for j in range(ncol)]
    cells_, rows_info, cl_boxes = [], [], []
    y = 0
    for band in spec:
        bh = 0
        for j, slot in enumerate(band):
            x = sum(colw[:j]) + CGAP * j
            for k in slot:
                for ri, row in enumerate(lay[k]):
                    yb = y + ri * (cells.H + ROWGAP)
                    xx = x
                    for t, name, nets in row:
                        cells_.append((t, name, nets, xx, yb))
                        xx += up(cells.width(t))
                    rows_info.append((x, xx, yb))
                cl_boxes.append((k, x, y, cw(k), chh(k)))
                bh = max(bh, chh(k))
                x += cw(k) + CGAP
        y += up(bh) + BGAP
    missing = set(clusters) - {k for b in spec for s_ in b for k in s_}
    assert not missing, missing
    return cells_, rows_info, cl_boxes


def place(mod):
    insts = list(design.flatten(mod))
    if mod in FP:
        clusters = {}
        for inst in insts:
            clusters.setdefault(cluster_key(mod, inst[1]), []).append(inst)
        return place_columns(mod, clusters, FP[mod], FP_MAXW.get(mod, {"*": MAXW}))
    clusters, order = {}, []
    for inst in insts:
        k = cluster_key(mod, inst[1])
        if k not in clusters:
            clusters[k] = []
            order.append(k)
        clusters[k].append(inst)
    if mod in BANDS:
        bands = [[] for _ in BANDS[mod]]
        for k in order:
            exact = [bi for bi, pre in enumerate(BANDS[mod]) if k in pre or k.split("_")[0] in pre]
            bi = exact[0] if exact else next(bi for bi, pre in enumerate(BANDS[mod]) if any(k.startswith(p) for p in pre))
            bands[bi].append(k)
    elif mod == "cla":
        bands = [order[:2], order[2:]]
    else:
        bands = [order]
    cells_, rows_info, cl_boxes = [], [], []
    y = 0
    for band in bands:
        x, bh = 0, 0
        for k in band:
            rows = split_rows(clusters[k])
            cw = 0
            for ri, row in enumerate(rows):
                yb = y + ri * (cells.H + ROWGAP)
                xx = x
                for t, name, nets in row:
                    cells_.append((t, name, nets, xx, yb))
                    xx += up(cells.width(t))
                rows_info.append((x, xx, yb))
                cw = max(cw, xx - x)
            ch = len(rows) * cells.H + (len(rows) - 1) * ROWGAP
            cl_boxes.append((k, x, y, cw, ch))
            x += cw + CGAP
            bh = max(bh, ch)
        y += up(bh) + BGAP
    return cells_, rows_info, cl_boxes


class Grid:
    def __init__(self, x0, y0, x1, y1):
        self.i0, self.j0 = (x0 - OFF) // P, (y0 - OFF) // P
        self.ni, self.nj = (x1 - x0) // P + 2, (y1 - y0) // P + 2
        self.node = {L: {} for L in SP}
        self.edge = {L: {} for L in SP}

    def xy(self, i, j):
        return OFF + P * i, OFF + P * j

    def ij(self, x, y):
        return (x - OFF) // P, (y - OFF) // P

    def inside(self, i, j):
        return self.i0 <= i < self.i0 + self.ni and self.j0 <= j < self.j0 + self.nj

    def mark(self, L, rect, owner):
        x1, y1, x2, y2 = rect
        s = SP[L]
        ia, ib = (x1 - s - 5 - OFF) // P, (x2 + s - OFF) // P + 1
        ja, jb = (y1 - s - 5 - OFF) // P, (y2 + s - OFF) // P + 1
        for i in range(ia, ib + 1):
            for j in range(ja, jb + 1):
                x, y = self.xy(i, j)
                if x + 5 + s > x1 and x - s < x2 and y + 5 + s > y1 and y - s < y2:
                    self._set(self.node[L], (i, j), owner)
                if x + 14 + s > x1 and x + 1 - s < x2 and y + 4 + s > y1 and y + 1 - s < y2:
                    self._set(self.edge[L], (i, j, 0), owner)
                if x + 4 + s > x1 and x + 1 - s < x2 and y + 14 + s > y1 and y + 1 - s < y2:
                    self._set(self.edge[L], (i, j, 1), owner)

    @staticmethod
    def _set(d, k, owner):
        cur = d.get(k)
        if cur is None:
            d[k] = owner
        elif cur != owner:
            d[k] = "#"

    def free_node(self, L, i, j, net):
        o = self.node[L].get((i, j))
        return o is None or o == net

    def free_edge(self, L, i, j, d, net):
        o = self.edge[L].get((i, j, d))
        return o is None or o == net


def route_net(G, net, pins, used, pinnodes=frozenset()):
    """pins: list of (i, j). Returns list of path segments [(L, i, j), ...]."""
    tree = {(2, pins[0][0], pins[0][1]), (1, pins[0][0], pins[0][1])}
    paths = []
    rest = sorted(pins[1:], key=lambda p: abs(p[0] - pins[0][0]) + abs(p[1] - pins[0][1]))
    for pi, pj in rest:
        if (2, pi, pj) in tree:
            continue
        tgt = {(L, i, j) for L, i, j in tree}
        ti = [i for _, i, _ in tree]
        tj = [j for _, _, j in tree]
        hk = min(CAPW.values()) if SPEED else 1
        h = lambda i, j: hk * max(0, min(abs(i - a) + abs(j - b) for a, b in zip(ti[:40], tj[:40])))
        start = (2, pi, pj, True)
        dist = {start: 0}
        prev = {}
        pq = [(h(pi, pj), 0, start)]
        found = None
        while pq:
            f, g, st = heapq.heappop(pq)
            if g > dist.get(st, 1e18):
                continue
            L, i, j, wasvia = st
            if (L, i, j) in tgt and not wasvia and st != start:
                found = st
                break
            moves = []
            for di, dj, d in ((1, 0, 0), (-1, 0, 0), (0, 1, 1), (0, -1, 1)):
                ni_, nj_ = i + di, j + dj
                if not G.inside(ni_, nj_):
                    continue
                ek = (min(i, ni_), min(j, nj_), d)
                if not G.free_edge(L, *ek, net) or not G.free_node(L, ni_, nj_, net):
                    continue
                if used["e"].get((L,) + ek, net) != net or used["n"].get((L, ni_, nj_), net) != net:
                    continue
                if SPEED:
                    c = CAPW[L] * (1 if (d == 0) == HPREF[L] else 2)
                else:
                    c = 1 if (d == 0) == HPREF[L] else 3
                moves.append(((L, ni_, nj_, False), c))
            if not wasvia and (i, j) not in pinnodes:
                for nl in (L - 1, L + 1):
                    if nl < 1 or nl > 4:
                        continue
                    if not G.free_node(nl, i, j, net) or used["n"].get((nl, i, j), net) != net:
                        continue
                    # vias are stored per layer pair, so a stack (m2-m3 + m3-m4) at one point keeps both;
                    # a via of another net at this point blocks it
                    if any(used["v"].get((i, j, lv), net) != net for lv in (1, 2, 3)):
                        continue
                    moves.append(((nl, i, j, True), VIACOST))
            for ns, c in moves:
                ng = g + c
                if ng < dist.get(ns, 1e18):
                    dist[ns] = ng
                    prev[ns] = st
                    heapq.heappush(pq, (ng + h(ns[1], ns[2]), ng, ns))
        if not found:
            return None
        seg = [found]
        while seg[-1] != start:
            seg.append(prev[seg[-1]])
        seg = [(L, i, j) for L, i, j, _ in reversed(seg)]
        for a, b in zip(seg, seg[1:]):
            if a[0] == b[0]:
                d = 0 if a[2] == b[2] else 1
                used["e"][(a[0], min(a[1], b[1]), min(a[2], b[2]), d)] = net
            else:
                used["v"][(a[1], a[2], min(a[0], b[0]))] = net
            used["n"][a] = net
            used["n"][b] = net
        for s in seg:
            tree.add(s)
        paths.append(seg)
    return paths


def plan(mod):
    ports = design.M[mod][0]
    placed, rows, boxes = place(mod)
    W = max(x + w for _, x, _, w, _ in boxes)
    Hh = max(y + h for _, _, y, _, h in boxes)
    G = Grid(-80, -60, W + 80, Hh + 60)
    pins = {}
    for t, name, nets, x, y in placed:
        rr, _ = cells.rects(t)
        for l, x1, y1, x2, y2 in rr:
            box = (x + x1, y + y1, x + x2, y + y2)
            if l in ("metal1", "ndcontact", "pdcontact", "polycontact", "psubstratepcontact", "nsubstratencontact"):
                G.mark(1, box, "#")
            elif l == "metal2":
                G.mark(2, box, "#")
            elif l == "m2contact" and y1 != cells.Y_PIN:
                G.mark(1, box, "#")
                G.mark(2, box, "#")
        for p, net, px in zip(cells.ports(t), nets, cells.pin_x(t)):
            i, j = G.ij(x + px, y + cells.Y_PIN)
            G.mark(2, (x + px, y + cells.Y_PIN, x + px + 5, y + cells.Y_PIN + 5), net)
            G.node[1][(i, j)] = net
            pins.setdefault(net, []).append((i, j))
    extra = []
    for x0, x1, yb in rows:
        gx = x0 - 12
        extra += [("metal1", gx, yb - 2, x0 + 4, yb + 6), ("m2contact", gx, yb - 2, gx + 5, yb + 3),
                  ("metal1", gx, yb + cells.H - 6, x0 + 4, yb + cells.H + 1),
                  ("m2contact", gx, yb + cells.H - 4, gx + 5, yb + cells.H + 1)]
        G.mark(1, (gx, yb - 2, x0 + 4, yb + 6), "gnd")
        G.mark(1, (gx, yb + cells.H - 6, x0 + 4, yb + cells.H + 1), "vdd")
        G.mark(2, (gx, yb - 2, gx + 5, yb + 3), "gnd")
        G.mark(2, (gx, yb + cells.H - 4, gx + 5, yb + cells.H + 1), "vdd")
        pins.setdefault("gnd", []).append(G.ij(gx, yb - 2))
        pins.setdefault("vdd", []).append(G.ij(gx, yb + cells.H - 4))
    pinnodes = frozenset(p for n in pins for p in pins[n])
    nets = [n for n in pins if len(pins[n]) > 1 and n not in ("vdd", "gnd")]
    span = lambda n: (max(i for i, _ in pins[n]) - min(i for i, _ in pins[n]) +
                      max(j for _, j in pins[n]) - min(j for _, j in pins[n]))
    nets.sort(key=span)
    nets += ["gnd", "vdd"]
    used = {"n": {}, "e": {}, "v": {}}
    routes, failed = {}, []
    for n in nets:
        pts = pins[n]
        if n in ("vdd", "gnd"):
            pts = sorted(pts, key=lambda p: (p[1], p[0]))
        r = route_net(G, n, pts, used, pinnodes)
        if r is None:
            failed.append(n)
        else:
            routes[n] = r
    if failed:
        raise RuntimeError(f"{mod}: unrouted nets {failed}")
    return dict(ports=ports, placed=placed, rows=rows, boxes=boxes, W=W, Hh=Hh, G=G, pins=pins, nets=nets,
                used=used, extra=extra)


def build(mod, verbose=True):
    P_ = plan(mod)
    ports, placed, rows, boxes, W, Hh, G, pins, nets, used, extra = (
        P_["ports"], P_["placed"], P_["rows"], P_["boxes"], P_["W"], P_["Hh"], P_["G"], P_["pins"], P_["nets"],
        P_["used"], P_["extra"])

    paint = list(extra)
    for (L, i, j, d), n in used["e"].items():
        x, y = G.xy(i, j)
        paint.append((LAYER[L], x + 1, y + 1, x + 14, y + 4) if d == 0 else (LAYER[L], x + 1, y + 1, x + 4, y + 14))
    for (i, j, L), n in used["v"].items():
        x, y = G.xy(i, j)
        paint.append((VIA[L], x, y, x + 5, y + 5))
    for (L, i, j), n in used["n"].items():
        x, y = G.xy(i, j)
        paint.append((LAYER[L], x + 1, y + 1, x + 4, y + 4))
    fill = []
    for x0, x1, yb in rows:
        fill += [("nwell", x0, yb + cells.YP - 6, x1, yb + cells.H + 3), ("metal1", x0, yb, x1, yb + 6),
                 ("metal1", x0, yb + cells.H - 6, x1, yb + cells.H)]

    tcl = [f"load {mod} -force", "select top cell", "erase *", "box 0 0 0 0"]
    for t, name, nets_, x, y in placed:
        tcl += [f"box {x} {y} {x} {y}", f"getcell {t}"]
    for layer in ("nwell", "metal1", "metal2", "m2contact", "metal3", "m3contact", "metal4", "m4contact"):
        for l, x1, y1, x2, y2 in fill + paint:
            if l == layer:
                tcl += [f"box {x1} {y1} {x2} {y2}", f"paint {l}"]
    labelled = set()
    for n in ports + (["vdd", "gnd"]):
        if n not in pins:
            continue
        i, j = pins[n][0]
        x, y = G.xy(i, j)
        tcl += [f"box {x + 1} {y + 1} {x + 4} {y + 4}", "paint metal2", f"box {x + 2} {y + 2} {x + 2} {y + 2}",
                f"label {n} c metal2", "port make"]
        labelled.add(n)
    for n in pins:
        if n in labelled or (mod not in ("top4",) and os.environ.get("IT4_LABEL_ALL") != "1"):
            continue
        i, j = pins[n][0]
        x, y = G.xy(i, j)
        tcl += [f"box {x + 1} {y + 1} {x + 4} {y + 4}", "paint metal2", f"box {x + 2} {y + 2} {x + 2} {y + 2}",
                f"label {n} c metal2"]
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
    src = open(os.path.join(MAG, f"{mod}.spice")).read()
    lines = [l for l in src.splitlines() if l.strip() and not l.startswith("*")]
    txt = "\n".join(lines) + "\n"
    txt = re.sub(r" nfet ", " CMOSN ", txt)
    txt = re.sub(r" pfet ", " CMOSP ", txt)
    open(os.path.join(ROOT, "post", f"{mod}_ext.cir"), "w").write(txt)
    layers = {}
    for L in (1, 2, 3, 4):
        layers[LAYER[L]] = sum(1 for k in used["e"] if k[0] == L)
    info = dict(cells=len(placed), w=W, h=Hh, clusters=[list(b) for b in boxes], nets=len(nets),
                place=[[t, name, x, y] for t, name, _, x, y in placed], rows=[list(r) for r in rows],
                wire_segments=layers)
    json.dump(info, open(os.path.join(ROOT, "results", f"layout_{mod}.json"), "w"))
    if verbose:
        print(f"{mod}: cells={len(placed)} clusters={len(boxes)} {W}L x {Hh}L ({W * .09:.1f} x {Hh * .09:.1f} um) "
              f"nets={len(nets)} wire segments {layers} {drc}")
    return info




def _fp():
    """Iteration 4 floorplans (bit-sliced columns, bands in data-flow order, clusters kept one row)."""
    pg = lambda p, i: f"{p}pg_b{i}"
    cl = lambda p, i: f"{p}cl_c{i}"
    sm = lambda p, i: f"{p}sm_x{i}"
    FP["cla4"] = [[[pg("", i)] for i in range(4)], [[cl("", i + 1)] for i in range(4)], [[sm("", i)] for i in range(4)]]
    FP["add4l"] = [[[pg("ad_", i)] for i in range(4)], [[cl("ad_", i + 1)] for i in range(4)],
                   [[sm("ad_", i), f"ld{i}"] for i in range(4)]]
    # registered adder: column 0 holds the carry-in flop and c1; bit i in column i+1; the carry-out flop
    # sits next to the c4 cluster that drives it
    FP["top4"] = [[["fci"]] + [[f"fa{i}"] for i in range(4)],
                  [[]] + [[f"fb{i}"] for i in range(4)],
                  [[]] + [[pg("ad_", i)] for i in range(4)],
                  [[cl("ad_", i + 1)] for i in range(4)] + [["fc"]],
                  [[]] + [[sm("ad_", i), f"ld{i}"] for i in range(4)],
                  [[]] + [[f"fs{i}"] for i in range(4)]]
    for m, gated in (("simd8", True), ("base8", False)):
        FP[m] = [[[sm("lo_", i), f"ld{i}"] for i in range(4)],
                 [[pg("lo_", i)] for i in range(4)],
                 [[cl("lo_", i + 1)] for i in range(4)] + ([["g"]] if gated else []),
                 [[cl("hi_", i + 1)] for i in range(4)],
                 [[pg("hi_", i)] for i in range(4)],
                 [[sm("hi_", i), f"ld{i + 4}"] for i in range(4)]]
    for m in FP:
        FP_MAXW[m] = {"*": 400}


if os.environ.get("IT4_FP", "1") == "1":
    _fp()


if __name__ == "__main__":
    for m in sys.argv[1:]:
        build(m)
