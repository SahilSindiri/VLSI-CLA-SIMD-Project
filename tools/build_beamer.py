"""Final presentation as a Beamer PDF, in the style of the mid-submission deck.
Takes the mid-submission frames (iteration 2, kept unchanged), adds an introduction to the four iterations, and
after every question a frame with iterations 3 and 4 and a frame comparing all four iterations; ends with the
four-iteration summary and the final decision.
Run from final_vlsi:  python3 tools/build_beamer.py
-> final_report/SahilSindiri_2025102065_FinalPresentation.pdf   (source in final_report/presentation_src/)"""
import json, os, re, shutil, subprocess

FV = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(FV, "final_report", "presentation_src")
D = json.load(open(os.path.join(FV, "comparison", "compare_data.json")))
R4 = os.path.join(FV, "build_iteration4", "results")
LVS4 = json.load(open(os.path.join(R4, "lvs.json")))
WST4 = json.load(open(os.path.join(R4, "worst.json")))

ps = lambda v: "--" if v is None else f"{v * 1e12:.1f}"
ps0 = lambda v: "--" if v is None else f"{v * 1e12:.0f}"
mhz = lambda v: "--" if not v else f"{v / 1e6:.0f}"
mw = lambda v: "--" if not v else f"{v * 1e3:.2f}"
pj = lambda v: "--" if not v else f"{v * 1e12:.2f}"
pct = lambda a, b: "--" if not a or not b else f"{(a - b) / b * 100:+.1f}\\,\\%"

fm, pw, ad, P, dff = D["fmax"], D["power"], D["adder"], D["p2"], D["dff"]
f1, f2, f3, f4 = fm["post"]["f_verified_report"]
FINAL = 4 if (f4 and f4 > f2 and f4 >= (f3 or 0)) else (3 if f3 and f3 > f2 else 2)
ov = lambda k, i: dff[k]["tsu"][i] + dff[k]["tcq"][i]


def img(path, h=None, w=None):
    opt = f"height={h}\\textheight" if h else f"width={w}\\linewidth"
    return f"\\includegraphics[{opt},keepaspectratio]{{{path}}}"


def table(header, rows, size="scriptsize", align=None):
    al = align or ("l" + "c" * (len(header) - 1))
    out = [f"\\begin{{adjustbox}}{{max width=\\linewidth}}{{\\{size}\\begin{{tabular}}{{{al}}}\\toprule",
           " & ".join(f"\\textbf{{{h}}}" for h in header) + " \\\\ \\midrule"]
    out += [" & ".join(str(c) for c in r) + " \\\\" for r in rows]
    out.append("\\bottomrule\\end{tabular}}\\end{adjustbox}")
    return "\n".join(out)


def block(t, title="Observation"):
    return f"\\begin{{block}}{{{title}}}\\footnotesize {t}\\end{{block}}"


def frame(title, body):
    return f"\\begin{{frame}}[t]{{{title}}}\n{body}\n\\end{{frame}}\n"


def cols(left, right, wl=0.5, wr=0.48):
    return (f"\\begin{{columns}}[T]\\begin{{column}}{{{wl}\\textwidth}}\n{left}\n\\end{{column}}"
            f"\\begin{{column}}{{{wr}\\textwidth}}\n{right}\n\\end{{column}}\\end{{columns}}")


def four(lab, vals, f):
    return [lab] + [f(v) for v in vals]


H4 = ["", "It.~1", "It.~2", "It.~3", "It.~4"]
C = lambda f: f"figs/cmp/{f}"
I3 = lambda f: f"figs/it3/{f}"
I4 = lambda f: f"figs/it4/{f}"


# ============================================================================ new frames
def intro():
    s = frame("Four design iterations and the decision rule",
        table(["", "Logic", "Flip-flop", "Layout", "Verified $\\fmax$ post-layout"], [
            ["It.~1", "static CMOS, XOR from four NAND2, minimum size", "six-NAND", "functional bands", f"{mhz(f1)} MHz"],
            ["It.~2", "static CMOS, XOR = INV + AOI22, sized for speed", "six-NAND", "functional bands", f"{mhz(f2)} MHz"],
            ["It.~3", "dual-rail footed domino, pulsed precharge", "six-NAND", "functional bands", f"{mhz(f3)} MHz"],
            ["It.~4", "as iteration 2", "\\textbf{TSPC}", "\\textbf{bit-sliced, low-C routing}",
             f"\\textbf{{{mhz(f4)} MHz}}"]], "footnotesize", "lllll") + "\\par\\vspace{6pt}" + cols(
        "\\begin{itemize}\\footnotesize\n\\item Iterations 1 and 2: mid-submission (the iteration 2 slides are kept and marked).\n"
        "\\item Iteration 3: dynamic (domino) logic, to evaluate the adder in fewer stages.\n"
        "\\item Iteration 4: keeps the iteration 2 adder; (A) TSPC flip-flop, (D) speed-oriented layout.\n"
        "\\item Every question of Parts I and II repeated for iterations 3 and 4.\n\\end{itemize}",
        block("A later iteration replaces iteration 2 only if its \\textbf{verified post-layout $\\fmax$} "
              f"is higher. Iteration 3: {mhz(f3)} MHz, rejected. Iteration 4: {mhz(f4)} MHz ({pct(f4, f2)}): "
              f"\\textbf{{iteration {FINAL} is the final design}}.", "Decision rule (fixed beforehand)"), 0.52, 0.46))
    s += frame("Iteration 3 -- dual-rail footed domino", cols(
        "\\begin{itemize}\n"
        "\\item NMOS-only pull-down networks: one domino stage per block (PG, carry, sum).\n"
        "\\item Domino outputs only rise $\\Rightarrow$ XOR needs both rails: $p_t = a b' + a' b$, $p_f = ab + a'b'$; "
        "$c_{t}$ from $g, p_t, c_{0t}$; $c_f$ from $k, p_t, c_{0f}$; $s = p_t c_f + p_f c_t$.\n"
        "\\item Every gate: CK precharge PMOS, CK footer NMOS, 4$\\lam$ keeper, output inverter.\n"
        "\\item CK = NAND(clk, delayed clk): precharge window after every clk edge, so the flip-flop outputs settle "
        f"before evaluation. clk $\\rightarrow$ CK = {ps0(ad['post']['clk_ck'])} ps post-layout.\n\\end{{itemize}}\n" +
        block(f"Evaluation is fast, but the precharge window is dead time in every cycle: verified {mhz(f3)} MHz "
              f"against {mhz(f2)} MHz, with {pct(pw['post']['P'][2], pw['post']['P'][1])} power. Rejected."),
        "\\centering " + img(I3("STICK_dc4.png"), w=1) + "\\par\\scriptsize Stick diagram of the $c_4$ domino carry gate",
        0.5, 0.48))
    s += frame("Iteration 4 (A) -- TSPC flip-flop", cols(
        f"\\footnotesize Iteration 2 spends $\\tcq + \\tsu$ = {ps(ov('post', 1))} ps of its {ps0(fm['post']['T_verified'][1])} ps "
        "cycle inside the six-NAND flip-flops. The true single-phase-clock flip-flop needs only clk:\\par\\vspace{3pt}" +
        table(["Stage", "clk = 0", "clk = 1"], [
            ["ts1: p-latch (2P series, 1N)", "$X = \\bar d$", "$X$ holds / falls only"],
            ["ts2: precharged (1P, 2N series)", "$Y$ = 1", "$Y = \\bar X$"],
            ["ts3: n-latch (1P, 2N series)", "holds", "$QB = \\bar Y$"],
            ["inv2: output inverter", "", "$Q = d$"]], "scriptsize", "lll") +
        "\\par\\vspace{3pt}" + table(["Post-layout (ps)", "$\\tcq$", "$\\tsu$", "$\\thd$", "$\\tcq+\\tsu$"], [
            ["six-NAND (it.~2)", ps(dff['post']['tcq'][1]), ps(dff['post']['tsu'][1]), ps(dff['post']['th'][1]), ps(ov('post', 1))],
            ["TSPC (it.~4)", ps(dff['post']['tcq'][3]), ps(dff['post']['tsu'][3]), ps(dff['post']['th'][3]), ps(ov('post', 3))]]) +
        block(f"13 transistors instead of {D['devices']['dff'][1]}; clk $\\rightarrow$ Q is three gates with no feedback loop. "
              f"Saves \\textbf{{{ps0(ov('post', 1) - ov('post', 3))} ps in every cycle}}."),
        "\\centering " + img(I4("IT4_MAG_dff.png"), h=0.36) + "\\\\[2pt]" + img(I4("IT4_P1_Q3_DFF.png"), h=0.36),
        0.54, 0.44))
    ex = json.load(open(os.path.join(R4, "layout_experiments.json")))
    pa = ex["parasitics_it2_layout"]
    s += frame("Iteration 4 (D) -- speed-oriented layout", cols(
        "\\begin{itemize}\n"
        "\\item Metal2 has $>$10$\\times$ the capacitance per length of metal3/4 $\\Rightarrow$ router weights every step by "
        "the layer capacitance and prefers metal3/4.\n"
        "\\item Bit-sliced floor plan: one column per bit (DFFs, PG, carry, sum, load, output DFF).\n"
        "\\item Router bug fixed (stacked vias overwrote each other); all 13 modules LVS-match.\n\\end{itemize}\n" +
        block(f"Extracted iteration 2 adder: {pa['no parasitic C']:.0f} ps with no wiring C, {pa['ground + coupling (full extraction)']:.0f} ps "
              "with all of it. Low-C routing cut ground C by 20--50\\,\\% but raised coupling: no net gain. The floor plan "
              f"gave {ex['floorplan']['iteration 2 floorplan']:.0f} $\\rightarrow$ {ex['floorplan']['column (bit-sliced) floorplan, iteration 4']:.0f} ps "
              "and much less area. \\textbf{Most of the speed-up comes from (A).}"),
        "\\centering " + img(C("IT4_wire_cap.png"), h=0.33) + "\\\\[2pt]" + img(C("IT4_parasitics.png"), h=0.36), 0.5, 0.48))
    return s


