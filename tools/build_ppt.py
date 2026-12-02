"""Final presentation (.pptx) of the VLSI course project: four iterations compared question by question.
Run with the project venv:  .venv_pptx/bin/python tools/build_ppt.py   -> final_report/SahilSindiri_2025102065_FinalPresentation.pptx
Charts are native PowerPoint charts (editable); layouts, circuit plots and MAGIC screenshots are images."""
import json, os, sys

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt, Emu
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compare_iterations as CMP

FV = os.path.abspath(os.path.join(HERE, ".."))
B3 = os.path.join(FV, "build_iteration3", "shots")
B4 = os.path.join(FV, "build_iteration4", "shots")
B2 = os.path.join(FV, "build_compare", "iteration2", "shots")
P3W = os.path.join(FV, "Part3_Verilog_FPGA", "waveforms")
OUT = os.path.join(FV, "final_report", "SahilSindiri_2025102065_FinalPresentation.pptx")
D = CMP.collect()

# ---------------------------------------------------------------- design tokens
HEX = lambda h: RGBColor.from_string(h)
DARK, DARK2 = "0E2A30", "16404A"          # deep teal-charcoal (silicon / die colour)
INK, INK2, MUTED = "1B1B1B", "3D3D3A", "6B6A66"
LIGHT, CARD, LINE = "FFFFFF", "F2F5F6", "D9DEE0"
ACC = "E0A33A"                            # copper accent (metal layers)
IT = ["2A78D6", "EB6834", "1BAF7A", "9A4FD0"]       # iteration colours, same as every graph in the report
HEAD, BODY = "Cambria", "Calibri"
W, H = Inches(13.333), Inches(7.5)

prs = Presentation()
prs.slide_width, prs.slide_height = W, H
BLANK = prs.slide_layouts[6]


def slide(dark=False):
    s = prs.slides.add_slide(BLANK)
    bg = s.background.fill
    bg.solid()
    bg.fore_color.rgb = HEX(DARK if dark else LIGHT)
    return s


def text(s, x, y, w, h, runs, size=16, color=INK, font=BODY, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, name=None, spacing=None):
    """runs: str, or list of paragraphs; a paragraph is str or list of (text, {bold, color, size, italic})."""
    tb = s.shapes.add_textbox(x, y, w, h)
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.02)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = anchor
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if spacing:
            p.space_after = Pt(spacing)
        for t, o in ([(para, {})] if isinstance(para, str) else para):
            r = p.add_run()
            r.text = t
            f = r.font
            f.name = o.get("font", font)
            f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold)
            f.italic = o.get("italic", False)
            f.color.rgb = HEX(o.get("color", color))
    return tb


def bullets(s, x, y, w, h, items, size=16, color=INK, gap=8):
    tb = s.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.02)
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        pPr = p._p.get_or_add_pPr()
        pPr.set("marL", str(Inches(0.28)))
        pPr.set("indent", str(-Inches(0.22)))
        bu = pPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}buChar", {"char": "•"})
        pPr.append(bu)
        for t, o in ([(it, {})] if isinstance(it, str) else it):
            r = p.add_run()
            r.text = t
            r.font.name = BODY
            r.font.size = Pt(o.get("size", size))
            r.font.bold = o.get("bold", False)
            r.font.color.rgb = HEX(o.get("color", color))
    return tb


def title(s, t, sub=None, dark=False):
    text(s, Inches(0.6), Inches(0.38), Inches(12.1), Inches(0.75), t, size=32, font=HEAD, bold=True,
         color=LIGHT if dark else INK, name="Title")
    if sub:
        text(s, Inches(0.6), Inches(1.08), Inches(12.1), Inches(0.45), sub, size=16,
             color="BFD3D8" if dark else MUTED, name="Subtitle")


def footer(s, n, dark=False):
    text(s, Inches(0.6), Inches(7.05), Inches(8), Inches(0.3), "Sahil Sindiri · 2025102065 · VLSI Design, Monsoon 2026",
         size=10, color="8FB3BB" if dark else MUTED)
    text(s, Inches(11.7), Inches(7.05), Inches(1.0), Inches(0.3), str(n), size=10, color="8FB3BB" if dark else MUTED,
         align=PP_ALIGN.RIGHT)


def rect(s, x, y, w, h, fill=CARD, line=None, rounded=True):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE, x, y, w, h)
    if rounded:
        sh.adjustments[0] = 0.06
    sh.fill.solid()
    sh.fill.fore_color.rgb = HEX(fill)
    if line:
        sh.line.color.rgb = HEX(line)
        sh.line.width = Pt(1)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def dot(s, x, y, d, color, label=None, size=14):
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, x, y, d, d)
    c.fill.solid()
    c.fill.fore_color.rgb = HEX(color)
    c.line.fill.background()
    c.shadow.inherit = False
    if label:
        tf = c.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = label
        r.font.size = Pt(size)
        r.font.bold = True
        r.font.name = BODY
        r.font.color.rgb = HEX(LIGHT)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return c


