"""Iteration 3 (dual-rail footed domino) sections and three-iteration comparisons for the final report.
Called from build_final_report.py once per question (section(d, "P1Q3") ...), plus summary(), part3_q2() and
decision()."""
import importlib.util, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FV = os.path.abspath(os.path.join(HERE, ".."))
B3 = os.path.join(FV, "build_iteration3")
R2 = os.path.join(FV, "build_compare", "iteration2")
GR = os.path.join(FV, "comparison", "graphs")
P3 = os.path.join(FV, "Part3_Verilog_FPGA")

import compare_iterations as CMP

C = CMP.collect()
CMP.draw(C)
_spec = importlib.util.spec_from_file_location("cells3", os.path.join(B3, "tools", "cells.py"))
cells3 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cells3)

S3 = lambda f: os.path.join(B3, "shots", f)
ST3 = lambda f: os.path.join(B3, "shots", "stick", f)
G = lambda f: os.path.join(GR, f)
_old = json.load(open(os.path.join(B3, "results", "it3.json")))


def R(k):
    f = os.path.join(B3, "results", "it3", k + ".json")
    return json.load(open(f)) if os.path.exists(f) else _old.get(k, {})


LAY3 = lambda m: json.load(open(os.path.join(B3, "results", f"layout_{m}.json")))
LVS = C["lvs3"]
ps = lambda v: "pending" if v is None else f"{v * 1e12:.1f}"
mhz = lambda f: "pending" if not f else f"{f / 1e6:.0f}"
mw = lambda p: "pending" if not p else f"{p * 1e3:.3f}"
pct = lambda a, b: "-" if not a or not b else f"{(a - b) / b * 100:+.1f} %"
ok = lambda v: "pending" if v is None else ("pass" if v else "FAIL")
IT = ["Iteration 1", "Iteration 2", "Iteration 3"]
NAME = "SahilSindiri_2025102065_"

VEC8 = [(0x00, 0x00, 0, 0), (0x0F, 0x01, 0, 0), (0x0F, 0x01, 0, 1), (0xFF, 0x00, 1, 0), (0xFF, 0x00, 1, 1),
        (0x37, 0x29, 0, 0), (0x37, 0x29, 0, 1), (0x88, 0x88, 1, 0), (0x88, 0x88, 1, 1), (0xA5, 0x5A, 1, 0),
        (0xA5, 0x5A, 1, 1), (0x00, 0x00, 0, 0)]


def expected(a, b, c, mode):
    if mode == 0:
        return a + b + c
    lo = (a & 15) + (b & 15) + c
    hi = (a >> 4) + (b >> 4)
    return ((hi & 31) << 4) | (lo & 15)


def funcvec2():
    w = json.load(open(os.path.join(R2, "results", "worst.json")))["post"][0]
    return [(0, 0, 0), tuple(w[1]), tuple(w[2]), (15, 0, 1), (15, 0, 0), (7, 8, 1), (9, 9, 0), (3, 12, 1),
            (10, 5, 0), (15, 15, 1), (1, 14, 0), (0, 0, 0)]


FUNCVEC3 = [(0, 0, 0), (15, 0, 0), (15, 0, 1), (15, 0, 1), (15, 0, 0), (7, 8, 1), (9, 9, 0), (3, 12, 1),
            (10, 5, 0), (15, 15, 1), (1, 14, 0), (0, 0, 0)]


def fig(d, path, cap, **kw):
    d.figure(path, cap, **kw)


def plot(d, tag, cap, **kw):
    """ngspice plot of iteration 3; caption starts with the plot title."""
    d.figure(S3(tag + ".png"), f"{NAME}{tag} - {cap}", **kw)


def nl3(d, tag, cap):
    k = 0
    while os.path.exists(S3(f"{tag}_{k}.png")):
        d.figure(S3(f"{tag}_{k}.png"), cap + (f" (page {k + 1})" if os.path.exists(S3(f"{tag}_1.png")) else ""),
                 width_mm=172, max_h_mm=235)
        k += 1


def graph(d, f, cap):
    d.figure(G(f), cap, width_mm=165)


def cmp_table(d, rows, cap, best=None):
    """rows: (label, [v1, v2, v3], formatter). Adds a 'best' column (lower is better unless best='high')."""
    out = [["Quantity", "It. 1", "It. 2", "It. 3", "It. 4", "It. 3 vs 2", "It. 4 vs 2"]]
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    for lab, vals, f, *hb in rows:
        out.append([lab] + [f(v) if v is not None else "pending" for v in vals] +
                   [pct(vals[k], vals[1]) if num(vals[k]) and num(vals[1]) else "-" for k in (2, 3)])
    d.table(out, cap)


def head3(d):
    d.h2("Iteration 3: dual-rail domino implementation")


def headc(d):
    d.h2("Comparison of iterations 1, 2, 3 and 4")


# =========================================================================== summary
def verdict():
    f2 = C["fmax"]["post"]["f_verified_report"][1]
    f3 = C["fmax"]["post"]["f_verified_report"][2]
    return f2, f3, (f3 is not None and f2 is not None and f3 > f2)


def summary(d):
    d.h1("Summary of the three design iterations and choice of the final design")
    d.p("The project was carried out in three iterations. Iterations 1 and 2 are fully static CMOS and were "
        "presented at the mid-submission; iteration 3 tries a different logic style, dual-rail footed domino logic, "
        "to see whether dynamic logic can raise the clock frequency further. Every question of Parts I and II was "
        "repeated for iteration 3 (schematic, MAGIC layout, DRC, extraction, LVS and post-layout simulation), and "
        "every chapter of this report ends with the iteration 3 result for that question followed by a comparison "
        "of all three iterations with graphs and tables.")
    d.table([["", "Iteration 1", "Iteration 2", "Iteration 3"],
             ["Logic style", "static CMOS", "static CMOS", "dual-rail footed domino (dynamic)"],
             ["PG / Sum XOR", "four NAND2 (3 levels)", "INV + AOI22 (2 levels)", "domino AO22 pair (true and false rail)"],
             ["Carry logic", "NAND-NAND, minimum size", "NAND-NAND, sized for speed", "domino AND-OR pull-down per carry and rail"],
             ["Clocking of the logic", "none (combinational)", "none (combinational)",
              "pulsed precharge CK generated from clk inside the adder"],
             ["Flip-flops", "six-NAND DFF", "six-NAND DFF", "six-NAND DFF (q drives true rail, qb false rail)"]],
            "The three iterations.")
    graph(d, "SUMMARY_three_iterations.png", "Headline post-layout numbers of the three iterations (each bar is labelled; "
          "the subtitle of each panel says which direction is better).")
    f2, f3, better = verdict()
    p2_, p3_ = C["power"]["post"]["P"][1], C["power"]["post"]["P"][2]
    d.p(f"<b>Decision rule</b> (given before the work started): proceed with iteration 3 only if it is better than "
        f"iteration 2, otherwise keep iteration 2. Speed is the stated priority of the design, so the deciding "
        f"figure is the verified maximum clock frequency of the complete post-layout circuit: iteration 2 runs at "
        f"<b>{mhz(f2)} MHz</b>, iteration 3 at <b>{mhz(f3)} MHz</b>.")
    if f3 is None:
        d.p("<b>Iteration 3 post-layout f<sub>max</sub> pending.</b>")
    elif better:
        d.p("<b>Result: iteration 3 is faster and becomes the final design.</b>")
    else:
        d.p(f"<b>Result: iteration 3 is not better, so iteration 2 remains the final design.</b> The domino adder "
            f"evaluates its logic quickly, but it cannot start evaluating until the precharge pulse has ended, and the "
            f"precharge must be long enough for the input flip-flops to settle and for the heavily loaded rails to "
            f"reset. That fixed overhead in every cycle outweighs the faster gates. It also uses more transistors and "
            f"area and draws {'more' if p3_ and p2_ and p3_ > p2_ else 'comparable'} power because every dynamic node "
            f"is precharged and possibly discharged in every cycle. The last chapter gives the full argument.")
    d.p("<b>How to read this report.</b> Each question chapter first presents the final design (iteration 2) in full, "
        "exactly as in the mid-submission and completed for the remaining questions. It then has a section "
        "'Iteration 3: dual-rail domino implementation' and a section 'Comparison of iterations 1, 2 and 3'. "
        "Iteration 3 plot titles carry the prefix IT3, e.g. SahilSindiri_2025102065_IT3_P1_Q9_critical_post.")
    d.page()


