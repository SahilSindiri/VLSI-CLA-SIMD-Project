"""Euler-path standard-cell generator for the SCN6M_DEEP (lambda = 0.09 um) Magic technology.

Each cell is one static CMOS stage described by a common Euler path: the input
order along the poly columns and the diffusion node met between consecutive
gates in the NMOS row and in the PMOS row. The same description gives the
Magic layout, the transistor netlist and the stick diagram.

Vertical template (lambda): GND rail 0-6, n-internal metal2 bus 9-14, NMOS
18..18+Wn, input pads 61-73 (pin vias at Y_PIN), output bus 76-80, PMOS 84..84+Wp,
p-internal metal1 bus 119-123, VDD rail 126-132.
"""

H = 132
Y_PIN = 68
X0 = 6
YN, YP = 18, 84
WN_MAX, WP_MAX = 40, 32

# name: (gate column order, NMOS node sequence, PMOS node sequence, Wn, Wp)
CELLS = {
    "inv":   (["A1"], ["GND", "Y"], ["VDD", "Y"], 8, 16),
    "invl":  (["A1"], ["GND", "Y"], ["VDD", "Y"], 10, 20),
    "nand2": (["A1", "A2"], ["GND", "s1", "Y"], ["VDD", "Y", "VDD"], 16, 16),
    "nand3": (["A1", "A2", "A3"], ["GND", "s1", "s2", "Y"], ["VDD", "Y", "VDD", "Y"], 24, 16),
    "nand4": (["A1", "A2", "A3", "A4"], ["GND", "s1", "s2", "s3", "Y"],
              ["VDD", "Y", "VDD", "Y", "VDD"], 32, 16),
    "nand5": (["A1", "A2", "A3", "A4", "A5"], ["GND", "s1", "s2", "s3", "s4", "Y"],
              ["VDD", "Y", "VDD", "Y", "VDD", "Y"], 40, 16),
    # Y = NOT(A1.A2 + A3.A4); Euler order A1 A3 A4 A2
    "aoi22": (["A1", "A3", "A4", "A2"], ["n1", "Y", "n2", "GND", "n1"],
              ["VDD", "X", "Y", "X", "VDD"], 16, 32),
    # ---- iteration 4: TSPC (true single-phase clock) flip-flop stages ----
    # None in a node sequence = no transistor of that row under the column (the diffusion strip ends).
    # ts1: X = NOT D while clk = 0 (PMOS VDD-D-clk-X, NMOS X-D-GND); A1 = D, A2 = clk
    "ts1": (["A1", "A2"], ["GND", "Y", None], ["VDD", "s1", "Y"], 12, 32),
    # ts2: precharged while clk = 0, evaluates Y = NOT X while clk = 1 (PMOS VDD-clk-Y, NMOS GND-clk-X-Y);
    #      A1 = clk (bottom NMOS + precharge PMOS), A2 = X (top NMOS)
    "ts2": (["A1", "A2"], ["GND", "s1", "Y"], ["VDD", "Y", None], 24, 8),
    # ts3: QB = NOT Y while clk = 1, holds while clk = 0 (PMOS VDD-Y-QB, NMOS GND-clk-Y-QB);
    #      A1 = clk (bottom NMOS), A2 = Y (top NMOS + PMOS)
    "ts3": (["A1", "A2"], ["GND", "s1", "Y"], [None, "VDD", "Y"], 16, 24),
    # inv2: two-finger (folded) inverter, both gates driven by the same net; shared drain = half the
    #       output diffusion of a single finger of the same total width
    "inv2": (["A1", "A2"], ["GND", "Y", "GND"], ["VDD", "Y", "VDD"], 16, 28),
}

FUNC = {"inv": "inverter", "invl": "load inverter", "nand2": "NAND2", "nand3": "NAND3",
        "nand4": "NAND4", "nand5": "NAND5", "aoi22": "AOI22", "ts1": "TSPC stage 1 (clocked p-latch)",
        "ts2": "TSPC stage 2 (precharged)", "ts3": "TSPC stage 3 (clocked n-latch)",
        "inv2": "two-finger inverter"}


def nin(name):
    return len(CELLS[name][0])


def ports(name):
    return [f"A{i + 1}" for i in range(nin(name))] + ["Y"]


def _needs(seq, j):
    n = seq[j]
    if n is None:
        return False
    return n in ("VDD", "GND", "Y") or seq.count(n) > 1


def present(seq, i):
    """Transistor i (between seq[i] and seq[i+1]) exists in this row."""
    return seq[i] is not None and seq[i + 1] is not None


def span(seq):
    idx = [j for j, n in enumerate(seq) if n is not None]
    return idx[0], idx[-1]