def q(key):
    """(iterations 3 and 4 frame, comparison frame) for one question."""
    a, b = "", ""
    if key == "P1Q1":
        b = frame("Q1 -- Comparison of the four iterations", table(
            ["Critical-path stage", "It.~1", "It.~2", "It.~3", "It.~4"], [
                ["PG ($a, b \\rightarrow p$)", "4$\\times$NAND2 XOR: 3 levels", "INV + AOI22: 2 levels", "1 domino stage", "as it.~2"],
                ["CLA ($p, g, c_0 \\rightarrow c_4$)", "NAND--NAND: 2", "NAND--NAND: 2", "1 domino stage", "as it.~2"],
                ["Sum ($p, c \\rightarrow s$)", "3 levels", "2 levels", "1 domino stage", "as it.~2"],
                ["Flip-flop", "six-NAND", "six-NAND", "six-NAND", "TSPC (13 T)"],
                ["Overhead per cycle", "$\\tcq+\\tsu$", "$\\tcq+\\tsu$", "precharge window", "smaller $\\tcq+\\tsu$"]],
            "footnotesize", "lllll") + block(
            "Iteration 3 shortens the logic but adds a fixed precharge window; iteration 4 keeps the logic of iteration 2 "
            "and shrinks the flip-flop overhead instead."))
    elif key == "P1Q2":
        a = frame("Q2 -- Iterations 3 and 4: topology and sizing", cols(
            "\\footnotesize\\textbf{Iteration 4 TSPC sizes} (L = 2$\\lam$):\\par" + table(["Cell", "Wn ($\\lam$)", "Wp ($\\lam$)"], [
                ["ts1", "12", "32 (2 series)"], ["ts2", "24 (2 series)", "8"], ["ts3", "16 (2 series)", "24"],
                ["inv2", "2$\\times$16", "2$\\times$28"]]) +
            block("192 sizing combinations swept with the real PG load; cost $\\tcq + \\tsu$ from 225.5 to 259.5\\,ps. The chosen "
                  "one (227.3\\,ps) has a smaller precharge stage ts2 than the fastest (less clock load). The adder keeps the "
                  "iteration 2 sizes. Iteration 3 cells: domino AND/AO22/carry gates with precharge, footer and keeper."),
            "\\centering " + img(C("IT4_dff_sizing_sweep.png"), w=1) + "\\\\[2pt]" +
            img(I4("STICK_ts1.png"), h=0.27) + "\\hfill" + img(I4("STICK_ts2.png"), h=0.27) + "\\hfill" +
            img(I4("STICK_ts3.png"), h=0.27), 0.42, 0.56))
        dv = D["devices"]
        b = frame("Q2 -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P1_Q2_devices.png"), w=1),
            table(H4, [four("PG", dv["pg4"], str), four("CLA", dv["cla"], str), four("Sum", dv["sum4"], str),
                       four("4-bit adder", dv["cla4"], str), four("DFF", dv["dff"], str),
                       four("full circuit", dv["top4"], str)], "footnotesize") +
            block("Transistors from the extracted netlists. Domino needs about 50\\,\\% more devices in the adder; "
                  "iteration 4 has the fewest in the full circuit because of the 13-transistor flip-flop."), 0.56, 0.42))
    elif key == "P1Q3":
        a = frame("Q3 -- Iterations 3 and 4: block simulations (pre-layout)", cols(
            "\\centering " + img(I3("IT3_P1_Q3_ADDER4.png"), h=0.36) + "\\par\\scriptsize It.~3: domino 4-bit adder, all 12 vectors correct\\\\[2pt]"
            + img(I3("IT3_P1_Q3_CLA.png"), h=0.33) + "\\par\\scriptsize It.~3: dual-rail carry block",
            "\\centering " + img(I4("IT4_P1_Q3_DFF.png"), h=0.36) + "\\par\\scriptsize It.~4: TSPC flip-flop\\\\[2pt]"
            + img(I4("IT4_P1_Q3_ADDER4.png"), h=0.33) + "\\par\\scriptsize It.~4: adder (same as it.~2), all correct"))
        bl = D["blocks"]["pre"]
        b = frame("Q3 -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P1_Q3_block_delay_pre.png"), w=1),
            table(H4, [four("PG (ps)", bl["PG"], ps), four("CLA (ps)", bl["CLA"], ps), four("Sum (ps)", bl["Sum"], ps)]) +
            block("Iteration 3 delays are measured from CK rising, the others from the input edge. Iteration 4 has the "
                  "same adder as iteration 2, so the same schematic delays."), 0.56, 0.42))
    elif key == "P1Q4":
        a = frame("Q4 -- Iteration 4: TSPC setup, hold and clock-to-Q", cols(
            table(["", "$\\tcq$", "$\\tsu$", "$\\thd$"], [
                ["It.~4 pre", ps(dff["pre"]["tcq"][3]), ps(dff["pre"]["tsu"][3]), ps(dff["pre"]["th"][3])],
                ["It.~4 post", ps(dff["post"]["tcq"][3]), ps(dff["post"]["tsu"][3]), ps(dff["post"]["th"][3])]], "footnotesize") +
            "\\par\\scriptsize ps; same method as iteration 2 (4\\,ps steps, 10\\,\\% $\\tcq$ degradation)" +
            block("Setup is one gate (ts1 must set $X$ before the edge). While clk = 1 ts1 can only pull $X$ low, so a late "
                  f"data change cannot reach $Y$: hold {ps(dff['post']['th'][3])} ps, far below the shortest path. "
                  "Iteration 3 reuses the iteration 2 flip-flop."),
            "\\centering " + img(I4("IT4_P1_Q4_DFF_setup_pre.png"), h=0.29) + "\\\\[1pt]" +
            img(I4("IT4_P1_Q4_DFF_hold_pre.png"), h=0.29) + "\\\\[1pt]" + img(I4("IT4_P1_Q5_DFF_setup_post.png"), h=0.25),
            0.5, 0.48))
        b = frame("Q4 -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P1_Q4_dff_post.png"), w=1) + "\\\\[2pt]" + img(C("P1_Q4_dff_overhead_post.png"), w=0.9),
            table(H4, [four("$\\tsu$ post", dff["post"]["tsu"], ps), four("$\\thd$ post", dff["post"]["th"], ps),
                       four("$\\tcq$ post", dff["post"]["tcq"], ps),
                       four("$\\tcq + \\tsu$", [ov("post", i) for i in range(4)], ps)]) +
            block(f"The TSPC flip-flop removes {ps0(ov('post', 1) - ov('post', 3))} ps "
                  f"({(ov('post', 1) - ov('post', 3)) / ov('post', 1) * 100:.0f}\\,\\%) of overhead from every cycle."),
            0.55, 0.43))
    elif key == "P1Q5":
        mods = ["dff", "pg4", "cla", "sum4", "cla4", "add4l", "top4", "simd8", "base8"]
        a = frame("Q5 -- Iterations 3 and 4: layouts, DRC = 0, LVS", cols(
            "\\centering " + img(I3("MAG_add4l.png"), h=0.36) + "\\par\\scriptsize It.~3: domino adder + loads\\\\[2pt]" +
            img(I4("IT4_MAG_add4l.png"), h=0.33) + "\\par\\scriptsize It.~4: adder + loads, bit-sliced",
            table(["Module (it.~4)", "Devices", "Nets", "LVS"], [
                [m, f"{LVS4[m]['devices_sch']}/{LVS4[m]['devices_ext']}", f"{LVS4[m]['nets_sch']}/{LVS4[m]['nets_ext']}",
                 "match" if LVS4[m]["graph_match"] and LVS4[m]["sizes_match"] else "FAIL"] for m in mods]) +
            "\\par\\scriptsize schematic / extracted; graph-based LVS (sizes and topology)" +
            block("All iteration 3 and 4 layouts are DRC clean and LVS-match. The new TSPC cells reuse the iteration 2 "
                  "cell template; the 13-transistor flip-flop fits in one cell row."), 0.46, 0.52))
        bp = D["blocks"]["post"]
        ar = D["area_um2"]
        b = frame("Q5 -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P1_Q5_block_delay_post.png"), h=0.4) + "\\\\[2pt]" + img(C("P1_Q5_Q7_area.png"), h=0.38),
            table(H4, [four("PG post (ps)", bp["PG"], ps), four("CLA post (ps)", bp["CLA"], ps),
                       four("Sum post (ps)", bp["Sum"], ps), four("DFF area ($\\mu$m$^2$)", ar["dff"], lambda v: f"{v:.0f}"),
                       four("adder+loads ($\\mu$m$^2$)", ar["add4l"], lambda v: f"{v:.0f}")]) +
            block("Iteration 4 has the same blocks as iteration 2: its post-layout block delays differ only through the "
                  "new routing. The domino blocks are the largest (two rails, precharge, footer, keeper)."), 0.55, 0.43))
    elif key == "P1Q6":
        fl = D["full"]["pre"]
        a = frame("Q6 -- Iterations 3 and 4: full registered circuit (pre-layout)", cols(
            "\\centering " + img(I3("IT3_P1_Q6_full_pre.png"), h=0.36) + "\\par\\scriptsize It.~3\\\\[2pt]" +
            img(I3("IT3_P1_Q6_clk_to_out_pre.png"), h=0.33),
            "\\centering " + img(I4("IT4_P1_Q6_full_pre.png"), h=0.36) + "\\par\\scriptsize It.~4\\\\[2pt]" +
            img(I4("IT4_P1_Q6_clk_to_sum_pre.png"), h=0.33)))
        b = frame("Q6 -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P1_Q6_Q9_adder_delay_pre.png"), w=1),
            table(H4, [four("adder worst $\\tpd$ (ps)", ad["pre"]["worst"], ps),
                       four("clk $\\rightarrow$ sum (ps)", fl["clk2s"], ps),
                       four("function", fl["func_ok"], lambda v: "pass" if v else "FAIL")]) +
            block("Schematic level. Iteration 3's adder delay is from CK; the clock-edge-to-sum time is the fair "
                  "comparison, and iteration 4 is the shortest because of its faster flip-flop."), 0.55, 0.43))
    elif key == "P1Q7":
        dm = D["dims_um"]["top4"]
        a = frame("Q7 -- Iteration 4: bit-sliced floor plan", cols(
            "\\centering " + img(I4("IT4_FP_top4.png"), h=0.8),
            "\\begin{itemize}\n\\item Column $i$: DFFs $a_i$, $b_i$, PG bit $i$, carry $c_{i+1}$, sum bit $i$ + load, output DFF $s_i$.\n"
            "\\item Data flows upwards inside a column; only carries and propagate signals cross columns, towards higher bits.\n"
            f"\\item Size {dm[3][0]:.1f}$\\times${dm[3][1]:.1f}\\,$\\mu$m (it.~2: {dm[1][0]:.1f}$\\times${dm[1][1]:.1f}\\,$\\mu$m).\n\\end{{itemize}}\n"
            "\\centering " + img(C("IT4_add4l_floorplan.png"), w=1), 0.45, 0.53))
        b = frame("Q7 -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P1_Q5_Q7_area.png"), w=1),
            table(H4, [["size ($\\mu$m)"] + [f"{w:.0f}$\\times${h:.0f}" for w, h in dm],
                       four("area ($\\mu$m$^2$)", D["area_um2"]["top4"], lambda v: f"{v:.0f}"),
                       four("transistors", D["devices"]["top4"], str)]) +
            block("Iteration 4 is the smallest of the speed-sized designs ("
                  f"{pct(D['area_um2']['top4'][3], D['area_um2']['top4'][1])} vs iteration 2); only iteration 1, built "
                  "from minimum-size gates, is smaller in area."), 0.55, 0.43))
    elif key == "P1Q8":
        fl = D["full"]["post"]
        a = frame("Q8 -- Iterations 3 and 4: complete layout and post-layout simulation", cols(
            "\\centering " + img(I3("MAG_top4.png"), h=0.4) + "\\hfill" + img(I4("IT4_MAG_top4.png"), h=0.4) +
            "\\par\\scriptsize left: iteration 3, right: iteration 4 (both DRC = 0)\\\\[2pt]" +
            img(I4("IT4_MAG_top4_zoom_pg_cla.png"), h=0.3) + "\\par\\scriptsize It.~4 zoom: PG and carry rows",
            "\\centering " + img(I4("IT4_P1_Q8_full_post.png"), h=0.38) + "\\\\[2pt]" +
            img(I4("IT4_P1_Q8_clk_to_sum_post.png"), h=0.34) + "\\par\\scriptsize It.~4 post-layout: all results correct",
            0.52, 0.46))
        b = frame("Q8 -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P1_Q8_clk_to_sum.png"), w=1),
            table(H4, [four("clk $\\rightarrow$ sum, pre (ps)", D["full"]["pre"]["clk2s"], ps),
                       four("clk $\\rightarrow$ sum, post (ps)", fl["clk2s"], ps),
                       four("post function", fl["func_ok"], lambda v: "pass" if v else "FAIL")]) +
            block("Measured from the same reference (the clock edge) in the same registered circuit, so this is the "
                  f"fairest delay comparison: iteration 4 settles {ps0(fl['clk2s'][1] - fl['clk2s'][3])} ps earlier than iteration 2."),
            0.55, 0.43))
    elif key == "P1Q9":
        rows = [[str(i + 1), f"{tuple(w[1])} $\\rightarrow$ {tuple(w[2])}", w[3], ps(w[0])] for i, w in enumerate(WST4["post"][:5])]
        a = frame("Q9 -- Iterations 3 and 4: critical path (post-layout)", cols(
            "\\centering " + img(I3("IT3_P1_Q9_critical_post.png"), h=0.36) + "\\par\\scriptsize It.~3: CK $\\rightarrow$ outputs\\\\[2pt]" +
            img(I4("IT4_P1_Q9_critical_post.png"), h=0.36) + "\\par\\scriptsize It.~4: $c_0$ hint vector",
            table(["Rank", "Vector pair (a, b, $c_0$)", "Out", "ps"], rows) +
            "\\par\\scriptsize It.~4 search on the extracted adder\\par\\vspace{2pt}\\centering " +
            img(I4("IT4_P1_Q9_worstvec_post.png"), h=0.33), 0.48, 0.5))
        b = frame("Q9 -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P1_Q6_Q9_adder_delay_post.png"), w=1),
            table(H4, [four("hint vector (ps)", ad["post"]["hint"], ps), four("true worst (ps)", ad["post"]["worst"], ps)]) +
            block(f"Iteration 3: from CK; add clk $\\rightarrow$ CK = {ps0(ad['post']['clk_ck'])} ps "
                  f"($\\Rightarrow$ {ps0(ad['post']['worst_from_clk3'])} ps from the clock). Iteration 4 is only "
                  f"{pct(ad['post']['worst'][3], ad['post']['worst'][1])} faster than iteration 2: same logic, layout only."),
            0.55, 0.43))
    elif key == "P1Q10":
        a = frame("Q10 -- Iteration 4: maximum clock frequency (post-layout)", cols(
            table(["$\\tpd$ used", "$\\tpd$", "$\\tsu$", "$\\thd$", "$\\fmax$ (MHz)", "Sim."], [
                ["$c_0$ hint", ps(ad["post"]["hint"][3]), ps(dff["post"]["tsu"][3]), ps(dff["post"]["th"][3]),
                 mhz(fm["post"]["f_formula_hint"][3]), "fails"],
                ["true worst", ps(ad["post"]["worst"][3]), ps(dff["post"]["tsu"][3]), ps(dff["post"]["th"][3]),
                 mhz(fm["post"]["f_formula_true"][3]), "fails"],
                ["clk$\\rightarrow$sum + $\\tsu$", ps(D["full"]["post"]["clk2s"][3]), ps(dff["post"]["tsu"][3]), "--",
                 mhz(f4), "pass"]]) +
            block(f"Same rule as iteration 2: $T$ = clk$\\rightarrow$sum + $\\tsu$, rounded to 10\\,ps and verified with the "
                  f"complete extracted circuit including the worst vector pair. \\textbf{{Verified $\\fmax$ = {mhz(f4)} MHz}} "
                  f"(T = {ps0(fm['post']['T_verified'][3])} ps); schematic {mhz(fm['pre']['f_verified_report'][3])} MHz."),
            "\\centering " + img(I4("IT4_P1_Q10_fmax_verified_post.png"), h=0.4) + "\\\\[2pt]" +
            img(I4("IT4_P1_Q10_formula_fmax_post.png"), h=0.36) +
            "\\par\\scriptsize top: verified period, all correct; bottom: formula frequency, wrong results", 0.56, 0.42))
        b = frame("Q10 -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P1_Q10_fmax_post.png"), h=0.42) + "\\\\[2pt]" + img(C("P1_Q10_fmax_pre.png"), h=0.36),
            table(H4, [four("verified post (MHz)", fm["post"]["f_verified_report"], mhz),
                       four("period (ps)", fm["post"]["T_verified"], ps0),
                       four("verified pre (MHz)", fm["pre"]["f_verified_report"], mhz),
                       four("formula, true $\\tpd$", fm["post"]["f_formula_true"], mhz)]) +
            block(f"\\textbf{{Iteration 4 is the fastest: {mhz(f4)} MHz, {pct(f4, f2)} against iteration 2.}} The formula "
                  "omits $\\tcq$ and is optimistic for all static designs."), 0.55, 0.43))
    elif key == "P1Q11":
        p = pw["post"]
        a = frame("Q11 -- Iterations 3 and 4: power at their own $\\fmax$", cols(
            "\\centering " + img(I3("IT3_P1_Q11_power_post.png"), h=0.38) + "\\par\\scriptsize It.~3 post-layout\\\\[2pt]" +
            img(I4("IT4_P1_Q11_power_post.png"), h=0.38) + "\\par\\scriptsize It.~4 post-layout",
            table(["", "It.~3", "It.~4"], [["clock (MHz)", mhz(f3), mhz(f4)], ["$\\Pavg$ (mW)", mw(p["P"][2]), mw(p["P"][3])],
                                           ["energy / cycle (pJ)", pj(p["E_cycle"][2]), pj(p["E_cycle"][3])],
                                           ["PDP (pJ)", pj(p["PDP"][2]), pj(p["PDP"][3])]], "footnotesize") +
            block("Same method as iteration 2: 10 random vectors at the design's own $\\fmax$. Domino precharges every "
                  "dynamic node each cycle; the TSPC flip-flops have fewer transistors and a smaller clock load."),
            0.5, 0.48))
        b = frame("Q11 -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P1_Q11_P.png"), h=0.27) + "\\\\[1pt]" + img(C("P1_Q11_E_cycle.png"), h=0.27) +
            "\\\\[1pt]" + img(C("P1_Q11_PDP.png"), h=0.27),
            table(H4, [four("clock (MHz)", fm["post"]["f_verified_report"], mhz), four("$\\Pavg$ (mW)", p["P"], mw),
                       four("energy/cycle (pJ)", p["E_cycle"], pj), four("PDP (pJ)", p["PDP"], pj)]) +
            block(f"Iteration 4 needs {pct(p['E_cycle'][3], p['E_cycle'][1])} energy per cycle and, even at the higher "
                  "clock, less average power than iteration 2. Iteration 3 needs about twice the energy."), 0.5, 0.48))
    elif key == "P2Q1":
        a = frame("Q1 -- Iterations 3 and 4: SIMD adder layouts and function", cols(
            "\\centering " + img(I3("MAG_simd8.png"), h=0.42) + "\\hfill" + img(I4("IT4_MAG_simd8.png"), h=0.42) +
            "\\par\\scriptsize left: iteration 3 (dual-rail gate), right: iteration 4 (bit-sliced)\\\\[2pt]" +
            img(I4("IT4_FP_simd8.png"), h=0.3),
            "\\centering " + img(I4("IT4_P2_Q1_simd8_func_post.png"), h=0.38) + "\\\\[2pt]" +
            img(I3("IT3_P2_Q1_simd8_func_post.png"), h=0.36) + "\\par\\scriptsize post-layout, both modes: it.~4 (top), it.~3 (bottom), all correct",
            0.52, 0.46))
        dv, ar = D["devices"], D["area_um2"]
        b = frame("Q1 (Part II) -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P2_Q1_area_devices.png"), h=0.38) + "\\\\[2pt]" + img(C("P2_Q1_area.png"), h=0.38),
            table(H4, [four("SIMD transistors", dv["simd8"], str), four("baseline transistors", dv["base8"], str),
                       four("SIMD area ($\\mu$m$^2$)", ar["simd8"], lambda v: f"{v:.0f}"),
                       four("baseline area ($\\mu$m$^2$)", ar["base8"], lambda v: f"{v:.0f}"),
                       four("function pre/post", [x and y for x, y in zip(P["pre"]["func_ok"], P["post"]["func_ok"])],
                            lambda v: "pass" if v else "FAIL")]) +
            block("Part II has no flip-flops, so iteration 4 differs from iteration 2 only in its layout."), 0.52, 0.46))
    elif key == "P2Q2":
        a = frame("Q2 (Part II) -- Iterations 3 and 4: carry-gating cell", cols(
            "\\centering " + img(I3("IT3_P2_Q2_gate_post.png"), h=0.38) + "\\par\\scriptsize It.~3: dual-rail gate "
            "($c_{t}\\cdot\\overline{mode}$ and $c_f + mode$)",
            "\\centering " + img(I4("IT4_P2_Q2_gate_post.png"), h=0.38) + "\\par\\scriptsize It.~4: INV + NAND2 + INV (as it.~2)"))
        g = P["post"]["gate_tplh"]
        b = frame("Q2 (Part II) -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P2_Q2_gate.png"), w=1),
            table(H4, [four("$\\tLH$ pre (ps)", P["pre"]["gate_tplh"], ps), four("$\\tLH$ post (ps)", g, ps)]) +
            block("Iteration 3 has to produce both carry-in rails; in mode 1 its false rail is forced high to signal "
                  "a valid zero."), 0.55, 0.43))
    elif key == "P2Q3":
        a = frame("Q3 (Part II) -- Iteration 4: delay in both modes (post-layout)",
                  "\\centering " + img(I4("IT4_P2_Q3_simd8_mode0_post.png"), h=0.4) + "\\hfill" +
                  img(I4("IT4_P2_Q3_simd8_mode1_post.png"), h=0.4) + "\\\\[3pt]" +
                  img(I3("IT3_P2_Q3_simd8_mode0_post.png"), h=0.36) + "\\hfill" + img(I3("IT3_P2_Q3_simd8_mode1_post.png"), h=0.36) +
                  "\\par\\scriptsize top: iteration 4, mode 0 / mode 1; bottom: iteration 3, mode 0 / mode 1")
        pq = P["post"]
        b = frame("Q3 (Part II) -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P2_Q3_tpd_post.png"), w=1),
            table(H4, [four("mode 0 (ps)", pq["tpd_m0"], ps), four("mode 1 (ps)", pq["tpd_m1"], ps),
                       four("baseline (ps)", pq["tpd_base"], ps), four("search, mode 0 (ps)", pq["search_m0"], ps)]) +
            block("$A$ = 0xFF, $B$ = 0x00, $c_0$ toggled. Iteration 3 from CK. Mode 1 is always one 4-bit CLA."), 0.55, 0.43))
    elif key == "P2Q4":
        a = frame("Q4 (Part II) -- Iteration 4: power at $f_8$ (post-layout)",
                  "\\centering " + img(I4("IT4_P2_Q4_power_base8_m0_post.png"), h=0.3) + "\\hfill" +
                  img(I4("IT4_P2_Q4_power_simd8_m0_post.png"), h=0.3) + "\\hfill" +
                  img(I4("IT4_P2_Q4_power_simd8_m1_post.png"), h=0.3) +
                  "\\par\\scriptsize baseline, SIMD mode 0, SIMD mode 1\\par\\vspace{4pt}" +
                  table(["", "It.~2", "It.~4"], [
                      ["$f_8 = 1/(t_{pd8}+\\tsu+\\thd)$ (MHz)", mhz(P["f8"]["f"][1]), mhz(P["f8"]["f"][3])],
                      ["$P$ baseline / mode 0 / mode 1 (mW)", " / ".join(mw(P["power"][k][1]) for k in ("base8", "simd8_m0", "simd8_m1")),
                       " / ".join(mw(P["power"][k][3]) for k in ("base8", "simd8_m0", "simd8_m1"))]], "footnotesize"))
        pen = P["penalty"]
        b = frame("Q4 (Part II) -- Comparison of the four iterations", cols(
            "\\centering " + img(C("P2_Q4_penalties.png"), h=0.27) + "\\\\[1pt]" + img(C("P2_Q4_power.png"), h=0.27) +
            "\\\\[1pt]" + img(C("P2_Q4_edp.png"), h=0.27),
            table(H4, [four("delay penalty (\\%)", pen["delay_pct"], lambda v: f"{v:+.1f}"),
                       four("power penalty (\\%)", pen["power_pct"], lambda v: f"{v:+.1f}"),
                       four("$f_8$ (MHz)", P["f8"]["f"], mhz)]) +
            block("The reconfigurability costs about 20\\,\\% delay and 6\\,\\% power in the static designs; the domino "
                  "gate adds less relative delay but the domino adders are much slower and hungrier overall."),
            0.5, 0.48))
    tgp = os.path.join(FV, "build_iteration4", "scratch", "tg_gate", "tg_results.json")
    if key == "P2Q4" and os.path.exists(tgp):
        T = json.load(open(tgp))
        cm, t1, t2 = T["cmos_and"], T["tg1"], T["tg2"]
        b += frame("Q4 (Part II) -- Transmission-gate gating cell: power penalty", cols(
            "\\begin{itemize}\\footnotesize\\setlength\\itemsep{2pt}\n"
            "\\item TG from $c_{out,0}$ to $c_{in,1}$ (NMOS gate $\\overline{mode}$, PMOS gate $mode$) plus an NMOS "
            "pull-down on $c_{in,1}$ (gate $mode$): 5 transistors instead of 8.\n"
            "\\item NAND2 + INV removed from the extracted SIMD netlist and the TG inserted; all other parasitics "
            "kept, same Q3/Q4 testbenches. Function correct in both modes.\n\\end{itemize}" +
            block("The TG cuts the power penalty from +5.9\\,\\% to about +1\\,\\%, but saves only 12\\,ps of delay: "
                  "the NAND5 that makes $c_4$ now drives the carry input of the upper CLA through a series switch. "
                  "The static AND is kept because it restores the carry and isolates the two nibbles. The TG cell "
                  "was not laid out.", "Result"),
            table(["", "CMOS AND", "TG", "TG 2x"], [
                ["$c_0\\to s_7$ (ps)", ps(cm["tpd_s7"]), ps(t1["tpd_s7"]), ps(t2["tpd_s7"])],
                ["delay penalty", f"{cm['delay_pct']:+.1f}\\,\\%", f"{t1['delay_pct']:+.1f}\\,\\%", f"{t2['delay_pct']:+.1f}\\,\\%"],
                ["$P$ mode 0 (mW)", mw(cm["pavg_m0"]), mw(t1["pavg_m0"]), mw(t2["pavg_m0"])],
                ["\\textbf{power penalty}", f"{cm['power_pct']:+.1f}\\,\\%", f"\\textbf{{{t1['power_pct']:+.1f}\\,\\%}}",
                 f"{t2['power_pct']:+.1f}\\,\\%"],
                ["mode 1 delay (ps)", ps(P["post"]["tpd_m1"][3]), ps(t1["tpd_max_m1"]), ps(t2["tpd_max_m1"])]],
                "footnotesize") +
            "\\par\\scriptsize Penalties vs baseline 8-bit CLA (651.7\\,ps, 1.932\\,mW), 10 vectors at $T$ = 1.34\\,ns. "
            "TG $W_n/W_p$ = 1.44/2.88\\,$\\mu$m (2x: 2.88/5.76).", 0.5, 0.48))
    return a + b


