"""Stick diagrams (Euler-path method) for the standard cells and the blocks built from them."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle
import cells, design

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "shots", "stick")
NDIFF, PDIFF, POLY, M1, M2, M3, M4 = "#2ca02c", "#d4b000", "#d62728", "#1f5fd6", "#9b30d0", "#17becf", "#8c8c8c"
Y_GND, Y_BOT, Y_N, Y_PAD, Y_OUT, Y_P, Y_TOP, Y_VDD = 3, 11.5, 30, 67, 78, 100, 121, cells.H - 3
LW = 2.2
BG = "#f7f3e8"


def node_label(n):
    return {"VDD": "VDD", "GND": "GND", "Y": "Y"}.get(n, n)


def draw_cell(ax, name, x0=0.0, y0=0.0, text=True, lw=LW, show_box=True):
    g = cells.geometry(name)
    k, cx, gx, W = g["k"], g["cx"], g["gx"], g["W"]
    nseq, pseq = g["nseq"], g["pseq"]
    X = lambda x: x0 + x
    Yv = lambda y: y0 + y
    if show_box:
        ax.add_patch(Rectangle((X(0), Yv(0)), W, cells.H, fill=False, ec="#bbbbbb", lw=0.6, ls=":"))
    ax.add_patch(Rectangle((X(1), Yv(Y_P - 14)), W - 2, cells.H - Y_P + 14, fill=False, ec="black", lw=0.8,
                           ls="--"))
    ax.plot([X(0), X(W)], [Yv(Y_GND)] * 2, color=M1, lw=lw * 2.2, solid_capstyle="butt")
    ax.plot([X(0), X(W)], [Yv(Y_VDD)] * 2, color=M1, lw=lw * 2.2, solid_capstyle="butt")
    sn, sp = cells.span(nseq), cells.span(pseq)
    if sn:
        ax.plot([X(cx[sn[0]] + 2), X(cx[sn[1]] + 2)], [Yv(Y_N)] * 2, color=NDIFF, lw=lw * 1.6, solid_capstyle="butt")
    if sp:
        ax.plot([X(cx[sp[0]] + 2), X(cx[sp[1]] + 2)], [Yv(Y_P)] * 2, color=PDIFF, lw=lw * 1.6, solid_capstyle="butt")
    for i, x in enumerate(gx):
        lo = Y_N - 9 if cells.has(nseq, i) else Y_PAD - 5
        hi = Y_P + 9 if cells.has(pseq, i) else Y_PAD + 5
        ax.plot([X(x + 1)] * 2, [Yv(lo), Yv(hi)], color=POLY, lw=lw)
        ax.plot(X(x + 1), Yv(Y_PAD), marker="s", ms=4, mfc="black", mec="black")
        if text:
            lab = cells.DYN[name][i] if name in cells.DYN else g["cols"][i]
            ax.text(X(x + 1), Yv((Y_N - 13) if cells.has(nseq, i) else (Y_PAD - 9)), lab, ha="center", va="top",
                    fontsize=8, color=POLY)
    ybus, top, bot = [], [], []
    for j in range(k + 1):
        if cx[j] is None:
            continue
        c = cx[j] + 2
        if cells._needs(nseq, j):
            ax.plot(X(c), Yv(Y_N), marker="x", ms=7, mew=1.8, color="black")
            n = nseq[j]
            if n == "GND":
                ax.plot([X(c)] * 2, [Yv(Y_N), Yv(Y_GND)], color=M1, lw=lw)
            elif n == "Y":
                ax.plot([X(c)] * 2, [Yv(Y_N), Yv(Y_OUT)], color=M1, lw=lw)
                ybus.append(c)
            else:
                ax.plot([X(c)] * 2, [Yv(Y_N), Yv(Y_BOT)], color=M1, lw=lw)
                ax.plot(X(c), Yv(Y_BOT), marker="X", ms=6, color=M2)
                bot.append(c)
        if cells._needs(pseq, j):
            ax.plot(X(c), Yv(Y_P), marker="x", ms=7, mew=1.8, color="black")
            n = pseq[j]
            if n == "VDD":
                ax.plot([X(c)] * 2, [Yv(Y_P), Yv(Y_VDD)], color=M1, lw=lw)
            elif n == "Y":
                ax.plot([X(c)] * 2, [Yv(Y_P), Yv(Y_OUT)], color=M1, lw=lw)
                ybus.append(c)
            else:
                ax.plot([X(c)] * 2, [Yv(Y_P), Yv(Y_TOP)], color=M1, lw=lw)
                top.append(c)
    if g["extra"] is not None:
        ybus.append(g["extra"] + 3)
        ax.plot([X(g["extra"] + 3)] * 2, [Yv(Y_OUT), Yv(Y_PAD)], color=M1, lw=lw)
        yx = g["extra"] + 3
    else:
        yx = cx[k] + 2
    ax.plot([X(min(ybus)), X(max(ybus))], [Yv(Y_OUT)] * 2, color=M1, lw=lw)
    if len(bot) > 1:
        ax.plot([X(min(bot)), X(max(bot))], [Yv(Y_BOT)] * 2, color=M2, lw=lw)
    if len(top) > 1:
        ax.plot([X(min(top)), X(max(top))], [Yv(Y_TOP)] * 2, color=M1, lw=lw)
    if text:
        ax.text(X(yx + 4), Yv(Y_OUT), "Y", fontsize=9, va="center", fontweight="bold")
        ax.text(X(W / 2), Yv(Y_VDD + 6), "VDD", ha="center", fontsize=8)
        ax.text(X(W / 2), Yv(Y_GND - 6), "GND", ha="center", va="top", fontsize=8)
        for j in range(k + 1):
            xj = (cx[j] if cx[j] is not None else (gx[j - 1] + 6)) + 2
            if nseq[j] is not None:
                ax.text(X(xj), Yv(Y_N + 5), node_label(nseq[j]), fontsize=6.5, ha="center", color="#185c18")
            if pseq[j] is not None:
                ax.text(X(xj), Yv(Y_P - 9), node_label(pseq[j]), fontsize=6.5, ha="center", color="#7a6400")
    return W


def euler_graph(ax, cols, seq, title, colour):
    nodes = []
    for n in seq:
        if n not in nodes:
            nodes.append(n)
    pos = {}
    for i, n in enumerate(nodes):
        a = math.pi / 2 - 2 * math.pi * i / len(nodes)
        pos[n] = (math.cos(a), math.sin(a))
    pairs = {}
    for i, gname in enumerate(cols):
        u, v = seq[i], seq[i + 1]
        key = tuple(sorted((u, v)))
        m = pairs.get(key, 0)
        pairs[key] = m + 1
        rad = [0.0, 0.45, -0.45, 0.8][m % 4]
        pa, pb = pos[u], pos[v]
        ar = FancyArrowPatch(pa, pb, connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>", mutation_scale=12,
                             color=colour, lw=1.8, shrinkA=14, shrinkB=14)
        ax.add_patch(ar)
        mx, my = (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2
        dx, dy = pb[0] - pa[0], pb[1] - pa[1]
        ln = math.hypot(dx, dy) or 1
        lx, ly = mx + 0.5 * rad * dy, my - 0.5 * rad * dx
        ax.text(lx, ly, f"{gname}\n({i + 1})", ha="center", va="center", fontsize=8,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=colour, lw=0.8))
    for n, (x, y) in pos.items():
        ax.add_patch(plt.Circle((x, y), 0.13, fc="white", ec="black", lw=1.2, zorder=3))
        ax.text(x, y, node_label(n), ha="center", va="center", fontsize=7.5, zorder=4)
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=9)


def legend(ax):
    items = [("n-diffusion", NDIFF, "-"), ("p-diffusion", PDIFF, "-"), ("polysilicon", POLY, "-"),
             ("metal1", M1, "-"), ("metal2", M2, "-"), ("n-well", "black", "--")]
    for i, (t, c, ls) in enumerate(items):
        ax.plot([], [], color=c, ls=ls, lw=2.5, label=t)
    ax.plot([], [], "x", color="black", ms=7, mew=1.8, label="contact")
    ax.plot([], [], "s", color="black", ms=4, label="poly contact (input)")
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=7.5, frameon=False)


def cell_figure(name):
  with plt.xkcd(scale=0.6, length=120, randomness=2):
    return _cell_figure(name)


def _cell_figure(name):
    cols, nseq, pseq, wn, wp = cells.CELLS[name]
    W = cells.width(name)
    fig, st = plt.subplots(figsize=(1.6 + W / 18, 4.6), facecolor=BG)
    st.set_facecolor(BG)
    draw_cell(st, name)
    st.set_xlim(-8, W + 14)
    st.set_ylim(-16, cells.H + 14)
    st.set_aspect("equal")
    st.axis("off")
    fn = cells.FUNC[name]
    st.set_title(f"{fn}  -  Sahil Sindiri  2025102065", fontsize=10)
    out = os.path.join(OUT, f"STICK_{name}.png")
    fig.savefig(out, dpi=170, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
    return out


def block_figure(mod, title, cellnames=True):
  with plt.xkcd(scale=0.5, length=150, randomness=2):
    return _block_figure(mod, title, cellnames)


def _block_figure(mod, title, cellnames=True):
    import mkflat
    P = mkflat.plan(mod)
    G, used = P["G"], P["used"]
    W, Hh = P["W"], P["Hh"]
    fig_w = max(7, min(16, W / 28))
    fig, ax = plt.subplots(figsize=(fig_w, fig_w * (Hh + 120) / (W + 160) + 0.6), facecolor=BG)
    for t, name, nets, x, y in P["placed"]:
        draw_cell(ax, t, x, y, text=False, lw=1.3)
        if cellnames:
            ax.text(x + cells.width(t) / 2, y + Y_N - 16, f"{t}", ha="center", va="top", fontsize=5.5, color="#555555")
    col = {1: M1, 2: M2, 3: M3, 4: M4}
    for (L, i, j, d), n in used["e"].items():
        x, y = G.xy(i, j)
        x, y = x + 2.5, y + 2.5
        ax.plot([x, x + (10 if d == 0 else 0)], [y, y + (10 if d == 1 else 0)], color=col[L], lw=1.4)
    for (i, j), (n, L) in used["v"].items():
        x, y = G.xy(i, j)
        ax.plot(x + 2.5, y + 2.5, marker="s", ms=3.2, color="black")
    for l, x1, y1, x2, y2 in P["extra"]:
        if l == "metal1":
            ax.plot([x1, x2], [(y1 + y2) / 2] * 2, color=M1, lw=1.4)
    for n, pts in P["pins"].items():
        if n in P["ports"]:
            i, j = pts[0]
            x, y = G.xy(i, j)
            ax.text(x + 5, y + 7, n, fontsize=6.5, color="black", fontweight="bold")
    ax.set_xlim(-90, W + 70)
    ax.set_ylim(-60, Hh + 60)
    ax.set_aspect("equal")
    ax.axis("off")
    for t_, c, ls in (("n-diff", NDIFF, "-"), ("p-diff", PDIFF, "-"), ("poly", POLY, "-"), ("metal1", M1, "-"),
                      ("metal2", M2, "-"), ("metal3", M3, "-"), ("metal4", M4, "-")):
        ax.plot([], [], color=c, ls=ls, lw=2.5, label=t_)
    ax.plot([], [], "s", color="black", ms=4, label="via")
    ax.legend(loc="upper left", bbox_to_anchor=(1.0, 1.0), fontsize=7, frameon=False)
    ax.set_title(f"{title}  -  Sahil Sindiri  2025102065", fontsize=10)
    out = os.path.join(OUT, f"STICK_{mod}.png")
    fig.savefig(out, dpi=170, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
    return out


BLOCKS = [("pgbit", "Domino PG bit slice: g = a.b, k = a'.b', pt = a XOR b, pf = XNOR (dynamic stage + keeper + inverter each)"),
          ("dff", "Positive-edge D flip-flop (six NAND gates, unchanged from iteration 2)"),
          ("gate", "Dual-rail SIMD carry-gating cell: cin1t = c4t AND mode', cin1f = c4f OR mode"),
          ("pulse", "Precharge-pulse generator: CK = NAND(clk, clk delayed by 7 inverters), buffered"),
          ("sum4", "Domino sum block: s_i = pt_i cf_i + pf_i ct_i (4 bits)"),
          ("cla", "Domino carry look-ahead: true and false carries c1..c4 (sum-of-products pull-down)")]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for c in cells.CELLS:
        print(cell_figure(c))
    for m, t in BLOCKS:
        print(block_figure(m, t))
