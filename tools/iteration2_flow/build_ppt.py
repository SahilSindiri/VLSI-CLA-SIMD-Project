"""Mid-lab Beamer presentation (Part I and Part II): writes report/ppt/*.tex with every reading, compiles with tectonic."""
import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import cells
from p1_top import FUNCVEC
from p2 import VEC8

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "report", "ppt")
FIG = os.path.join(OUT, "figs")
os.makedirs(FIG, exist_ok=True)
J = lambda f, d="results": json.load(open(os.path.join(ROOT, d, f)))
dff, blk, top, p2, sz, cj, wst = (J("dff.json"), J("blocks.json"), J("top.json"), J("p2.json"), J("sizing.json"),
                                  J("cells.json"), J("worst.json"))
b1, t1, f1 = J("blocks.json", "iteration1/results"), J("top.json", "iteration1/results"), J("dff.json", "iteration1/results")
LAY = {k: J(f"layout_{k}.json") for k in ("top4", "simd8", "base8", "dff", "add4l", "pgbit", "xor2", "pg4", "cla",
                                           "sum4", "gate")}
nb = top["numbers"]
pre, post = nb["pre"], nb["post"]
ps = lambda v: "--" if v is None else f"{v * 1e12:.1f}"
mhz = lambda f: f"{f / 1e6:.0f}"
pct = lambda b, a: f"{(b - a) / a * 100:+.1f}\\,\\%"
um = lambda l: f"{l * .09:.1f}"

T = []
w = T.append


def img(f, width=None, height=None):
    src = os.path.join(ROOT, "shots", f)
    name = os.path.basename(f)
    shutil.copy2(src, os.path.join(FIG, name))
    o = []
    if width:
        o.append(f"width={width}")
    if height:
        o.append(f"height={height}")
    return f"\\includegraphics[{','.join(o + ['keepaspectratio'])}]{{figs/{name}}}"


def tab(rows, spec=None, size="\\scriptsize"):
    n = len(rows[0])
    spec = spec or "l" + "c" * (n - 1)
    s = [f"\\begin{{adjustbox}}{{max width=\\linewidth}}{{{size}\\begin{{tabular}}{{{spec}}}\\toprule"]
    s.append(" & ".join(f"\\textbf{{{c}}}" for c in rows[0]) + r" \\ \midrule")
    for r in rows[1:]:
        s.append(" & ".join(str(c) for c in r) + r" \\")
    s.append(r"\bottomrule\end{tabular}}\end{adjustbox}")
    return "\n".join(s)


def cols(left, right, lw=0.5):
    return (f"\\begin{{columns}}[T]\\begin{{column}}{{{lw}\\textwidth}}\n{left}\n\\end{{column}}"
            f"\\begin{{column}}{{{0.98 - lw:.2f}\\textwidth}}\n{right}\n\\end{{column}}\\end{{columns}}")


def items(*xs):
    return "\\begin{itemize}\n" + "\n".join(f"\\item {x}" for x in xs) + "\n\\end{itemize}"


def frame(title, body):
    w(f"\\begin{{frame}}[t]{{{title}}}\n{body}\n\\end{{frame}}\n")


def section(name):
    w(f"\\section{{{name}}}\n\\begin{{frame}}\\centering\\vfill{{\\Large\\bfseries\\color{{acc}} {name}}}\\vfill"
      f"\\end{{frame}}\n")


def obs(t):
    return f"\\begin{{block}}{{Observation}}\\footnotesize {t}\\end{{block}}"


C = lambda x: "\\centering " + x

# ================================================================ preamble
w(r"""\documentclass[aspectratio=169,10pt]{beamer}
\usetheme{default}
\usepackage[T1]{fontenc}
\usepackage{lmodern,booktabs,tikz,amsmath,adjustbox}
\usetikzlibrary{positioning,arrows.meta,calc}
\definecolor{acc}{RGB}{20,60,120}
\setbeamercolor{frametitle}{fg=white,bg=acc}
\setbeamercolor{block title}{fg=white,bg=acc!80}
\setbeamercolor{block body}{bg=acc!6}
\setbeamercolor{structure}{fg=acc}
\setbeamertemplate{navigation symbols}{}
\setbeamertemplate{frametitle}{\nointerlineskip\begin{beamercolorbox}[wd=\paperwidth,ht=2.4ex,dp=1.1ex,leftskip=.6em]{frametitle}\usebeamerfont{frametitle}\insertframetitle\end{beamercolorbox}}
\setbeamertemplate{footline}{\hfill\scriptsize\color{gray}Sahil Sindiri, 2025102065\quad\insertframenumber\,/\,\inserttotalframenumber\hspace{1em}\vspace{1ex}}
\setbeamerfont{frametitle}{size=\large,series=\bfseries}
\newcommand{\tpd}{t_{\mathrm{pd}}}
\newcommand{\tsu}{t_{\mathrm{setup}}}
\newcommand{\thd}{t_{\mathrm{hold}}}
\newcommand{\tcq}{t_{\mathrm{clk\text{-}q}}}
\newcommand{\tHL}{t_{\mathrm{pHL}}}
\newcommand{\tLH}{t_{\mathrm{pLH}}}
\newcommand{\fmax}{f_{\max}}
\newcommand{\Pavg}{P_{\mathrm{avg}}}
\newcommand{\lam}{\lambda}
\title{4-bit Carry Look-Ahead Adder and\\SIMD-Reconfigurable 8-bit Adder}
\subtitle{VLSI Design Course Project -- Mid Lab Evaluation (Part I and Part II)}
\author{Sahil Sindiri \quad 2025102065}
\institute{International Institute of Information Technology, Hyderabad}
\date{Monsoon 2026}
\begin{document}
\begin{frame}\titlepage
\centering\footnotesize TSMC 180\,nm (VDD = 1.8\,V) \;$\cdot$\; NGSPICE \;$\cdot$\; MAGIC (SCN6M\_DEEP.09) \;$\cdot$\; design priority: \textbf{speed}
\end{frame}
\begin{frame}[t]{Outline}\small
\begin{columns}[T]\begin{column}{0.48\textwidth}
\textbf{Part I -- 4-bit CLA}
\begin{enumerate}\setlength\itemsep{0pt}
\item[Q1] Proposed structure
\item[Q2] Topology and sizing
\item[Q3] Pre-layout block simulations
\item[Q4] DFF setup, hold, clock-to-Q
\item[Q5] Stick diagrams, layouts, post-layout blocks
\item[Q6] Full circuit, worst-case delay
\item[Q7] Floor plan and pitches
\item[Q8] Full layout, post-layout simulation
\item[Q9] Critical path delay
\item[Q10] Maximum clock frequency
\item[Q11] Power and PDP
\end{enumerate}
\end{column}\begin{column}{0.48\textwidth}
\textbf{Part II -- SIMD 8-bit adder}
\begin{enumerate}\setlength\itemsep{0pt}
\item[Q1] Architecture, layout, functionality
\item[Q2] Carry-gating cell
\item[Q3] Worst-case delay in both modes
\item[Q4] Delay, power and EDP penalty
\end{enumerate}
\vspace{0.6em}\textbf{Verilog -- behavioural simulation}
\begin{enumerate}\setlength\itemsep{0pt}
\item[V1] Approach and self-checking results
\item[V2] 4-bit CLA waveforms
\item[V3] SIMD adder waveforms
\item[V4] Registered adder of Fig.~1(i)
\end{enumerate}
\vspace{0.6em}\textbf{Summary of results}
\end{column}\end{columns}
\end{frame}
""")

# ================================================================ Part I
section("Part I: 4-bit Carry Look-Ahead Adder")