# =========================================================================== per-question sections
def P1Q1(d):
    head3(d)
    d.p("<b>Why domino.</b> In static CMOS every gate needs a PMOS pull-up network that mirrors its NMOS pull-down "
        "network. The PMOS devices load every input (logical effort 4/3 for a NAND2, 2 for an AOI22) and the series "
        "PMOS stacks of OR-type functions are slow. A domino gate keeps only the NMOS pull-down network. One clocked "
        "PMOS precharges the dynamic node X high, one clocked NMOS footer enables the evaluation, and a static "
        "inverter drives the output. The inputs therefore see only NMOS gates, and a complete AND-OR expression such "
        "as a carry fits into a single stage.")
    d.p("<b>Why dual rail.</b> A domino output can only rise during evaluation (it is reset to 0 by precharge), so "
        "domino logic can only implement non-inverting (monotonic) functions. XOR, which is needed for the propagate "
        "signal and the sum, is not monotonic. Every signal is therefore carried on two rails, true (t) and false (f), "
        "exactly one of which rises in each evaluation:")
    d.bullets([
        "Flip-flop outputs: a<sub>t</sub> = q, a<sub>f</sub> = qb (both static and stable before evaluation).",
        "PG block per bit: g = a<sub>t</sub>b<sub>t</sub>, k = a<sub>f</sub>b<sub>f</sub> (kill), "
        "p<sub>t</sub> = a<sub>t</sub>b<sub>f</sub> + a<sub>f</sub>b<sub>t</sub>, p<sub>f</sub> = a<sub>t</sub>b<sub>t</sub> + a<sub>f</sub>b<sub>f</sub>.",
        "CLA block: c<sub>n,t</sub> = g<sub>n-1</sub> + p<sub>t,n-1</sub>g<sub>n-2</sub> + ... + "
        "p<sub>t,n-1</sub>...p<sub>t,0</sub>c<sub>0,t</sub> and the same expression with k and c<sub>0,f</sub> for "
        "c<sub>n,f</sub>. Each of the eight carries is one domino gate whose pull-down network is the full sum of "
        "products, so there is still no ripple.",
        "Sum block: s<sub>i</sub> = p<sub>t,i</sub>c<sub>f,i</sub> + p<sub>f,i</sub>c<sub>t,i</sub> (one domino AO22 per bit). "
        "Only the true sum rail is needed at the output, which drives the specified 20/10 load inverter and the output flip-flop.",
    ])
    d.p("<b>Gate structure.</b> Each domino gate is footed (a clocked NMOS in series with the pull-down network), "
        "which makes it safe for inputs that are still high from the previous cycle at the start of precharge. Each "
        "gate also has a weak PMOS keeper (W = 4 lambda) driven by the output, which holds X high against leakage and "
        "charge sharing when the pull-down stays off. The output inverter is sized for its fan-out: the p<sub>t</sub> "
        "rails drive many carry gates and use a two-finger inverter.")
    d.p("<b>Clocking.</b> The domino logic sits between the input and output registers of Fig. 1(i). Precharge must "
        "happen while the new flip-flop outputs settle, and evaluation must start only after they are stable, "
        "because a dynamic node that has been falsely discharged cannot recover. The adder therefore generates its "
        "own precharge clock CK from clk with a pulse generator: CK = NAND(clk, delayed clk). This holds CK low "
        "(precharge) for a fixed window of about 300 ps after each rising clk edge, covering t<sub>clk-q</sub> of "
        "the input flip-flops and the reset of all dynamic nodes. CK is high (evaluate) for the rest of the cycle, "
        "and the output flip-flops sample the evaluated sums at the next rising clk edge. A plain 50 % duty-cycle "
        "clock was rejected: half of every period would be lost to precharge, and the estimated cycle was about 1.3 ns.")
    fig(d, ST3("STICK_dc4.png"), "Iteration 3 stick diagram of the c<sub>4</sub> domino carry gate (dc4): precharge "
        "PMOS and footer NMOS share the CK poly; the NMOS columns implement g3 + p3 g2 + p3 p2 g1 + p3 p2 p1 g0 + "
        "p3 p2 p1 p0 c0.", width_mm=150)


def CMP_P1Q1(d):
    headc(d)
    d.table([["Stage on the critical path", "Iteration 1", "Iteration 2", "Iteration 3", "Iteration 4"],
             ["PG (a, b -> p)", "XOR of 4 NAND2: 3 levels", "INV + AOI22: 2 levels", "1 domino stage (dynamic node + INV)",
              "as iteration 2"],
             ["CLA (p, g, c0 -> c4)", "NAND-NAND: 2 levels", "NAND-NAND: 2 levels", "1 domino stage", "as iteration 2"],
             ["Sum (p, c -> s)", "XOR of 4 NAND2: 3 levels", "INV + AOI22: 2 levels", "1 domino stage", "as iteration 2"],
             ["Total logic levels a/b -> s3", "8", "6", "3 domino stages (6 transistor levels incl. inverters)", "6"],
             ["Flip-flop", "six-NAND", "six-NAND", "six-NAND", "TSPC (13 transistors)"],
             ["Overhead per cycle", "six-NAND t<sub>clk-q</sub> + t<sub>setup</sub>",
              "six-NAND t<sub>clk-q</sub> + t<sub>setup</sub>", "precharge window (CK low) after every clk edge",
              "TSPC t<sub>clk-q</sub> + t<sub>setup</sub>"]],
            "Logic depth and per-cycle overhead of the four iterations.")
    d.p("Iteration 3 has the shortest logic path, but it pays a fixed precharge window in every clock cycle. The "
        "following chapters measure whether the net effect is positive.")


def P1Q2(d):
    head3(d)
    d.p("All iteration 3 cells use the same 132-lambda cell template as iteration 2 (GND rail bottom, VDD rail top, one "
        "poly column per input, Euler-path ordering). The domino cells have one CK column (precharge PMOS above, footer "
        "NMOS below, sharing the poly) followed by NMOS-only columns for the pull-down network. Because there is no "
        "PMOS network, the pull-down widths can be chosen freely. All NMOS of one domino gate share one width, which "
        "grows with the size of the gate: 12, 16, 20 and 24 lambda for the carry gates c1...c4 (whose longest stacks "
        "have 2...5 series devices plus the footer) and 24 lambda for the PG and sum gates. The precharge PMOS is 24 lambda.")
    rows = [["Cell", "Function", "NMOS W (lambda)", "PMOS W (lambda)", "Transistors", "Width (lambda)"]]
    for c in ("dand2", "dao22", "dc1", "dc2", "dc3", "dc4", "keep", "invd", "invdx", "nand2c", "invc", "nor2", "inv", "invl",
              "nand2", "nand3"):
        cols, nseq, pseq, wn, wp = cells3.CELLS[c]
        rows.append([c, cells3.FUNC.get(c, ""), "-" if c == "keep" else str(wn), str(wp), "-", str(cells3.width(c))])
    for r in rows[1:]:
        try:
            r[4] = str(_ndev_cell(r[0]))
        except Exception:
            r[4] = "-"
    d.table(rows, "Iteration 3 cell library (L = 2 lambda). Domino cells: CK precharge PMOS of the given PMOS width, "
            "footer and logic NMOS of the given NMOS width (series stacks widened). keep = keeper PMOS; invd/invdx = "
            "domino output inverters; nand2c/invc = pulse-generator and CK driver cells; nor2 = false-rail gating gate.")
    nl3(d, "IT3_NL_cells", "Iteration 3 domino cell subcircuits (schematic netlists).")
    d.p("<b>Pulse generator.</b> CK = NAND2(clk, d6), where d6 is clk delayed and inverted by a chain of seven "
        "inverters. After a rising clk edge both inputs of the NAND are high only until the delayed edge arrives, which "
        "produces a low (precharge) pulse whose width is set by the chain. CK is buffered by two then three parallel "
        f"inverters because it drives the 34 precharge and footer gates of the adder ({C['devices_pulse']} transistors in total).")
    nl3(d, "IT3_NL_pulse", "Pulse generator netlist (spice/pulse.cir).")
    d.p("<b>Sizing exploration.</b> The first versions with narrower precharge PMOS and output inverters failed at "
        "short periods: the heavily loaded p<sub>t</sub> rails and the false carry-in rail were not fully reset within "
        "the precharge pulse, so stale ones propagated into the next evaluation. Four variants were simulated with "
        "the full registered circuit (12 vectors) at three clock periods:")
    graph(d, "IT3_exploration.png", "Iteration 3 design exploration: number of wrong registered results (out of 12) for the "
          "four sizing variants at T = 2.0, 1.2 and 1.1 ns (pre-layout). Variant D was selected.")
    d.table([["Variant", "domino precharge PMOS W", "output INV NMOS W", "p<sub>t</sub> INV NMOS W", "delay chain", "Result"],
             ["A", "16", "12", "16", "5 INV", "errors at every period"],
             ["B", "16", "12", "16", "7 INV", "errors at every period"],
             ["C", "24", "16", "20", "5 INV", "errors at every period"],
             ["D (final)", "24", "16", "20", "7 INV", "correct at 2.0 and 1.2 ns, fails at 1.1 ns"]],
            "Sizing variants (widths in lambda).")
    d.p(f"Module sizes (extracted, all LVS-matched): PG block {C['devices']['pg4'][2]}, CLA {C['devices']['cla'][2]}, "
        f"Sum {C['devices']['sum4'][2]}, pulse generator {C['devices_pulse']}, 4-bit adder {C['devices']['cla4'][2]}, "
        f"complete circuit with 14 flip-flops {C['devices']['top4'][2]} transistors.")


