"""Layout-versus-schematic check for iteration 3 (no netgen on this machine).

Both netlists are flattened to transistors (type, W, L, gate, {source, drain}). Port nets are
anchored by name; then the net/device colours are refined Weisfeiler-Lehman style until stable,
and the colour multisets of the two netlists are compared. Equal multisets with the same number
of distinct colours means the two graphs are indistinguishable by refinement (in practice: same
circuit). Device counts per (type, W, L) are reported as well.
"""
import collections, hashlib, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(path):
    lines, out = open(path).read().splitlines(), []
    for l in lines:
        if l.startswith("+") and out:
            out[-1] += " " + l[1:]
        elif l.strip() and not l.startswith("*"):
            out.append(l)
    subs, top, cur = {}, [], None
    for l in out:
        w = l.split()
        if w[0].lower() == ".subckt":
            cur = w[1]
            subs[cur] = (w[2:], [])
        elif w[0].lower() == ".ends":
            cur = None
        elif cur:
            subs[cur][1].append(w)
        else:
            top.append(w)
    return subs, top


def _num(v):
    v = v.lower().rstrip("m") if False else v.lower()
    mult = {"u": 1e-6, "n": 1e-9, "p": 1e-12}
    if v[-1] in mult:
        return float(v[:-1]) * mult[v[-1]]
    return float(v)


def device(w):
    params = {k.lower(): v for k, v in (p.split("=") for p in w[6:] if "=" in p)}
    model = w[5].upper()
    t = "n" if "N" in model[-1:] or model in ("CMOSN", "NFET") else "p"
    t = "n" if model in ("CMOSN", "NFET") else "p"
    W = round(_num(params["w"]) * 1e9)
    L = round(_num(params["l"]) * 1e9)
    return t, W, L, w[1], w[2], w[3]


def flatten(subs, name, prefix="", nmap=None):
    ports, body = subs[name]
    nmap = nmap or {p: p for p in ports}
    g = lambda n: nmap.get(n, n if n.lower() in ("vdd", "gnd", "0") else prefix + n)
    for w in body:
        if w[0][0] in "Mm":
            t, W, L, d, gt, s = device(w)
            yield t, W, L, g(d), g(gt), g(s)
        elif w[0][0] in "Xx":
            sub = w[-1]
            sp = subs[sub][0]
            yield from flatten(subs, sub, prefix + w[0] + ".", dict(zip(sp, [g(n) for n in w[1:-1]])))


def norm(n):
    n = n.lower()
    return "gnd" if n in ("0", "gnd") else n


def refine(devs, anchors):
    devs = [(t, W, L, norm(d), norm(g), norm(s)) for t, W, L, d, g, s in devs]
    nets = sorted({n for dv in devs for n in dv[3:]})
    col = {n: (n if n in anchors else "net") for n in nets}
    adj = collections.defaultdict(list)
    for i, (t, W, L, d, g, s) in enumerate(devs):
        adj[g].append((i, "g"))
        adj[d].append((i, "sd"))
        adj[s].append((i, "sd"))
    h = lambda x: hashlib.md5(repr(x).encode()).hexdigest()[:16]
    dcol = [None] * len(devs)
    prev = -1
    for it in range(60):
        for i, (t, W, L, d, g, s) in enumerate(devs):
            dcol[i] = h((t, W, L, col[g], tuple(sorted((col[d], col[s])))))
        new = {}
        for n in nets:
            new[n] = n if n in anchors else h((col[n], tuple(sorted((dcol[i], r) for i, r in adj[n]))))
        col = new
        k = len(set(col.values())) + len(set(dcol))
        if k == prev:
            break
        prev = k
    return collections.Counter(dcol), collections.Counter(col.values()), devs, nets


def compare(mod, sch_path=None, ext_path=None):
    sch_path = sch_path or os.path.join(ROOT, "spice", f"{mod}.cir")
    ext_path = ext_path or os.path.join(ROOT, "post", f"{mod}_ext.cir")
    ss, _ = read(sch_path)
    es, _ = read(ext_path)
    sd = list(flatten(ss, mod))
    ed = list(flatten(es, mod))
    ports = [norm(p) for p in ss[mod][0]] + ["vdd", "gnd"]
    anchors = set(ports)
    cs, ns, sdv, snets = refine(sd, anchors)
    ce, ne, edv, enets = refine(ed, anchors)
    kind = lambda devs: collections.Counter((t, W, L) for t, W, L, *_ in devs)
    ks, ke = kind(sdv), kind(edv)
    ok = cs == ce and ns == ne
    res = dict(module=mod, devices_sch=len(sdv), devices_ext=len(edv), nets_sch=len(snets), nets_ext=len(enets),
               sizes_match=ks == ke, graph_match=ok, distinct_classes=len(cs),
               sizes={f"{t}mos W={W / 1000:.2f}u L={L / 1000:.2f}u": [ks.get((t, W, L), 0), ke.get((t, W, L), 0)]
                      for t, W, L in sorted(set(ks) | set(ke))})
    return res


if __name__ == "__main__":
    out = {}
    path = os.path.join(ROOT, "results", "lvs.json")
    if os.path.exists(path):
        out = json.load(open(path))
    for m in sys.argv[1:]:
        r = compare(m)
        out[m] = r
        print(f"{m}: devices {r['devices_sch']}/{r['devices_ext']} nets {r['nets_sch']}/{r['nets_ext']} "
              f"sizes {'match' if r['sizes_match'] else 'DIFFER'} graph {'MATCH' if r['graph_match'] else 'MISMATCH'}")
    json.dump(out, open(path, "w"), indent=1)
