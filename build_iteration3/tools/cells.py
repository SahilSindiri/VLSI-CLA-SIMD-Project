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
}

# ---------------------------------------------------------------- iteration 3 (domino)
# A dynamic (domino) stage is one Euler strip: column 1 = clock CK (footer NMOS and precharge
# PMOS share the poly), the other columns are the NMOS pull-down network only. The PMOS strip
# exists only under the CK column (VDD -CK- Y). Missing diffusion is written as None.
DYN = {}          # cell -> list of input symbols per column (CK first)


def _dyn(name, branches, wn, wp=24):
    """branches: product terms of the pull-down network, each listed bottom (f) -> top (Y)."""
    cols, sym, nseq = ["A1"], ["CK"], ["GND", "f"]
    cur, m = "f", 0
    for br in branches:
        seq = br if cur == "f" else list(reversed(br))
        for i, s in enumerate(seq):
            cols.append(f"A{len(cols) + 1}")
            sym.append(s)
            if i == len(seq) - 1:
                nxt = "Y" if cur == "f" else "f"
            else:
                m += 1
                nxt = f"m{m}"
            nseq.append(nxt)
        cur = nseq[-1]
    pseq = ["VDD", "Y"] + [None] * (len(cols) - 1)
    CELLS[name] = (cols, nseq, pseq, wn, wp)
    DYN[name] = sym


# 2-input AND (g = a.b, k = a'.b')
_dyn("dand2", [["B", "A"]], 24)
# AO22: Y' = A1.A2 + A3.A4 (p_t, p_f and the sum)
_dyn("dao22", [["A2", "A1"], ["A4", "A3"]], 24)
# carry look-ahead, sum of products: c(i+1) = g_i + p_i g_(i-1) + ... + p_i..p_0 c0
def _carry(n):
    terms = [[f"g{n - 1}"]]
    for j in range(n - 2, -2, -1):
        lead = "c0" if j < 0 else f"g{j}"
        terms.append([lead] + [f"p{i}" for i in range(j + 1, n)])
    return terms


for _n, _w in ((1, 12), (2, 16), (3, 20), (4, 24)):
    _dyn(f"dc{_n}", _carry(_n), _w)
# keeper: one weak PMOS VDD -K- Y (no NMOS)
CELLS["keep"] = (["A1"], [None, None], ["VDD", "Y"], 8, 4)
# high-skew domino output inverter and the clock driver (two parallel fingers)
CELLS["invd"] = (["A1"], ["GND", "Y"], ["VDD", "Y"], 16, 24)
CELLS["invdx"] = (["A1", "A2"], ["Y", "GND", "Y"], ["Y", "VDD", "Y"], 20, 32)
CELLS["nand2c"] = (["A1", "A2"], ["GND", "s1", "Y"], ["VDD", "Y", "VDD"], 40, 32)
CELLS["invc"] = (["A1", "A2"], ["Y", "GND", "Y"], ["Y", "VDD", "Y"], 20, 32)
CELLS["nor2"] = (["A1", "A2"], ["Y", "GND", "Y"], ["VDD", "s1", "Y"], 8, 32)

FUNC = {"inv": "inverter", "invl": "load inverter", "nand2": "NAND2", "nand3": "NAND3",
        "nand4": "NAND4", "nand5": "NAND5", "aoi22": "AOI22", "dand2": "domino AND2 (dynamic stage)",
        "dao22": "domino AO22 (dynamic stage)", "dc1": "domino carry c1", "dc2": "domino carry c2",
        "dc3": "domino carry c3", "dc4": "domino carry c4", "keep": "keeper PMOS",
        "invd": "domino output inverter (high skew)",
        "invdx": "domino output inverter, 2 fingers (high fan-out)", "invc": "clock driver", "nand2c": "pulse NAND2 (clock)", "nor2": "NOR2"}


def nin(name):
    return len(CELLS[name][0])


def ports(name):
    return [f"A{i + 1}" for i in range(nin(name))] + ["Y"]


def _needs(seq, j):
    n = seq[j]
    if n is None:
        return False
    return n in ("VDD", "GND", "Y") or seq.count(n) > 1


def has(seq, i):
    """True when column i has a transistor in this diffusion row."""
    return seq[i] is not None and seq[i + 1] is not None


def span(seq):
    idx = [j for j, n in enumerate(seq) if n is not None]
    return (idx[0], idx[-1]) if idx else None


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
    extra = None if nseq[-1] == "Y" else cx[k] + 10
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

    sn, sp = span(nseq), span(pseq)
    if sn:
        assert cx[sn[0]] is not None and cx[sn[1]] is not None, name
        add("ndiffusion", cx[sn[0]], YN, cx[sn[1]] + 4, YN + wn)
    if sp:
        assert cx[sp[0]] is not None and cx[sp[1]] is not None, name
        add("pdiffusion", cx[sp[0]], YP, cx[sp[1]] + 4, YP + wp)
    for i, x in enumerate(gx):
        lo = YN - 3 if has(nseq, i) else 61
        hi = YP + wp + 3 if has(pseq, i) else 67
        add("polysilicon", x, lo, x + 2, hi)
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
        add("metal1", e, 67, e + 7, 74)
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