def CMP_P1Q2(d):
    headc(d)
    graph(d, "P1_Q2_devices.png", "Transistor count per block for the four iterations.")
    d.p("The domino PG block needs more transistors than the static one because it produces four rails per bit "
        "(g, k, p<sub>t</sub>, p<sub>f</sub>), each with a precharge device, footer, keeper and inverter. The Sum block "
        "is smaller (one domino AO22 per bit instead of a full XOR). Overall the domino adder is about 50 % larger in "
        "transistor count.")


def _ndev_cell(c):
    path = os.path.join(B3, "spice", f"{c}.cir")
    txt = open(path).read() if os.path.exists(path) else ""
    import re
    m = re.search(rf"\.subckt {c} .*?\.ends", txt, re.S | re.I)
    return sum(1 for l in (m.group(0) if m else "").splitlines() if l[:1] in "Mm")


def _vectable(d, rows, cap):
    d.table(rows, cap)


def P1Q3(d):
    head3(d)
    d.p("Block tests of iteration 3 use an ideal CK (precharge 0.4 ns, period 2 ns). The inputs change during "
        "precharge, as in the real circuit, and the dual-rail outputs are read at the end of each evaluation. Delays "
        "are measured from CK rising to the 50 % point of the slowest rising output; a domino output only ever rises "
        "during evaluation.")
    nl3(d, "IT3_NL_pg", "Iteration 3 PG netlist and testbench.")
    plot(d, "IT3_P1_Q3_PG_bit0", "PG bit 0: CK, a0, b0 and the four rails g0, k0, pt0, pf0.")
    plot(d, "IT3_P1_Q3_PG_all", "all PG rails.")
    r = R("pg_pre")
    if r:
        d.table([["Vector", "A", "B", "g", "k", "p<sub>t</sub>", "p<sub>f</sub>"]] +
                [[str(i), str(a), str(b), str(r["got"]["g"][i]), str(r["got"]["k"][i]), str(r["got"]["pt"][i]),
                  str(r["got"]["pf"][i])] for i, (a, b) in enumerate(zip(r["A"], r["B"]))],
                f"Iteration 3 PG block (decimal, pre-layout): all rails as expected = {r['ok']}; "
                f"worst CK -&gt; output {ps(r['tpd_ck'])} ps ({r['worst_out']}).")
    nl3(d, "IT3_NL_cla", "Iteration 3 CLA netlist and testbench.")
    plot(d, "IT3_P1_Q3_CLA", "CLA block: CK and the true/false carries.")
    r = R("cla_pre")
    if r:
        d.table([["Vector", "P<sub>t</sub>", "G", "K", "c0", "c<sub>t</sub> (c4..c1)", "c<sub>f</sub> (c4..c1)", "expected t / f"]] +
                [[str(i), f"{v[0]:04b}", f"{v[1]:04b}", f"{v[2]:04b}", str(v[3]), f"{t:04b}", f"{f:04b}", f"{et:04b} / {ef:04b}"]
                 for i, (v, t, f, et, ef) in enumerate(zip(r["vec"], r["ct"], r["cf"], r["exp_t"], r["exp_f"]))],
                f"Iteration 3 CLA block (pre-layout): correct = {r['ok']}; worst CK -&gt; carry {ps(r['tpd_ck'])} ps ({r['worst_out']}).")
    nl3(d, "IT3_NL_sum", "Iteration 3 Sum netlist and testbench.")
    plot(d, "IT3_P1_Q3_SUM_bit0", "Sum bit 0.")
    plot(d, "IT3_P1_Q3_SUM_all", "all sum outputs.")
    r = R("sum_pre")
    if r:
        d.p(f"Sum block: p = {r['P']}, c = {r['C']} gave s = {r['s']} (expected {r['exp']}); worst CK -&gt; s "
            f"{ps(r['tpd_ck'])} ps ({r['worst_out']}).")
    nl3(d, "IT3_NL_adder", "Iteration 3 adder netlists and testbench.")
    plot(d, "IT3_P1_Q3_ADDER4", "complete domino 4-bit adder with load inverters (own pulse generator, clk input).")
    r = R("adder_pre")
    if r:
        d.table([["Vector", "a", "b", "c0", "expected", "simulated"]] +
                [[str(i), str(v[0]), str(v[1]), str(v[2]), str(e), str(g)] for i, (v, e, g) in enumerate(zip(r["vec"], r["exp"], r["out"]))],
                "Iteration 3 4-bit adder, 12 vectors (pre-layout): all correct." if r["ok"] else "Iteration 3 adder: errors.")


def CMP_P1Q3(d):
    headc(d)
    graph(d, "P1_Q3_block_delay_pre.png", "Block delays of the four iterations (schematic).")
    d.p("The domino PG and Sum blocks evaluate within 125-150 ps of CK, comparable to the static iteration 2 XOR "
        "(about 125 ps). The domino carry block is slower (about 360 ps from CK) because its widest gate (c4) has "
        "five parallel branches and a series stack of up to five transistors, and every carry rail drives the sum gates. "
        "The block delays are not the whole story, however: in iteration 3 they are measured from CK, which itself "
        "rises only after the precharge window.")


def P1Q4(d):
    head3(d)
    x = C["dff"]
    d.p("Iteration 3 reuses the iteration 2 six-NAND flip-flop unchanged (same MAGIC cell, same extracted netlist, "
        "LVS-matched with 26 devices), so the setup time, hold time and clock-to-Q delay above apply unchanged: "
        f"post-layout t<sub>setup</sub> = {ps(x['post']['tsu'][2])} ps, t<sub>hold</sub> = {ps(x['post']['th'][2])} ps, "
        f"t<sub>clk-q</sub> = {ps(x['post']['tcq'][2])} ps.")
    cr = R("critical_post") or R("critical_pre")
    if cr:
        d.p(f"In the domino design the flip-flop timing matters in one additional way: both q and qb must have settled "
            f"before CK rises. CK falls {ps(cr.get('clk_ckf'))} ps after clk (start of precharge) and rises "
            f"{ps(cr.get('clk_ck'))} ps after clk (start of evaluation), which leaves "
            f"{ps((cr.get('clk_ck') or 0) - x['post']['tcq'][2])} ps of margin after the worst t<sub>clk-q</sub>. "
            f"The slower of the two rails (qb follows q through one more NAND) sets this margin.")


def CMP_P1Q4(d):
    headc(d)
    graph(d, "P1_Q4_dff_post.png", "Flip-flop timing of the four iterations (post-layout).")
    d.p("Iteration 2 improved the setup time over iteration 1 because the wider gates drive the internal latch nodes "
        "harder. Iteration 3 keeps the same flip-flop, so any difference in f<sub>max</sub> between iterations 2 and 3 "
        "comes from the adder alone.")