# ============================================================================ Part III Q2 (Boolean board)
P3RUN = os.path.join(FV, "Part3_Verilog_FPGA", "boolean_board_run")
BR = json.load(open(os.path.join(P3RUN, "results_board.json")))
F3 = lambda f: f"figs/p3/{f}"


def fpga():
    os.makedirs(os.path.join(SRC, "figs", "p3"), exist_ok=True)
    for f in ("P3_Q2_board_mode0_leds_crop.png", "P3_Q2_board_mode1_cin0_leds_crop.png",
              "P3_Q2_scope_mode0_latency_screen.png", "P3_Q2_scope_mode1_cin1_latency_screen.png",
              "P3_Q2_scope_mode1_cin1_square_screen.png", "P3_Q2_setup_mode1_cin1.jpg"):
        shutil.copy2(os.path.join(P3RUN, "photos", f), os.path.join(SRC, "figs", "p3", f))
    for f in ("P3_Q2_vivado_sim_simd8.png", "P3_Q2_vivado_sim_cla4.png"):
        shutil.copy2(os.path.join(P3RUN, "vivado_sim", f), os.path.join(SRC, "figs", "p3", f))
    for f in ("P3_Q2_board_latency_sim.png", "P3_Q2_board_simd8_tb.png"):
        shutil.copy2(os.path.join(FV, "Part3_Verilog_FPGA", "waveforms", f), os.path.join(SRC, "figs", "p3", f))
    y, sim, sc = BR["yosys_xc7_estimate"], BR["simulation"], BR["hardware"]["scope"]
    s = frame("Part III Q2 -- FPGA implementation on the Boolean board", cols(
        "\\begin{itemize}\\footnotesize\\setlength\\itemsep{2pt}\n"
        "\\item Real Digital Boolean board: Spartan-7 XC7S50-1CSGA324C, 100\\,MHz clock (F14).\n"
        "\\item Two Vivado projects: \\texttt{top\\_cla4\\_scope\\_direct} (Part I, 4-bit CLA) and "
        "\\texttt{top\\_simd\\_scope} (Part II, SIMD 8-bit).\n"
        "\\item Adders as in Fig.~1(i): input DFFs $\\rightarrow$ CLA (pg\\_block, cla\\_gen, sum, "
        "carry\\_gate\\_cell) $\\rightarrow$ output DFFs.\n"
        "\\item \\textbf{Scope mode:} every $2^{16}$ clocks (655\\,$\\mu$s) the inputs alternate between the "
        "switch vector and $0+0+0$; \\textbf{sync} on PmodB pin 1 is the trigger.\n"
        "\\item SIMD design: BTN1 = cin, BTN2 = simd\\_mode, BTN3 = hold (debounced toggles); sum, cout\\_low, cout "
        "on LEDs and PmodB/PmodA.\n"
        "\\item Synthesis, implementation, bitstream and programming in Vivado; DONE LED lit.\n\\end{itemize}",
        table(["", "4-bit", "SIMD", "XC7S50"],
              [["LUT", y["cla4"]["LUT"], y["simd8"]["LUT"], "32\\,600"],
               ["Flip-flops", y["cla4"]["FF"], y["simd8"]["FF"], "65\\,200"],
               ["CARRY4", y["cla4"]["CARRY4"], y["simd8"]["CARRY4"], "8\\,150"],
               ["I/O buffers", y["cla4"]["IBUF"] + y["cla4"]["OBUF"], y["simd8"]["IBUF"] + y["simd8"]["OBUF"], "210"],
               ["LUT levels (adder)", y["cla4"]["adder_lut_levels"], y["simd8"]["adder_lut_levels"], "--"]],
              "footnotesize") +
        "\\par\\scriptsize Yosys synth\\_xilinx estimate (the Vivado report files were not returned)." +
        block("The SIMD XDC constrains 100\\,MHz; in the 4-bit XDC \\texttt{create\\_clock} is commented out, so that "
              "design has no timing check. Both run correctly on the board at 100\\,MHz.", "Timing"),
        0.55, 0.43))
    s += frame("Part III Q2 -- Simulation before programming", cols(
        img(F3("P3_Q2_board_latency_sim.png"), w=1) + "\\par\\vspace{4pt}" + img(F3("P3_Q2_board_simd8_tb.png"), w=1),
        "\\begin{itemize}\\footnotesize\\setlength\\itemsep{2pt}\n"
        f"\\item Directed testbenches of the board designs: {sim['user_tb_cla4']['pass']}/{sim['user_tb_cla4']['cases']} "
        f"and {sim['user_tb_simd8']['pass']}/{sim['user_tb_simd8']['cases']} correct.\n"
        f"\\item Exhaustive: 4-bit core {sim['exhaustive_cla4_core']['vectors']} vectors, SIMD core "
        f"{sim['exhaustive_simd8_core']['vectors']:,} vectors (both modes), \\textbf{{0 errors}}.\n"
        "\\item Board top levels: the PMOD sum follows sync after \\textbf{2 clock edges = 20\\,ns}.\n"
        "\\end{itemize}" +
        block("0xFF + 0x00 + 1: 0x00 with cout = 1 in mode 0, 0xF0 with cout\\_low = 1 in mode 1 (carry blocked).",
              "SIMD check"), 0.56, 0.42))
    s += frame("Part III Q2 -- Vivado behavioural simulation", cols(
        img(F3("P3_Q2_vivado_sim_simd8.png"), w=1) + "\\par\\scriptsize 8-bit SIMD (tb\\_simd\\_cla\\_8bit): sum 00, "
        "F0, 60, 50, 22, 32",
        img(F3("P3_Q2_vivado_sim_cla4.png"), w=1) + "\\par\\scriptsize 4-bit CLA (tb\\_cla\\_4bit\\_sync): sum 7, 0, "
        "F, 2, F, 0" +
        block("Same testbenches in the Vivado simulator. 0xFF + 0x00 + 1: 0x00 with cout = 1 (mode 0), 0xF0 with "
              "cout\\_low = 1 (mode 1). 0x99 + 0x99: 0x22 (mode 1), 0x32 with cout = 1 (mode 0). 4-bit: 3 + 4 = 7, "
              "15 + 0 + 1 = 0 (cout 1), 9 + 9 = 2 (cout 1). Matches Icarus.", "Result"), 0.5, 0.48))
    s += frame("Part III Q2 -- Results on the board (LEDs)", cols(
        img(F3("P3_Q2_board_mode0_leds_crop.png"), w=1) + "\\par\\scriptsize Mode 0: a = 0x06 (SW2, SW1), b = 0x11 "
        "(SW12, SW8) $\\Rightarrow$ LD4, LD2, LD1, LD0 = \\textbf{0x17 = 23}\\par\\vspace{6pt}" +
        img(F3("P3_Q2_board_mode1_cin0_leds_crop.png"), w=1) + "\\par\\scriptsize Mode 1, cin 0: a = 8 (SW3), b = 1 "
        "(SW8) $\\Rightarrow$ LD3, LD0 = \\textbf{9}; LD11 = simd\\_mode",
        table(["", "a + b", "Exp.", "LEDs"],
              [["mode 0", "0x06 + 0x11", "0x17", "0x17 \\checkmark"],
               ["mode 1, cin 0", "0x08 + 0x01", "0x09", "0x09 \\checkmark"]], "small") +
        block("The board gives the same sums as the simulations and as the transistor-level adders. In mode 1 the "
              "lower lane is the 4-bit CLA of Part I. Photos 4 to 6 (mode 1, cin 1): LD10 (cin) and LD11 (mode) lit."),
        0.55, 0.43))
    s += frame("Part III Q2 -- Oscilloscope measurements", cols(
        img(F3("P3_Q2_scope_mode0_latency_screen.png"), h=0.34) + "\\par\\scriptsize Photo 1, mode 0, 44\\,ns/div: "
        f"sync (CH1) to sum (CH2) = \\textbf{{{sc['photo1_delay_sync_to_sum_ns']}\\,ns}}\\par\\vspace{{4pt}}" +
        img(F3("P3_Q2_scope_mode1_cin1_square_screen.png"), h=0.34) + "\\par\\scriptsize Photo 5, mode 1, cin 1, "
        f"500\\,$\\mu$s/div: both channels {sc['sync_frequency_Hz']}\\,Hz",
        table(["", "Measured", "Expected"],
              [["delay, mode 0", f"{sc['photo1_delay_sync_to_sum_ns']} ns", "20 ns"],
               ["delay, mode 1", "2?.3 ns", "20 ns + skew"],
               ["sync freq.", "762.95 Hz", "762.94 Hz"],
               ["half period", "655.3 $\\mu$s", "655.36 $\\mu$s"],
               ["swing", f"{sc['output_pk_pk_V']} V", "3.3 V"]], "small") +
        "\\par\\scriptsize delay = sync rise to sum rise; expected frequency $10^8/2^{17}$, half period "
        "$2^{16}\\times 10$\\,ns; mode 1 digit blurred in the photo" +
        block("The 19.9\\,ns delay is two clock periods: the vector passes the input register, then the output "
              "register. The 762.95\\,Hz sync confirms the 100\\,MHz clock (0.001\\,\\%)."), 0.46, 0.52))
    s += frame("Part III Q2 -- Measurement set-up", cols(
        img(F3("P3_Q2_setup_mode1_cin1.jpg"), w=1) + "\\par\\scriptsize Photo 6: Boolean board, Keysight EDUX1052A "
        "(50\\,MHz, 1\\,GSa/s), probes on PmodB; mode 1, cin 1",
        img(F3("P3_Q2_scope_mode1_cin1_latency_screen.png"), w=1) + "\\par\\scriptsize Photo 4, mode 1, cin 1, "
        "44\\,ns/div: the sum edge again follows sync by about two clock periods" +
        block("FPGA: same function, 2--3 LUT levels, run at the 100\\,MHz board clock. Custom 180\\,nm "
              f"iteration {FINAL}: {mhz(f4 if FINAL == 4 else f2)}\\,MHz post-layout, from transistor sizing, a custom "
              "flip-flop and a hand-made layout.", "FPGA vs. custom CMOS"), 0.5, 0.48))
    return s