frame("Q1 -- Proposed structure", cols(
    r"""\footnotesize
\textbf{Equations} ($i = 0\ldots3$):
\[p_i = a_i \oplus b_i,\quad g_i = a_i b_i,\quad s_i = p_i \oplus c_i\]
\[c_{i+1} = g_i + p_i c_i \;\Rightarrow\; \text{expanded in } p,g,c_0\]
\[c_2 = g_1 + p_1 g_0 + p_1 p_0 c_0\]
\[c_4 = g_3 + p_3g_2 + p_3p_2g_1 + p_3p_2p_1g_0 + p_3p_2p_1p_0c_0\]
""" + items(
        "All carries computed \\textbf{in parallel}: no ripple.",
        "Registered circuit of Fig.~1(i): 9 input DFFs ($a$, $b$, $c_0$) $\\rightarrow$ CLA $\\rightarrow$ 5 output DFFs "
        "($s_3..s_0$, $c_4$).",
        "Every sum bit drives the specified 20$\\lam$/10$\\lam$ load inverter.",
        "Result appears at the output one clock after the inputs are captured."),
    r"""\centering
\begin{tikzpicture}[font=\scriptsize,b/.style={draw,thick,fill=acc!10,minimum height=8mm,align=center},>=Stealth]
\node[b,minimum height=26mm] (in) {Input\\DFFs\\(9)};
\node[b,right=4mm of in,yshift=8mm] (pg) {PG block\\$p=a\oplus b$\\$g=ab$};
\node[b,below=3mm of pg] (cla) {CLA block\\$c_1..c_4$};
\node[b,right=4mm of pg] (sum) {Sum block\\$s=p\oplus c$};
\node[b,right=4mm of sum,minimum height=26mm,yshift=-8mm] (out) {Output\\DFFs\\(5)};
\draw[->] (in.east|-pg) -- (pg);
\draw[->] (in.east|-cla) -- node[below]{$c_0$} (cla);
\draw[->] (pg) -- (cla);
\draw[->] (pg) -- (sum);
\draw[->] (cla) -| (sum);
\draw[->] (sum) -- (out.west|-sum);
\draw[->] (cla.east) -- node[below,pos=.8]{$c_4$} (out.west|-cla);
\draw[thick] (in.south) -- ++(0,-5mm) -| (out.south) node[pos=.25,below]{clk};
\end{tikzpicture}
""", 0.5))

frame("Q2 -- Topology (static CMOS, chosen for speed)", cols(items(
    "\\textbf{PG bit:} $p$ = XOR($a$,$b$); $\\bar g$ = NAND2($a$,$b$); $g$ = INV($\\bar g$).",
    "\\textbf{XOR} = AOI22($a$, $b$, $\\bar a$, $\\bar b$) after two inverters $\\Rightarrow$ \\textbf{2 gate levels} "
    "instead of 3 for the four-NAND XOR.",
    "\\textbf{Carry block:} NAND--NAND sum of products, e.g.\\ $c_4$ = NAND5($\\bar g_3$, NAND2($p_3$,$g_2$), "
    "NAND3, NAND4, NAND5($p_3p_2p_1p_0c_0$)) $\\Rightarrow$ 2 levels for every carry.",
    "\\textbf{Sum:} $s_i$ = XOR($c_i$, $p_i$), $c_i$ on the transistor nearest the output.",
    "\\textbf{DFF:} six-NAND positive-edge-triggered flip-flop from the same cells.",
    "Latest-arriving input of every series stack placed next to the output."),
    tab([["Cell", "Function", "Wn / Wp ($\\lam$)", "Euler order"]] +
        [[c, cells.FUNC[c], f"{cells.CELLS[c][3]} / {cells.CELLS[c][4]}", ", ".join(cells.CELLS[c][0])]
         for c in cells.CELLS]) +
    r"\par\vspace{1ex}\footnotesize NAND-$k$: series NMOS widened $k\times8\lam$; L = 2$\lam$, $\lam$ = 0.09\,$\mu$m.",
    0.5))

frame("Q2 -- Inverter sizing study (Wp/Wn sweep, FO4 load)", cols(
    tab([["Wp/Wn", "$V_M$ (V)", "$\\tHL$ (ps)", "$\\tLH$ (ps)", "avg (ps)"]] +
        [[f"{r['ratio']:.1f}", f"{r['vm']:.3f}", ps(r["tphl"]), ps(r["tplh"]), ps(r["tavg"])] for r in sz],
        size="\\footnotesize") + obs(
        f"Average delay is flat and minimum between 1.5 and 2 (about 69\\,ps). Wp/Wn = 1.5 has $\\tLH$ 54\\,\\% "
        f"larger than $\\tHL$; 2.5 equalises the edges but is slower on average. \\textbf{{Wp/Wn = 2}} is chosen "
        f"(Wn = 8$\\lam$, Wp = 16$\\lam$): within 0.2\\,ps of the fastest average, edges "
        f"{ps(sz[2]['tphl'])}/{ps(sz[2]['tplh'])}\\,ps, $V_M$ = {sz[2]['vm']:.3f}\\,V $\\approx$ VDD/2."),
    C(img("P1_Q2_inverter_VTC.png", height="0.36\\textheight")) + "\\\\[2pt]" +
    C(img("P1_Q2_inverter_FO4.png", height="0.36\\textheight")), 0.52))

frame("Q2 / Q5 -- Every cell characterised (FO4 load)", cols(
    tab([["Cell", "Wn/Wp", "$\\tHL$ pre", "$\\tHL$ post", "$\\tLH$ pre", "$\\tLH$ post"]] +
        [[c, f"{cells.CELLS[c][3]}/{cells.CELLS[c][4]}", ps(cj[c + "_pre"]["tphl"]), ps(cj[c + "_post"]["tphl"]),
          ps(cj[c + "_pre"]["tplh"]), ps(cj[c + "_post"]["tplh"])] for c in cells.CELLS], size="\\footnotesize") +
    "\\par\\scriptsize All delays in ps; inverter in two sizes (logic 8/16, load 10/20) and NAND in four sizes.",
    obs("Widening the series NMOS $k$ times keeps $\\tHL$ of NAND2...NAND5 nearly constant (61--63\\,ps), while "
        "$\\tLH$ grows with the number of parallel PMOS drains on the output (89 $\\rightarrow$ 125\\,ps). AOI22 is "
        "the slowest cell (two series devices in both networks). Post-layout delays rise by only 0--5\\,\\% "
        "(junction and wire capacitance).") + "\n" +
    C(img("P1_Q5_cell_inv_post.png", height="0.32\\textheight")), 0.55))

# ---------------- Q3
frame("Q3 -- D flip-flop (pre-layout)", cols(
    C(img("P1_Q3_DFF.png", width="\\linewidth")),
    items("Six-NAND positive-edge DFF, 10\\,fF load.",
          "$q$ follows $d$ only at rising clock edges; stable between edges.",
          f"$\\tcq$ = {ps(dff['pre']['func']['tcq_lh'])}\\,ps ($q$ rise), {ps(dff['pre']['func']['tcq_hl'])}\\,ps "
          f"($q$ fall) in the functional run."), 0.6))

pg0, pg1 = blk["pg_pre"], blk["pg_post"]
frame("Q3 -- Propagate / generate block", cols(
    tab([["A", "B", "p", "g"]] + [[a, b, p_, g] for a, b, p_, g in zip(pg0["A"], pg0["B"], pg0["p"], pg0["g"])],
        "cccc", "\\footnotesize") + "\\par\\scriptsize decimal, 4-bit buses" +
    obs(f"All vectors correct; $p = A \\oplus B$, $g = A\\cdot B$. Delay $a_0\\rightarrow p_0$ = "
        f"{ps(pg0['tp_a0_p0'])}\\,ps, $a_0\\rightarrow g_0$ = {ps(pg0['tp_a0_g0'])}\\,ps: $p$ is slower (INV + AOI22)."),
    C(img("P1_Q3_PG_all.png", height="0.38\\textheight")) + "\\\\[2pt]" +
    C(img("P1_Q3_PG_bit0.png", height="0.33\\textheight")), 0.4))

c0 = blk["cla_pre"]
frame("Q3 -- Carry look-ahead block", cols(
    tab([["P", "G", "$c_0$", "$c_4..c_1$", "expected"]] +
        [[v[0], v[1], v[2], c, e] for v, c, e in zip(c0["vec"], c0["c"], c0["exp"])], "ccccc", "\\footnotesize") +
    obs(f"All carries correct (e.g.\\ P = 15, $c_0$ = 1 sets every carry). $c_0 \\rightarrow c_4$ = "
        f"{ps(c0['tp_c0_c4'])}\\,ps: only two gate levels (NAND5 -- NAND5)."),
    C(img("P1_Q3_CLA.png", width="\\linewidth")), 0.42))

s0 = blk["sum_pre"]
frame("Q3 -- Sum block", cols(
    tab([["P", "C", "S", "expected"]] + [[a, b, s, e] for a, b, s, e in zip(s0["P"], s0["C"], s0["s"], s0["exp"])],
        "cccc", "\\footnotesize") +
    obs(f"$S = P \\oplus C$ for all vectors. $p_0 \\rightarrow s_0$ = {ps(s0['tp_p0_s0'])}\\,ps."),
    C(img("P1_Q3_SUM_all.png", height="0.38\\textheight")) + "\\\\[2pt]" +
    C(img("P1_Q3_SUM_bit0.png", height="0.33\\textheight")), 0.4))

ad = blk["adder_pre"]
frame("Q3 -- Complete 4-bit adder (with load inverters)", cols(
    tab([["A", "B", "$c_0$", "expected", "simulated"]] +
        [[v[0], v[1], v[2], e, o] for v, e, o in zip(ad["vec"], ad["exp"], ad["out"])], "ccccc", "\\scriptsize") +
    obs("All 12 vectors give the correct 5-bit result ($c_4 s_3..s_0$), including 15+15+1 = 31 and the full "
        "propagate case 15+0+1 = 16."),
    C(img("P1_Q3_ADDER4.png", width="\\linewidth")), 0.4))