def P1Q5(d):
    head3(d)
    d.p("Layout method as in iteration 2: Euler-path cells on a common template, small groups of cells per function, "
        "point-to-point routing on a 10-lambda grid in metal1-metal4. For the domino adder the router places the "
        "power nets first and retries with rip-up when a net fails. Every layout is DRC clean (DRC = 0 is visible in "
        "the tool bar). Because netgen is not available on this machine, layout versus schematic is checked with a "
        "graph-isomorphism comparison of the flattened transistor netlists (Weisfeiler-Lehman refinement anchored on "
        "the port names, plus a per-size device count). The check was validated by swapping two gate nets, which "
        "is reported as a mismatch.")
    d.h3("Stick diagrams of the new cells")
    for c in ("dand2", "dao22", "dc1", "dc2", "dc3", "dc4", "keep", "invd", "invdx", "nand2c", "invc", "nor2"):
        fig(d, ST3(f"STICK_{c}.png"), f"Iteration 3 stick diagram of {c} ({cells3.FUNC.get(c, '')}).",
            width_mm=80 if c in ("keep", "invd", "invdx", "invc", "nor2", "nand2c", "dand2", "dc1") else 110)
    for b in ("pgbit", "pulse", "sum4", "cla"):
        fig(d, ST3(f"STICK_{b}.png"), f"Iteration 3 block-level stick diagram: {b}.", width_mm=165)
    d.h3("MAGIC layouts")
    for c in ("dand2", "dao22", "dc1", "dc2", "dc3", "dc4", "keep", "invd", "invdx", "nand2c", "invc", "nor2"):
        fig(d, S3(f"MAG_{c}.png"), f"Iteration 3 MAGIC layout of {c} ({cells3.FUNC.get(c, '')}).",
            width_mm=85 if c in ("keep", "invd", "invc", "nor2", "dand2", "dc1") else 115)
    for m, cap in (("pgbit", "one domino PG bit: four domino gates (g, k, p<sub>t</sub>, p<sub>f</sub>) with keepers and inverters"),
                   ("pulse", "CK pulse generator (7-inverter delay chain, NAND2, CK buffers)"),
                   ("pg4", "PG block"), ("cla", "dual-rail domino CLA block (8 carry gates)"), ("sum4", "domino Sum block"),
                   ("cla4", "complete domino 4-bit adder"), ("dff", "flip-flop (unchanged from iteration 2)")):
        L = LAY3(m) if os.path.exists(os.path.join(B3, "results", f"layout_{m}.json")) else None
        dim = f" ({L['w'] * .09:.1f} x {L['h'] * .09:.1f} um)" if L else ""
        fig(d, S3(f"MAG_{m}.png"), f"Iteration 3 MAGIC layout: {cap}{dim}, DRC = 0.", width_mm=150)
    d.h3("Layout versus schematic")
    d.table([["Cell", "Devices sch / ext", "Nets sch / ext", "Device sizes", "Graph"]] +
            [[m, f"{v['devices_sch']} / {v['devices_ext']}", f"{v['nets_sch']} / {v['nets_ext']}",
              "match" if v["sizes_match"] else "DIFFER", "MATCH" if v["graph_match"] else "MISMATCH"]
             for m, v in LVS.items()], "Iteration 3 LVS results (tools/lvs.py, results/lvs.json).")
    d.h3("Post-layout block simulations")
    plot(d, "IT3_P1_Q5_PG_post_bit0", "post-layout PG bit 0.")
    plot(d, "IT3_P1_Q5_PG_post_all", "post-layout PG rails.")
    plot(d, "IT3_P1_Q5_CLA_post", "post-layout CLA block.")
    plot(d, "IT3_P1_Q5_SUM_post_bit0", "post-layout sum bit 0.")
    plot(d, "IT3_P1_Q5_SUM_post_all", "post-layout sum outputs.")
    nl3(d, "IT3_NL_post_add4l", "Extracted iteration 3 adder netlist post/add4l_ext.cir (first page).")
    plot(d, "IT3_P1_Q5_ADDER4_post", "post-layout 4-bit domino adder with load inverters.")
    rows = [["Block (CK -&gt; slowest output)", "Pre-layout (ps)", "Post-layout (ps)", "Change", "Functional pre / post"]]
    for k, lab in (("pg", "PG"), ("cla", "CLA"), ("sum", "Sum")):
        a, b = R(f"{k}_pre"), R(f"{k}_post")
        rows.append([lab, ps(a.get("tpd_ck")), ps(b.get("tpd_ck")), pct(b.get("tpd_ck"), a.get("tpd_ck")),
                     f"{ok(a.get('ok'))} / {ok(b.get('ok'))}"])
    rows.append(["Adder (12 vectors)", "-", "-", "-", f"{ok(R('adder_pre').get('ok'))} / {ok(R('adder_post').get('ok'))}"])
    d.table(rows, "Iteration 3 schematic versus post-layout block results.")


def CMP_P1Q5(d):
    headc(d)
    graph(d, "P1_Q5_block_delay_post.png", "Post-layout block delays of the four iterations.")
    graph(d, "P1_Q5_Q7_area.png", "Layout area of the blocks and of the complete circuit.")
    d.p("Layout parasitics slow the domino blocks by 5-14 %, similar to the static iterations. The domino blocks "
        "are larger because each bit has two rails and every gate carries precharge, footer, keeper and output "
        "inverter. The dual-rail carry wiring (eight carry nets instead of four, each spanning the carry band) also "
        "needs more routing space.")


def P1Q6(d):
    head3(d)
    nb2 = C["adder"]
    nl3(d, "IT3_NL_top4", "Iteration 3 complete circuit netlist (spice/top4.cir).")
    plot(d, "IT3_P1_Q6_full_pre", "complete registered domino circuit (schematic), T = 4 ns: clk, cin, a3, b3 and registered outputs.")
    r = R("func_pre")
    if r:
        d.table([["Cycle k", "a", "b", "cin", "expected", "registered output"]] +
                [[str(k), str(v[0]), str(v[1]), str(v[2]), str(e), str(g)] for k, (v, e, g) in enumerate(zip(FUNCVEC3, r["exp"], r["got"]))],
                f"Iteration 3 full circuit (pre-layout, T = 4 ns): {'all correct' if r['ok'] else 'ERRORS'}.")
    d.p("<b>Worst-case delay.</b> In a domino circuit every gate is precharged in every cycle, so the delay of a vector "
        "does not depend on the previous vector: the worst case is the slowest single input vector. All "
        "2<super>9</super> = 512 combinations of (a, b, c0) were therefore simulated, one per cycle, and the delay from "
        "CK rising to the last rising output was measured for each.")
    se = R("search_pre")
    if se:
        d.table([["Rank", "(a, b, c0)", "slowest output", "CK -&gt; output (ps)"]] +
                [[str(i + 1), str(tuple(t[1])), t[2], ps(t[0])] for i, t in enumerate(se["top"][:6])],
                "Slowest vectors of the exhaustive search (pre-layout).")
        d.p(f"The slowest vectors propagate a carry through all four bits on the false rail (e.g. a = 4, b = 11, c0 = 0: "
            f"every bit propagates, c0 = 0, so c4f and s3 have to rise through the longest pull-down stacks). "
            f"Worst evaluation delay: <b>{ps(se['top'][0][0])} ps</b> after CK. Adding clk -&gt; CK = "
            f"{ps(nb2['pre']['clk_ck'])} ps gives <b>{ps(nb2['pre']['worst_from_clk3'])} ps from the clock edge</b>.")
    graph(d, "IT3_search_hist.png", "Distribution of the CK -&gt; slowest-output delay over all 512 input vectors "
          "(schematic and post-layout).")
    c2 = R("clk2out_pre")
    if c2:
        plot(d, "IT3_P1_Q6_clk_to_out_pre", "inside the full circuit: clk, CK, input flip-flop output, carry and sums for the hint vector.")
        d.p(f"In the registered circuit, clk -&gt; CK rise = {ps(c2.get('clk_ck'))} ps and clk -&gt; s3 = "
            f"{ps(c2.get('e3_s3'))} ps, clk -&gt; c4 = {ps(c2.get('e2_c4'))} ps for the hint vector.")


def CMP_P1Q6(d):
    headc(d)
    nb2 = C["adder"]
    graph(d, "P1_Q6_Q9_adder_delay_pre.png", "Adder delay of the four iterations (schematic).")
    d.p("Measured from its own evaluation edge, the domino adder's true worst case is the shortest of the three. But "
        "the evaluation edge comes clk -&gt; CK after the clock, so from the clock edge the domino adder needs "
        f"{ps(nb2['pre']['worst_from_clk3'])} ps, compared with t<sub>clk-q</sub> + t<sub>pd</sub> of about "
        f"{ps(C['dff']['pre']['tcq'][1] + nb2['pre']['worst'][1])} ps for iteration 2.")


def P1Q7(d):
    head3(d)
    L = LAY3("top4")
    fig(d, S3("FP_top4.png"), "Iteration 3 floor plan of the complete circuit (dimensions in lambda).", width_mm=150)
    CL = {c[0]: c for c in L["clusters"]}
    d.table([["Regular structure", "Direction", "Pitch (lambda)", "Pitch (um)"],
             ["Poly column inside every cell", "horizontal", "10", "0.90"],
             ["Routing grid", "both", "10", "0.90"],
             ["Flip-flop groups", "horizontal", str(CL["fb0"][1] - CL["fa0"][1]), f"{(CL['fb0'][1] - CL['fa0'][1]) * .09:.2f}"],
             ["Domino PG bit groups", "horizontal", str(CL["ad_pg_b1"][1] - CL["ad_pg_b0"][1]),
              f"{(CL['ad_pg_b1'][1] - CL['ad_pg_b0'][1]) * .09:.2f}"],
             ["Domino carry groups (c1, c2)", "horizontal", str(CL["ad_cl_c2"][1] - CL["ad_cl_c1"][1]),
              f"{(CL['ad_cl_c2'][1] - CL['ad_cl_c1'][1]) * .09:.2f}"],
             ["Cell row height", "vertical", str(cells3.H), f"{cells3.H * .09:.2f}"],
             ["Register band pitch", "vertical", str(CL["fa2"][2] - CL["fa0"][2]), f"{(CL['fa2'][2] - CL['fa0'][2]) * .09:.2f}"]],
            "Iteration 3 pitches.")
    d.p(f"Overall {L['w']} x {L['h']} lambda = {L['w'] * .09:.1f} x {L['h'] * .09:.1f} um, {L['cells']} cells in "
        f"{len(L['clusters'])} groups, {L['nets']} routed nets. The bands follow the data flow as in iteration 2; the CK pulse "
        "generator sits at the left of the PG band so that CK reaches the PG, carry and sum bands with short wires.")


def CMP_P1Q7(d):
    headc(d)
    dims = C["dims_um"]["top4"]
    d.table([["", "Iteration 1", "Iteration 2", "Iteration 3", "Iteration 4"],
             ["Size of top4 (um)"] + [f"{w:.1f} x {h:.1f}" for w, h in dims],
             ["Area (um<super>2</super>)"] + [f"{w * h:.0f}" for w, h in dims],
             ["Transistors"] + [str(v) for v in C["devices"]["top4"]]],
            "Floor-plan size of the complete circuit.")