def ending():
    p = pw["post"]
    dv, ar = D["devices"], D["area_um2"]
    s = fpga()
    s += frame("Summary of the four iterations (post-layout)", cols(
        table(H4, [four("verified $\\fmax$ (MHz)", fm["post"]["f_verified_report"], mhz),
                   four("$\\tcq + \\tsu$ (ps)", [ov("post", i) for i in range(4)], ps0),
                   four("worst $\\tpd$ (ps)", ad["post"]["worst"], ps0),
                   four("$\\Pavg$ (mW)", p["P"], mw), four("energy/cycle (pJ)", p["E_cycle"], pj),
                   four("PDP (pJ)", p["PDP"], pj), four("transistors", dv["top4"], str),
                   four("area ($\\mu$m$^2$)", ar["top4"], lambda v: f"{v:.0f}"),
                   four("SIMD mode 0 (ps)", P["post"]["tpd_m0"], ps0),
                   four("SIMD delay pen. (\\%)", P["penalty"]["delay_pct"], lambda v: f"{v:+.1f}")], "footnotesize") +
        "\\par\\scriptsize It.~3 delays measured from CK",
        block(f"It.~1 $\\rightarrow$ 2: {pct(f2, f1)} (two-level XOR, sizing).\\\\ It.~2 $\\rightarrow$ 3: {pct(f3, f2)} "
              f"(precharge dead time, about twice the energy).\\\\ It.~2 $\\rightarrow$ 4: \\textbf{{{pct(f4, f2)}}} with "
              f"{pct(p['E_cycle'][3], p['E_cycle'][1])} energy per cycle and {pct(ar['top4'][3], ar['top4'][1])} area.", "Trend"),
        0.5, 0.48))
    s += frame("Headline numbers of the four iterations", "\\centering " + img(C("SUMMARY_four_iterations.png"), w=1) +
               "\\par\\scriptsize post-layout; each panel says whether higher or lower is better")
    if FINAL == 4:
        pts = [f"\\textbf{{Fastest:}} {mhz(f4)} MHz verified post-layout, against {mhz(f2)} MHz (it.~2) and {mhz(f3)} MHz (it.~3).",
               f"\\textbf{{Flip-flop (A) gives most of the gain:}} $\\tcq + \\tsu$ {ps0(ov('post', 1))} $\\rightarrow$ {ps0(ov('post', 3))} ps per cycle.",
               f"\\textbf{{Layout (D):}} worst $\\tpd$ only {ps0(ad['post']['worst'][1])} $\\rightarrow$ {ps0(ad['post']['worst'][3])} ps; "
               f"area {pct(ar['top4'][3], ar['top4'][1])}.",
               f"\\textbf{{Less energy and smaller:}} {pct(p['E_cycle'][3], p['E_cycle'][1])} energy per cycle, "
               f"{dv['top4'][3]} instead of {dv['top4'][1]} transistors.",
               "\\textbf{Trade-off:} the TSPC flip-flop is dynamic, so it needs a running clock with sharp edges.",
               "\\textbf{Iteration 3 rejected:} the domino precharge window is dead time every cycle and costs about twice the energy."]
    else:
        pts = [f"Iteration 2 remains final at {mhz(f2)} MHz."]
    s += frame(f"Decision: iteration {FINAL} is the final design",
               "\\begin{itemize}\\setlength\\itemsep{4pt}\n" + "\n".join(f"\\item {x}" for x in pts) + "\n\\end{itemize}\n" +
               block("Decision rule fixed beforehand: adopt a later iteration only if its verified post-layout $\\fmax$ "
                     f"beats iteration 2. Iteration 4: {mhz(f4)} vs {mhz(f2)} MHz $\\Rightarrow$ adopted.", "Result"))
    return s