def image(s, path, x, y, w=None, h=None, box=None):
    """Place an image; with box=(w, h) it is fitted inside the box and centred."""
    if not os.path.exists(path):
        rect(s, x, y, box[0] if box else w, box[1] if box else h, fill="FFE9E9")
        text(s, x, y, Inches(4), Inches(0.4), f"missing: {os.path.basename(path)}", size=11, color="A00000")
        return None
    iw, ih = Image.open(path).size
    if box:
        bw, bh = box
        sc = min(bw / iw, bh / ih)
        w, h = int(iw * sc), int(ih * sc)
        x, y = x + (bw - w) // 2, y + (bh - h) // 2
        return s.shapes.add_picture(path, x, y, w, h)
    return s.shapes.add_picture(path, x, y, w, h)


def chart(s, x, y, w, h, cats, series, fmt='0', title_=None, names=("Iteration 1", "Iteration 2", "Iteration 3", "Iteration 4"),
          colors=IT, legend=True, label_size=11):
    """series: per-iteration value lists (None -> 0 with no label)."""
    cd = CategoryChartData()
    cd.categories = cats
    for nm, vals in zip(names, series):
        cd.add_series(nm, [v if v is not None else 0 for v in vals])
    gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, x, y, w, h, cd)
    ch = gf.chart
    ch.font.name = BODY
    ch.font.size = Pt(12)
    ch.font.color.rgb = HEX(INK2)
    ch.has_title = bool(title_)
    if title_:
        ch.chart_title.text_frame.text = title_
        tp = ch.chart_title.text_frame.paragraphs[0]
        tp.runs[0].font.size = Pt(14)
        tp.runs[0].font.bold = True
        tp.runs[0].font.color.rgb = HEX(INK)
    ch.has_legend = legend
    if legend:
        ch.legend.position = XL_LEGEND_POSITION.BOTTOM
        ch.legend.include_in_layout = False
        ch.legend.font.size = Pt(12)
    plot = ch.plots[0]
    plot.gap_width = 70
    plot.overlap = -8
    for i, ser in enumerate(plot.series):
        ser.format.fill.solid()
        ser.format.fill.fore_color.rgb = HEX(colors[i])
        ser.invert_if_negative = False
        ser.data_labels.show_value = True
        ser.data_labels.number_format = fmt
        ser.data_labels.number_format_is_linked = False
        ser.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
        ser.data_labels.font.size = Pt(label_size)
        ser.data_labels.font.color.rgb = HEX(INK)
    va = ch.value_axis
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = HEX("E4E3DF")
    va.format.line.fill.background()
    va.tick_labels.font.size = Pt(11)
    va.tick_labels.font.color.rgb = HEX(MUTED)
    ca = ch.category_axis
    ca.tick_labels.font.size = Pt(12)
    ca.format.line.color.rgb = HEX(LINE)
    ca.has_major_gridlines = False
    return ch


def stat(s, x, y, w, value, label, color, sub=None, vsize=38):
    rect(s, x, y, w, Inches(1.75), fill=CARD)
    dot(s, x + Inches(0.25), y + Inches(0.25), Inches(0.3), color)
    text(s, x + Inches(0.65), y + Inches(0.2), w - Inches(0.8), Inches(0.4), label, size=14, color=INK2, bold=True)
    text(s, x + Inches(0.25), y + Inches(0.6), w - Inches(0.4), Inches(0.72), value, size=vsize, font=HEAD, bold=True, color=INK)
    if sub:
        text(s, x + Inches(0.25), y + Inches(1.34), w - Inches(0.4), Inches(0.34), sub, size=12, color=MUTED)


def notes(s, t):
    s.notes_slide.notes_text_frame.text = t


V = lambda a, i: a[i] if a and a[i] is not None else None
ps = lambda v: "–" if v is None else f"{v * 1e12:.0f} ps"
mhz = lambda v: "–" if not v else f"{v / 1e6:.0f}"
T = CMP.T
fm, pw, ad, P = D["fmax"], D["power"], D["adder"], D["p2"]
f1, f2, f3, f4 = fm["post"]["f_verified_report"]
final_it = 4 if (f4 and f2 and f4 > f2 and f4 >= (f3 or 0)) else (3 if (f3 and f2 and f3 > f2) else 2)
pct_ = lambda a, b: f"{(a / b - 1) * 100:+.0f} %" if a and b else "–"
n = 0


def nxt(dark=False):
    global n
    n += 1
    s = slide(dark)
    footer(s, n, dark)
    return s


# ================================================================== 1 title
s = nxt(True)
text(s, Inches(0.8), Inches(1.5), Inches(12.0), Inches(1.0), "4-bit CLA, SIMD 8-bit adder and FPGA",
     size=40, font=HEAD, bold=True, color=LIGHT)
text(s, Inches(0.8), Inches(2.55), Inches(11.5), Inches(0.7),
     "Four design iterations in TSMC 180 nm: static CMOS, dual-rail domino and a TSPC flip-flop", size=22, color="BFD3D8")