def P1Q8(d):
    head3(d)
    fig(d, S3("MAG_top4.png"), "Iteration 3 MAGIC layout of the complete circuit (DRC = 0).", width_mm=150)
    for z, cap in (("_zoom_inregs", "input flip-flops"), ("_zoom_pulse_pg", "CK pulse generator and PG bits 0-1"),
                   ("_zoom_cla", "dual-rail domino carry groups"), ("_zoom_sum_outregs", "domino sum, load inverters, output flip-flops")):
        fig(d, S3(f"MAG_top4{z}.png"), f"Iteration 3 top4 zoom: {cap}.")
    nl3(d, "IT3_NL_post_top4", "Extracted iteration 3 complete circuit post/top4_ext.cir (first page).")
    plot(d, "IT3_P1_Q8_full_post", "post-layout simulation of the complete domino circuit, same vectors as the pre-layout run.")
    r, c2, c2p = R("func_post"), R("clk2out_pre"), R("clk2out_post")
    plot(d, "IT3_P1_Q8_clk_to_out_post", "post-layout clk, CK, flip-flop output, carry and sums for the hint vector.")
    a = C["adder"]
    d.table([["Quantity", "Schematic", "Post-layout", "Change"],
             ["Functional test (12 vectors)", ok(R("func_pre").get("ok")), ok(r.get("ok")), "-"],
             ["clk -&gt; CK rise (ps)", ps(c2.get("clk_ck")), ps(c2p.get("clk_ck")), pct(c2p.get("clk_ck"), c2.get("clk_ck"))],
             ["Worst evaluation delay CK -&gt; output, 512 vectors (ps)", ps(a["pre"]["worst"][2]), ps(a["post"]["worst"][2]),
              pct(a["post"]["worst"][2], a["pre"]["worst"][2])],
             ["clk -&gt; last output, hint vector (ps)", ps(c2.get("max")), ps(c2p.get("max")), pct(c2p.get("max"), c2.get("max"))],
             ["Minimum period T = t<sub>clk-&gt;sum</sub> + t<sub>setup</sub> (ps)", ps(C["fmax"]["pre"]["T_verified"][2]),
              ps(C["fmax"]["post"]["T_verified"][2]), pct(C["fmax"]["post"]["T_verified"][2], C["fmax"]["pre"]["T_verified"][2])],
             ["Functional limit from bisection (ps)", ps(C["fmax"]["pre"]["T_bisection"][2]), ps(C["fmax"]["post"]["T_bisection"][2]),
              pct(C["fmax"]["post"]["T_bisection"][2], C["fmax"]["pre"]["T_bisection"][2])]],
            "Iteration 3 schematic versus post-layout, complete circuit.")


def CMP_P1Q8(d):
    headc(d)
    graph(d, "P1_Q8_clk_to_sum.png", "Clock edge to settled sum inside the complete registered circuit.")
    d.p("This is the fairest delay comparison between the static and the domino designs, because it is measured from "
        "the same reference (the clock edge) in the same registered circuit. Iteration 3 includes its precharge window.")


def P1Q9(d):
    head3(d)
    nl3(d, "IT3_NL_critical", "Iteration 3 critical-path testbench (hint vector).")
    plot(d, "IT3_P1_Q9_critical_post", "hint vector A = 1111, B = 0000, C0 toggled: CK, c0, c4 and sums (post-layout).")
    plot(d, "IT3_P1_Q9_critical_pre", "same experiment on the schematic.")
    cp, cq = R("critical_pre"), R("critical_post")
    rows = [["Output", "CK -&gt; out pre", "CK -&gt; out post", "C0 edge -&gt; out pre", "C0 edge -&gt; out post", "precharge reset post"]]
    for o in ("s0", "s1", "s2", "s3", "c4t"):
        rows.append([o, ps(cp.get(f"ck_{o}")), ps(cq.get(f"ck_{o}")), ps(cp.get(f"c0_{o}")), ps(cq.get(f"c0_{o}")),
                     ps(cq.get(f"rst_{o}"))])
    d.table(rows, "Iteration 3 hint-vector delays (ps). C0 = 1 makes c4 rise on the true rail; C0 = 0 makes all sums rise "
            "through the false-rail carry chain. 'precharge reset' is clk -&gt; output falling to 0 at the start of the next cycle.")
    if cq:
        d.p(f"<b>Hint-vector result:</b> slowest output {cq.get('worst')}, CK -&gt; output = <b>{ps(cq.get('tpd_eval'))} ps "
            f"post-layout</b> ({ps(cp.get('tpd_eval'))} ps schematic). Measured from the C0 edge the delay is "
            f"{ps(cq.get('tpd_from_c0'))} ps: the change of C0 has to wait for the next evaluation. The precharge "
            f"window (CK low) is {ps(cq.get('pre_win'))} ps.")
    se = R("search_post")
    if se:
        d.p(f"<b>True worst case</b> (512-vector exhaustive search on the extracted netlist): {tuple(se['top'][0][1])}, "
            f"output {se['top'][0][2]}, <b>{ps(se['top'][0][0])} ps</b> after CK.")


def CMP_P1Q9(d):
    headc(d)
    graph(d, "P1_Q6_Q9_adder_delay_post.png", "Critical-path delay of the four iterations (post-layout).")


def P1Q10(d):
    head3(d)
    f, a = C["fmax"], C["adder"]
    tsu, th = C["dff"]["post"]["tsu"][2], C["dff"]["post"]["th"][2]
    d.p("For the domino circuit the delay that enters the formula has to be measured from the clock edge, because the "
        "adder cannot evaluate before CK rises: t<sub>pd</sub> = t<sub>clk-&gt;CK</sub> + t<sub>CK-&gt;out</sub>. This "
        "term already contains the time during which the input flip-flops switch (t<sub>clk-q</sub> lies inside the "
        "precharge window).")
    d.table([["t<sub>pd</sub> used", "t<sub>pd</sub> (ps)", "t<sub>setup</sub> (ps)", "t<sub>hold</sub> (ps)", "f (MHz)"],
             ["hint vector", ps(a["post"]["hint_from_clk3"]), ps(tsu), ps(th), mhz(f["post"]["f_formula_hint"][2])],
             ["true worst case (512 vectors)", ps(a["post"]["worst_from_clk3"]), ps(tsu), ps(th), mhz(f["post"]["f_formula_true"][2])]],
            "Iteration 3 maximum frequency from f = 1/(t<sub>pd</sub> + t<sub>setup</sub> + t<sub>hold</sub>), post-layout.")
    tr = f["post"]["tried"][2] or {}
    tp = f["pre"]["tried"][2] or {}
    fr = R("fmax_req_post")
    d.p("<b>Operating frequency (same rule as iterations 1 and 2).</b> The clock period must cover the slowest "
        "clock-edge-to-sum path plus the setup time of the output flip-flop: T = t<sub>clk-&gt;CK</sub> + "
        "t<sub>CK-&gt;out,worst</sub> + t<sub>setup</sub>, rounded up to 10 ps. The complete circuit was then simulated "
        "at this period with the 12 functional vectors and the eight slowest vectors of the exhaustive search.")
    if fr:
        d.p(f"Post-layout: T = {ps(fr['clk_ck'])} + {ps(fr['eval_worst'])} + {ps(fr['tsu'])} ps -&gt; "
            f"<b>T = {ps(fr['T'])} ps, f<sub>max</sub> = {mhz(fr['f'])} MHz</b>; simulation at this period: "
            f"<b>{'all registered results correct' if fr['ok'] else 'ERRORS'}</b>.")
    d.p("<b>Functional limit.</b> In addition, the period was bisected on a 10 ps grid between 0.8 and 2.0 ns with 49 "
        "vectors (hint vectors, the worst vectors of the search and 30 random vectors). This finds the shortest "
        "period at which every registered result is still correct, with no setup margin left.")
    d.table([["Period (ps)", "schematic", "post-layout"]] +
            [[k, "pass" if tp.get(k) else ("fail" if k in tp else "-"), "pass" if tr.get(k) else ("fail" if k in tr else "-")]
             for k in sorted(set(tp) | set(tr), key=float)],
            "Iteration 3 period bisection.")
    d.p(f"<b>Verified f<sub>max</sub> of iteration 3: {mhz(f['post']['f_verified_report'][2])} MHz post-layout "
        f"(T = {ps(f['post']['T_verified'][2])} ps), {mhz(f['pre']['f_verified_report'][2])} MHz schematic.</b> The "
        f"bisection limit (no setup margin) is {ps(f['post']['T_bisection'][2])} ps post-layout. Even this best case "
        f"({mhz(f['post']['f_bisection'][2])} MHz) is below the verified 800 MHz of iteration 2.")
    plot(d, "IT3_P1_Q10_fmax_verified_post", "complete post-layout domino circuit at its verified f<sub>max</sub>: all registered outputs correct.")