# ---------------- Q4
def drow(k):
    x = dff[k]
    return [k, ps(x["su_r"]["nominal"]), ps(x["su_f"]["nominal"]), ps(x["su_r"]["bound"]), ps(x["su_f"]["bound"]),
            ps(x["tsetup"]), ps(x["ho_r"]["bound"]), ps(x["ho_f"]["bound"]), ps(x["thold"])]


frame("Q4 -- DFF setup time, hold time, clock-to-Q", cols(
    items("Data edge swept against the rising clock edge in one NGSPICE \\texttt{.control} loop "
          "(\\texttt{foreach} + \\texttt{alter}), \\textbf{4\\,ps steps}; 250\\,MHz clock, 10\\,fF load.",
          "Limit = point where $\\tcq$ grows by \\textbf{10\\,\\%} over its nominal value (or the capture fails).",
          "Both polarities characterised; the worse one is reported.") +
    tab([["", "$\\tcq$ q$\\uparrow$", "$\\tcq$ q$\\downarrow$", "$t_{su}$ d$\\uparrow$", "$t_{su}$ d$\\downarrow$",
          "$\\tsu$", "$t_h$ (1)", "$t_h$ (0)", "$\\thd$"], drow("pre"), drow("post")], size="\\scriptsize") +
    "\\par\\scriptsize all values in ps" +
    obs("Data arriving later than $\\tsu$ leaves the internal latch still resolving at the edge, so $\\tcq$ "
        "rises sharply and finally the wrong value is stored. Hold is close to zero (negative when capturing a 1) "
        "because the feedback locks the input latches within one NAND delay after the edge."),
    C(img("P1_Q4_DFF_setup_pre.png", height="0.29\\textheight")) + "\\\\[1pt]" +
    C(img("P1_Q4_DFF_hold_pre.png", height="0.29\\textheight")) + "\\\\[1pt]" +
    C(img("P1_Q4_DFF_setup_wave_pre.png", height="0.25\\textheight")), 0.56))

# ---------------- Q5
frame("Q5 -- Stick diagrams (Euler-path method)", items(
    "Pull-down and pull-up drawn as graphs (nodes = diffusion, edges = transistors); one input order that is an "
    "Euler path in \\textbf{both} graphs gives one unbroken diffusion strip per network.",
    "AOI22 Euler order A1, A3, A4, A2; NAND gates A1...A$k$.") +
    "\\centering " + "\\hfill".join(img(f"stick/STICK_{c}.png", height="0.27\\textheight")
                                     for c in ("inv", "invl", "nand2", "nand3")) + "\\\\[3pt]" +
    "\\hfill".join(img(f"stick/STICK_{c}.png", height="0.29\\textheight") for c in ("nand4", "nand5", "aoi22")))

frame("Q5 -- Standard-cell layouts (MAGIC, DRC = 0)", items(
    f"Common template: GND rail bottom, VDD rail top in n-well, poly columns in Euler order, pins on a "
    f"10$\\lam$ grid; cell height {cells.H}$\\lam$ ({um(cells.H)}\\,$\\mu$m).") +
    "\\centering " + "\\hfill".join(img(f"MAG_{c}.png", height="0.3\\textheight") for c in ("inv", "invl", "nand2", "nand3")) +
    "\\\\[3pt]" + "\\hfill".join(img(f"MAG_{c}.png", height="0.3\\textheight") for c in ("nand4", "nand5", "aoi22")))

frame("Q5 -- Block layouts", cols(
    C(img("MAG_dff.png", height="0.36\\textheight")) +
    f"\\par\\centering\\scriptsize DFF {LAY['dff']['w']}$\\times${LAY['dff']['h']}$\\lam$ "
    f"({um(LAY['dff']['w'])}$\\times${um(LAY['dff']['h'])}\\,$\\mu$m)\\\\[3pt]" +
    C(img("MAG_cla.png", height="0.36\\textheight")) +
    f"\\par\\centering\\scriptsize CLA block {um(LAY['cla']['w'])}$\\times${um(LAY['cla']['h'])}\\,$\\mu$m",
    C(img("MAG_pg4.png", height="0.36\\textheight")) +
    f"\\par\\centering\\scriptsize PG block {um(LAY['pg4']['w'])}$\\times${um(LAY['pg4']['h'])}\\,$\\mu$m\\\\[3pt]" +
    C(img("MAG_sum4.png", height="0.36\\textheight")) +
    f"\\par\\centering\\scriptsize Sum block {um(LAY['sum4']['w'])}$\\times${um(LAY['sum4']['h'])}\\,$\\mu$m", 0.49))

frame("Q5 -- 4-bit adder layout and extraction", cols(
    C(img("MAG_add4l.png", height="0.72\\textheight")) +
    f"\\par\\centering\\scriptsize {um(LAY['add4l']['w'])}$\\times${um(LAY['add4l']['h'])}\\,$\\mu$m, DRC = 0",
    items("Extraction: \\texttt{extract all; ext2spice format ngspice; scale off; cthresh 0; rthresh 0; "
          "hierarchy off}; nfet/pfet mapped to CMOSN/CMOSP.",
          "Port order of every extracted subcircuit = schematic, so the \\textbf{identical testbench} is reused "
          "(only the \\texttt{.include} changes).",
          "Bands bottom to top: PG bits, carry groups $c_1..c_4$, sum bits + four 20/10 load inverters.") + "\n" +
    C(img("P1_Q5_ADDER4_post.png", height="0.38\\textheight")), 0.45))

rows = [["Block / quantity", "Pre (ps)", "Post (ps)", "Change"]]
for n_, a, b in (("DFF $\\tcq$ (q rise)", dff["pre"]["su_r"]["nominal"], dff["post"]["su_r"]["nominal"]),
                 ("DFF $\\tcq$ (q fall)", dff["pre"]["su_f"]["nominal"], dff["post"]["su_f"]["nominal"]),
                 ("DFF $\\tsu$", dff["pre"]["tsetup"], dff["post"]["tsetup"]),
                 ("DFF $\\thd$", dff["pre"]["thold"], dff["post"]["thold"]),
                 ("PG: $a_0\\rightarrow p_0$", pg0["tp_a0_p0"], pg1["tp_a0_p0"]),
                 ("PG: $a_0\\rightarrow g_0$", pg0["tp_a0_g0"], pg1["tp_a0_g0"]),
                 ("CLA: $c_0\\rightarrow c_4$", c0["tp_c0_c4"], blk["cla_post"]["tp_c0_c4"]),
                 ("Sum: $p_0\\rightarrow s_0$", s0["tp_p0_s0"], blk["sum_post"]["tp_p0_s0"]),
                 ("Adder: $c_0\\rightarrow s_3$ (A=1111, B=0000)", blk["critical_pre"]["tpd_max"],
                  blk["critical_post"]["tpd_max"])):
    rows.append([n_, ps(a), ps(b), pct(b, a) if abs(a) > 2e-11 else f"{(b - a) * 1e12:+.1f} ps"])
rows.append(["Functional checks (DFF, PG, CLA, Sum, adder)", "pass", "pass", "--"])
frame("Q5 -- Schematic vs post-layout: blocks", cols(
    tab(rows, "lccc", "\\footnotesize") +
    obs("Every block stays functionally identical after layout. Delays rise by only 1--12\\,\\%: the extracted "
        "netlist adds wire, poly-extension and real junction capacitance, and compact grouping keeps wires short. "
        "The DFF changes most because its internal nodes fan out to gates in both rows."),
    C(img("P1_Q5_DFF_post.png", height="0.25\\textheight")) + "\\\\[1pt]" +
    C(img("P1_Q5_PG_post_all.png", height="0.22\\textheight")) + "\\\\[1pt]" +
    C(img("P1_Q5_CLA_post.png", height="0.22\\textheight")), 0.58))

frame("Q5 -- Post-layout DFF timing and blocks", "\\centering " +
      "\\hfill".join(img(f, height="0.36\\textheight") for f in
                     ("P1_Q5_DFF_setup_post.png", "P1_Q5_DFF_hold_post.png", "P1_Q5_DFF_setup_wave_post.png")) +
      "\\\\[3pt]" + "\\hfill".join(img(f, height="0.36\\textheight") for f in
                                    ("P1_Q5_PG_post_bit0.png", "P1_Q5_SUM_post_bit0.png", "P1_Q5_SUM_post_all.png")) +
      f"\\par\\footnotesize Post-layout DFF: $\\tsu$ = {ps(dff['post']['tsetup'])}\\,ps, $\\thd$ = "
      f"{ps(dff['post']['thold'])}\\,ps, $\\tcq$ = {ps(dff['post']['su_r']['nominal'])} / "
      f"{ps(dff['post']['su_f']['nominal'])}\\,ps.")