for i, (lab, sub) in enumerate((("Iteration 1", "static CMOS, NAND XOR"), ("Iteration 2", "static CMOS, AOI XOR, sized"),
                                ("Iteration 3", "dual-rail domino"), ("Iteration 4", "TSPC DFF + speed layout"))):
    x = Inches(0.8 + i * 3.05)
    dot(s, x, Inches(4.0), Inches(0.5), IT[i], str(i + 1), 16)
    text(s, x + Inches(0.65), Inches(3.95), Inches(2.4), Inches(0.35), lab, size=16, bold=True, color=LIGHT)
    text(s, x + Inches(0.65), Inches(4.3), Inches(2.4), Inches(0.6), sub, size=13, color="BFD3D8")
text(s, Inches(0.8), Inches(5.5), Inches(11.5), Inches(0.9),
     [[("Sahil Sindiri", {"bold": True, "color": LIGHT}), ("  ·  Roll no. 2025102065", {"color": "BFD3D8"})],
      [("VLSI Design, Monsoon 2026, IIIT Hyderabad", {"color": "BFD3D8"})]], size=16)
notes(s, "Introduce the project: Part I a registered 4-bit carry look-ahead adder, Part II a SIMD-reconfigurable "
         "8-bit adder, Part III Verilog and FPGA. The design went through four iterations: the third tried dynamic logic, the fourth a faster flip-flop and layout.")

# ================================================================== 2 roadmap
s = nxt()
title(s, "Four iterations, one decision rule", "Speed is the priority; a later iteration replaces iteration 2 only if it is better")
cards = [("Iteration 1", IT[0], ["Static CMOS", "XOR from four NAND2 (3 levels)", "Minimum-size gates",
                                  f"Verified {mhz(f1)} MHz post-layout"]),
         ("Iteration 2", IT[1], ["Static CMOS", "XOR = INV + AOI22 (2 levels)", "Logical-effort sizing",
                                  f"Verified {mhz(f2)} MHz post-layout"]),
         ("Iteration 3", IT[2], ["Dual-rail footed domino", "Every block = 1 domino stage", "Self-generated precharge pulse",
                                  f"Verified {mhz(f3)} MHz post-layout"]),
         ("Iteration 4", IT[3], ["Iteration 2 adder", "TSPC flip-flop (13 T)", "Bit-sliced floor plan, low-C routing",
                                  f"Verified {mhz(f4)} MHz post-layout"])]
for i, (lab, c, its) in enumerate(cards):
    x = Inches(0.5 + i * 3.1)
    rect(s, x, Inches(1.8), Inches(2.9), Inches(4.0))
    dot(s, x + Inches(0.25), Inches(2.1), Inches(0.5), c, str(i + 1), 16)
    text(s, x + Inches(0.9), Inches(2.13), Inches(1.95), Inches(0.5), lab, size=19, font=HEAD, bold=True)
    bullets(s, x + Inches(0.25), Inches(2.9), Inches(2.5), Inches(2.8), its, size=15)
text(s, Inches(0.6), Inches(6.1), Inches(12), Inches(0.6),
     [[("Outcome: ", {"bold": True}), (f"iteration {final_it} is the final design", {"bold": True, "color": IT[final_it - 1]}),
       (" (verified post-layout clock frequency decides).", {})]], size=18)
notes(s, "Iterations 1 and 2 were presented at the mid-submission. Iterations 3 and 4 repeat every question of Parts I "
         "and II: schematic, layout, DRC, extraction, LVS and post-layout simulation.")

# ================================================================== 3 Part I architecture
s = nxt()
title(s, "Part I: registered 4-bit carry look-ahead adder", "Fig. 1(i): 9 input DFFs → PG → CLA → Sum → 5 output DFFs")
image(s, os.path.join(B2, "FP_top4.png"), Inches(0.6), Inches(1.7), box=(Inches(5.2), Inches(5.2)))
bullets(s, Inches(6.2), Inches(1.8), Inches(6.5), Inches(5.0), [
    [("PG: ", {"bold": True}), ("p = a XOR b, g = a·b", {})],
    [("CLA: ", {"bold": True}), ("every carry expanded to a full sum of products, no ripple: c4 = g3 + p3g2 + p3p2g1 + p3p2p1g0 + p3p2p1p0c0", {})],
    [("Sum: ", {"bold": True}), ("s = p XOR c, each bit drives the 20λ/10λ load inverter", {})],
    [("Flip-flop: ", {"bold": True}), ("six-NAND positive-edge DFF in iterations 1–3, TSPC in iteration 4", {})],
    [("Iteration 2: ", {"bold": True}), ("XOR = INV + AOI22, NAND-NAND carries, NAND-k stacks widened k×", {})],
    [("Iteration 3: ", {"bold": True}), ("the same equations on true and false rails in domino logic", {})],
    [("Iteration 4: ", {"bold": True}), ("iteration 2 adder, TSPC flip-flops, bit-sliced layout", {})],
], size=16)
notes(s, "Floor plan shown is iteration 2. Inputs launched at edge k, captured at edge k+1; T must cover tclk-q + tpd + tsetup.")

