"""Iteration 3: full (dual-rail) domino 4-bit CLA and the 8-bit SIMD adder built from it.

Every logic function of the adder is a footed domino gate = dynamic stage (CK precharge PMOS,
CK footer NMOS, NMOS pull-down network) + weak keeper PMOS + high-skew output inverter.
Domino gates are non-inverting and their outputs only rise during evaluation, so XOR needs
both rails of its inputs: the adder is dual rail from the flip-flops (q / qb) to the carries.

    g_i  = a_i . b_i                 k_i  = a_i' . b_i'          (generate / kill)
    pt_i = a_i b_i' + a_i' b_i       pf_i = a_i b_i + a_i' b_i'  (propagate, both rails)
    ct_(n) = g_(n-1) + pt_(n-1) g_(n-2) + ... + pt_(n-1)..pt_0 c0t      (true carry)
    cf_(n) = k_(n-1) + pt_(n-1) k_(n-2) + ... + pt_(n-1)..pt_0 c0f      (false carry)
    s_i  = pt_i cf_i + pf_i ct_i                                   (= p_i XOR c_i)

Clocking (pulsed precharge): CK = NAND(clk, delayed clk') buffered (module pulse, inside cla4).
After every rising clk edge CK is low for a fixed window (~ the delay chain): precharge, while the
input flip-flops launch new data (q and qb settle inside the window). For the rest of the cycle CK
is high: evaluate; the result must reach the output flip-flops before the next rising clk edge.
"""
import cells


def dgate(cell, name, sym, out, big=False):
    """Instances of one domino gate; sym maps the cell's input symbols to nets (CK included).
    big: two-finger output inverter for the high fan-out propagate rail."""
    x = f"{name}x"
    nets = [sym[s] for s in cells.DYN[cell]] + [x]
    inv = ("invdx", f"{name}i", [x, x, out]) if big else ("invd", f"{name}i", [x, out])
    return [(cell, f"{name}d", nets), ("keep", f"{name}k", [out, x]), inv]