# ---------------- Q6
fp = top["func_pre"]
frame("Q6 -- Full registered circuit (pre-layout)", cols(
    tab([["Cycle", "a", "b", "cin", "expected", "registered"]] +
        [[k, v[0], v[1], v[2], e, g] for k, (v, e, g) in enumerate(zip(FUNCVEC, fp["exp"], fp["got"]))],
        "cccccc", "\\scriptsize") + f"\\par\\scriptsize $T_{{clk}}$ = {fp['Tc'] * 1e9:.0f}\\,ns" +
    obs("A vector applied in cycle $k$ is captured at edge $k$, added, and captured by the output DFFs at "
        "edge $k+1$: the result appears one clock period later, as in Fig.~1(iii). All results correct."),
    C(img("P1_Q6_full_pre.png", width="\\linewidth")), 0.42))

frame("Q6 -- Worst-case delay of the adder (random search in NGSPICE)", cols(
    tab([["Rank", "From (a,b,c$_0$)", "To (a,b,c$_0$)", "Output", "Pre (ps)", "Post (ps)"]] +
        [[i + 1, str(tuple(r[1])), str(tuple(r[2])), r[3], ps(r[0]),
          next((ps(q[0]) for q in wst["post"] if q[1] == r[1] and q[2] == r[2]), "--")]
         for i, r in enumerate(wst["pre"][:8])], "cccccc", "\\scriptsize") +
    "\\par\\scriptsize 300 random back-to-back vectors, 235 transitions changed an output; last 50\\,\\% crossing." +
    obs(f"The $c_0$ hint vector (A=1111, B=0000) gives only {ps(blk['critical_pre']['tpd_max'])}\\,ps because "
        f"$c_0$ enters the CLA directly, while $a$, $b$ first pass the PG XOR. Operand transitions switch $p$, $g$ "
        f"and carries together; $s_3$ glitches and settles last. \\textbf{{Worst case: "
        f"{tuple(wst['pre'][0][1])} $\\rightarrow$ {tuple(wst['pre'][0][2])}, {ps(pre['tpd_true'])}\\,ps}} "
        f"(pre-layout)."),
    C(img("P1_Q6_clk_to_sum_pre.png", width="\\linewidth")) +
    f"\\par\\footnotesize Inside the full circuit: clock edge $\\rightarrow$ settled sum = "
    f"\\textbf{{{ps(top['clk2s_pre']['max'])}\\,ps}}.\\\\ $T_{{min}}$ = {ps(top['clk2s_pre']['max'])} + "
    f"{ps(pre['tsu'])} = {ps(top['clk2s_pre']['max'] + pre['tsu'])}\\,ps $\\Rightarrow$ "
    f"$\\fmax \\approx$ {mhz(pre['f_sim'])}\\,MHz (pre).", 0.56))

c2, c2p = top["clk2s_pre"], top["clk2s_post"]
frame("Q6 -- Clock-edge-to-sum readings and design iterations", cols(
    tab([["Path (from clk edge)", "Pre (ps)", "Post (ps)"]] +
        [[k.replace("_", " $\\rightarrow$ ").replace("ab", "a,b").replace("c0", "$c_0$"), ps(c2.get(k)), ps(c2p.get(k))]
         for k in sorted(set(c2) | set(c2p)) if k != "max"] + [["\\textbf{max}", ps(c2["max"]), ps(c2p["max"])]],
        "lcc", "\\scriptsize"),
    tab([["Quantity", "Iter.~1", "Iter.~2", "Change"]] +
        [[l, ps(a), ps(b), pct(b, a)] for l, a, b in (
            ("Adder $c_0$ vector, pre", b1["critical_pre"]["tpd_max"], blk["critical_pre"]["tpd_max"]),
            ("Adder $c_0$ vector, post", b1["critical_post"]["tpd_max"], blk["critical_post"]["tpd_max"]),
            ("Adder worst case, pre", t1["numbers"]["pre"]["tpd_true"], pre["tpd_true"]),
            ("Adder worst case, post", t1["numbers"]["post"]["tpd_true"], post["tpd_true"]),
            ("DFF $\\tcq$, post", t1["numbers"]["post"]["tcq"], post["tcq"]),
            ("DFF $\\tsu$, post", f1["post"]["tsetup"], dff["post"]["tsetup"]))] +
        [["$\\fmax$ verified, post (MHz)", mhz(t1["numbers"]["post"]["f_sim"]), mhz(post["f_sim"]),
          pct(post["f_sim"], t1["numbers"]["post"]["f_sim"])]], "lccc", "\\scriptsize") +
    "\\par\\scriptsize Iter.~1: four-NAND2 XOR, minimum gates. Iter.~2: INV+AOI22 XOR, gates sized for speed." +
    obs("The XOR sits twice on the critical path (PG and Sum), so the two-level XOR plus wider stacks gives the "
        "largest gain; the cells grow taller, accepted since speed is the priority."), 0.4))

# ---------------- Q7
L = LAY["top4"]
CL = {c[0]: c for c in L["clusters"]}
ph = lambda a, b: CL[b][1] - CL[a][1]
frame("Q7 -- Floor plan of the complete circuit", cols(
    C(img("FP_top4.png", height="0.8\\textheight")),
    tab([["Regular structure", "Dir.", "$\\lam$", "$\\mu$m"],
         ["Poly / contact column in cells", "H", "10", "0.90"],
         ["Routing grid (wires, pins)", "H, V", "10", "0.90"],
         ["Flip-flop groups", "H", ph("fa0", "fb0"), um(ph("fa0", "fb0"))],
         ["PG bit groups", "H", ph("ad_pg_b0", "ad_pg_b1"), um(ph("ad_pg_b0", "ad_pg_b1"))],
         ["Sum bit groups", "H", ph("ad_sm_x0", "ad_sm_x1"), um(ph("ad_sm_x0", "ad_sm_x1"))],
         ["Cell row height", "V", cells.H, um(cells.H)],
         ["Row pitch inside a group", "V", 170, um(170)],
         ["Register band pitch", "V", CL["fa2"][2] - CL["fa0"][2], um(CL["fa2"][2] - CL["fa0"][2])]],
        "lccc", "\\scriptsize") +
    items("Six bands along the data flow: 2 input-DFF bands, PG, carry ($c_1..c_4$, growing with index), "
          "Sum + load inverters, output DFFs.",
          f"Size {L['w']}$\\times${L['h']}$\\lam$ = {um(L['w'])}$\\times${um(L['h'])}\\,$\\mu$m; "
          f"{len(L['clusters'])} groups, {L['cells']} cells, {L['nets']} nets.",
          "Wire segments: " + ", ".join(f"{k} {v}" for k, v in L["wire_segments"].items()) + "."), 0.42))

# ---------------- Q8
frame("Q8 -- Layout of the complete circuit (DRC = 0)", cols(
    C(img("MAG_top4.png", height="0.82\\textheight")),
    C(img("MAG_top4_zoom_inregs.png", height="0.24\\textheight")) + "\\\\[1pt]" +
    C(img("MAG_top4_zoom_pg_cla.png", height="0.24\\textheight")) + "\\\\[1pt]" +
    C(img("MAG_top4_zoom_sum_outregs.png", height="0.24\\textheight")) +
    "\\par\\scriptsize Zooms: input DFFs; PG bits and carry groups; sum bits, load inverters and output DFFs.", 0.5))