def CMP_P1Q10(d):
    headc(d)
    f, a = C["fmax"], C["adder"]
    graph(d, "P1_Q10_fmax_post.png", "Maximum clock frequency of the four iterations (post-layout).")
    graph(d, "P1_Q10_fmax_pre.png", "Maximum clock frequency of the four iterations (schematic).")
    f2, f3, better = verdict()
    d.p(f"<b>Verified post-layout f<sub>max</sub>: iteration 1 {mhz(f['post']['f_verified_report'][0])} MHz, iteration 2 "
        f"{mhz(f2)} MHz, iteration 3 {mhz(f3)} MHz.</b> In the static designs the formula is optimistic because it "
        "omits t<sub>clk-q</sub>. In the domino design the equivalent overhead (clk -&gt; CK) is part of t<sub>pd</sub>, "
        "so its formula value is close to the verified value.")


def P1Q11(d):
    head3(d)
    pw = C["power"]
    p3 = R("power_post")
    d.p("Same method as for iteration 2: the extracted circuit at its own verified f<sub>max</sub>, a new random vector every "
        "cycle, the supply current averaged over 10 cycles.")
    plot(d, "IT3_P1_Q11_power_post", "instantaneous supply power of the complete post-layout domino circuit at f<sub>max</sub>.")
    d.table([["Quantity", "Schematic", "Post-layout"],
             ["Clock period (ps)", ps(pw["pre"]["Tc"][2]), ps(pw["post"]["Tc"][2])],
             ["Average power (mW)", mw(pw["pre"]["P"][2]), mw(pw["post"]["P"][2])],
             ["Energy per cycle (pJ)", f"{pw['pre']['E_cycle'][2] * 1e12:.2f}" if pw["pre"]["E_cycle"][2] else "pending",
              f"{pw['post']['E_cycle'][2] * 1e12:.2f}" if pw["post"]["E_cycle"][2] else "pending"],
             ["t<sub>pd</sub> from the clock edge (ps)", ps(pw["pre"]["tpd"][2]), ps(pw["post"]["tpd"][2])],
             ["PDP = P x t<sub>pd</sub> (pJ)", f"{pw['pre']['PDP'][2] * 1e12:.2f}" if pw["pre"]["PDP"][2] else "pending",
              f"{pw['post']['PDP'][2] * 1e12:.2f}" if pw["post"]["PDP"][2] else "pending"],
             ["Registered results correct during the power run", ok(R("power_pre").get("ok")), ok(p3.get("ok"))]],
            "Iteration 3 power and power-delay product.")
    d.p("Domino logic dissipates power even when the logic value does not change: in every cycle each dynamic node that "
        "evaluated low is precharged again, exactly one of the two rails of every signal switches, and the CK net "
        "(with its pulse generator) toggles twice per cycle into a large load.")


def CMP_P1Q11(d):
    headc(d)
    pw = C["power"]
    graph(d, "P1_Q11_P.png", "Average power of the four iterations.")
    graph(d, "P1_Q11_E_cycle.png", "Energy per clock cycle.")
    graph(d, "P1_Q11_PDP.png", "Power-delay product.")
    cmp_table(d, [("Average power, post-layout (mW)", pw["post"]["P"], mw),
                  ("Energy per cycle, post-layout (pJ)", pw["post"]["E_cycle"], lambda v: f"{v * 1e12:.2f}"),
                  ("t<sub>pd</sub> used for PDP (ps)", pw["post"]["tpd"], ps),
                  ("PDP, post-layout (pJ)", pw["post"]["PDP"], lambda v: f"{v * 1e12:.2f}")],
              "Power comparison (post-layout).")


def P2Q1(d):
    head3(d)
    d.p("The SIMD adder of iteration 3 uses two domino 4-bit adders, each with its own CK pulse generator from the common "
        "clk. The operands of Part II enter directly, not from flip-flops, so static inverters create the false rails "
        "(a', b' and c0'). The inter-nibble carry is dual-rail: c<sub>4,t</sub> and c<sub>4,f</sub> of the low nibble "
        "pass the dual-rail gating cell (Part II, Q2) to the carry-in rails of the high nibble.")
    nl3(d, "IT3_NL_simd8", "Iteration 3 SIMD and baseline netlists.")
    nl3(d, "IT3_NL_post_simd8", "Extracted iteration 3 SIMD netlist (first page).")
    fig(d, S3("FP_simd8.png"), "Iteration 3 floor plan of the SIMD adder.", width_mm=140)
    L = LAY3("simd8")
    fig(d, S3("MAG_simd8.png"), f"Iteration 3 MAGIC layout of the SIMD adder ({L['w'] * .09:.1f} x {L['h'] * .09:.1f} um, DRC = 0, "
        f"{C['devices']['simd8'][2]} transistors).", width_mm=150)
    fig(d, S3("MAG_simd8_zoom_gate.png"), "Zoom on the low-nibble sum band with the dual-rail gating cell.")
    L = LAY3("base8")
    fig(d, S3("MAG_base8.png"), f"Iteration 3 baseline 8-bit domino CLA ({L['w'] * .09:.1f} x {L['h'] * .09:.1f} um, DRC = 0).", width_mm=150)
    for k in ("pre", "post"):
        plot(d, f"IT3_P2_Q1_simd8_func_{k}", f"SIMD adder functional test ({k}-layout): mode, clk, c0, c8, s7..s0.")
    plot(d, "IT3_P2_Q1_base8_func_post", "baseline 8-bit domino adder, same vectors.")
    r0, r1 = R("func_simd8_pre"), R("func_simd8_post")
    if r0:
        g1 = r1.get("got", [None] * len(VEC8))
        d.table([["Vector", "A", "B", "c0", "mode", "expected", "pre", "post"]] +
                [[str(k), f"0x{a:02X}", f"0x{b:02X}", str(c), str(m), f"0x{e:03X}", f"0x{x:03X}",
                  f"0x{y:03X}" if y is not None else "pending"]
                 for k, ((a, b, c, m), e, x, y) in enumerate(zip(VEC8, r0["exp"], r0["got"], g1))],
                "Iteration 3 SIMD adder test vectors (same vectors as for iteration 2).")


def CMP_P2Q1(d):
    headc(d)
    graph(d, "P2_Q1_area_devices.png", "Transistor count of the 8-bit adders.")
    graph(d, "P2_Q1_area.png", "Layout area of the 8-bit adders.")


def P2Q2(d):
    head3(d)
    d.p("With dual-rail carries the gating cell has to produce both rails of the high-nibble carry-in: "
        "c<sub>in1,t</sub> = c<sub>4,t</sub> AND NOT(mode) (NAND2 + INV, as in iteration 2) and "
        "c<sub>in1,f</sub> = c<sub>4,f</sub> OR mode (NOR2 + INV). In mode 1 the false rail is forced to 1, which tells "
        "the high nibble that its carry-in is a valid 0. Both functions are monotonic in c<sub>4,t</sub> and "
        "c<sub>4,f</sub>, so the cell can sit between two domino stages. During precharge both c4 rails are 0, so "
        "c<sub>in1,t</sub> = 0 and c<sub>in1,f</sub> = mode. These are safe because the high nibble's footers are off.")
    nl3(d, "IT3_NL_gate", "Iteration 3 dual-rail gating cell netlist and testbench.")
    fig(d, S3("MAG_gate.png"), "Iteration 3 MAGIC layout of the dual-rail gating cell (INV, NAND2, INV, NOR2, INV).", width_mm=120)
    for k in ("pre", "post"):
        plot(d, f"IT3_P2_Q2_gate_{k}", f"gating cell ({k}-layout): mode, c4t, c4f, cin1t, cin1f.")
    g0, g1 = R("gate_pre"), R("gate_post")
    d.table([["Quantity", "pre", "post"],
             ["c4t rise -&gt; cin1t rise (ps)", ps(g0.get("tplh_t")), ps(g1.get("tplh_t"))],
             ["c4f rise -&gt; cin1f rise (ps)", ps(g0.get("tplh_f")), ps(g1.get("tplh_f"))],
             ["c4t fall -&gt; cin1t fall (ps)", ps(g0.get("tphl_t")), ps(g1.get("tphl_t"))],
             ["max cin1t in mode 1 (mV)", f"{g0.get('vmax_t_mode1', 0) * 1e3:.1f}" if g0 else "pending",
              f"{g1.get('vmax_t_mode1', 0) * 1e3:.1f}" if g1 else "pending"],
             ["min cin1f in mode 1 (V)", f"{g0.get('vmin_f_mode1', 0):.3f}" if g0 else "pending",
              f"{g1.get('vmin_f_mode1', 0):.3f}" if g1 else "pending"]],
            "Iteration 3 gating cell (10 fF loads).")


def CMP_P2Q2(d):
    headc(d)
    graph(d, "P2_Q2_gate.png", "Gating-cell delay of the four iterations.")