# ================================================================== 4 domino idea
s = nxt()
title(s, "Iteration 3: dual-rail domino", "NMOS-only pull-down networks, one stage per block, precharged every cycle")
image(s, os.path.join(B3, "stick", "STICK_dc4.png"), Inches(0.6), Inches(1.7), box=(Inches(6.4), Inches(4.9)))
bullets(s, Inches(7.3), Inches(1.8), Inches(5.4), Inches(5.0), [
    [("Why domino: ", {"bold": True}), ("no PMOS pull-up network, so inputs see only NMOS gates and a whole carry expression fits in one stage", {})],
    [("Why dual rail: ", {"bold": True}), ("domino outputs only rise, so XOR needs both rails: pt = a·b' + a'·b, pf = a·b + a'·b'", {})],
    [("Carries: ", {"bold": True}), ("ct from g, pt, c0t; cf from k, pt, c0f; 8 domino gates", {})],
    [("Sum: ", {"bold": True}), ("s = pt·cf + pf·ct", {})],
    [("Every gate: ", {"bold": True}), ("CK precharge PMOS, CK footer NMOS, 4λ keeper and output inverter", {})],
], size=16)
text(s, Inches(0.6), Inches(6.6), Inches(6.4), Inches(0.35), "Stick diagram of the c4 domino carry gate (dc4)", size=11, color=MUTED)
notes(s, "Domino logic removes the PMOS network from the logic, which lowers the input capacitance. Its outputs only rise "
         "during evaluation, so non-monotonic functions like XOR need both polarities: dual rail.")

# ================================================================== 5 pulsed precharge
cr = D["adder"]["post"]
c3p = json.load(open(os.path.join(FV, "build_iteration3", "results", "it3", "critical_post.json"))) \
    if os.path.exists(os.path.join(FV, "build_iteration3", "results", "it3", "critical_post.json")) else {}
s = nxt()
title(s, "Clocking the domino adder", "A pulse generator turns each clk edge into a precharge window")
image(s, os.path.join(B3, "IT3_P1_Q9_critical_post.png"), Inches(0.6), Inches(1.7), box=(Inches(7.2), Inches(5.1)))
stat(s, Inches(8.2), Inches(1.8), Inches(4.5), ps(c3p.get("pre_win")), "Precharge window (CK low)", IT[2],
     "covers DFF tclk-q and the rail reset")
stat(s, Inches(8.2), Inches(3.75), Inches(4.5), ps(c3p.get("clk_ck")), "clk edge → evaluation starts", IT[2],
     "dead time in every cycle")
text(s, Inches(8.2), Inches(5.75), Inches(4.5), Inches(1.1),
     "CK = NAND(clk, clk delayed by 7 inverters), buffered to the 34 precharge/footer gates.", size=14, color=INK2)
notes(s, "Evaluation cannot start until the flip-flop outputs are stable and all dynamic nodes are precharged. "
         "Narrower precharge devices or a shorter pulse (variants A to C) failed functionally.")

# ================================================================== 5b iteration 4: TSPC
fd = D["dff"]["post"]
ov2 = fd["tsu"][1] + fd["tcq"][1]
ov4 = (fd["tsu"][3] or 0) + (fd["tcq"][3] or 0)
s = nxt()
title(s, "Iteration 4: TSPC flip-flop", "Iteration 2 spent ~30 % of every cycle inside the six-NAND flip-flops")
image(s, os.path.join(B4, "IT4_MAG_dff.png"), Inches(0.6), Inches(1.7), box=(Inches(6.6), Inches(4.4)))
text(s, Inches(0.6), Inches(6.15), Inches(6.6), Inches(0.35), "MAGIC layout of the 13-transistor TSPC flip-flop (DRC = 0)",
     size=11, color=MUTED)
stat(s, Inches(7.6), Inches(1.8), Inches(5.1), ps(ov2), "It. 2: tclk-q + tsetup", IT[1], "six-NAND DFF, post-layout")
stat(s, Inches(7.6), Inches(3.75), Inches(5.1), ps(ov4), "It. 4: tclk-q + tsetup", IT[3], "TSPC DFF, post-layout")
text(s, Inches(7.6), Inches(5.75), Inches(5.1), Inches(1.2),
     "Single clock, no inverted clock: p-latch → precharged stage → n-latch → inverter. clk→Q is three gates with no "
     "feedback loop to resolve.", size=14, color=INK2)
notes(s, "Change A. The adder is unchanged from iteration 2. The TSPC sizing came from a 192-combination sweep that "
         "minimised tclk-q + tsetup with the real PG load.")

# ================================================================== 5c iteration 4: layout
s = nxt()
title(s, "Iteration 4: speed-oriented layout", "Low-capacitance routing helped less than expected; the bit-sliced floor plan helped area")
image(s, os.path.join(FV, "comparison", "graphs", "IT4_parasitics.png"), Inches(0.5), Inches(1.6), box=(Inches(6.6), Inches(3.0)))
image(s, os.path.join(B4, "IT4_FP_top4.png"), Inches(7.4), Inches(1.6), box=(Inches(5.4), Inches(5.2)))
bullets(s, Inches(0.6), Inches(4.8), Inches(6.5), Inches(2.1), [
    "Metal2 has >10× the capacitance per length of metal3/4, so the new router weights each layer by its capacitance",
    "Ground C on critical nets −20…50 %, but coupling rose: no net delay gain from routing alone",
    "Bit-sliced columns: shorter carry wires (≈1 % faster adder) and a much smaller layout",
], size=14)
notes(s, "Change D. The parasitic breakdown shows device and junction capacitance dominate after layout; routing cannot "
         "remove them. A latent router bug (stacked vias overwriting each other) was found and fixed; LVS matches.")