# ============================================================================ assemble
tex = open(os.path.join(SRC, "mid_reference.tex")).read()
tex = tex.replace("\\subtitle{VLSI Design Course Project -- Mid Lab Evaluation (Part I and Part II)}",
                  "\\subtitle{VLSI Design Course Project -- Final Evaluation: four design iterations}")
tex = tex.replace("design priority: \\textbf{speed}",
                  f"design priority: \\textbf{{speed}}\\\\[4pt]\\small Final design: \\textbf{{iteration {FINAL}}}, "
                  f"verified \\textbf{{{mhz(f4 if FINAL == 4 else f2)} MHz}} post-layout")
tex = tex.replace("\\vspace{0.6em}\\textbf{Summary of results}",
                  "\\vspace{0.6em}\\textbf{FPGA, summary and final decision}")
tex = tex.replace("\\textbf{Part I -- 4-bit CLA}", "\\textbf{Four iterations: overview}\\par\\vspace{0.3em}\\textbf{Part I -- 4-bit CLA}")
tex = tex.replace("\\begin{frame}[t]{Outline}\\small", "\\begin{frame}[t]{Outline}\\small\\footnotesize "
                  "Every question: iteration 2 (mid-submission slides) $\\rightarrow$ iterations 3 and 4 $\\rightarrow$ "
                  "comparison of all four iterations.\\par\\vspace{0.4em}")