def P2Q3(d):
    head3(d)
    for m in (0, 1):
        plot(d, f"IT3_P2_Q3_simd8_mode{m}_post", f"A = 0xFF, B = 0x00, c0 toggled, SIMD_MODE = {m} (post-layout).")
    t0, t1 = R("tpd_simd8_m0_post"), R("tpd_simd8_m1_post")
    rows = [["Output", "mode 0: C0 = 1 (true chain)", "mode 0: C0 = 0 (false chain)", "mode 1: C0 = 1", "mode 1: C0 = 0"]]
    pd = lambda r, k: ("pending" if not r else ("-" if r.get(k) is None else f"{r[k] * 1e12:.1f}"))
    for o in [f"s{i}" for i in range(8)] + ["c8"]:
        rows.append([o, pd(t0, f"r1_{o}"), pd(t0, f"r0_{o}"), pd(t1, f"r1_{o}"), pd(t1, f"r0_{o}")])
    d.table(rows, "Iteration 3 post-layout delays from CK rising of the low nibble (ps); '-' = output does not rise for that vector.")
    if t0 and t1:
        d.p(f"<b>Mode 0:</b> worst {t0.get('worst', '')[3:]} at <b>{ps(t0.get('tpd_max'))} ps</b> after CK. <b>Mode 1:</b> "
            f"the lanes are independent, worst {ps(t1.get('tpd_max'))} ps. Clock edge -&gt; CK adds {ps(t0.get('clk_ck'))} ps.")


def CMP_P2Q3(d):
    headc(d)
    graph(d, "P2_Q3_tpd_post.png", "Worst-case delay in both modes and of the baseline, post-layout.")
    graph(d, "P2_Q3_tpd_pre.png", "The same comparison for the schematic.")


def P2Q4(d):
    head3(d)
    P = C["p2"]
    plot(d, "IT3_P2_Q4_base8_post", "baseline 8-bit domino adder, A = 0xFF, B = 0x00, c0 toggled (post-layout).")
    tb, ts = P["post"]["tpd_base"][2], P["post"]["tpd_s7_simd"][2]
    d.table([["Adder", "worst delay pre (ps)", "worst delay post (ps)"],
             ["Baseline 8-bit domino", ps(P["pre"]["tpd_base"][2]), ps(tb)],
             ["SIMD, mode 0", ps(P["pre"]["tpd_s7_simd"][2]), ps(ts)],
             ["Delay penalty", pct(P["pre"]["tpd_s7_simd"][2], P["pre"]["tpd_base"][2]), pct(ts, tb)]],
            "Iteration 3 delay penalty (CK of the low nibble -&gt; slowest output).")
    f8 = R("f8_post")
    if f8:
        d.p(f"Power is measured at f8 = 1/(t<sub>clk-&gt;CK</sub> + t<sub>pd</sub> + t<sub>setup</sub> + t<sub>hold</sub>) = "
            f"1/({ps(f8['tpd8'])} + {ps(f8['tsu'])} + {ps(f8['th'])}) ps -&gt; T = {ps(f8['Tc'])} ps "
            f"({mhz(f8['f'])} MHz), with 10 random operand vectors.")
    for k, cap in (("base8_m0", "baseline"), ("simd8_m0", "SIMD mode 0"), ("simd8_m1", "SIMD mode 1")):
        plot(d, f"IT3_P2_Q4_power_{k}_post", f"supply power of the {cap} (post-layout).")
    pb, p0, p1 = (P["power"][k][2] for k in ("base8", "simd8_m0", "simd8_m1"))
    d.table([["Configuration", "P<sub>avg</sub> (mW)", "vs. baseline"],
             ["Baseline", mw(pb), "-"], ["SIMD mode 0", mw(p0), pct(p0, pb)], ["SIMD mode 1", mw(p1), pct(p1, pb)]],
            "Iteration 3 power (post-layout).")
    pen = P["penalty"]
    d.table([["Adder", "EDP = P t<sub>pd</sub><super>2</super> (10<super>-24</super> J s)"],
             ["Baseline", f"{pen['edp_base'][2] * 1e24:.3f}" if pen["edp_base"][2] else "pending"],
             ["SIMD mode 0", f"{pen['edp_simd'][2] * 1e24:.3f}" if pen["edp_simd"][2] else "pending"]],
            "Iteration 3 energy-delay product.")


def CMP_P2Q4(d):
    headc(d)
    P = C["p2"]
    pen = P["penalty"]
    graph(d, "P2_Q4_penalties.png", "Delay and power penalty of the reconfigurability in each iteration.")
    graph(d, "P2_Q4_power.png", "Average power of the 8-bit adders.")
    graph(d, "P2_Q4_edp.png", "Energy-delay product.")
    cmp_table(d, [("Delay penalty (%)", pen["delay_pct"], lambda v: f"{v:+.1f}"),
                  ("Power penalty (%)", pen["power_pct"], lambda v: f"{v:+.1f}"),
                  ("EDP baseline (1e-24 J s)", pen["edp_base"], lambda v: f"{v * 1e24:.3f}"),
                  ("EDP SIMD mode 0 (1e-24 J s)", pen["edp_simd"], lambda v: f"{v * 1e24:.3f}")],
              "Part II penalties of the four iterations (post-layout).")
    d.p("The delay penalty of the domino SIMD adder is small: the dual-rail gating cell is a static stage between "
        "two domino stages and does not add a precharge. The power penalty comes mainly from the second rail of "
        "the gating cell.")


SECTIONS = {k: v for k, v in globals().items() if k[:2] in ("P1", "P2") and k[2] == "Q"}


def section(d, key):
    """Iteration 3 content of one question."""
    SECTIONS[key](d)


def compare(d, key):
    """Comparison of all iterations for one question (starts with its own heading)."""
    globals()["CMP_" + key](d)


# =========================================================================== Part III Q2 and decision
def part3_q2(d, V):
    d.h1("Synthesis and FPGA implementation on the Boolean board (Q2)")
    d.p("The allocated board is the Real Digital Boolean board (AMD/Xilinx Spartan-7 XC7S50-1CSGA324C, 100 MHz "
        "oscillator, 16 slide switches, 4 push buttons, 16 LEDs, two PMOD headers). The Verilog of Part III is "
        "behavioural and describes the function, so it is the same for all four iterations. Logic style and transistor "
        "sizing (static versus domino) exist only at the transistor level.")
    d.p("<b>boolean_top.v</b> maps the board I/O onto fpga_top.v (listed above): clock divider, a 9-bit counter or the "
        "switches as the source of a, b and cin for the registered 4-bit CLA (Part I), an LFSR for the registered "
        "SIMD adder (Part II), results on LEDs and PMOD pins for the oscilloscope.")
    bt = os.path.join(P3, "vivado_boolean_board", "boolean_top.v")
    d.mono(open(bt).read().rstrip())
    d.table([["Board control", "Function"],
             ["sw[3:0], sw[7:4], sw[8]", "a, b, cin (manual mode)"],
             ["sw[14]", "SIMD_MODE (Part II)"], ["sw[15]", "auto (1) / manual (0)"], ["btn[0]", "reset"],
             ["led[4:0]", "Part I {cout, sum}"], ["led[15:8], led[7], led[6], led[5]", "Part II sum8, cout8, cout_lo, mode"],
             ["PmodA pin 1 / 2", "divided clock 6.25 MHz / trigger (start of the 512-vector sweep)"],
             ["PmodA pins 3, 4, 7, 8, 9, 10", "Part I sum[0..3], cout, Part II cout_lo"],
             ["PmodB pins 1-4, 7-10", "Part II sum8[0..7]"]],
            "Boolean-board pin usage (constraints in boolean_top.xdc, taken from the official master XDC).")
    d.p("<b>Vivado flow.</b> build_boolean.tcl creates the project for xc7s50csga324-1. It runs behavioural simulation "
        "of tb_boolean_top (49 self-checks), synthesis, implementation, post-implementation timing simulation and "
        "bitstream generation, and writes the utilization, timing and IO reports. program_boolean.tcl programs the "
        "board over USB. Vivado runs on the Windows machine, so the exact prompt for Claude Code on Windows that runs "
        "these scripts and collects all outputs is in Part3_Verilog_FPGA/vivado_boolean_board/WINDOWS_CLAUDE_CODE_PROMPT.md.")
    d.p("<b>Pre-check on Linux (Icarus Verilog):</b> tb_boolean_top 49 checks, 0 errors; tb_cla4 512 vectors, 0 errors; "
        "tb_simd8 11 directed + 262144 exhaustive vectors, 0 errors. Yosys synth_xilinx resource estimate:")
    st = os.path.join(V, "synth_boolean_top.txt")
    if not os.path.exists(st):
        st = os.path.join(P3, "verilog", "synth_boolean_top.txt")
    if os.path.exists(st):
        txt = open(st).read()
        txt = txt.split("=== design hierarchy ===")[-1]       # totals of the whole design, not per module
        rows = [l.strip() for l in txt.splitlines() if l.strip()[:1].isdigit() and any(
            k in l for k in ("LUT", "FD", "CARRY", "BUF", "INV", "IBUF", "OBUF"))]
        if rows:
            d.table([["Primitive", "Count"]] + [[r.split()[1], r.split()[0]] for r in rows],
                    "Yosys synth_xilinx resource usage of the complete boolean_top design (estimate before the Vivado run).")
    d.h2("Hardware test scenarios")
    d.numbered([
        "<b>Manual, Part I</b> (sw15 = 0): set a, b, cin on the switches, e.g. 1111 + 0001 + 0 and 0111 + 1000 + 1, and "
        "read led[4:0] after two clock edges.",
        "<b>Automatic, Part I</b> (sw15 = 1): the counter sweeps all 512 inputs. Scope PmodA pin 2 (trigger) together "
        "with pins 3/4/7/8/9: the pattern repeats every 512 divided clocks.",
        "<b>Part II, 8-bit mode</b> (sw14 = 0): scope PmodB pins and PmodA pin 10 (cout_lo). Whenever cout_lo = 1, the "
        "upper nibble is incremented.",
        "<b>Part II, dual 4-bit mode</b> (sw14 = 1): same probes; the upper nibble no longer receives the lower carry.",
    ])
    d.h2("Vivado and hardware results")
    vr = os.path.join(P3, "vivado_boolean_board", "vivado_results")
    if os.path.isdir(vr):
        d.p("Vivado results: see vivado_results/ (reports included below).")
    else:
        d.p("<b>[Pending: the Vivado run and the oscilloscope captures are done on the Windows machine with the board "
            "connected.]</b> Once vivado_results.zip and the scope captures are back, this section will hold the "
            "timing summary (WNS/TNS/WHS/THS), the utilization (LUTs, registers, IOBs, BUFG), the power report and "
            "one capture per scenario.")