# ================================================================== 6 Q2 devices + Q3 block delays
s = nxt()
title(s, "Q1–Q3: size and block delays", "Domino blocks evaluate fast, but the dual-rail design is larger")
dv = D["devices"]
chart(s, Inches(0.5), Inches(1.6), Inches(6.1), Inches(5.2), ["PG", "CLA", "Sum", "4-bit adder"],
      T([dv["pg4"], dv["cla"], dv["sum4"], dv["cla4"]]), title_="Transistors per block")
b = D["blocks"]["pre"]
chart(s, Inches(6.8), Inches(1.6), Inches(6.1), Inches(5.2), ["PG", "CLA", "Sum"],
      [[v * 1e12 if v else None for v in x] for x in T([b["PG"], b["CLA"], b["Sum"]])],
      title_="Block delay, schematic (ps)")
notes(s, "Iteration 3 block delays are measured from CK rising. The domino PG and Sum blocks match the static XOR; the "
         "dual-rail carry gate with five parallel branches is slower.")

# ================================================================== 7 Q4 DFF
s = nxt()
title(s, "Q4: flip-flop setup, hold and clock-to-Q", "Iterations 2 and 3 share the six-NAND DFF; iteration 4 uses TSPC")
f = D["dff"]["post"]
chart(s, Inches(0.5), Inches(1.6), Inches(7.6), Inches(5.2), ["t setup", "t hold", "t clk-q"],
      [[v * 1e12 if v is not None else None for v in x] for x in T([f["tsu"], f["th"], f["tcq"]])], title_="Post-layout DFF timing (ps)")
bullets(s, Inches(8.4), Inches(1.9), Inches(4.4), Inches(4.8), [
    "Data swept against the clock edge; t setup and t hold at 10 % tclk-q degradation",
    "Iteration 2's wider NAND gates drive the internal latch nodes harder, which improves t setup",
    "In the domino design q and qb must both settle before CK rises, inside the precharge window",
    f"TSPC (iteration 4): tclk-q + tsetup {ps(ov4)} instead of {ps(ov2)}",
], size=16)
notes(s, "Setup and hold come from the characterisation sweeps of the mid-submission; iteration 3 reuses the iteration 2 cell.")

# ================================================================== 8 Q5/Q8 layouts
s = nxt()
title(s, "Q5 and Q8: layouts, DRC = 0, post-layout verified", "Complete registered circuit of iterations 2, 3 and 4")
dm = D["dims_um"]["top4"]
for k, (src, it_) in enumerate(((B2, 1), (B3, 2), (B4, 3))):
    fn = "MAG_top4.png" if it_ < 3 else "IT4_MAG_top4.png"
    x = Inches(0.5 + k * 4.15)
    image(s, os.path.join(src, fn), x, Inches(1.6), box=(Inches(4.0), Inches(4.7)))
    text(s, x, Inches(6.4), Inches(4.0), Inches(0.5), f"Iteration {it_ + 1}: {dm[it_][0]:.0f} × {dm[it_][1]:.0f} µm, "
         f"{dv['top4'][it_]} transistors", size=13, color=INK2, align=PP_ALIGN.CENTER)
notes(s, "Euler-path cells on a common 132λ template; grouped placement; point-to-point routing on a 10λ grid, metal1 to "
         "metal4. Iteration 3 LVS was checked with a graph-isomorphism comparison because netgen is not installed.")

# ================================================================== 9 Q7 floorplan / area
s = nxt()
title(s, "Q7: floor plan and area", "Iteration 4 floor plan: one column per bit, data flows upwards")
image(s, os.path.join(B4, "IT4_FP_top4.png"), Inches(0.6), Inches(1.6), box=(Inches(4.6), Inches(5.3)))
ar = D["area_um2"]
chart(s, Inches(5.5), Inches(1.6), Inches(7.3), Inches(5.2), ["4-bit adder + loads", "complete circuit"],
      [[v / 1e3 for v in x] for x in T([ar["add4l"], ar["top4"]])], fmt="0.0", title_="Layout area (×1000 µm²)")
notes(s, "Pitches: 10λ poly and routing grid; the DFF, PG and sum groups repeat at fixed horizontal pitches. "
         "The domino layout is larger because each bit has two rails and every gate has precharge, footer, keeper and inverter. "
         "Iteration 4 has the fewest transistors; only the minimum-size iteration 1 is smaller in area.")