fq = top["func_post"]
frame("Q8 -- Post-layout simulation of the complete circuit", cols(
    C(img("P1_Q8_full_post.png", height="0.44\\textheight")) + "\\\\[2pt]" +
    C(img("P1_Q8_clk_to_sum_post.png", height="0.33\\textheight")),
    tab([["Quantity", "Pre", "Post", "Change"],
         ["Functional test (all vectors)", "pass", "pass" if fq["ok"] else "fail", "--"],
         ["DFF $\\tcq$ max (ps)", ps(pre["tcq"]), ps(post["tcq"]), pct(post["tcq"], pre["tcq"])],
         ["DFF $\\tsu$ (ps)", ps(pre["tsu"]), ps(post["tsu"]), pct(post["tsu"], pre["tsu"])],
         ["DFF $\\thd$ (ps)", ps(pre["th"]), ps(post["th"]), "--"],
         ["Adder, $c_0$ vector (ps)", ps(pre["tpd_hint"]), ps(post["tpd_hint"]), pct(post["tpd_hint"], pre["tpd_hint"])],
         ["Adder worst case $\\tpd$ (ps)", ps(pre["tpd_true"]), ps(post["tpd_true"]), pct(post["tpd_true"], pre["tpd_true"])],
         ["clk $\\rightarrow$ sum settled (ps)", ps(c2["max"]), ps(c2p["max"]), pct(c2p["max"], c2["max"])],
         ["$T_{min}$ (ps)", ps(pre["T_sim"]), ps(post["T_sim"]), pct(post["T_sim"], pre["T_sim"])],
         ["$\\fmax$ (MHz)", mhz(pre["f_sim"]), mhz(post["f_sim"]), pct(post["f_sim"], pre["f_sim"])],
         ["$\\Pavg$ at own $\\fmax$ (mW)", f"{top['power_pre']['pavg'] * 1e3:.2f}",
          f"{top['power_post']['pavg'] * 1e3:.2f}", pct(top["power_post"]["pavg"], top["power_pre"]["pavg"])]],
        "lccc", "\\scriptsize") +
    obs("Same registered results before and after layout. Wiring capacitance slows the register-to-register path "
        f"by {pct(c2p['max'], c2['max']).replace('+', '')}, so $\\fmax$ drops from {mhz(pre['f_sim'])} to "
        f"{mhz(post['f_sim'])}\\,MHz."), 0.45))

# ---------------- Q9
cp, cq = blk["critical_pre"], blk["critical_post"]
wv0, wv1 = blk["worstvec_pre"], blk["worstvec_post"]
frame("Q9 -- Critical path delay (A = 1111, B = 0000, $c_0$ toggling)", cols(
    tab([["Output", "$\\tHL$ pre", "$\\tLH$ pre", "$\\tHL$ post", "$\\tLH$ post"]] +
        [[f"$s_{o[1]}$" if o != "c4" else "$c_4$", ps(cp.get(f"tphl_{o}")), ps(cp.get(f"tplh_{o}")),
          ps(cq.get(f"tphl_{o}")), ps(cq.get(f"tplh_{o}"))] for o in ("s0", "s1", "s2", "s3", "c4")],
        "ccccc", "\\footnotesize") + "\\par\\scriptsize ps, 50\\,\\% of $c_0$ to 50\\,\\% of each output" +
    obs(f"Slowest output $s_3$ ($\\tHL$): \\textbf{{{ps(cq['tpd_max'])}\\,ps post}} ({ps(cp['tpd_max'])}\\,ps pre). "
        f"$c_4$ is faster ({ps(cq['tplh_c4'])}\\,ps) since it comes straight from the two-level CLA, while $s_3$ "
        f"needs $c_3$ plus an XOR. $s_1..s_3$ are almost equal $\\Rightarrow$ carries are parallel, no ripple."),
    C(img("P1_Q9_critical_post.png", height="0.4\\textheight")) + "\\\\[2pt]" +
    C(img("P1_Q9_critical_pre.png", height="0.36\\textheight")), 0.52))

frame("Q9 -- True worst case (worst vector from the search)", cols(
    tab([["Edge / output", "Pre (ps)", "Post (ps)"]] +
        [[k.replace("fwd_", "forward ").replace("rev_", "reverse "), ps(wv0.get(k)), ps(wv1.get(k))]
         for k in sorted((set(wv0) | set(wv1)) - {"tpd_max", "worst"})] +
        [["\\textbf{max}", ps(wv0["tpd_max"]), ps(wv1["tpd_max"])]], "lcc", "\\footnotesize") +
    obs(f"Vector {tuple(wst['post'][0][1])} $\\rightarrow$ {tuple(wst['post'][0][2])} and back. Re-simulated "
        f"directly: {ps(wv1['tpd_max'])}\\,ps post; the search found {ps(post['tpd_true'])}\\,ps for the same "
        f"pair. \\textbf{{$\\tpd$,max = {ps(post['tpd_true'])}\\,ps}} is used for $\\fmax$ (2.8$\\times$ the "
        f"$c_0$ hint-vector delay)."),
    C(img("P1_Q9_worstvec_post.png", height="0.4\\textheight")) + "\\\\[2pt]" +
    C(img("P1_Q9_worstvec_pre.png", height="0.36\\textheight")), 0.48))

# ---------------- Q10
fv, ft, fh = top["fmax_verify_post"], top["fmax_formula_true_post"], top["fmax_formula_hint_post"]
frame("Q10 -- Maximum clock frequency (post-layout)", cols(
    "\\footnotesize Formula: $\\fmax = 1/(\\tpd + \\tsu + \\thd)$\\par\\vspace{2pt}" +
    tab([["$\\tpd$ used", "$\\tpd$", "$\\tsu$", "$\\thd$", "$\\fmax$ (MHz)", "Sim."],
         ["$c_0$ hint vector", ps(post["tpd_hint"]), ps(post["tsu"]), ps(post["th"]), mhz(post["f_hint"]),
          "pass" if fh["ok"] else "fails"],
         ["true worst case", ps(post["tpd_true"]), ps(post["tsu"]), ps(post["th"]), mhz(post["f_true"]),
          "pass" if ft["ok"] else "fails"],
         ["clk$\\rightarrow$sum + $\\tsu$", ps(c2p["max"]), ps(post["tsu"]), "--", mhz(post["f_sim"]),
          "pass" if fv["ok"] else "fails"]], "lccccc", "\\scriptsize") + "\\vspace{3pt}" +
    obs(f"The formula omits the launching DFF's $\\tcq$ ({ps(post['tcq'])}\\,ps): inputs reach the adder only "
        f"$\\tcq$ after the edge, so $T \\geq \\tcq + \\tpd + \\tsu$; hold limits the shortest path, not $T$. "
        f"Errors at {mhz(post['f_true'])}\\,MHz (cycles 2, 7). \\textbf{{Verified $\\fmax$ = {mhz(post['f_sim'])}"
        f"\\,MHz}} (T = {post['T_sim'] * 1e12:.0f}\\,ps)."),
    C(img("P1_Q10_fmax_verified_post.png", height="0.4\\textheight")) + "\\\\[2pt]" +
    C(img("P1_Q10_formula_fmax_post.png", height="0.36\\textheight")) +
    "\\par\\centering\\scriptsize top: 800 MHz, all correct; bottom: formula frequency, wrong results", 0.56))

frame("Q10 -- Registered results at the three frequencies (post-layout)", cols(
    tab([["Cycle", "expected", f"{mhz(post['f_sim'])} MHz", f"{mhz(post['f_true'])} MHz",
          f"{mhz(post['f_hint'])} MHz"]] +
        [[k, e, a, b if b == e else f"\\textbf{{\\color{{red}}{b}}}", c if c == e else f"\\textbf{{\\color{{red}}{c}}}"]
         for k, (e, a, b, c) in enumerate(zip(fv["exp"], fv["got"], ft["got"], fh["got"]))],
        "ccccc", "\\footnotesize") + "\\par\\scriptsize wrong results in red" +
    obs(f"At {mhz(post['f_sim'])}\\,MHz all 10 results are correct. At the formula value with the true worst "
        f"case ({mhz(post['f_true'])}\\,MHz) cycles 2 and 7 fail (worst vector pair); with the $c_0$ hint-vector "
        f"delay ({mhz(post['f_hint'])}\\,MHz) almost every result is wrong."),
    C(img("P1_Q10_formula_fmax_post.png", height="0.62\\textheight")) +
    f"\\par\\centering\\scriptsize Full post-layout circuit at {mhz(post['f_true'])}\\,MHz", 0.45))

# ---------------- Q11
pp, pw = top["power_pre"], top["power_post"]
frame("Q11 -- Average power and power-delay product", cols(
    items(f"Full circuit clocked at its own $\\fmax$, a new random vector every cycle; supply current averaged over "
          f"\\textbf{{10 cycles}}: \\texttt{{.meas tran iavg AVG i(vdd)}}, $\\Pavg$ = VDD$\\cdot I_{{avg}}$.") +
    tab([["Quantity", "Pre", "Post"],
         ["Clock (MHz)", f"{1e-6 / pp['Tc']:.0f}", f"{1e-6 / pw['Tc']:.0f}"],
         ["$\\Pavg$ (mW)", f"{pp['pavg'] * 1e3:.3f}", f"{pw['pavg'] * 1e3:.3f}"],
         ["$\\tpd$,max (ps)", ps(pre["tpd_true"]), ps(post["tpd_true"])],
         ["PDP = $\\Pavg\\cdot\\tpd$ (pJ)", f"{pp['pdp'] * 1e12:.3f}", f"{pw['pdp'] * 1e12:.3f}"],
         ["PDP with $c_0$-vector $\\tpd$ (fJ)", f"{pp['pavg'] * pre['tpd_hint'] * 1e15:.1f}",
          f"{pw['pavg'] * post['tpd_hint'] * 1e15:.1f}"],
         ["Energy per cycle $\\Pavg T$ (pJ)", f"{pp['pavg'] * pp['Tc'] * 1e12:.3f}", f"{pw['pavg'] * pw['Tc'] * 1e12:.3f}"]],
        "lcc", "\\footnotesize") +
    obs(f"$\\Pavg$ is almost the same because the post-layout run is at a lower clock; the energy per cycle rises "
        f"by {(pw['pavg'] * pw['Tc'] / (pp['pavg'] * pp['Tc']) - 1) * 100:.0f}\\,\\% from the extracted wiring "
        f"capacitance. The 14 DFFs, switching every edge, take a large share of the power."),
    C(img("P1_Q11_power_post.png", height="0.4\\textheight")) + "\\\\[2pt]" +
    C(img("P1_Q11_power_pre.png", height="0.36\\textheight")), 0.52))