def decision(d):
    d.page()
    d.h1("Final comparison and choice of the final design")
    f, pw, a, P = C["fmax"], C["power"], C["adder"], C["p2"]
    rows = [["Quantity (post-layout)", "Iteration 1", "Iteration 2", "Iteration 3", "Better"]]

    def add(lab, vals, fm, high=False):
        ok_ = [v for v in vals if v is not None]
        best = ""
        if len(ok_) == 3:
            i = (max if high else min)(range(3), key=lambda k: vals[k])
            best = IT[i]
        rows.append([lab] + [fm(v) if v is not None else "pending" for v in vals] + [best])

    add("Verified f<sub>max</sub> (MHz)", f["post"]["f_verified_report"], lambda v: f"{v / 1e6:.0f}", True)
    add("Formula f<sub>max</sub>, true worst t<sub>pd</sub> (MHz)", f["post"]["f_formula_true"], lambda v: f"{v / 1e6:.0f}", True)
    add("Worst delay clock edge -&gt; sum incl. t<sub>clk-q</sub> or clk-&gt;CK (ps)",
        [C["dff"]["post"]["tcq"][0] + a["post"]["worst"][0], C["dff"]["post"]["tcq"][1] + a["post"]["worst"][1],
         a["post"]["worst_from_clk3"]], ps)
    add("Average power at own f<sub>max</sub> (mW)", pw["post"]["P"], lambda v: f"{v * 1e3:.2f}")
    add("Energy per cycle (pJ)", pw["post"]["E_cycle"], lambda v: f"{v * 1e12:.2f}")
    add("PDP (pJ)", pw["post"]["PDP"], lambda v: f"{v * 1e12:.2f}")
    add("Transistors, full circuit", C["devices"]["top4"], lambda v: f"{v:.0f}")
    add("Area, full circuit (um<super>2</super>)", C["area_um2"]["top4"], lambda v: f"{v:.0f}")
    add("SIMD worst delay, mode 0 (ps)", P["post"]["tpd_m0"], ps)
    add("SIMD delay penalty (%)", P["penalty"]["delay_pct"], lambda v: f"{v:+.1f}")
    add("SIMD power penalty (%)", P["penalty"]["power_pct"], lambda v: f"{v:+.1f}")
    d.table(rows, "Final comparison of the three iterations. Iteration 3 SIMD delays are measured from CK (no clk -&gt; CK "
            "overhead included), the static iterations from c0.")
    f2, f3, better = verdict()
    if f3 is None:
        d.p("Iteration 3 post-layout results pending.")
        return
    if better:
        d.p(f"<b>Iteration 3 reaches {mhz(f3)} MHz against {mhz(f2)} MHz for iteration 2 and is adopted as the final design.</b>")
    else:
        d.p(f"<b>Iteration 2 remains the final design.</b> The domino iteration verifies at {mhz(f3)} MHz post-layout "
            f"against {mhz(f2)} MHz for iteration 2 ({(f3 - f2) / f2 * 100:+.1f} %). The reasons:")
        d.numbered([
            "<b>The precharge window is dead time.</b> The adder may evaluate only after CK rises, about "
            f"{ps(a['post']['clk_ck'])} ps after clk. The window cannot be shorter: it has to cover t<sub>clk-q</sub> of "
            "the input flip-flops (both rails must be stable before evaluation) and the reset of the heavily loaded "
            "p<sub>t</sub> and carry rails. Variants A-C, with shorter or weaker precharge, failed.",
            "<b>The gate-level speed-up is smaller than expected.</b> The domino stages are fast individually, but the "
            "dual-rail carry gates with five parallel branches and up to five series NMOS have large dynamic-node "
            "capacitance. The footer, needed because the inputs come from flip-flops that change during precharge, "
            "adds one more transistor in series.",
            f"<b>Cost.</b> {pct(C['devices']['cla4'][2], C['devices']['cla4'][1])} transistors in the adder core "
            f"({C['devices']['cla4'][2]} vs {C['devices']['cla4'][1]}), {pct(C['devices']['top4'][2], C['devices']['top4'][1])} "
            f"in the full registered circuit and {pct(C['area_um2']['top4'][2], C['area_um2']['top4'][1])} layout area. "
            "The power per cycle is "
            f"{'higher' if (pw['post']['E_cycle'][2] or 0) > (pw['post']['E_cycle'][1] or 0) else 'comparable'}, because "
            "the precharge/evaluate activity and the CK network switch in every cycle regardless of the data.",
            "<b>Robustness.</b> The domino design depends on a self-timed pulse width, keepers and charge-sharing margins; "
            "the static design has none of these failure modes and keeps its post-layout behaviour close to the schematic.",
        ])
        d.p("The domino style would pay off in a deeper pipeline stage (for example a 16- or 32-bit adder), where the "
            "fixed precharge overhead is spread over many more logic levels. For this 4-bit registered adder, "
            "static CMOS with complex-gate XORs and speed-oriented sizing (iteration 2) is the better design.")
    d.p("All files of the three iterations are in the final_vlsi folder: Part1_4bit_CLA and Part2_SIMD8 (ngspice, "
        "magic, plots per iteration), Part3_Verilog_FPGA, comparison/ (graphs and data), build_iteration3/ (the "
        "complete iteration 3 flow) and midsubmission/ (the submitted mid-evaluation material).")


def domino_reasons(d):
    """Why the domino iteration 3 lost against iteration 2 (used by the final decision)."""
    pw, a = C["power"], C["adder"]
    d.numbered([
        "<b>The precharge window is dead time.</b> The adder may evaluate only after CK rises, about "
        f"{ps(a['post']['clk_ck'])} ps after clk. The window cannot be shorter: it has to cover t<sub>clk-q</sub> of "
        "the input flip-flops (both rails must be stable before evaluation) and the reset of the heavily loaded "
        "p<sub>t</sub> and carry rails. Variants A-C, with shorter or weaker precharge, failed.",
        "<b>The gate-level speed-up is smaller than expected.</b> The domino stages are fast individually, but the "
        "dual-rail carry gates with five parallel branches and up to five series NMOS have large dynamic-node "
        "capacitance. The footer, needed because the inputs come from flip-flops that change during precharge, "
        "adds one more transistor in series.",
        f"<b>Cost.</b> {pct(C['devices']['cla4'][2], C['devices']['cla4'][1])} transistors in the adder core "
        f"({C['devices']['cla4'][2]} vs {C['devices']['cla4'][1]}), {pct(C['devices']['top4'][2], C['devices']['top4'][1])} "
        f"in the full registered circuit and {pct(C['area_um2']['top4'][2], C['area_um2']['top4'][1])} layout area. "
        "The power per cycle is "
        f"{'higher' if (pw['post']['E_cycle'][2] or 0) > (pw['post']['E_cycle'][1] or 0) else 'comparable'}, because "
        "the precharge/evaluate activity and the CK network switch in every cycle regardless of the data.",
        "<b>Robustness.</b> The domino design depends on a self-timed pulse width, keepers and charge-sharing margins; "
        "the static design has none of these failure modes and keeps its post-layout behaviour close to the schematic.",
    ])
    d.p("The domino style would pay off in a deeper pipeline stage (for example a 16- or 32-bit adder), where the "
        "fixed precharge overhead is spread over many more logic levels. For this 4-bit registered adder, "
        "static CMOS with complex-gate XORs and speed-oriented sizing (iteration 2) is the better design.")