# ================================================================== 10 Q6/Q9 critical path
s = nxt()
title(s, "Q6 and Q9: critical path", "Iteration 4 has the shortest clock-edge-to-sum path")
a_ = D["adder"]["post"]
cats = ["hint vector A=1111, B=0000", "true worst case"]
chart(s, Inches(0.5), Inches(1.6), Inches(7.4), Inches(5.2), cats,
      [[v * 1e12 if v else None for v in x] for x in T([a_["hint"], a_["worst"]])], title_="Adder delay, post-layout (ps)")
clk2 = D["full"]["post"]["clk2s"]
stat(s, Inches(8.3), Inches(1.5), Inches(4.4), ps(D["dff"]["post"]["tcq"][1] + a_["worst"][1]),
     "It. 2: tclk-q + worst tpd", IT[1], "six-NAND DFF + adder")
stat(s, Inches(8.3), Inches(3.3), Inches(4.4), ps(a_["worst_from_clk3"]), "It. 3: clk edge → slowest output", IT[2],
     f"= clk→CK {ps(a_['clk_ck'])} + worst evaluation")
stat(s, Inches(8.3), Inches(5.1), Inches(4.4),
     ps((D["dff"]["post"]["tcq"][3] or 0) + (a_["worst"][3] or 0)) if a_["worst"][3] else "–",
     "It. 4: tclk-q + worst tpd", IT[3], "TSPC DFF + same adder")
notes(s, "For the static designs the worst case came from a vector-pair search; the hint vector is not the worst. "
         "For domino logic the previous vector does not matter, so all 512 single vectors cover every case.")

# ================================================================== 11 Q10 fmax
s = nxt()
title(s, "Q10: maximum clock frequency", "Verified by simulating the complete post-layout circuit with the worst vector pair")
for i, v in enumerate((f1, f2, f3, f4)):
    stat(s, Inches(0.5 + i * 3.1), Inches(1.7), Inches(2.9), f"{mhz(v)} MHz", f"Iteration {i + 1}", IT[i],
         f"T = {1e12 / v:.0f} ps" if v else None, vsize=30)
ff = fm["post"]
chart(s, Inches(0.5), Inches(3.7), Inches(12.3), Inches(3.25), ["formula 1/(tpd+tsu+th), true worst", "verified by simulation"],
      [[v / 1e6 if v else None for v in x] for x in T([ff["f_formula_true"], ff["f_verified_report"]])], legend=True)
notes(s, "The formula omits tclk-q for the static designs and is therefore optimistic. For the domino design the "
         "clk-to-CK delay is part of tpd, so its formula value is close to the verified one.")

# ================================================================== 12 Q11 power
s = nxt()
title(s, "Q11: power and power-delay product", "Each design at its own verified f max, 10 random vectors")
pp = pw["post"]
chart(s, Inches(0.5), Inches(1.6), Inches(6.1), Inches(5.2), ["average power (mW)"],
      [[v * 1e3 if v else None] for v in pp["P"]], fmt="0.00", title_="Average power (mW)")
chart(s, Inches(6.8), Inches(1.6), Inches(6.1), Inches(5.2), ["energy / cycle", "PDP = P × tpd"],
      [[(e or 0) * 1e12, (q or 0) * 1e12] for e, q in zip(pp["E_cycle"], pp["PDP"])], fmt="0.00", title_="Energy (pJ)")
notes(s, "Domino logic precharges and possibly discharges every dynamic node in every cycle, one rail of every signal "
         "switches, and the CK net toggles twice per cycle: its energy per cycle is much higher. Iteration 4 runs faster, so its "
         "average power rises with f, while its energy per cycle stays close to iteration 2.")

# ================================================================== 13 Part II architecture
s = nxt()
title(s, "Part II: SIMD-reconfigurable 8-bit adder", "Two 4-bit CLAs; a gating cell passes or blocks the inter-nibble carry")
for k, pth in enumerate((os.path.join(B2, "MAG_simd8.png"), os.path.join(B3, "MAG_simd8.png"),
                         os.path.join(B4, "IT4_MAG_simd8.png"))):
    image(s, pth, Inches(0.5 + k * 3.0), Inches(1.6), box=(Inches(2.9), Inches(4.9)))
bullets(s, Inches(9.6), Inches(1.8), Inches(3.3), Inches(5.0), [
    [("Mode 0: ", {"bold": True}), ("cin,hi = cout,lo, one 8-bit adder", {})],
    [("Mode 1: ", {"bold": True}), ("cin,hi = 0, two independent 4-bit lanes", {})],
    [("It. 2 gate: ", {"bold": True}), ("INV + NAND2 + INV", {})],
    [("It. 3 gate: ", {"bold": True}), ("dual rail: ct·mode' and cf + mode", {})],
], size=15)
text(s, Inches(0.5), Inches(6.6), Inches(8.9), Inches(0.35), "Layouts of iterations 2, 3 and 4 (left to right, all DRC = 0)",
     size=11, color=MUTED)
notes(s, "In domino form the gating cell must produce both carry-in rails; in mode 1 the false rail is forced high, which "
         "tells the upper nibble its carry-in is a valid zero.")