# introduction after the outline
a = tex.index("\\section{Part I: 4-bit Carry Look-Ahead Adder}")
tex = tex[:a] + "\\section{Four iterations}\n" + intro() + "\n" + tex[a:]
# per-question insertions: after the last mid frame of each question
anchors = [("Q1 -- Proposed structure", "P1Q1"), ("Q2 / Q5 -- Every cell characterised", "P1Q2"),
           ("Q3 -- Complete 4-bit adder", "P1Q3"), ("Q4 -- DFF setup time", "P1Q4"),
           ("Q5 -- Post-layout DFF timing and blocks", "P1Q5"), ("Q6 -- Clock-edge-to-sum readings", "P1Q6"),
           ("Q7 -- Floor plan of the complete circuit", "P1Q7"), ("Q8 -- Post-layout simulation", "P1Q8"),
           ("Q9 -- True worst case", "P1Q9"), ("Q10 -- Registered results at the three", "P1Q10"),
           ("Q11 -- Average power", "P1Q11"), ("Q1 -- Functional verification", "P2Q1"),
           ("Q2 -- Carry-gating cell", "P2Q2"), ("Q3 -- Waveforms in both modes", "P2Q3"),
           ("Q4 -- Power penalty", "P2Q4")]
for title, key in anchors:
    i = tex.index("{" + title)
    j = tex.index("\\end{frame}", i) + len("\\end{frame}")
    tex = tex[:j] + "\n\n" + q(key) + tex[j:]
