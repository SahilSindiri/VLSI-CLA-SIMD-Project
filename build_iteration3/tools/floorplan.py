import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import cells, design

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
COL = {"PULSE": "#d9d9d9", "INV": "#c7e9c0", "DFF": "#9ecae1", "PG": "#a1d99b", "CLA": "#fdae6b", "SUM": "#bcbddc", "LOAD": "#fc9272",
       "GATE": "#fee08b"}


def group(path):
    m = re.match(r"(?:(lo|hi|ad)_)?(pg|cl|sm)_(?:[xi](\d)|(t|o)(\d))", path)
    pre = path.split("_")[0]
    if re.match(r"f(a|b|s|c|ci)\d?$", pre):
        return "DFF", pre
    if pre.startswith("ld"):
        return "LOAD", "ld"
    if pre in ("mi", "gn", "gi"):
        return "GATE", "gate"
    m = re.search(r"(pg|cl|sm)_(?:[xin](\d)|(t|o)(\d))", path)
    kind = {"pg": "PG", "cl": "CLA", "sm": "SUM"}[m.group(1)]
    bit = m.group(2) or m.group(4)
    head = path.split("_")[0] if path.split("_")[0] in ("lo", "hi") else ""
    return kind, f"{head}{kind}{bit}"


def cluster_label(k):
    p = k.split("_")
    if p[-1] == "pz":
        return "CK pulse gen. + driver", "PULSE"
    if k in ("ni", "nj", "nc"):
        return {"ni": "a -> a' inverters", "nj": "b -> b' inverters", "nc": "c0'"}[k], "INV"
    if "sm" in p and p[-1].startswith("s"):
        i = int(p[-1][1:])
        return f"domino SUM bits {2 * i},{2 * i + 1}", "SUM"
    if "pg" in p:
        return f"domino PG bit {p[-1][-1]}", "PG"
    if "cl" in p:
        return f"domino carry {p[-1]} (t+f)", "CLA"
    if p[0].startswith("f"):
        return "DFF " + {"fa": "a", "fb": "b", "fs": "s", "fc": "cout", "fci": "cin"}.get(p[0][:3] if p[0] == "fci" else p[0][:2], "") + (
            p[0][2:] if p[0] not in ("fc", "fci") else ""), "DFF"
    if "pg" in p:
        return f"PG bit {p[-1][-1]}", "PG"
    if "cl" in p:
        return f"carry {p[-1]}", "CLA"
    if "sm" in p:
        return f"SUM bit {p[-1][-1]}", "SUM"
    if p[0].startswith("ld"):
        return "load", "LOAD"
    if p[0] == "g":
        return "gate", "GATE"
    return k, "CLA"


def draw(mod, out):
    info = json.load(open(os.path.join(ROOT, "results", f"layout_{mod}.json")))
    fig, ax = plt.subplots(figsize=(10, 10 * info["h"] / max(info["w"], 1) * 0.95 + 1))
    for k, x, y, w, h in info["clusters"]:
        lab, kind = cluster_label(k)
        if mod in ("simd8", "base8") and k.split("_")[0] in ("lo", "hi"):
            lab = k.split("_")[0].upper() + " " + lab
        ax.add_patch(Rectangle((x, y), w, h, fc=COL[kind], ec="black", lw=0.7))
        ax.text(x + w / 2, y + h / 2, lab.replace(" ", "\n", 1) if w < 120 else lab, ha="center", va="center",
                fontsize=6.5)
    ax.set_xlim(-100, info["w"] + 100)
    ax.set_ylim(-60, info["h"] + 60)
    ax.set_aspect("equal")
    ax.set_xlabel("x (lambda, 1 lambda = 0.09 um)")
    ax.set_ylabel("y (lambda)")
    ax.set_title(f"Iteration 3 (domino) floor plan of {mod}: {info['w'] * .09:.1f} um x {info['h'] * .09:.1f} um, {info['cells']} cells in "
                 f"{len(info['clusters'])} groups; white space between groups carries the wiring", fontsize=9)
    plt.tight_layout()
    plt.savefig(out, dpi=170, bbox_inches="tight")


if __name__ == "__main__":
    for m in ("top4", "simd8"):
        draw(m, os.path.join(ROOT, "shots", f"FP_{m}.png"))