# ================================================================ Part II
section("Part II: SIMD-Reconfigurable 8-bit Adder")

frame("Q1 -- Architecture", cols(items(
    "Two copies of the Part I CLA: CLA$_0$ (bits 3:0), CLA$_1$ (bits 7:4).",
    "Carry-gating cell: $c_{in,1} = c_{out,0}\\cdot\\overline{\\mathrm{SIMD\\_MODE}}$.",
    "\\textbf{Mode 0}: one 8-bit adder. \\textbf{Mode 1}: $c_{in,1}$ forced to 0, two independent 4-bit adders "
    "($c_{out,0}$ = low-lane carry, $c_8$ = high-lane carry).",
    "All 8 sum bits drive 20/10$\\lam$ load inverters.",
    "Baseline: the same circuit with $c_{out,0}$ wired directly to $c_{in,1}$."),
    r"""\centering
\begin{tikzpicture}[font=\scriptsize,b/.style={draw,thick,fill=acc!10,minimum width=20mm,minimum height=10mm,align=center},>=Stealth]
\node[b] (c1) {CLA$_1$\\bits 7:4};
\node[b,right=14mm of c1] (c0) {CLA$_0$\\bits 3:0};
\node[draw,thick,fill=orange!20,align=center,below=6mm of $(c1)!.5!(c0)$] (g) {AND gate\\INV+NAND2+INV};
\draw[->] (c0.south) |- node[pos=.3,right]{$c_{out,0}$} (g.east);
\draw[->] (g.west) -| node[pos=.7,left]{$c_{in,1}$} (c1.south);
\draw[<-] (g.south) -- ++(0,-5mm) node[below]{SIMD\_MODE};
\draw[<-] (c0.east) -- ++(5mm,0) node[right]{$c_0$};
\draw[->] (c1.west) -- ++(-5mm,0) node[left]{$c_8$};
\draw[<-] (c1.north) -- ++(0,4mm) node[above]{$a_{7:4}, b_{7:4}$};
\draw[<-] (c0.north) -- ++(0,4mm) node[above]{$a_{3:0}, b_{3:0}$};
\end{tikzpicture}\\[4pt]
""" + img("FP_simd8.png", height="0.36\\textheight"), 0.48))

frame("Q1 -- Layouts (DRC = 0)", cols(
    C(img("MAG_simd8.png", height="0.72\\textheight")) +
    f"\\par\\centering\\scriptsize SIMD adder {um(LAY['simd8']['w'])}$\\times${um(LAY['simd8']['h'])}\\,$\\mu$m",
    C(img("MAG_base8.png", height="0.72\\textheight")) +
    f"\\par\\centering\\scriptsize Baseline {um(LAY['base8']['w'])}$\\times${um(LAY['base8']['h'])}\\,$\\mu$m",
    0.5) + f"\\par\\footnotesize The gating cell sits at the end of the low-nibble sum band next to $c_{{out,0}}$; "
    f"area overhead {pct(LAY['simd8']['w'] * LAY['simd8']['h'], LAY['base8']['w'] * LAY['base8']['h'])} (one extra "
    f"routing column).")

f0, f1_ = p2["func_simd8_pre"], p2["func_simd8_post"]
frame("Q1 -- Functional verification (both modes)", cols(
    tab([["A", "B", "$c_0$", "mode", "expected", "pre", "post", "baseline"]] +
        [[f"0x{a:02X}", f"0x{b:02X}", c, m, f"0x{e:03X}", f"0x{g0:03X}", f"0x{g1:03X}", f"0x{gb:03X}"]
         for (a, b, c, m), e, g0, g1, gb in zip(VEC8, f0["exp"], f0["got"], f1_["got"], p2["func_base8_post"]["got"])],
        "cccccccc", "\\scriptsize") +
    obs("0x0F + 0x01 = 0x010 in mode 0 but 0x000 in mode 1 (low-lane carry not passed); 0xFF + 0x00 + 1 = 0x100 "
        "vs 0x0F0. All vectors correct pre and post; baseline ignores the mode."),
    C(img("P2_Q1_simd8_func_post.png", height="0.38\\textheight")) + "\\\\[2pt]" +
    C(img("P2_Q1_base8_func_post.png", height="0.36\\textheight")), 0.55))

g0, g1 = p2["gate_pre"], p2["gate_post"]
frame("Q2 -- Carry-gating cell", cols(
    items("Static CMOS AND: INV(SIMD\\_MODE) $\\rightarrow$ NAND2 with $c_{out,0}$ (on the transistor next to the "
          "output) $\\rightarrow$ INV.",
          "NOT(SIMD\\_MODE) is constant during operation: off the critical path.",
          "Adds two gate delays to the inter-nibble carry.") +
    tab([["", "Pre", "Post"], ["$\\tLH$ $c_4\\rightarrow c_{in,1}$ (ps)", ps(g0["tplh"]), ps(g1["tplh"])],
         ["$\\tHL$ $c_4\\rightarrow c_{in,1}$ (ps)", ps(g0["tphl"]), ps(g1["tphl"])],
         ["max $c_{in,1}$ in mode 1 (mV)", f"{g0['vmax_mode1'] * 1e3:.1f}", f"{g1['vmax_mode1'] * 1e3:.1f}"]],
        "lcc", "\\footnotesize") +
    obs("Mode 0: $c_{in,1}$ follows $c_4$ (10\\,fF load). Mode 1: $c_{in,1}$ stays at 0\\,V (below 5\\,mV) while "
        "$c_4$ toggles."),
    C(img("P2_Q2_gate_post.png", height="0.33\\textheight")) + "\\\\[1pt]" +
    C(img("P2_Q2_gate_pre.png", height="0.3\\textheight")) + "\\\\[1pt]" +
    C(img("MAG_gate.png", height="0.17\\textheight")), 0.5))

t0, t1_, tb = p2["tpd_simd8_m0_post"], p2["tpd_simd8_m1_post"], p2["tpd_base8_post"]
t0p, t1p, tbp = p2["tpd_simd8_m0_pre"], p2["tpd_simd8_m1_pre"], p2["tpd_base8_pre"]
rows = [["Out", "m0 $\\uparrow$", "m0 $\\downarrow$", "m1 $\\uparrow$", "m1 $\\downarrow$", "base $\\uparrow$",
         "base $\\downarrow$"]]
for i in range(8):
    o = f"s{i}"
    rows.append([f"$s_{i}$", ps(t0[f"r_{o}"]), ps(t0[f"f_{o}"]), ps(t1_.get(f"r_{o}")) if i < 4 else "--",
                 ps(t1_.get(f"f_{o}")) if i < 4 else "--", ps(tb[f"r_{o}"]), ps(tb[f"f_{o}"])])
rows.append(["$c_8$", ps(t0["r_c8"]), ps(t0["f_c8"]), "--", "--", ps(tb["r_c8"]), ps(tb["f_c8"])])
s0_, s1_, sb_ = p2["search_simd8_m0_post"], p2["search_simd8_m1_post"], p2["search_base8_post"]
frame("Q3 -- Worst-case delay in both modes (post-layout, A = 0xFF, B = 0x00)", cols(
    tab(rows, "ccccccc", "\\scriptsize") + "\\par\\scriptsize ps from $c_0$ rising ($\\uparrow$) / falling "
    "($\\downarrow$); -- = output does not move\\par\\vspace{3pt}" +
    tab([["Mode", "$c_0$ vector pre", "$c_0$ vector post", "Random search post"],
         ["SIMD\\_MODE = 0", ps(t0p["tpd_max"]), ps(t0["tpd_max"]), ps(s0_[0][0])],
         ["SIMD\\_MODE = 1", ps(t1p["tpd_max"]), ps(t1_["tpd_max"]), ps(s1_[0][0])],
         ["Baseline", ps(tbp["tpd_max"]), ps(tb["tpd_max"]), ps(sb_[0][0])]], "lccc", "\\scriptsize"),
    obs(f"\\textbf{{Mode 0:}} carry passes CLA$_0$, the gate and CLA$_1$; slowest $s_7$ = "
        f"\\textbf{{{ps(t0['tpd_max'])}\\,ps}}. \\textbf{{Mode 1:}} $s_4..s_7$ never move (min "
        f"{min(t1_[f'min_s{i}'] for i in range(4, 8)):.3f}\\,V); $\\tpd$ = \\textbf{{{ps(t1_['tpd_max'])}\\,ps}} "
        f"($s_3$) = one 4-bit CLA. Random search (200 transitions): mode 0 {tuple(s0_[0][1])}$\\rightarrow$"
        f"{tuple(s0_[0][2])}, {s0_[0][3]}; mode 1 equals the 4-bit worst case."), 0.55))

