"""Concise two-column project report (main submission); the long report stays as backup."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, Image as RLImage, KeepTogether, NextPageTemplate,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle, FrameBreak)
from PIL import Image
from pdfdoc import trim_white
import cells

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
S = lambda f: os.path.join(ROOT, "shots", f)
J = lambda f: json.load(open(os.path.join(ROOT, "results", f)))
dff, blk, top, p2, sz, cj, wst = (J("dff.json"), J("blocks.json"), J("top.json"), J("p2.json"), J("sizing.json"),
                                  J("cells.json"), J("worst.json"))
nb = top["numbers"]
ps = lambda v: f"{v * 1e12:.1f}"
OUT = os.path.join(ROOT, "report", "SahilSindiri_2025102065.pdf")
TMP = os.path.join(ROOT, "report", ".img")
os.makedirs(TMP, exist_ok=True)

BODY = ParagraphStyle("b", fontName="Times-Roman", fontSize=9.5, leading=11.6, alignment=TA_JUSTIFY, spaceAfter=4)
H1 = ParagraphStyle("h1", fontName="Times-Roman", fontSize=10.5, leading=13, alignment=TA_CENTER, spaceBefore=7,
                    spaceAfter=4)
H2 = ParagraphStyle("h2", fontName="Times-Italic", fontSize=9.5, leading=12, spaceBefore=4, spaceAfter=2)
CAP = ParagraphStyle("c", fontName="Times-Roman", fontSize=8, leading=9.5, alignment=TA_CENTER, spaceAfter=6)
TC = ParagraphStyle("tc", fontName="Times-Roman", fontSize=7.8, leading=9, alignment=TA_CENTER)
TIT = ParagraphStyle("t", fontName="Times-Roman", fontSize=22, leading=26, alignment=TA_CENTER, spaceAfter=6)
AUT = ParagraphStyle("a", fontName="Times-Roman", fontSize=10, leading=12.5, alignment=TA_CENTER)
COLW = 86 * mm

st = []
fig_n = [0]
tab_n = [0]
sec = [0]
sub = [0]
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


def h1(t):
    sec[0] += 1
    sub[0] = 0
    st.append(Paragraph(f"{ROMAN[sec[0] - 1]}. {t.upper()}", H1))


def h2(t):
    sub[0] += 1
    st.append(Paragraph(f"{chr(64 + sub[0])}. {t}", H2))


def p(t):
    st.append(Paragraph(t, BODY))


def fig(f, cap, w=COLW, maxh=95 * mm):
    path = trim_white(S(f), TMP)
    iw, ih = Image.open(path).size
    W, Hh = w, w * ih / iw
    if Hh > maxh:
        Hh, W = maxh, maxh * iw / ih
    fig_n[0] += 1
    im = RLImage(path, width=W, height=Hh)
    st.append(KeepTogether([im, Paragraph(f"Fig. {fig_n[0]}. {cap}", CAP)]))


def table(rows, cap, widths=None):
    tab_n[0] += 1
    data = [[Paragraph(str(c), TC) for c in r] for r in rows]
    t = Table(data, colWidths=widths, hAlign="CENTER")
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.black), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5)]))
    st.append(KeepTogether([t, Paragraph(f"TABLE {ROMAN[tab_n[0] - 1] if tab_n[0] <= 10 else tab_n[0]}<br/>{cap.upper()}",
                                         CAP)]))


# ---------------------------------------------------------------- title
st.append(Paragraph("4-bit Carry Look Ahead Adder and SIMD-Reconfigurable 8-bit Adder", TIT))
st.append(Paragraph("VLSI Design Course Project<br/>Sahil Sindiri<br/>2025102065<br/>"
                    "International Institute of Information Technology, Hyderabad", AUT))
st.append(Spacer(1, 6))
st.append(NextPageTemplate("two"))
st.append(FrameBreak())

p("<b><i>Abstract</i>&#8212;This report presents a registered 4-bit carry look-ahead (CLA) adder designed for speed "
  "in TSMC 180 nm static CMOS (NGSPICE) with MAGIC layout, its use in a SIMD-reconfigurable 8-bit adder, and a "
  "Verilog/FPGA implementation. Inputs and outputs pass through positive-edge D flip-flops.</b>")
p("<b><i>Keywords</i>&#8212;CLA, propagate/generate, AOI22 XOR, D flip-flop, Euler path, SIMD, post-layout</b>")

h1("Introduction")
p("For two 4-bit numbers a<sub>3</sub>...a<sub>0</sub> and b<sub>3</sub>...b<sub>0</sub> the propagate and generate "
  "signals are p<sub>i</sub> = a<sub>i</sub> &#8853; b<sub>i</sub>, g<sub>i</sub> = a<sub>i</sub>&#183;b<sub>i</sub>, "
  "the carries c<sub>i+1</sub> = g<sub>i</sub> + p<sub>i</sub>c<sub>i</sub> and the sum s<sub>i</sub> = p<sub>i</sub> "
  "&#8853; c<sub>i</sub>. Expanding every carry in terms of p, g and c<sub>0</sub>, e.g. c<sub>2</sub> = g<sub>1</sub> + "
  "p<sub>1</sub>g<sub>0</sub> + p<sub>1</sub>p<sub>0</sub>c<sub>0</sub>, removes the ripple: all carries are computed "
  "in parallel. Speed was the design priority.")

h1("Design Details")
h2("Structure")
p("Nine D flip-flops register a, b and c<sub>0</sub>; the CLA adder (PG block, carry block, sum block) computes the "
  "result, which five flip-flops capture at the next rising edge. Each sum bit drives the specified 20&#955;/10&#955; "
  "load inverter. All logic is static CMOS:")
p("&#8226; <b>PG block:</b> p = XOR(a, b), gb = NAND2(a, b), g = INV(gb).<br/>"
  "&#8226; <b>XOR:</b> XOR(a, b) = AOI22(a, b, a', b') after two inverters &#8211; two gate levels instead of three "
  "for a four-NAND XOR.<br/>"
  "&#8226; <b>Carry block:</b> NAND-NAND sum of products, e.g. c<sub>4</sub> = NAND5(gb<sub>3</sub>, NAND2(p<sub>3</sub>,"
  "g<sub>2</sub>), NAND3(...), NAND4(...), NAND5(p<sub>3</sub>,p<sub>2</sub>,p<sub>1</sub>,p<sub>0</sub>,c<sub>0</sub>)): "
  "two levels for every carry.<br/>"
  "&#8226; <b>Sum block:</b> s<sub>i</sub> = XOR(c<sub>i</sub>, p<sub>i</sub>).<br/>"
  "&#8226; <b>D flip-flop:</b> six-NAND positive-edge-triggered flip-flop.")
h2("Sizing")
p("The unit inverter ratio was chosen from a Wp/Wn sweep with a fan-out-of-4 load (Table I). Wp/Wn = 2 is within "
  "0.2 ps of the fastest average delay with better-balanced edges, so Wn = 8&#955;, Wp = 16&#955;. NAND-k gates use "
  "k&#215;8&#955; series NMOS and 16&#955; PMOS; AOI22 uses 16&#955;/32&#955;; L = 2&#955;, &#955; = 0.09 &#181;m.")
table([["Wp/Wn", "V<sub>M</sub> (V)", "t<sub>pHL</sub> (ps)", "t<sub>pLH</sub> (ps)", "avg (ps)"]] +
      [[f"{r['ratio']:.1f}", f"{r['vm']:.3f}", ps(r["tphl"]), ps(r["tplh"]), ps(r["tavg"])] for r in sz],
      "Inverter sizing (FO4 load)")
table([["Cell", "Wn/Wp (&#955;)", "t<sub>pHL</sub>", "t<sub>pLH</sub>"]] +
      [[c, f"{cells.CELLS[c][3]}/{cells.CELLS[c][4]}", ps(cj[c + "_pre"]["tphl"]), ps(cj[c + "_pre"]["tplh"])]
       for c in cells.CELLS], "Gate sizes and FO4 delays (ps)")

h1("Pre-Layout Simulation in NGSPICE")
h2("D flip-flop")
fig("P1_Q3_DFF.png", "D flip-flop: clk, d, q")
p(f"Setup and hold were found by sweeping the data edge inside one NGSPICE .control loop (4 ps steps); the limit is "
  f"where t<sub>clk-q</sub> grows by 10 %. t<sub>clk-q</sub> = {ps(dff['pre']['su_r']['nominal'])} / "
  f"{ps(dff['pre']['su_f']['nominal'])} ps (rise/fall), t<sub>setup</sub> = {ps(dff['pre']['tsetup'])} ps, "
  f"t<sub>hold</sub> = {ps(dff['pre']['thold'])} ps.")
fig("P1_Q4_DFF_setup_pre.png", "t<sub>clk-q</sub> versus data-to-clock time (setup sweep)")
h2("CLA adder")
fig("P1_Q3_ADDER4.png", "4-bit adder outputs c4, s3...s0 for 12 test vectors (all correct)")
cp, cq = blk["critical_pre"], blk["critical_post"]
p(f"<b>Critical path:</b> A = 1111, B = 0000, C<sub>0</sub> toggling. The slowest output is S<sub>3</sub>: "
  f"t<sub>pd,max</sub> = {ps(cp['tpd_max'])} ps. A search over 300 random input transitions (also in NGSPICE) shows "
  f"that changing operands is slower: worst {tuple(wst['pre'][0][1])} &#8594; {tuple(wst['pre'][0][2])}, "
  f"{ps(nb['pre']['tpd_true'])} ps.")
fig("P1_Q9_critical_pre.png", "Critical path, C<sub>0</sub> 0&#8594;1&#8594;0")
h2("Full circuit")
fig("P1_Q6_full_pre.png", "Registered adder: clk, cin, a3, b3, cq4, sq3...sq0")
p(f"Results appear one clock after the inputs are captured. Clock edge to settled sum = "
  f"{ps(top['clk2s_pre']['max'])} ps, so T<sub>min</sub> = t<sub>clk&#8594;sum</sub> + t<sub>setup</sub> and "
  f"f<sub>max</sub> = {nb['pre']['f_sim'] / 1e6:.0f} MHz (pre-layout).")

h1("Stick Diagrams and Layout")
p("Each gate was drawn with the Euler-path method: one input order common to the pull-up and pull-down graphs "
  "gives one unbroken diffusion strip per network.")
fig("stick/STICK_nand2.png", "NAND2 stick diagram", w=40 * mm)
fig("stick/STICK_aoi22.png", "AOI22 stick diagram (Euler order A1, A3, A4, A2)", w=48 * mm)
fig("MAG_aoi22.png", "AOI22 layout")
fig("MAG_dff.png", "D flip-flop layout (six NAND gates)")
fig("MAG_top4.png", "Complete circuit layout (DRC = 0)", maxh=110 * mm)
L = json.load(open(os.path.join(ROOT, "results", "layout_top4.json")))
CL = {c[0]: c for c in L["clusters"]}
fig("FP_top4.png", "Floor plan", maxh=100 * mm)
p(f"Gates of one function form a group; groups follow the data flow (input DFFs, PG bits, carries, sum bits, output "
  f"DFFs) and all wires are drawn point to point. Horizontal pitch: DFF {CL['fb0'][1] - CL['fa0'][1]}&#955; "
  f"({(CL['fb0'][1] - CL['fa0'][1]) * .09:.1f} &#181;m), PG/sum bit {CL['ad_pg_b1'][1] - CL['ad_pg_b0'][1]}&#955;; "
  f"vertical pitch: cell row {cells.H}&#955;, row in a group 170&#955;; area {L['w'] * .09:.1f} &#215; "
  f"{L['h'] * .09:.1f} &#181;m.")

h1("Post-Layout Simulation")
pw, pp = top["power_post"], top["power_pre"]
table([["Quantity", "Schematic", "Post-layout"],
       ["DFF t<sub>clk-q</sub> (ps)", ps(nb["pre"]["tcq"]), ps(nb["post"]["tcq"])],
       ["t<sub>setup</sub> / t<sub>hold</sub> (ps)", f"{ps(dff['pre']['tsetup'])} / {ps(dff['pre']['thold'])}",
        f"{ps(dff['post']['tsetup'])} / {ps(dff['post']['thold'])}"],
       ["t<sub>pd</sub>, C<sub>0</sub> vector (ps)", ps(cp["tpd_max"]), ps(cq["tpd_max"])],
       ["t<sub>pd,max</sub>, worst vector (ps)", ps(nb["pre"]["tpd_true"]), ps(nb["post"]["tpd_true"])],
       ["f<sub>max</sub> verified (MHz)", f"{nb['pre']['f_sim'] / 1e6:.0f}", f"{nb['post']['f_sim'] / 1e6:.0f}"],
       ["P<sub>avg</sub> at f<sub>max</sub> (mW)", f"{pp['pavg'] * 1e3:.2f}", f"{pw['pavg'] * 1e3:.2f}"],
       ["PDP (pJ)", f"{pp['pdp'] * 1e12:.2f}", f"{pw['pdp'] * 1e12:.2f}"]],
      "Schematic versus post-layout")
fig("P1_Q9_critical_post.png", "Post-layout critical path")
p(f"<b>Maximum frequency:</b> the given formula 1/(t<sub>pd,max</sub> + t<sub>setup</sub> + t<sub>hold</sub>) "
  f"gives {nb['post']['f_true'] / 1e6:.0f} MHz, but the full circuit fails there because the formula omits "
  f"t<sub>clk-q</sub>. Simulating the extracted circuit, it works reliably up to <b>{nb['post']['f_sim'] / 1e6:.0f} "
  f"MHz</b>.")
fig("P1_Q10_fmax_verified_post.png", f"Extracted circuit at {nb['post']['f_sim'] / 1e6:.0f} MHz, all outputs correct")
p(f"<b>Power:</b> averaged over 10 cycles of random inputs at f<sub>max</sub>, P<sub>avg</sub> = "
  f"{pw['pavg'] * 1e3:.2f} mW and PDP = P<sub>avg</sub>&#183;t<sub>pd,max</sub> = {pw['pdp'] * 1e12:.2f} pJ.")

h1("SIMD-Reconfigurable 8-bit Adder")
p("Two copies of the 4-bit CLA are joined by a carry-gating cell cin<sub>1</sub> = c<sub>4</sub>&#183;"
  "NOT(SIMD_MODE), built as INV, NAND2, INV. Mode 0 is one 8-bit adder; in mode 1 the inter-block carry is forced to "
  "0 and the halves add independently. The baseline joins c<sub>4</sub> directly to cin<sub>1</sub>.")
fig("P2_Q1_simd8_func_post.png", "SIMD adder, both modes, post-layout (all vectors correct)")
t0, t1, tb = p2["tpd_simd8_m0_post"], p2["tpd_simd8_m1_post"], p2["tpd_base8_post"]
pb, pm0, pm1 = (p2[k]["pavg"] for k in ("pow_base8_post", "pow_simd8_m0_post", "pow_simd8_m1_post"))
d = t0["tpd_s7"] - tb["tpd_s7"]
table([["", "Baseline", "SIMD mode 0", "SIMD mode 1"],
       ["t<sub>pd</sub> (ps)", ps(tb["tpd_s7"]), ps(t0["tpd_s7"]), ps(t1["tpd_max"])],
       [f"P<sub>avg</sub> at {p2['f8']['f'] / 1e6:.0f} MHz (mW)", f"{pb * 1e3:.3f}", f"{pm0 * 1e3:.3f}", f"{pm1 * 1e3:.3f}"],
       ["EDP (10<super>-22</super> J&#183;s)", f"{pb * tb['tpd_s7'] ** 2 * 1e22:.2f}", f"{pm0 * t0['tpd_s7'] ** 2 * 1e22:.2f}",
        f"{pm1 * t1['tpd_max'] ** 2 * 1e22:.2f}"]],
      "Post-layout, A = 0xFF, B = 0x00, C<sub>in</sub> toggling")
p(f"Delay penalty = {d * 1e12:.1f} ps ({d / tb['tpd_s7'] * 100:.1f} %), power penalty = "
  f"{(pm0 - pb) / pb * 100:.1f} %: the cost of the two extra gates on the inter-block carry. In mode 1 the adder "
  f"needs only {ps(t1['tpd_max'])} ps.")
fig("MAG_simd8.png", "SIMD adder layout", maxh=100 * mm)

h1("Verilog and FPGA")
p("The CLA and SIMD adder were described behaviourally in Verilog and verified with self-checking testbenches: all "
  "512 CLA input combinations and all 262144 SIMD combinations (a, b, cin, mode, also compared with a baseline "
  "8-bit adder) give 0 errors.")
fig("P3_Q1_simd8_wave.png", "SIMD adder simulation (GTKWave)")
p("For the Boolean board (XC7S50) the design is wrapped with switches for a, b, cin and SIMD_MODE, LEDs for the "
  "result, and Pmod pins for the oscilloscope. <i>[Oscilloscope captures to be added after the lab run.]</i>")

h1("Conclusion")
p(f"A static CMOS 4-bit CLA built for speed (AOI22-based XOR, NAND-NAND carries) works up to "
  f"{nb['post']['f_sim'] / 1e6:.0f} MHz after layout, with a critical path of {ps(cq['tpd_max'])} ps for the "
  f"C<sub>0</sub> vector. The SIMD extension costs {d / tb['tpd_s7'] * 100:.0f} % delay and "
  f"{(pm0 - pb) / pb * 100:.0f} % power in 8-bit mode.")


def footer(c, doc):
    c.saveState()
    c.setFont("Times-Roman", 8)
    c.drawCentredString(A4[0] / 2, 10 * mm, str(doc.page))
    c.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=15 * mm,
                      bottomMargin=16 * mm, title="4-bit CLA Adder - Sahil Sindiri 2025102065",
                      author="Sahil Sindiri (2025102065)")
fw = (A4[0] - 30 * mm - 8 * mm) / 2
fh = A4[1] - 31 * mm
title_h = 58 * mm
first = [Frame(15 * mm, A4[1] - 15 * mm - title_h, A4[0] - 30 * mm, title_h, id="t"),
         Frame(15 * mm, 16 * mm, fw, fh - title_h, id="l1"),
         Frame(15 * mm + fw + 8 * mm, 16 * mm, fw, fh - title_h, id="r1")]
two = [Frame(15 * mm, 16 * mm, fw, fh, id="l"), Frame(15 * mm + fw + 8 * mm, 16 * mm, fw, fh, id="r")]
doc.addPageTemplates([PageTemplate("first", first, onPage=footer), PageTemplate("two", two, onPage=footer)])
doc.build(st)
print("written", OUT)
