"""Geometric connectivity check of the router output: per net, union-find over the painted rectangles
(same layer touching/overlapping, vias joining their two layers) and the pin vias."""
import sys, collections
import mkflat, cells


def check(mod):
    P = mkflat.plan(mod)
    G, used, pins = P["G"], P["used"], P["pins"]
    rects = collections.defaultdict(list)   # net -> [(layerset, x1, y1, x2, y2)]
    for (L, i, j, d), n in used["e"].items():
        x, y = G.xy(i, j)
        r = (x + 1, y + 1, x + 14, y + 4) if d == 0 else (x + 1, y + 1, x + 4, y + 14)
        rects[n].append(({L}, *r))
    for (i, j, L), n in used["v"].items():
        x, y = G.xy(i, j)
        rects[n].append(({L, L + 1}, x, y, x + 5, y + 5))
    for (L, i, j), n in used["n"].items():
        x, y = G.xy(i, j)
        rects[n].append(({L}, x + 1, y + 1, x + 4, y + 4))
    bad = []
    for n, pl in pins.items():
        if n in ("vdd", "gnd") or len(pl) < 2:
            continue
        rs = rects[n] + [({1, 2}, *(lambda x, y: (x, y, x + 5, y + 5))(*G.xy(i, j))) for i, j in pl]
        par = list(range(len(rs)))
        f = lambda a: a if par[a] == a else f(par[a])
        for a in range(len(rs)):
            for b in range(a + 1, len(rs)):
                la, *ra = rs[a]
                lb, *rb = rs[b]
                if la & lb and ra[0] <= rb[2] and rb[0] <= ra[2] and ra[1] <= rb[3] and rb[1] <= ra[3]:
                    par[f(a)] = f(b)
        comps = {f(len(rects[n]) + k) for k in range(len(pl))}
        if len(comps) > 1:
            bad.append((n, len(comps)))
    return bad


if __name__ == "__main__":
    for m in sys.argv[1:]:
        print(m, check(m))