# ================================================================== 14 Part II delays
s = nxt()
title(s, "Part II Q2–Q3: delay in both modes", "Worst-case carry vector A = 0xFF, B = 0x00, post-layout")
pq = P["post"]
chart(s, Inches(0.5), Inches(1.6), Inches(8.2), Inches(5.2), ["SIMD mode 0", "SIMD mode 1", "baseline 8-bit"],
      [[v * 1e12 if v else None for v in x] for x in T([pq["tpd_m0"], pq["tpd_m1"], pq["tpd_base"]])],
      title_="Worst delay (ps)")
g = pq["gate_tplh"]
bullets(s, Inches(9.0), Inches(1.9), Inches(3.8), Inches(4.8), [
    f"Gating cell c4 → cin1: {ps(g[0])} / {ps(g[1])} / {ps(g[2])} / {ps(g[3])}",
    "Mode 1 halves the delay: the lanes are independent",
    "Iteration 3 delays are measured from CK (add clk→CK)",
], size=15)
notes(s, "Mode 0 passes the carry through both CLAs and the gating cell; mode 1 is the delay of a single 4-bit CLA.")

# ================================================================== 15 Part II penalties
s = nxt()
title(s, "Part II Q4: cost of reconfigurability", "SIMD adder in mode 0 versus the baseline 8-bit CLA, post-layout")
pen = P["penalty"]
chart(s, Inches(0.5), Inches(1.6), Inches(6.1), Inches(5.2), ["delay penalty", "power penalty"],
      T([pen["delay_pct"], pen["power_pct"]]), fmt='0.0"%"', title_="Penalty (%)")
chart(s, Inches(6.8), Inches(1.6), Inches(6.1), Inches(5.2), ["baseline", "SIMD mode 0"],
      [[(a or 0) * 1e24, (b_ or 0) * 1e24] for a, b_ in zip(pen["edp_base"], pen["edp_simd"])], fmt="0.00",
      title_="EDP = P·tpd² (×10⁻²⁴ J·s)")
notes(s, "Power measured at f8 = 1/(tpd8 + tsu + th) with 10 random operand vectors for the baseline, mode 0 and mode 1. "
         "Transmission-gate gating cell (simulated in the extracted netlist, cell not laid out): power penalty +0.6 % "
         "instead of +5.9 %, delay penalty +20.0 % instead of +21.9 %, mode 1 delay 288 ps instead of 271 ps. The static "
         "AND is kept because it restores the carry and isolates the nibbles.")

# ================================================================== 16 Part III
P3P = os.path.join(FV, "Part3_Verilog_FPGA", "boolean_board_run", "photos")
s = nxt()
title(s, "Part III Q2: FPGA on the Boolean board", "Spartan-7 XC7S50, 100 MHz; 4-bit CLA and SIMD 8-bit adder")
image(s, os.path.join(P3P, "P3_Q2_scope_mode0_latency_screen.png"), Inches(0.6), Inches(1.6), box=(Inches(6.2), Inches(3.4)))
image(s, os.path.join(P3P, "P3_Q2_board_mode0_leds_crop.png"), Inches(0.6), Inches(5.1), box=(Inches(6.2), Inches(1.4)))
bullets(s, Inches(7.2), Inches(1.7), Inches(5.6), Inches(5.0), [
    "Exhaustive Verilog checks: 0 errors",
    "Vivado simulation: both designs match",
    "Mode 0: 0x06 + 0x11 = 0x17 on LEDs",
    "Mode 1, cin 0: 8 + 1 = 9 on LEDs",
    "Sync → sum 19.9 ns = 2 clocks",
    "Sync 762.95 Hz = 100 MHz / 2^17",
    "Output swing 3.54 V pk-pk",
], size=14)
notes(s, "Two Vivado projects: top_cla4_scope_direct and top_simd_scope. Scope mode alternates the switch vector with "
         "0 + 0 + 0 every 2^16 clocks; sync on PmodB pin 1 triggers the oscilloscope. Resource estimate (Yosys): "
         "SIMD design 56 LUTs, 120 flip-flops.")

# ================================================================== 17 summary
s = nxt()
title(s, "Four iterations at a glance", "Post-layout, each design at its own verified f max")
cats = ["f max (MHz)", "power (mW)", "energy/cycle (pJ)", "area (×1000 µm²)", "transistors (÷100)"]
vals = [[(f or 0) / 1e6 for f in fm["post"]["f_verified_report"]],
        [(p or 0) * 1e3 for p in pp["P"]], [(e or 0) * 1e12 for e in pp["E_cycle"]],
        [a / 1e3 for a in ar["top4"]], [d_ / 100 for d_ in dv["top4"]]]
rows = [["", "It. 1", "It. 2", "It. 3", "It. 4"]] + [[c] + [f"{v:.0f}" if c.startswith("f") else f"{v:.2f}"
                                                          for v in vv] for c, vv in zip(cats, vals)]
tb = s.shapes.add_table(len(rows), 5, Inches(0.6), Inches(1.8), Inches(7.6), Inches(4.2)).table
tb.columns[0].width = Inches(2.8)
for c_ in range(1, 5):
    tb.columns[c_].width = Inches(1.2)
