"""Total extracted wiring capacitance (C elements of the ext2spice netlist) per net and in total."""
import collections, re, sys


def caps(path):
    tot = collections.Counter()
    for l in open(path):
        w = l.split()
        if w and w[0][0] in "Cc" and len(w) >= 4:
            v = w[3].lower()
            v = v[:-1] if v.endswith("ff") else v
            m = {"f": 1e-15, "a": 1e-18, "p": 1e-12}
            val = float(v[:-1]) * m[v[-1]] if v[-1] in m else float(v)
            for n in w[1:3]:
                if n not in ("0", "gnd", "vdd", "GND", "VDD"):
                    tot[n] += val
    return tot


if __name__ == "__main__":
    for p in sys.argv[1:]:
        c = caps(p)
        print(p, f"total {sum(c.values()) * 1e15:.1f} fF over {len(c)} nets")
