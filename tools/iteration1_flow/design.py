"""Single source of truth for the circuit hierarchy.

Every module is (ports, instances); an instance is (type, name, nets) with nets
in the port order of `type`. Leaf types are the Magic cells in cells.CELLS whose
port order is A1..Ak, Y (A1 = bottom of the NMOS stack, Ak = next to output).
From this description we emit the schematic SPICE netlist and the layout.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import cells

LAMBDA = 0.09


def leaf_ports(t):
    k = cells.CELLS[t][0]
    return [f"A{i + 1}" for i in range(k)] + ["Y"]


def r(n, s):
    return [f"{s}{i}" for i in range(n)]


M = {}

M["xor2"] = (["a", "b", "y", "nab"], [
    ("nand2", "n1", ["a", "b", "nab"]),
    ("nand2", "n2", ["a", "nab", "x2"]),
    ("nand2", "n3", ["b", "nab", "x3"]),
    ("nand2", "n4", ["x2", "x3", "y"]),
])

M["dff"] = (["d", "clk", "q", "qb"], [
    ("nand2", "g1", ["n4", "n2", "n1"]),
    ("nand2", "g2", ["n1", "clk", "n2"]),
    ("nand3", "g3", ["n2", "n4", "clk", "n3"]),
    ("nand2", "g4", ["n3", "d", "n4"]),
    ("nand2", "g5", ["qb", "n2", "q"]),
    ("nand2", "g6", ["q", "n3", "qb"]),
])

M["pg4"] = (r(4, "a") + r(4, "b") + r(4, "p") + r(4, "g") + r(4, "gb"),
            [x for i in range(4) for x in (
                ("xor2", f"x{i}", [f"a{i}", f"b{i}", f"p{i}", f"gb{i}"]),
                ("inv", f"i{i}", [f"gb{i}", f"g{i}"]))])

M["cla"] = (r(4, "p") + r(3, "g") + r(4, "gb") + ["c0", "c1", "c2", "c3", "c4"], [
    ("nand2", "t10", ["p0", "c0", "t10"]),
    ("nand2", "o1", ["gb0", "t10", "c1"]),
    ("nand2", "t21", ["p1", "g0", "t21"]),
    ("nand3", "t20", ["p1", "p0", "c0", "t20"]),
    ("nand3", "o2", ["gb1", "t21", "t20", "c2"]),
    ("nand2", "t32", ["p2", "g1", "t32"]),
    ("nand3", "t31", ["p2", "p1", "g0", "t31"]),
    ("nand4", "t30", ["p2", "p1", "p0", "c0", "t30"]),
    ("nand4", "o3", ["gb2", "t32", "t31", "t30", "c3"]),
    ("nand2", "t43", ["p3", "g2", "t43"]),
    ("nand3", "t42", ["p3", "p2", "g1", "t42"]),
    ("nand4", "t41", ["p3", "p2", "p1", "g0", "t41"]),
    ("nand5", "t40", ["p3", "p2", "p1", "p0", "c0", "t40"]),
    ("nand5", "o4", ["gb3", "t43", "t42", "t41", "t40", "c4"]),
])

M["sum4"] = (r(4, "p") + r(4, "c") + r(4, "s"),
             [("xor2", f"x{i}", [f"p{i}", f"c{i}", f"s{i}", f"nx{i}"]) for i in range(4)])

M["cla4"] = (r(4, "a") + r(4, "b") + ["c0"] + r(4, "s") + ["c4"], [
    ("pg4", "pg", r(4, "a") + r(4, "b") + r(4, "p") + r(4, "g") + r(4, "gb")),
    ("cla", "cl", r(4, "p") + r(3, "g") + r(4, "gb") + ["c0", "c1", "c2", "c3", "c4"]),
    ("sum4", "sm", r(4, "p") + ["c0", "c1", "c2", "c3"] + r(4, "s")),
])

M["add4l"] = (M["cla4"][0], [("cla4", "ad", M["cla4"][0])] +
              [("invl", f"ld{i}", [f"s{i}", f"lo{i}"]) for i in range(4)])

top = []
for i in range(4):
    top += [("dff", f"fa{i}", [f"a{i}", "clk", f"ra{i}", f"rab{i}"]),
            ("dff", f"fb{i}", [f"b{i}", "clk", f"rb{i}", f"rbb{i}"])]
top += [("dff", "fci", ["cin", "clk", "rc0", "rcb0"])]
top += [("cla4", "ad", r(4, "ra") + r(4, "rb") + ["rc0"] + r(4, "s") + ["c4"])]
top += [("invl", f"ld{i}", [f"s{i}", f"lo{i}"]) for i in range(4)]
top += [("dff", f"fs{i}", [f"s{i}", "clk", f"sq{i}", f"sqb{i}"]) for i in range(4)]
top += [("dff", "fc", ["c4", "clk", "cq4", "cqb4"])]
M["top4"] = (r(4, "a") + r(4, "b") + ["cin", "clk"] + r(4, "sq") + ["cq4"], top)


def eight(gated):
    ins = [("cla4", "lo", r(4, "a") + r(4, "b") + ["c0"] + r(4, "s") + ["c4"])]
    if gated:
        ins += [("inv", "mi", ["mode", "modeb"]),
                ("nand2", "gn", ["modeb", "c4", "c4gb"]),
                ("inv", "gi", ["c4gb", "cin1"])]
        cin = "cin1"
    else:
        cin = "c4"
    ins += [("cla4", "hi", [f"a{i}" for i in range(4, 8)] + [f"b{i}" for i in range(4, 8)] + [cin] +
             [f"s{i}" for i in range(4, 8)] + ["c8"])]
    ins += [("invl", f"ld{i}", [f"s{i}", f"lo{i}"]) for i in range(8)]
    ports = r(8, "a") + r(8, "b") + ["c0"] + (["mode"] if gated else []) + r(8, "s") + ["c8"]
    return ports, ins


M["simd8"] = eight(True)
M["base8"] = eight(False)
M["gate"] = (["c4", "mode", "cin1"], [
    ("inv", "mi", ["mode", "modeb"]),
    ("nand2", "gn", ["modeb", "c4", "c4gb"]),
    ("inv", "gi", ["c4gb", "cin1"]),
])


def ports(t):
    return leaf_ports(t) if t in cells.CELLS else M[t][0]


def flatten(mod, prefix="", netmap=None):
    """Yield (leaftype, instpath, [top-level nets])."""
    ps, insts = M[mod]
    netmap = netmap or {p: p for p in ps}
    for t, name, nets in insts:
        full = [netmap.get(n, f"{prefix}{n}") for n in nets]
        if t in cells.CELLS:
            yield t, prefix + name, full
        else:
            yield from flatten(t, f"{prefix}{name}_", dict(zip(M[t][0], full)))


def used_modules(mod, acc=None):
    acc = acc if acc is not None else []
    for t, _, _ in M[mod][1]:
        if t not in cells.CELLS and t not in acc:
            used_modules(t, acc)
            acc.append(t)
    return acc


def used_leaves(mod):
    out = []
    for t, _, _ in flatten(mod):
        if t not in out:
            out.append(t)
    return [c for c in cells.CELLS if c in out]


def leaf_spice(t):
    k, wn, wp = cells.CELLS[t]
    pins = leaf_ports(t)
    L = 2 * LAMBDA
    lines = [f".subckt {t} {' '.join(pins)} vdd gnd"]
    Wn, Wp = wn * LAMBDA, wp * LAMBDA
    ad = lambda w: f"AS={5 * LAMBDA * w:.4g}p AD={5 * LAMBDA * w:.4g}p PS={2 * w + 10 * LAMBDA:.4g}u PD={2 * w + 10 * LAMBDA:.4g}u"
    for i in range(k):
        lines.append(f"MP{i + 1} Y {pins[i]} vdd vdd CMOSP W={Wp:.4g}u L={L:.4g}u {ad(Wp)}")
    nodes = ["gnd"] + [f"n{i + 1}" for i in range(k - 1)] + ["Y"]
    for i in range(k):
        lines.append(f"MN{i + 1} {nodes[i + 1]} {pins[i]} {nodes[i]} gnd CMOSN W={Wn:.4g}u L={L:.4g}u {ad(Wn)}")
    lines.append(".ends")
    return "\n".join(lines)


def module_spice(m):
    ps, insts = M[m]
    lines = [f".subckt {m} {' '.join(ps)} vdd gnd"]
    for t, name, nets in insts:
        lines.append(f"X{name} {' '.join(nets)} vdd gnd {t}")
    lines.append(".ends")
    return "\n".join(lines)


def spice(mod):
    leaves = set(t for t, _, _ in flatten(mod))
    out = [leaf_spice(t) for t in cells.CELLS if t in leaves]
    out += [module_spice(m) for m in used_modules(mod) + [mod]]
    return "\n\n".join(out) + "\n"


if __name__ == "__main__":
    print(spice(sys.argv[1]))
