"""Waveform figures for Part III Q2 (Boolean-board designs), drawn from the Icarus VCD files.

python3 tools/plot_vcd_board.py
Writes Part3_Verilog_FPGA/waveforms/P3_Q2_*.png with the title SahilSindiri_2025102065_<q>.
"""
import os
import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIM = os.path.join(ROOT, "Part3_Verilog_FPGA", "boolean_board_run", "sim")
OUT = os.path.join(ROOT, "Part3_Verilog_FPGA", "waveforms")
TITLE = "SahilSindiri_2025102065_"
INK, MUTED, GRID = "#1f2328", "#59636e", "#d0d7de"
SIG_C = "#1f5fa8"      # one hue for every trace: identity is given by the row label


def parse_vcd(path):
    """Return {full_name: [(t, value_str)]} and timescale in ns."""
    ids, scope, data, t = {}, [], {}, 0
    ts_ns = 1.0
    txt = open(path).read()
    m = re.search(r"\$timescale\s+(\d+)\s*(\w+)\s+\$end", txt)
    if m:
        ts_ns = int(m.group(1)) * {"s": 1e9, "ms": 1e6, "us": 1e3, "ns": 1, "ps": 1e-3, "fs": 1e-6}[m.group(2)]
    head, _, body = txt.partition("$enddefinitions")
    for tok in re.finditer(r"\$scope\s+\w+\s+(\S+)\s+\$end|\$upscope|\$var\s+\w+\s+(\d+)\s+(\S+)\s+(\S+)(?:\s+\[[^\]]*\])?\s+\$end", head):
        if tok.group(1):
            scope.append(tok.group(1))
        elif tok.group(0).startswith("$upscope"):
            scope.pop()
        else:
            ids.setdefault(tok.group(3), []).append(".".join(scope + [tok.group(4)]))
    for line in body.splitlines():
        line = line.strip()
        if not line or line.startswith("$"):
            continue
        if line[0] == "#":
            t = int(line[1:])
            continue
        if line[0] in "bB":
            val, code = line[1:].split()
        elif line[0] in "01xzXZ":
            val, code = line[0], line[1:]
        else:
            continue
        for n in ids.get(code, []):
            data.setdefault(n, []).append((t * ts_ns, val))
    return data


def find(data, suffix):
    for k in data:
        if k.endswith(suffix):
            return data[k]
    raise KeyError(suffix)


def fmt(v, base):
    if any(c in v for c in "xXzZ"):
        return "x"
    n = int(v, 2)
    return f"0x{n:02X}" if base == "hex" else str(n)


