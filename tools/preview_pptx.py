"""Approximate slide renderer for visual QA when LibreOffice is not available: draws shapes, pictures, text
(wrapped with real font metrics), tables and native column charts with matplotlib, and reports text that
overflows its box or runs off the slide.  Usage: python preview_pptx.py deck.pptx outdir"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, Rectangle
from matplotlib.font_manager import FontProperties, findfont
from matplotlib.textpath import TextPath
from PIL import Image
import io
from pptx import Presentation
from pptx.util import Emu

EMU_IN = 914400
SUB = {"Cambria": "DejaVu Serif", "Calibri": "DejaVu Sans"}   # wider than the real fonts -> conservative


_FONTS = {}


def tw(txt, size, bold, fam):
    from PIL import ImageFont
    key = (SUB.get(fam, "DejaVu Sans"), bold)
    if key not in _FONTS:
        _FONTS[key] = findfont(FontProperties(family=key[0], weight="bold" if bold else "normal"))
    f = ImageFont.truetype(_FONTS[key], 100)
    return f.getlength(txt) / 100 * size / 72.0 * 0.90   # inches (DejaVu is ~10 % wider than Calibri/Cambria)


def wrap_para(runs, width_in):
    """runs: list of (text, size, bold, fam). Returns line count and max size."""
    words = []
    for t, sz, b, fam in runs:
        for w in t.replace("\n", " ").split(" "):
            words.append((w, sz, b, fam))
    lines, cur = 1, 0.0
    msz = max((r[1] for r in runs), default=12)
    for w, sz, b, fam in words:
        ww = tw(w + " ", sz, b, fam)
        if cur + ww > width_in and cur > 0:
            lines += 1
            cur = ww
        else:
            cur += ww
    return lines, msz


def render(path, outdir):
    prs = Presentation(path)
    SW, SH = prs.slide_width / EMU_IN, prs.slide_height / EMU_IN
    os.makedirs(outdir, exist_ok=True)
    issues = []
    for k, s in enumerate(prs.slides, 1):
        fig = plt.figure(figsize=(SW, SH), dpi=80)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, SW)
        ax.set_ylim(SH, 0)
        ax.axis("off")
        try:
            bg = "#" + str(s.background.fill.fore_color.rgb)
        except Exception:
            bg = "#ffffff"
        ax.add_patch(Rectangle((0, 0), SW, SH, color=bg))
        boxes = []
        for sh in s.shapes:
            x, y = sh.left / EMU_IN, sh.top / EMU_IN
            w, h = sh.width / EMU_IN, sh.height / EMU_IN
            if x < -0.01 or y < -0.01 or x + w > SW + 0.01 or y + h > SH + 0.01:
                issues.append(f"slide {k}: shape '{sh.name}' off slide ({x:.2f},{y:.2f},{w:.2f},{h:.2f})")
            if sh.shape_type == 13:   # picture
                im = Image.open(io.BytesIO(sh.image.blob))
                ax.imshow(im, extent=(x, x + w, y + h, y), aspect="auto", zorder=2)
                boxes.append((x, y, w, h, "pic"))
                continue
            if sh.has_chart if hasattr(sh, "has_chart") else False:
                ch = sh.chart
                ax.add_patch(Rectangle((x, y), w, h, fill=False, ec="#cccccc", lw=0.5, zorder=2))
                plot = ch.plots[0]
                cats = list(plot.categories)
                ser = list(plot.series)
                vals = [list(se.values) for se in ser]
                vmax = max(max(v) for v in vals) or 1
                n, m = len(ser), len(cats)
                px0, px1, py0, py1 = x + 0.5, x + w - 0.2, y + h - 0.9, y + (0.6 if ch.has_title else 0.3)
                gw = (px1 - px0) / m
                bw = gw * 0.75 / n
                for j in range(m):
                    for i in range(n):
                        bh = vals[i][j] / vmax * (py0 - py1) * 0.85
                        col = "#" + str(ser[i].format.fill.fore_color.rgb)
                        bx = px0 + j * gw + gw * 0.125 + i * bw
                        ax.add_patch(Rectangle((bx, py0 - bh), bw * 0.95, bh, color=col, zorder=3))
                        ax.text(bx + bw / 2, py0 - bh - 0.05, f"{vals[i][j]:.3g}", ha="center", va="bottom", fontsize=7, zorder=4)
                    ax.text(px0 + (j + 0.5) * gw, py0 + 0.1, str(cats[j]), ha="center", va="top", fontsize=8, wrap=True)
                if ch.has_title:
                    ax.text(x + w / 2, y + 0.1, ch.chart_title.text_frame.text, ha="center", va="top", fontsize=10, weight="bold")
                if ch.has_legend:
                    ax.text(x + w / 2, y + h - 0.25, "   ".join(se.name for se in ser), ha="center", fontsize=8)
                boxes.append((x, y, w, h, "chart"))
                continue
            if sh.has_table if hasattr(sh, "has_table") else False:
                tb = sh.table
                rh = h / len(tb.rows)
                cw = [c.width / EMU_IN for c in tb.columns]
                for r, row in enumerate(tb.rows):
                    cx = x
                    for c, cell in enumerate(row.cells):
                        try:
                            fc = "#" + str(cell.fill.fore_color.rgb)
                        except Exception:
                            fc = "#ffffff"
                        ax.add_patch(Rectangle((cx, y + r * rh), cw[c], rh, fc=fc, ec="#bbbbbb", lw=0.5, zorder=2))
                        ax.text(cx + 0.08, y + r * rh + rh / 2, cell.text, va="center", fontsize=11, zorder=3,
                                color="white" if r == 0 else "black")
                        cx += cw[c]
                boxes.append((x, y, w, h, "table"))
                continue
            # autoshape fill
            try:
                if sh.fill.type == 1:
                    col = "#" + str(sh.fill.fore_color.rgb)
                    if sh.shape_type == 1 and "Oval" in sh.name:
                        ax.add_patch(Ellipse((x + w / 2, y + h / 2), w, h, color=col, zorder=1))
                    else:
                        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.08",
                                                    color=col, zorder=1))
            except Exception:
                pass
            if sh.has_text_frame and sh.text_frame.text.strip():
                tf = sh.text_frame
                ml = (tf.margin_left or 0) / EMU_IN
                ty = y + (tf.margin_top or 0) / EMU_IN
                need = 0.0
                for p in tf.paragraphs:
                    runs = [(r.text, r.font.size.pt if r.font.size else 18, bool(r.font.bold), r.font.name or "Calibri")
                            for r in p.runs]
                    if not runs:
                        continue
                    indent = 0.28 if p._p.pPr is not None and p._p.pPr.get("marL") else 0
                    nl, msz = wrap_para(runs, w - 2 * ml - indent)
                    lh = msz * 1.2 / 72
                    sa = (p.space_after.pt / 72) if p.space_after else 0
                    txt = "".join(r[0] for r in runs)
                    col = "#" + str(p.runs[0].font.color.rgb) if p.runs and p.runs[0].font.color and p.runs[0].font.color.type else "#000000"
                    ha = {2: "center", 3: "right"}.get(p.alignment, "left") if p.alignment else "left"
                    tx = x + ml + indent if ha == "left" else (x + w / 2 if ha == "center" else x + w - ml)
                    if sh.shape_type != 1:
                        import textwrap
                        cpl = max(8, int(len(txt) / nl) + 1)
                        ax.text(tx, ty + need, textwrap.fill(("• " if indent else "") + txt, cpl), va="top", ha=ha,
                                fontsize=msz, color=col, family=SUB.get(runs[0][3], "DejaVu Sans"),
                                weight="bold" if runs[0][2] else "normal", zorder=4, linespacing=1.15)
                    else:
                        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=msz, color=col, zorder=4)
                    need += nl * lh + sa
                if sh.shape_type != 1 and need > h + 0.05:
                    issues.append(f"slide {k}: text box '{tf.text[:40]}' needs {need:.2f} in, has {h:.2f} in")
                if sh.shape_type != 1:
                    boxes.append((x, y, w, max(h, need), "text"))
        # overlap check between text boxes and pictures/charts/text
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                if "text" not in (a[4], b[4]):
                    continue
                ox = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
                oy = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
                if ox > 0.05 and oy > 0.05:
                    issues.append(f"slide {k}: overlap {a[4]}@({a[0]:.1f},{a[1]:.1f}) with {b[4]}@({b[0]:.1f},{b[1]:.1f}) "
                                  f"by {ox:.2f} x {oy:.2f} in")
        fig.savefig(os.path.join(outdir, f"slide-{k:02d}.png"))
        plt.close(fig)
    return issues


if __name__ == "__main__":
    for i in render(sys.argv[1], sys.argv[2]):
        print(i)