def geometry(name):
    cols, nseq, pseq, wn, wp = CELLS[name]
    k = len(cols)
    contact = [_needs(nseq, j) or _needs(pseq, j) for j in range(k + 1)]
    ny_strap = [nseq[j] == "Y" for j in range(k + 1)]
    cx, gx = [None] * (k + 1), [None] * k
    cx[0] = X0
    for i in range(k):
        if cx[i] is not None:
            g = cx[i] + (16 if (ny_strap[i] and contact[i]) else 6)
        else:
            g = gx[i - 1] + 10
        gx[i] = g
        cx[i + 1] = g + 4 if contact[i + 1] else None
    extra = None if (nseq[-1] == "Y" or (nseq[-1] is None and pseq[-1] == "Y")) else cx[k] + 10
    right = (extra + 7) if extra is not None else cx[k] + 7
    W = max(cx[k] + 10, right + 4)
    return dict(cols=cols, nseq=nseq, pseq=pseq, wn=wn, wp=wp, k=k, contact=contact,
                cx=cx, gx=gx, extra=extra, W=W)


def width(name):
    return geometry(name)["W"]


def pin_x(name):
    """x of the left edge of each pin via: inputs A1..Ak (port order) then Y."""
    g = geometry(name)
    by_port = {p: g["gx"][i] - 4 for i, p in enumerate(g["cols"])}
    xs = [by_port[p] for p in ports(name)[:-1]]
    if g["extra"] is not None:
        return xs + [g["extra"] + 2]
    return xs + [g["cx"][g["k"]] + 2]


def rects(name):
    g = geometry(name)
    k, W, cx, gx = g["k"], g["W"], g["cx"], g["gx"]
    wn, wp, nseq, pseq = g["wn"], g["wp"], g["nseq"], g["pseq"]
    r = []
    add = lambda layer, x1, y1, x2, y2: r.append((layer, x1, y1, x2, y2))

    add("nwell", 0, YP - 6, W, H + 3)
    add("metal1", 0, 0, W, 6)
    add("metal1", 0, H - 6, W, H)
    for x in range(4, W - 6, 8):
        add("psubstratepcontact", x, 1, x + 4, 5)
        add("nsubstratencontact", x, H - 5, x + 4, H - 1)

    na, nb = span(nseq)
    pa, pb = span(pseq)
    add("ndiffusion", cx[na], YN, cx[nb] + 4, YN + wn)
    add("pdiffusion", cx[pa], YP, cx[pb] + 4, YP + wp)
    for x in gx:
        add("polysilicon", x, YN - 3, x + 2, YP + wp + 3)
        add("polysilicon", x - 3, 62, x + 2, 66)
        add("polycontact", x - 3, 62, x + 1, 66)
        add("metal1", x - 4, 61, x + 1, 73)
        add("m2contact", x - 4, Y_PIN, x + 1, Y_PIN + 5)

    ycols, xn, xp = [], [], []
    for j in range(k + 1):
        if cx[j] is None:
            continue
        c = cx[j]
        nn, pn = nseq[j], pseq[j]
        if _needs(nseq, j):
            add("ndcontact", c, YN, c + 4, YN + wn)
            if nn == "GND":
                add("metal1", c, 6, c + 4, YN)
            elif nn == "Y":
                add("metal1", c, YN + wn, c + 4, 80)
                ycols.append(c)
            else:
                add("metal1", c, 9, c + 5, YN)
                add("m2contact", c, 9, c + 5, 14)
                xn.append(c)
        if _needs(pseq, j):
            add("pdcontact", c, YP, c + 4, YP + wp)
            if pn == "VDD":
                add("metal1", c, YP + wp, c + 4, H - 6)
            elif pn == "Y":
                add("metal1", c, 76, c + 4, YP)
                ycols.append(c)
            else:
                add("metal1", c, YP + wp, c + 4, 123)
                xp.append(c)
    if g["extra"] is not None:
        e = g["extra"]
        add("metal1", e, 67, e + 7, 80)
        add("m2contact", e + 2, Y_PIN, e + 7, Y_PIN + 5)
        ycols.append(e + 2)
    else:
        e = cx[k]
        add("metal1", e, 67, e + 7, 80 if nseq[-1] is None else 74)
        add("m2contact", e + 2, Y_PIN, e + 7, Y_PIN + 5)
    add("metal1", min(ycols), 76, max(ycols) + 4, 80)
    if len(xn) > 1:
        add("metal2", min(xn), 9, max(xn) + 5, 14)
    if len(xp) > 1:
        add("metal1", min(xp), 119, max(xp) + 4, 123)
    return r, W


def labels(name):
    px = pin_x(name)
    out = [(p, x + 2, Y_PIN + 2, "metal2") for p, x in zip(ports(name), px)]
    out += [("vdd", 1, H - 3, "metal1"), ("gnd", 1, 3, "metal1")]
    return out


ORDER = ["nwell", "ndiffusion", "pdiffusion", "polysilicon", "ndcontact", "pdcontact",
         "polycontact", "psubstratepcontact", "nsubstratencontact", "metal1", "m2contact", "metal2"]


def tcl(name):
    r, W = rects(name)
    lines = ["edit"]
    for layer in ORDER:
        for (l, x1, y1, x2, y2) in r:
            if l == layer:
                lines += [f"box {x1} {y1} {x2} {y2}", f"paint {l}"]
    for text, x, y, layer in labels(name):
        lines += [f"box {x} {y} {x} {y}", f"label {text} c {layer}", "port make"]
    lines.append(f"box 0 0 {W} {H}")
    return "\n".join(lines)