frame("Q3 -- Waveforms in both modes (A = 0xFF, B = 0x00, $c_0$ pulsed)", "\\centering " +
      "\\hfill".join(img(f"P2_Q3_simd8_mode{m}_post.png", height="0.38\\textheight") for m in (0, 1)) +
      "\\\\[3pt]" + "\\hfill".join(img(f"P2_Q3_simd8_mode{m}_pre.png", height="0.38\\textheight") for m in (0, 1)) +
      "\\par\\scriptsize left: SIMD\\_MODE = 0 (carry reaches $s_7$, $c_8$); right: SIMD\\_MODE = 1 ($s_4..s_7$ flat). "
      "Top: post-layout, bottom: pre-layout.")

d = t0["tpd_s7"] - tb["tpd_s7"]
dp = t0p["tpd_s7"] - tbp["tpd_s7"]
frame("Q4 -- Delay penalty of reconfigurability", cols(
    tab([["Adder", "$\\tpd$ $c_0\\rightarrow s_7$ pre", "post"],
         ["Baseline 8-bit CLA", ps(tbp["tpd_s7"]), ps(tb["tpd_s7"])],
         ["SIMD adder, mode 0", ps(t0p["tpd_s7"]), ps(t0["tpd_s7"])],
         ["Delay penalty (ps)", ps(dp), ps(d)],
         ["Delay penalty (\\%)", pct(t0p["tpd_s7"], tbp["tpd_s7"]), pct(t0["tpd_s7"], tb["tpd_s7"])],
         ["Random search worst (ps)", "--", f"{ps(sb_[0][0])} vs {ps(s0_[0][0])}"],
         ["Random search penalty", "--", pct(s0_[0][0], sb_[0][0])]], "lcc", "\\footnotesize") +
    obs(f"$\\Delta\\tpd$ = \\textbf{{{d * 1e12:.1f}\\,ps ({d / tb['tpd_s7'] * 100:.1f}\\,\\%)}}: the extra NAND2 + "
        f"INV on the inter-nibble carry plus the larger $c_4$ net. With the operand search the relative penalty is "
        f"smaller ({pct(s0_[0][0], sb_[0][0])}) because the fixed gate delay is added to a longer path."),
    C(img("P2_Q4_base8_post.png", height="0.38\\textheight")) + "\\\\[2pt]" +
    C(img("P2_Q4_base8_pre.png", height="0.36\\textheight")) + "\\par\\centering\\scriptsize baseline: post (top), pre (bottom)", 0.52))

f8 = p2["f8"]
pb, pm0, pm1 = (p2[k]["pavg"] for k in ("pow_base8_post", "pow_simd8_m0_post", "pow_simd8_m1_post"))
eb, e0, e1 = pb * tb["tpd_s7"] ** 2, pm0 * t0["tpd_s7"] ** 2, pm1 * t1_["tpd_max"] ** 2
frame("Q4 -- Power penalty and energy-delay product", cols(
    f"\\footnotesize Same 10 random vectors for all three, $c_0$ toggling, at $\\fmax$ of the SIMD adder: "
    f"1/({ps(f8['tpd8'])} + {ps(f8['tsu'])} + {ps(f8['th'])})\\,ps = {mhz(f8['f'])}\\,MHz (T = "
    f"{f8['Tc'] * 1e12:.0f}\\,ps).\\par\\vspace{{2pt}}" +
    tab([["Configuration", "$\\Pavg$ (mW)", "vs base", "$\\tpd$ (ps)", "EDP ($10^{-22}$\\,J\\,s)", "vs base"],
         ["Baseline 8-bit", f"{pb * 1e3:.3f}", "--", ps(tb["tpd_s7"]), f"{eb * 1e22:.3f}", "--"],
         ["SIMD mode 0", f"{pm0 * 1e3:.3f}", pct(pm0, pb), ps(t0["tpd_s7"]), f"{e0 * 1e22:.3f}", pct(e0, eb)],
         ["SIMD mode 1", f"{pm1 * 1e3:.3f}", pct(pm1, pb), ps(t1_["tpd_max"]), f"{e1 * 1e22:.3f}", pct(e1, eb)]],
        "lccccc", "\\scriptsize") + "\\par\\scriptsize EDP = $\\Pavg\\cdot\\tpd^2$" +
    obs(f"\\textbf{{Power penalty {pct(pm0, pb)}}} (gating cell toggling with $c_{{out,0}}$, larger $c_4$ net). "
        f"Mode 1 uses less power: carries from the low nibble no longer ripple into the high nibble. "
        f"The EDP in mode 0 is {pct(e0, eb)} worse (squared delay penalty), but mode 1 gives two 4-bit additions "
        f"per cycle at only {ps(t1_['tpd_max'])}\\,ps."),
    "\\centering " + img("P2_Q4_power_base8_m0_post.png", height="0.26\\textheight") + "\\\\[1pt]" +
    img("P2_Q4_power_simd8_m0_post.png", height="0.26\\textheight") + "\\\\[1pt]" +
    img("P2_Q4_power_simd8_m1_post.png", height="0.26\\textheight"), 0.56))

# ================================================================ Verilog
section("Verilog: Behavioural Simulation")


def wave(f, h="0.53\\textheight"):
    """GTKWave screenshot cropped to the signal names and waveform area."""
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "shots", f))
    name = f.replace(".png", "_crop.png")
    im.crop((565, 212, 1568, 690)).save(os.path.join(FIG, name))
    return f"\\centering\\includegraphics[height={h},width=\\linewidth,keepaspectratio]{{figs/{name}}}\\par"


frame("V1 -- Approach and self-checking results", cols(items(
    "Modules: \\texttt{cla4} (the same $p$, $g$ and expanded carry equations as the transistor design), "
    "\\texttt{simd8} (two \\texttt{cla4} + $c_{in,hi} = c_4\\cdot\\overline{\\mathrm{mode}}$), \\texttt{base8} "
    "(direct 8-bit chain), \\texttt{reg\\_cla4} (input and output registers of Fig.~1(i)).",
    "Simulated with Icarus Verilog; waveforms dumped to VCD and viewed in GTKWave.",
    "Every testbench is \\textbf{self-checking}: it compares the DUT with Verilog's own $a+b+c_{in}$ and increments "
    "\\texttt{errors} on any mismatch, so \\texttt{errors} = 0 in every plot is the proof of correctness.",
    "A behavioural model has zero gate delay: outputs change at the same instant as the inputs. Timing and "
    "power come from the NGSPICE parts."),
    tab([["Testbench", "Vectors", "Errors"],
         ["\\texttt{cla4}: exhaustive $\\{c_{in}, a, b\\}$", "512", "0"],
         ["\\texttt{simd8}: directed, both modes", "11", "0"],
         ["\\texttt{simd8}: exhaustive $\\{$mode, $c_{in}$, $a$, $b\\}$", "262144", "0"],
         ["\\texttt{simd8} vs \\texttt{base8} in mode 0", "131072", "0"],
         ["\\texttt{reg\\_cla4}: clocked, 10\\,ns period", "6", "all correct"]], "lcc", "\\footnotesize") +
    obs("The exhaustive tests cover every possible input, so the equations are verified completely, not just for "
        "selected vectors. The 262144-vector SIMD run is not dumped to VCD (it would be hundreds of MB); the plots "
        "show the directed vectors."), 0.5))

frame("V2 -- 4-bit CLA: complete exhaustive run (0 -- 2560 ns)", wave("P3_Q1_cla4_wave_full.png") +
      "\\vspace{2pt}" + cols(items(
          "Loop index $i = \\{c_{in}, a, b\\}$, one vector per 5\\,ns: $b$ counts fastest (solid band), $a$ steps "
          "every 16 vectors = 80\\,ns, $c_{in}$ goes to 1 at 1280\\,ns (after 256 vectors).",
          "\\texttt{errors} stays 0 for all 512 vectors."),
          obs("\\textbf{cout pulses get wider as $a$ grows}: for fixed $a$, $c_{out} = 1$ when "
              "$b > 15 - a - c_{in}$. With $a = 0$, $c_{in} = 0$ it never rises; with $a = 15$ it is high for 15 of "
              "the 16 $b$ values. After $c_{in} = 1$ each pulse is one vector wider (one more $b$ overflows)."), 0.45))

