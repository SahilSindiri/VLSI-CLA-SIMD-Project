"""Leaf-cell generator for the SCN6M_DEEP (lambda = 0.09um) Magic technology.

Every cell is a static CMOS NAND-k (k=1 is the inverter) built on a fixed row
template so that cells can be abutted: GND rail at the bottom, VDD rail at the
top, one vertical poly column per input at a 10-lambda gate pitch.
Pins are exposed as metal2 vias (m2contact) inside the cell at Y_PIN.
"""

H = 92            # cell height (lambda)
Y_PIN = 44        # lower edge of every pin via
X0 = 6            # x of first diffusion contact
PITCH = 10        # poly / contact pitch

# (inputs, Wn, Wp) in lambda, L = 2 lambda for every device
CELLS = {
    "inv":   (1, 6, 12),
    "invl":  (1, 10, 20),      # specified 20/10 load inverter
    "nand2": (2, 12, 12),
    "nand3": (3, 18, 12),
    "nand4": (4, 24, 12),
    "nand5": (5, 24, 12),
}


def width(k):
    return PITCH * k + 16


def pin_x(k):
    """x of the left edge of each pin via: inputs A1..Ak then output Y."""
    xs = [X0 + 6 + PITCH * i - 4 for i in range(k)]
    return xs + [X0 + PITCH * k + 1]


def rects(name):
    k, wn, wp = CELLS[name]
    W = width(k)
    cx = [X0 + PITCH * j for j in range(k + 1)]
    gx = [X0 + 6 + PITCH * i for i in range(k)]
    r = []
    add = lambda layer, x1, y1, x2, y2: r.append((layer, x1, y1, x2, y2))

    add("nwell", 0, 54, W, 95)
    add("metal1", 0, 0, W, 6)
    add("metal1", 0, 86, W, 92)
    for x in range(4, W - 6, 8):
        add("psubstratepcontact", x, 1, x + 4, 5)
        add("nsubstratencontact", x, 87, x + 4, 91)

    yn, yp = 10, 60
    add("ndiffusion", cx[0], yn, cx[k] + 4, yn + wn)
    add("pdiffusion", cx[0], yp, cx[k] + 4, yp + wp)
    for g in gx:
        add("polysilicon", g, yn - 3, g + 2, yp + wp + 3)
    for j, c in enumerate(cx):
        add("pdcontact", c, yp, c + 4, yp + wp)
        if j % 2 == 0:
            add("metal1", c, yp + wp, c + 4, 86)          # VDD strap
        else:
            add("metal1", c, 52, c + 4, yp)               # OUT strap
    add("ndcontact", cx[0], yn, cx[0] + 4, yn + wn)
    add("ndcontact", cx[k], yn, cx[k] + 4, yn + wn)
    add("metal1", cx[0], 6, cx[0] + 4, yn)                # GND strap
    add("metal1", cx[min(1, k)], 52, cx[k] + 4, 56)       # OUT bus
    add("metal1", cx[k], yn + wn, cx[k] + 4, 52)          # NMOS drain -> bus
    for g in gx:
        add("polysilicon", g - 3, 38, g + 2, 42)
        add("polycontact", g - 3, 38, g + 1, 42)
        add("metal1", g - 4, 37, g + 1, 49)
        add("m2contact", g - 4, Y_PIN, g + 1, Y_PIN + 5)
    add("metal1", cx[k], 43, cx[k] + 6, 50)
    add("m2contact", cx[k] + 1, Y_PIN, cx[k] + 6, Y_PIN + 5)
    return r, W


def labels(name):
    k = CELLS[name][0]
    px = pin_x(k)
    pins = [f"A{i + 1}" for i in range(k)] + ["Y"]
    out = [(p, x + 2, Y_PIN + 2, "metal2") for p, x in zip(pins, px)]
    out += [("vdd", 1, 89, "metal1"), ("gnd", 1, 3, "metal1")]
    return out


def tcl(name):
    r, W = rects(name)
    order = ["nwell", "ndiffusion", "pdiffusion", "polysilicon", "ndcontact", "pdcontact",
             "polycontact", "psubstratepcontact", "nsubstratencontact", "metal1", "m2contact"]
    lines = [f"cellname rename (UNNAMED) {name}" if False else "", f"load {name} -force" if False else ""]
    lines = [f"edit"]
    for layer in order:
        for (l, x1, y1, x2, y2) in r:
            if l == layer:
                lines.append(f"box {x1} {y1} {x2} {y2}")
                lines.append(f"paint {l}")
    for text, x, y, layer in labels(name):
        lines.append(f"box {x} {y} {x} {y}")
        lines.append(f"label {text} c {layer}")
        lines.append(f"port make")
    lines.append(f"box 0 0 {W} {H}")
    return "\n".join(lines)
