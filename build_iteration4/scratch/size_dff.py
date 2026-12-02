"""TSPC sizing exploration: tcq into the real adder-input load (one PG bit) and setup time
(data edge swept in 5 ps steps by parallel flop copies), all in one transient per size set."""
import itertools, json, os, re, subprocess, sys
T = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(T, "..", "tools"))
import cells, design

OFFS = list(range(0, 260, 5))           # data edge this many ps before the clk edge (clk 50 % at 6.025 ns)
EDGE = 6.025e-9


def bench(sz, path):
    for c, (wn, wp) in sz.items():
        cols, ns, ps, _, _ = cells.CELLS[c]
        cells.CELLS[c] = (cols, ns, ps, wn, wp)
    sp = design.spice("dff")
    pg = design.spice("pgbit")
    lines = ["tspc sizing", ".include ../spice/TSMC_180nm.txt", sp, pg, "Vdd vdd 0 1.8",
             "Vclk clk 0 PULSE(0 1.8 2n 50p 50p 1.95n 4n)"]
    meas = []
    for o in OFFS + [1000]:
        for d, (v0, v1) in (("r", (0, 1.8)), ("f", (1.8, 0))):
            t = EDGE - o * 1e-12 - 25e-12
            lines.append(f"Vd{d}{o} d{d}{o} 0 PWL(0 {v0} {t * 1e12:.1f}p {v0} {t * 1e12 + 50:.1f}p {v1})")
            lines.append(f"X{d}{o} d{d}{o} clk q{d}{o} qb{d}{o} vdd 0 dff")
            lines.append(f"Xl{d}{o} q{d}{o} q{d}{o} p{d}{o} g{d}{o} gb{d}{o} vdd 0 pgbit")
            meas.append(f".meas tran t{d}{o} TRIG v(clk) VAL=0.9 RISE=2 TARG v(q{d}{o}) VAL=0.9 "
                        f"{'RISE' if d == 'r' else 'FALL'}=1")
            meas.append(f".meas tran e{d}{o} FIND v(q{d}{o}) AT=7.9n")
    lines += [".tran 1p 8n"] + meas + [".end"]
    # first clock edge at 2.025 ns captures the initial value; data then changes before the 6.025 ns edge
    open(path, "w").write("\n".join(lines) + "\n")


def evaluate(sz, tag="x"):
    path = os.path.join(T, f"sz_{tag}.cir")
    bench(sz, path)
    out = subprocess.run(["ngspice", "-b", os.path.basename(path)], cwd=T, capture_output=True, text=True)
    m = {k.lower(): float(v) for k, v in re.findall(r"^(\w+)\s*=\s*([-+0-9.eE]+)", out.stdout, re.M)}
    res = {}
    for d in "rf":
        nom = m.get(f"t{d}1000")
        ok_v = (lambda e: e > 0.9) if d == "r" else (lambda e: e < 0.9)
        tsu = None
        for o in sorted(OFFS, reverse=True):
            t, e = m.get(f"t{d}{o}"), m.get(f"e{d}{o}")
            if t is not None and e is not None and ok_v(e) and nom and t <= 1.1 * nom:
                tsu = o
            else:
                break
        res[d] = (nom, tsu)
    return res, out


if __name__ == "__main__":
    base = {c: cells.CELLS[c][3:5] for c in ("ts1", "ts2", "ts3", "inv2")}
    r, out = evaluate(base, "base")
    print("base", base, r)
    if "-v" in sys.argv:
        print(out.stdout[-3000:], out.stderr[-2000:])