frame("V2 -- 4-bit CLA: carries at work ($a$ = 7, $c_{in}$ = 0)", wave("P3_Q1_cla4_wave_carry.png") +
      "\\vspace{2pt}" + cols(
          tab([["$b$", "$p$", "$g$", "$c[4:0]$", "sum", "cout"],
               ["0", "0111", "0000", "00000", "7", "0"], ["1", "0110", "0001", "01110", "8", "0"],
               ["2", "0101", "0010", "01100", "9", "0"], ["8", "1111", "0000", "00000", "15", "0"],
               ["9", "1110", "0001", "11110", "0", "1"]], "cccccc", "\\scriptsize") +
          "\\par\\scriptsize $c[4:0]$ includes $c_0 = c_{in}$ as bit 0 (plot shows it in decimal)",
          obs("$p = a\\oplus b$ falls as $g = a\\cdot b$ rises. A generate at bit $k$ sets every carry above it while "
              "those bits propagate ($b$ = 1: $g_0$ sets $c_1..c_3$). $b$ = 8 gives $p$ = 1111 but with "
              "$c_{in}$ = 0 nothing propagates: all carries 0, sum 15. At $b$ = 9 the carry reaches $c_4$: "
              "cout = 1, sum = 0 (7 + 9 = 16)."), 0.42))

frame("V2 -- 4-bit CLA: carry-in = 1 ($a$ = 15)", wave("P3_Q1_cla4_wave_cin1.png") + "\\vspace{2pt}" + cols(items(
    "$c[4:0]$ = 31 = 11111 for every $b$, so cout = 1 and sum = $b$ ($15 + b + 1 = 16 + b$).",
    "$p + g = 15$ always: $a$ = 1111, so each bit of $b$ makes either $p_i$ or $g_i$ high."),
    obs("At every bit either $g_i = 1$ or $p_i = 1$ with an incoming carry, so all carries are 1. At $b$ = 0 "
        "($p$ = 1111) this is the Part I critical-path vector ($A$ = 1111, $B$ = 0000, $c_0$ = 1): the longest "
        "logical carry chain, which the CLA computes in one step as $p_3p_2p_1p_0c_0$ instead of rippling."), 0.45))

frame("V3 -- SIMD adder: both modes (values in hex)", wave("P3_Q1_simd8_wave_hex.png", "0.47\\textheight") + "\\vspace{2pt}" + cols(
    tab([["$a$", "$b$", "$c_{in}$", "mode", "$c_4$", "$c_{in,hi}$", "sum", "cout\\_lo", "cout"],
         ["0F", "01", "0", "0", "1", "1", "10", "1", "0"], ["0F", "01", "0", "1", "1", "0", "00", "1", "0"],
         ["FF", "00", "1", "0", "1", "1", "00", "1", "1"], ["FF", "00", "1", "1", "1", "0", "F0", "1", "0"],
         ["37", "29", "0", "0", "1", "1", "60", "1", "0"], ["37", "29", "0", "1", "1", "0", "50", "1", "0"]],
        "ccccccccc", "\\scriptsize") + "\\par\\scriptsize one vector per 10\\,ns",
    obs("$c_4$ is the same in both modes, but $c_{in,hi}$ follows it only in mode 0 (AND with NOT mode). Mode 0: "
        "the low carry enters the high nibble (0x0F + 0x01 = 0x10). Mode 1: it is blocked, each nibble wraps on its "
        "own (0x37 + 0x29: low 7 + 9 = 0x10 $\\rightarrow$ 0, high 3 + 2 = 5 $\\rightarrow$ 0x50) and the lost "
        "carry appears on cout\\_lo."), 0.48))

frame("V4 -- Registered adder of Fig.~1(i): latency", wave("P3_Q2_reg_cla4_wave.png", "0.47\\textheight") + "\\vspace{2pt}" + cols(
    tab([["Applied", "$a$", "$b$", "$c_{in}$", "$s$", "sum\\_q", "cout\\_q", "$a+b+c$"],
         ["10 ns", "15", "5", "0", "4", "4 @ 25 ns", "1", "20"], ["20 ns", "6", "11", "0", "1", "1 @ 35 ns", "1", "17"],
         ["30 ns", "15", "0", "1", "0", "0 @ 45 ns", "1", "16"], ["40 ns", "7", "8", "1", "0", "0 @ 55 ns", "1", "16"],
         ["50 ns", "15", "15", "1", "15", "15 @ 65 ns", "1", "31"]], "cccccccc", "\\scriptsize") +
    "\\par\\scriptsize clock period 10\\,ns, rising edges at 5, 15, 25 ... ns; inputs change on falling edges",
    obs("Inputs are captured into $a_q$, $b_q$ at the next rising edge; the adder output $s$ changes at once "
        "(no gate delay in RTL) and sum\\_q takes it at the following edge: the result appears \\textbf{one clock "
        "after capture}, as in Fig.~1(iii). The red \\texttt{XXX} at the start is the registers' unknown value "
        "before the first edge (no reset)."), 0.48))

# ================================================================ summary
frame("Summary of results", cols(
    tab([["Part I (post-layout)", "Value"],
         ["Unit inverter Wp/Wn", "2 (8/16$\\lam$)"],
         ["DFF $\\tcq$ (rise / fall)", f"{ps(dff['post']['su_r']['nominal'])} / {ps(dff['post']['su_f']['nominal'])} ps"],
         ["DFF $\\tsu$ / $\\thd$", f"{ps(dff['post']['tsetup'])} / {ps(dff['post']['thold'])} ps"],
         ["Critical path, $c_0$ vector", f"{ps(cq['tpd_max'])} ps ($s_3$)"],
         ["True worst case $\\tpd$", f"{ps(post['tpd_true'])} ps"],
         ["$\\fmax$ formula / verified", f"{mhz(post['f_true'])} (fails) / \\textbf{{{mhz(post['f_sim'])}}} MHz"],
         ["$\\Pavg$ at $\\fmax$ / PDP", f"{pw['pavg'] * 1e3:.2f} mW / {pw['pdp'] * 1e12:.2f} pJ"],
         ["Layout area", f"{um(L['w'])}$\\times${um(L['h'])} $\\mu$m"]], "ll", "\\footnotesize"),
    tab([["Part II (post-layout)", "Value"],
         ["Gating cell $\\tLH$ / $\\tHL$", f"{ps(g1['tplh'])} / {ps(g1['tphl'])} ps"],
         ["$\\tpd$ mode 0 / mode 1", f"{ps(t0['tpd_max'])} / {ps(t1_['tpd_max'])} ps"],
         ["Baseline $\\tpd$", f"{ps(tb['tpd_s7'])} ps"],
         ["Delay penalty", f"{d * 1e12:.1f} ps ({d / tb['tpd_s7'] * 100:.1f}\\,\\%)"],
         ["Power penalty", pct(pm0, pb)],
         ["EDP mode 0 vs baseline", pct(e0, eb)]], "ll", "\\footnotesize") + "\\par\\vspace{4pt}" +
    tab([["Verilog", "Value"],
         ["CLA4 exhaustive", "512 vectors, 0 errors"],
         ["SIMD8 exhaustive", "262144 vectors, 0 errors"]], "ll", "\\footnotesize") + "\\par\\vspace{4pt}" +
    obs("Speed-first static CMOS (AOI22 XOR, NAND--NAND carries) gives parallel carries and a verified "
        f"{mhz(post['f_sim'])}\\,MHz after layout. Reconfigurability costs about "
        f"{d / tb['tpd_s7'] * 100:.0f}\\,\\% delay and {(pm0 - pb) / pb * 100:.0f}\\,\\% power in 8-bit mode."),
    0.5))

w("\\begin{frame}\\centering\\vfill{\\Large\\bfseries\\color{acc} Thank you}\\\\[1ex]Sahil Sindiri -- 2025102065\\vfill"
  "\\end{frame}\n\\end{document}\n")

tex = os.path.join(OUT, "SahilSindiri_2025102065_MidLab.tex")
open(tex, "w").write("\n".join(T))
r = subprocess.run([os.path.join(ROOT, "tools", "tectonic", "tectonic"), "-X", "compile", "--keep-logs",
                    os.path.basename(tex)], cwd=OUT, capture_output=True, text=True)
print(r.stdout[-3000:], r.stderr[-6000:])
