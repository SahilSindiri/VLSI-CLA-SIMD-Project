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
    return cells.ports(t)


def r(n, s):
    return [f"{s}{i}" for i in range(n)]


M = {}
from domino import build_modules
build_modules(M, r)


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
    """Transistor netlist read straight off the Euler-path description of the cell."""
    cols, nseq, pseq, wn, wp = cells.CELLS[t]
    L = 2 * LAMBDA
    Wn, Wp = wn * LAMBDA, wp * LAMBDA
    ad = lambda w: f"AS={5 * LAMBDA * w:.4g}p AD={5 * LAMBDA * w:.4g}p PS={2 * w + 10 * LAMBDA:.4g}u PD={2 * w + 10 * LAMBDA:.4g}u"
    node = lambda n, side: {"VDD": "vdd", "GND": "gnd", "Y": "Y"}.get(n, f"{side}{n}")
    lines = [f".subckt {t} {' '.join(leaf_ports(t))} vdd gnd"]
    for i, g in enumerate(cols):
        if cells.has(pseq, i):
            lines.append(f"MP{i + 1} {node(pseq[i], 'p')} {g} {node(pseq[i + 1], 'p')} vdd CMOSP "
                         f"W={Wp:.4g}u L={L:.4g}u {ad(Wp)}")
    for i, g in enumerate(cols):
        if cells.has(nseq, i):
            lines.append(f"MN{i + 1} {node(nseq[i], 'n')} {g} {node(nseq[i + 1], 'n')} gnd CMOSN "
                         f"W={Wn:.4g}u L={L:.4g}u {ad(Wn)}")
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