# Q2 iteration 2 cell table mentions DFF "six-NAND" only; fine. Replace mid summary with final ending.
a = tex.index("\\begin{frame}[t]{Summary of results}")
b = tex.index("\\begin{frame}\\centering\\vfill{\\Large\\bfseries\\color{acc} Thank you}")
tex = tex[:a] + "\\section{Final decision}\n\\begin{frame}\\centering\\vfill{\\Large\\bfseries\\color{acc} FPGA, summary and final decision}\\vfill\\end{frame}\n" + ending() + "\n" + tex[b:]
# mark the iteration 2 frames so the reader knows which iteration a slide shows
tex = re.sub(r"\\begin\{frame\}\[t\]\{(Q\d+ (?:/ Q\d+ )?-- (?!Iteration|Comparison)[^}]*)\}",
             lambda m: m.group(0) if ("Comparison" in m.group(1) or "Iteration" in m.group(1) or len(m.group(1)) > 58)
             else "\\begin{frame}[t]{" + m.group(1) + " \\hfill{\\normalsize\\mdseries iteration 2}\\hspace{0.6em}}", tex)

name = "SahilSindiri_2025102065_FinalPresentation"
open(os.path.join(SRC, name + ".tex"), "w").write(tex)
for _ in range(2):
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", name + ".tex"], cwd=SRC,
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-3000:])
        raise SystemExit("pdflatex failed")
shutil.copy2(os.path.join(SRC, name + ".pdf"), os.path.join(FV, "final_report", name + ".pdf"))
print("written", os.path.join(FV, "final_report", name + ".pdf"))