def build_modules(M, r):
    M["dff"] = (["d", "clk", "q", "qb"], [
        ("nand2", "g1", ["n4", "n2", "n1"]),
        ("nand2", "g2", ["n1", "clk", "n2"]),
        ("nand3", "g3", ["n2", "n4", "clk", "n3"]),
        ("nand2", "g4", ["n3", "d", "n4"]),
        ("nand2", "g5", ["qb", "n2", "q"]),
        ("nand2", "g6", ["q", "n3", "qb"]),
    ])
    M["ldinv"] = (["a", "y"], [("invl", "l", ["a", "y"])])

    # precharge-pulse generator: CK = NAND(clk, clk delayed and inverted by 7 inverters), buffered.
    # CK is low (precharge) for ~the chain delay after every rising clk edge, high (evaluate) after.
    ND = 7
    chain = [("inv", f"d{i}", ["clk" if i == 0 else f"d{i - 1}", f"d{i}"]) for i in range(ND)]
    M["pulse"] = (["clk", "ck"], chain + [
        ("nand2c", "pn", [f"d{ND - 1}", "clk", "pb"]),
        ("invc", "b1", ["pb", "pb", "pbb"]),
        ("invc", "b0", ["pb", "pb", "pbb"]),
        ("invc", "b2", ["pbb", "pbb", "ck"]),
        ("invc", "b3", ["pbb", "pbb", "ck"]),
        ("invc", "b4", ["pbb", "pbb", "ck"]),
    ])

    M["pgbit"] = (["at", "af", "bt", "bf", "ck", "g", "k", "pt", "pf"],
                  dgate("dand2", "g", {"CK": "ck", "A": "at", "B": "bt"}, "g") +
                  dgate("dand2", "k", {"CK": "ck", "A": "af", "B": "bf"}, "k") +
                  dgate("dao22", "t", {"CK": "ck", "A1": "at", "A2": "bf", "A3": "af", "A4": "bt"}, "pt", big=True) +
                  dgate("dao22", "f", {"CK": "ck", "A1": "at", "A2": "bt", "A3": "af", "A4": "bf"}, "pf"))

    pgp = r(4, "at") + r(4, "af") + r(4, "bt") + r(4, "bf") + ["ck"] + r(4, "g") + r(4, "k") + r(4, "pt") + r(4, "pf")
    M["pg4"] = (pgp, [("pgbit", f"b{i}", [f"at{i}", f"af{i}", f"bt{i}", f"bf{i}", "ck",
                                          f"g{i}", f"k{i}", f"pt{i}", f"pf{i}"]) for i in range(4)])

    cports = r(4, "pt") + r(4, "g") + r(4, "k") + ["c0t", "c0f", "ck"] + [f"c{i}t" for i in range(1, 5)] + \
        [f"c{i}f" for i in range(1, 5)]
    ins = []
    for n in range(1, 5):
        for rail, gk, c0 in (("t", "g", "c0t"), ("f", "k", "c0f")):
            sym = {"CK": "ck", "c0": c0}
            sym.update({f"g{j}": f"{gk}{j}" for j in range(4)})
            sym.update({f"p{j}": f"pt{j}" for j in range(4)})
            ins += dgate(f"dc{n}", f"{rail}{n}", sym, f"c{n}{rail}")
    M["cla"] = (cports, ins)

    M["sum4"] = (r(4, "pt") + r(4, "pf") + r(4, "ct") + r(4, "cf") + ["ck"] + r(4, "s"),
                 sum((dgate("dao22", f"x{i}", {"CK": "ck", "A1": f"cf{i}", "A2": f"pt{i}", "A3": f"ct{i}",
                                               "A4": f"pf{i}"}, f"s{i}") for i in range(4)), []))

    c4p = (r(4, "at") + r(4, "af") + r(4, "bt") + r(4, "bf") + ["c0t", "c0f", "clk"] + r(4, "s") +
           ["c4t", "c4f"])
    M["cla4"] = (c4p, [
        ("pulse", "pz", ["clk", "ck"]),
        ("pg4", "pg", r(4, "at") + r(4, "af") + r(4, "bt") + r(4, "bf") + ["ck"] + r(4, "g") + r(4, "k") +
         r(4, "pt") + r(4, "pf")),
        ("cla", "cl", r(4, "pt") + r(4, "g") + r(4, "k") + ["c0t", "c0f", "ck"] +
         ["c1t", "c2t", "c3t", "c4t", "c1f", "c2f", "c3f", "c4f"]),
        ("sum4", "sm", r(4, "pt") + r(4, "pf") + ["c0t", "c1t", "c2t", "c3t"] + ["c0f", "c1f", "c2f", "c3f"] +
         ["ck"] + r(4, "s")),
    ])
    M["add4l"] = (c4p, [("cla4", "ad", c4p)] + [("ldinv", f"ld{i}", [f"s{i}", f"lo{i}"]) for i in range(4)])

    top = []
    for i in range(4):
        top += [("dff", f"fa{i}", [f"a{i}", "clk", f"ra{i}", f"rab{i}"]),
                ("dff", f"fb{i}", [f"b{i}", "clk", f"rb{i}", f"rbb{i}"])]
    top += [("dff", "fci", ["cin", "clk", "rc0", "rcb0"])]
    top += [("cla4", "ad", r(4, "ra") + r(4, "rab") + r(4, "rb") + r(4, "rbb") + ["rc0", "rcb0", "clk"] +
             r(4, "s") + ["c4", "c4f"])]
    top += [("ldinv", f"ld{i}", [f"s{i}", f"lo{i}"]) for i in range(4)]
    top += [("dff", f"fs{i}", [f"s{i}", "clk", f"sq{i}", f"sqb{i}"]) for i in range(4)]
    top += [("dff", "fc", ["c4", "clk", "cq4", "cqb4"])]
    M["top4"] = (r(4, "a") + r(4, "b") + ["cin", "clk"] + r(4, "sq") + ["cq4"], top)

    # Part II: dual-rail carry-gating cell (SIMD_MODE = 1 forces carry 0: true rail 0, false rail 1)
    M["gate"] = (["c4t", "c4f", "mode", "cin1t", "cin1f"], [
        ("inv", "mi", ["mode", "modeb"]),
        ("nand2", "gn", ["modeb", "c4t", "gtb"]),
        ("inv", "gi", ["gtb", "cin1t"]),
        ("nor2", "gr", ["mode", "c4f", "gfb"]),
        ("inv", "gj", ["gfb", "cin1f"]),
    ])

    def eight(gated):
        ins = [("inv", f"ni{i}", [f"a{i}", f"af{i}"]) for i in range(8)]
        ins += [("inv", f"nj{i}", [f"b{i}", f"bf{i}"]) for i in range(8)]
        ins += [("inv", "nc", ["c0", "c0f"])]
        ins += [("cla4", "lo", [f"a{i}" for i in range(4)] + [f"af{i}" for i in range(4)] +
                 [f"b{i}" for i in range(4)] + [f"bf{i}" for i in range(4)] + ["c0", "c0f", "clk"] +
                 [f"s{i}" for i in range(4)] + ["c4", "c4f"])]
        if gated:
            ins += [("gate", "g", ["c4", "c4f", "mode", "cin1", "cin1f"])]
            ct, cf = "cin1", "cin1f"
        else:
            ct, cf = "c4", "c4f"
        ins += [("cla4", "hi", [f"a{i}" for i in range(4, 8)] + [f"af{i}" for i in range(4, 8)] +
                 [f"b{i}" for i in range(4, 8)] + [f"bf{i}" for i in range(4, 8)] + [ct, cf, "clk"] +
                 [f"s{i}" for i in range(4, 8)] + ["c8", "c8f"])]
        ins += [("ldinv", f"ld{i}", [f"s{i}", f"lo{i}"]) for i in range(8)]
        ports = r(8, "a") + r(8, "b") + ["c0"] + (["mode"] if gated else []) + ["clk"] + r(8, "s") + ["c8"]
        return ports, ins

    M["simd8"] = eight(True)
    M["base8"] = eight(False)