for r, row in enumerate(rows):
    for c, val in enumerate(row):
        cell = tb.cell(r, c)
        cell.text = val or " "
        p = cell.text_frame.paragraphs[0]
        p.runs[0].font.size = Pt(16)
        p.runs[0].font.name = BODY
        p.runs[0].font.bold = r == 0 or c == 0
        p.runs[0].font.color.rgb = HEX(LIGHT if r == 0 else INK)
        p.alignment = PP_ALIGN.LEFT if c == 0 else PP_ALIGN.CENTER
        cell.fill.solid()
        cell.fill.fore_color.rgb = HEX(DARK2 if r == 0 else (CARD if r % 2 else LIGHT))
best = {0: "high"}
bullets(s, Inches(8.5), Inches(1.9), Inches(4.4), Inches(4.8), [
    [("Iteration 1 → 2: ", {"bold": True}), (f"{pct_(f2, f1)} f max from two-level XORs and sizing", {})],
    [("Iteration 2 → 3: ", {"bold": True}), (f"{pct_(f3, f2)} f max, {pct_(pp['P'][2], pp['P'][1])} power: "
                                              "precharge is dead time in every cycle", {})],
    [("Iteration 2 → 4: ", {"bold": True}), (f"{pct_(f4, f2)} f max, {pct_(pp['E_cycle'][3], pp['E_cycle'][1])} energy "
                                              f"per cycle, {pct_(ar['top4'][3], ar['top4'][1])} area", {})],
], size=16)
notes(s, f"Read across the rows: iteration {final_it} is the fastest verified design.")

# ================================================================== 18 decision
s = nxt(True)
title(s, f"Decision: iteration {final_it} is the final design", None, dark=True)
if final_it == 2:
    pts = [("Slower clock", f"{mhz(f3)} MHz vs {mhz(f2)} MHz post-layout: the precharge window (~{ps(a_['clk_ck'])} to "
                            f"evaluation) is paid every cycle"),
           ("More energy", f"{(pp['E_cycle'][2] or 0) * 1e12:.1f} pJ vs {(pp['E_cycle'][1] or 0) * 1e12:.1f} pJ per cycle: "
                           "precharge activity and the CK net switch regardless of the data"),
           ("Bigger", f"{dv['top4'][2]} vs {dv['top4'][1]} transistors, {ar['top4'][2] / ar['top4'][1]:.1f}× layout area"),
           ("Less robust", "depends on a self-timed pulse width, keepers and charge-sharing margins")]
elif final_it == 4:
    pts = [("Fastest", f"{mhz(f4)} MHz vs {mhz(f2)} MHz for iteration 2 ({pct_(f4, f2)}) and {mhz(f3)} MHz for the domino iteration 3"),
           ("Less flip-flop overhead", f"TSPC tclk-q + tsetup {ps(ov4)} instead of {ps(ov2)} in every cycle"),
           ("Smaller and less energy", f"{dv['top4'][3]} vs {dv['top4'][1]} transistors, "
                                       f"{pct_(ar['top4'][3], ar['top4'][1])} area, {pct_(pp['E_cycle'][3], pp['E_cycle'][1])} energy per cycle"),
           ("Trade-off", "the TSPC flip-flop is dynamic: it needs a running clock with sharp edges")]
else:
    pts = [("Faster", f"{mhz(f3)} MHz vs {mhz(f2)} MHz post-layout")]
for i, (h_, t_) in enumerate(pts):
    y = Inches(1.55 + i * 1.2)
    dot(s, Inches(0.8), y + Inches(0.05), Inches(0.45), ACC, str(i + 1), 16)
    text(s, Inches(1.5), y, Inches(11), Inches(0.45), h_, size=22, font=HEAD, bold=True, color=LIGHT)
    text(s, Inches(1.5), y + Inches(0.45), Inches(11), Inches(0.7), t_, size=16, color="BFD3D8")
text(s, Inches(0.8), Inches(6.45), Inches(11.8), Inches(0.5),
     "Iteration 3 (domino) was rejected: its precharge window is dead time in every cycle and it costs more energy."
     if final_it == 4 else
     "Domino would pay off in a deeper stage (16 or 32 bits), where the fixed precharge overhead is spread over more logic.",
     size=15, color=ACC)
notes(s, "Decision rule agreed beforehand: adopt a later iteration only if it beats iteration 2 in verified post-layout "
         f"f max. Final design: iteration {final_it}.")

# ================================================================== 19 thanks
s = nxt(True)
text(s, Inches(0.8), Inches(2.6), Inches(11.5), Inches(1.0), "Thank you", size=48, font=HEAD, bold=True, color=LIGHT)
text(s, Inches(0.8), Inches(3.6), Inches(11.5), Inches(0.6), "Questions and live demo: NGSPICE · MAGIC · Verilog · Boolean board",
     size=20, color="BFD3D8")
notes(s, "Demo order: MAGIC layout with DRC = 0, one post-layout NGSPICE run, GTKWave of the exhaustive tests, then the board.")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
prs.save(OUT)
print("written", OUT, "slides:", n)