def draw(rows, t0, t1, title, fname, notes=(), clk_period=None, height=None):
    """rows: list of (label, changes, kind['bit'|'hex'|'dec'])."""
    n = len(rows)
    fig, ax = plt.subplots(figsize=(12, height or 0.55 * n + 1.4))
    for i, (lab, ch, kind) in enumerate(rows):
        y = n - 1 - i
        ch = [(t, v) for t, v in ch]
        pts = [(t0, None)]
        last = None
        for t, v in ch:
            if t <= t0:
                last = v
        seq = [(t0, last)] + [(t, v) for t, v in ch if t0 < t < t1] + [(t1, None)]
        for (ta, va), (tb, _) in zip(seq[:-1], seq[1:]):
            if va is None:
                continue
            if kind == "bit":
                lvl = y + (0.7 if va == "1" else 0.1)
                ax.plot([ta, tb], [lvl, lvl], color=SIG_C, lw=1.6, solid_capstyle="butt")
            else:
                d = min(0.25 * (clk_period or (t1 - t0) / 40), (tb - ta) / 3)
                xs = [ta, ta + d, tb - d, tb, tb - d, ta + d, ta]
                ys = [y + 0.4, y + 0.72, y + 0.72, y + 0.4, y + 0.08, y + 0.08, y + 0.4]
                ax.plot(xs, ys, color=SIG_C, lw=1.2)
                if tb - ta > (t1 - t0) / 45:
                    ax.text((ta + tb) / 2, y + 0.4, fmt(va, kind), ha="center", va="center", fontsize=8, color=INK)
        if kind == "bit":   # vertical edges
            for (ta, va), (tb, vb) in zip(seq[:-1], seq[1:-1] + [(t1, None)]):
                pass
            prev = seq[0][1]
            for t, v in seq[1:-1]:
                if prev is not None and v != prev:
                    ax.plot([t, t], [y + 0.1, y + 0.7], color=SIG_C, lw=1.6)
                prev = v
        ax.text(t0 - (t1 - t0) * 0.01, y + 0.4, lab, ha="right", va="center", fontsize=9, color=INK)
    if clk_period:
        k = int(t0 // clk_period)
        while k * clk_period < t1:
            ax.axvline(k * clk_period + clk_period / 2, color=GRID, lw=0.6, zorder=0)
            k += 1
    for (tx, txt) in notes:
        ax.axvline(tx, color="#b54708", lw=1.0, ls="--", zorder=0)
        ax.text(tx, n + 0.05, txt, ha="center", va="bottom", fontsize=8, color="#b54708", bbox=dict(fc="white", ec="none", pad=1))
    ax.set_xlim(t0, t1)
    ax.ticklabel_format(useOffset=False, style="plain", axis="x")
    ax.set_ylim(-0.2, n + 0.6)
    ax.set_yticks([])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.set_xlabel("time (ns)", color=MUTED, fontsize=9)
    ax.set_title(TITLE + title, fontsize=11, color=INK)
    fig.tight_layout()
    os.makedirs(OUT, exist_ok=True)
    fig.savefig(os.path.join(OUT, fname), dpi=170)
    plt.close(fig)
    print("wrote", fname)


def main():
    d = parse_vcd(os.path.join(SIM, "cla_4bit.vcd"))
    draw([("clk", find(d, "tb_cla_4bit_sync.clk"), "bit"),
          ("rst_n", find(d, "tb_cla_4bit_sync.rst"), "bit"),
          ("a", find(d, "tb_cla_4bit_sync.a"), "dec"),
          ("b", find(d, "tb_cla_4bit_sync.b"), "dec"),
          ("cin", find(d, "tb_cla_4bit_sync.cin"), "bit"),
          ("a_q", find(d, "uut.a_q"), "dec"),
          ("b_q", find(d, "uut.b_q"), "dec"),
          ("sum_comb", find(d, "uut.sum_comb"), "dec"),
          ("sum (reg)", find(d, "tb_cla_4bit_sync.sum"), "dec"),
          ("cout (reg)", find(d, "tb_cla_4bit_sync.cout"), "bit")],
         0, 86, "P3_Q2_board_cla4_tb", "P3_Q2_board_cla4_tb.png", clk_period=10,
         notes=[(25, "3+4=7"), (35, "15+0+1=16"), (45, "7+8=15"), (55, "9+9=18"), (65, "15+15+1=31")])

    d = parse_vcd(os.path.join(SIM, "simd_cla_8bit.vcd"))
    draw([("clk", find(d, "tb_simd_cla_8bit.clk"), "bit"),
          ("simd_mode", find(d, "tb_simd_cla_8bit.simd_mode"), "bit"),
          ("cin", find(d, "tb_simd_cla_8bit.cin"), "bit"),
          ("a", find(d, "tb_simd_cla_8bit.a"), "hex"),
          ("b", find(d, "tb_simd_cla_8bit.b"), "hex"),
          ("a_q", find(d, "uut.a_q"), "hex"),
          ("b_q", find(d, "uut.b_q"), "hex"),
          ("sum (reg)", find(d, "tb_simd_cla_8bit.sum"), "hex"),
          ("cout_low (reg)", find(d, "tb_simd_cla_8bit.cout_low"), "bit"),
          ("cout (reg)", find(d, "tb_simd_cla_8bit.cout"), "bit")],
         0, 86, "P3_Q2_board_simd8_tb", "P3_Q2_board_simd8_tb.png", clk_period=10,
         notes=[(25, "m0 FF+00+1"), (35, "m1 -> F0"), (45, "m0 2F+31=60"), (55, "m1 -> 50"), (65, "m1 -> 22"),
                (75, "m0 -> 1_32")])

    d = parse_vcd(os.path.join(SIM, "board_simd.vcd"))
    sync = find(d, "top.pb1")
    rise = [t for (t, v), (_, pv) in zip(sync[1:], sync[:-1]) if v == "1" and pv == "0"]
    sm = find(d, "top.sum")
    t_r = t_s = None
    for r in rise:                     # first sync edge whose vector gives a non-zero sum
        t_s = next((t for t, v in sm if t > r and v != "00000000"), None)
        if t_s is not None and t_s - r < 50:
            t_r = r
            break
    t0 = (t_r - 40) if t_r else 2999000
    notes = []
    if t_r and t_s:
        notes = [(t_r, "sync (PmodB 1) rises"), (t_s, f"sum changes: +{t_s - t_r:.0f} ns = 2 clocks")]
    draw([("clk 100 MHz", find(d, "tb_board_check_simd.clk"), "bit"),
          ("sync = pb1", sync, "bit"),
          ("a (mux)", find(d, "top.a"), "hex"),
          ("b (mux)", find(d, "top.b"), "hex"),
          ("a_q", find(d, "u_simd.a_q"), "hex"),
          ("b_q", find(d, "u_simd.b_q"), "hex"),
          ("sum_comb", find(d, "u_simd.sum_comb"), "hex"),
          ("sum (PMOD)", sm, "hex")],
         t0, t0 + 110, "P3_Q2_board_latency_sim", "P3_Q2_board_latency_sim.png", clk_period=10, notes=notes)


if __name__ == "__main__":
    main()
