"""Part III Q2 of the final report: the FPGA implementation on the Boolean board, with the Vivado sources,
the pre-board simulations and the hardware results (board photographs and oscilloscope readings)."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
FV = os.path.abspath(os.path.join(HERE, ".."))
P3 = os.path.join(FV, "Part3_Verilog_FPGA")
RUN = os.path.join(P3, "boolean_board_run")
PH = lambda f: os.path.join(RUN, "photos", f)
WV = lambda f: os.path.join(P3, "waveforms", f)
VS = lambda f: os.path.join(RUN, "vivado_sim", f)
R = json.load(open(os.path.join(RUN, "results_board.json")))

XC7S50 = {"LUT": 32600, "FF": 65200, "CARRY4": 8150, "IOB": 210, "BUFG": 32}


def src(*p):
    return open(os.path.join(RUN, *p)).read().rstrip()


def used_xdc(path, ports):
    """Only the constraint lines of ports that the design uses (the board master file lists every pin)."""
    keep = []
    for l in open(path):
        s = l.strip()
        if not s or s.startswith("#"):
            continue
        if "get_ports" in s:
            m = re.search(r"get_ports\s*\{?\s*([A-Za-z_0-9]+)", s)
            if not m or m.group(1) not in ports:
                continue
        keep.append(s)
    return "\n".join(keep)


def log_tail(name, n):
    return "\n".join(open(os.path.join(RUN, "sim", name)).read().rstrip().splitlines()[-n:])


def part3_q2(d):
    sim, y, hw = R["simulation"], R["yosys_xc7_estimate"], R["hardware"]
    sc = hw["scope"]
    d.h1("Synthesis and FPGA implementation on the Boolean board (Q2)")
    d.p("The allocated board is the Real Digital Boolean board: AMD Spartan-7 XC7S50-1CSGA324C, 100 MHz oscillator "
        "on pin F14, 16 slide switches, 4 push buttons, 16 LEDs and PMOD headers A to D. The Verilog of Part III is "
        "behavioural and describes the function, so it is the same for all four iterations. Logic style, transistor "
        "sizing and flip-flop type (static, domino, TSPC) exist only at the transistor level.")
    d.p("Two Vivado projects were built for the board, both for part xc7s50csga324-1:")
    d.table([["Design", "Top module", "Files", "Adder"],
             ["Part I: 4-bit CLA", "top_cla4_scope_direct", "4-BitCLA.v, top_cla4_scope.v, boolean.xdc",
              "cla_4bit: input registers a, b, cin; cla_4bit_comb; output registers sum, cout"],
             ["Part II: SIMD 8-bit adder", "top_simd_scope", "SIMD.v, top_simd_scope.v, boolean_simd_clean.xdc",
              "simd_cla_8bit: input registers a, b; two cla_4bit_comb joined by carry_gate_cell; output "
              "registers sum, cout_low, cout"]],
            "The two designs implemented on the Boolean board (sources in Part3_Verilog_FPGA/boolean_board_run).")
    d.p("Both adders follow Fig. 1(i): inputs are captured by D flip-flops, the combinational CLA computes the sum and "
        "the result is captured by output flip-flops on the next rising edge. The flip-flops have an asynchronous "
        "active-low reset. The combinational part is written block by block, as in the transistor-level design: "
        "<b>pg_block</b> (p = a XOR b, g = a AND b), <b>cla_gen</b> (two-level look-ahead equations for c1 to c4), "
        "<b>sum</b> (s = p XOR c), and for Part II <b>carry_gate_cell</b> (cin of the upper nibble = c4 AND NOT "
        "simd_mode). In simd_cla_8bit, cin and simd_mode are not registered inside the adder, but on the board they come "
        "from the registered push-button toggles of the top level, so every path is still register to register.")

    d.h2("Scope-mode wrapper")
    d.p("A slide switch only changes once, which gives the oscilloscope nothing to trigger on. Both top levels therefore "
        "have a <b>scope mode</b>: a free-running 16-bit counter toggles a phase bit every 2<super>16</super> clocks "
        "(655.36 us at 100 MHz). In one phase the adder sees the switch vector, in the other phase 0 + 0 + 0. The phase "
        "is brought out as <b>sync</b> on PmodB pin 1 (high while the switch vector is applied) and is used as the "
        "trigger. Every sum bit that is 1 for the switch vector then toggles with the same 762.94 Hz period "
        "(100 MHz / 2<super>17</super>). In <b>hold</b> mode the switch vector is applied permanently, so the LEDs can "
        "be read. In the SIMD design, cin, simd_mode and hold are toggled by debounced push buttons and shown on LEDs.")
    d.table([["Control", "4-bit CLA (top_cla4_scope_direct)", "SIMD adder (top_simd_scope)"],
             ["SW[3:0]", "a", "a[3:0]"], ["SW[7:4]", "b", "a[7:4]"], ["SW[8]", "cin", "b[0]"],
             ["SW[15:9]", "SW[15] = hold (1) / scope (0)", "b[7:1]"],
             ["BTN[0]", "reset", "reset (also clears the three toggles)"],
             ["BTN[1] / BTN[2] / BTN[3]", "-", "cin toggle / simd_mode toggle / hold toggle"],
             ["LEDs", "LED[3:0] = sum, LED[4] = cout",
              "LED[7:0] = sum, LED[8] = cout_low, LED[9] = cout, LED[10] = cin, LED[11] = simd_mode, LED[12] = hold"],
             ["PmodB 1", "sync (scope CH1, trigger)", "sync (scope CH1, trigger)"],
             ["PmodB 2, 3, 4, 7", "sum[0], sum[1], sum[2], sum[3]", "sum[0], sum[1], sum[2], sum[3]"],
             ["PmodB 8, 9, 10", "cout, a[0] (latency reference), -", "sum[4], sum[5], sum[6]"],
             ["PmodA 1, 2, 3, 4", "-", "sum[7], cout_low, cout, a[0] (latency reference)"],
             ["PmodB 5", "GND (probe ground clips)", "GND (probe ground clips)"]],
            "Board controls and PMOD outputs of the two designs.")

    d.h2("RTL and constraints")
    d.p("<b>4-BitCLA.v</b> (Part I adder with input and output registers)")
    d.mono(src("cla4", "4-BitCLA.v"))
    d.p("<b>top_cla4_scope.v</b> (board wrapper of the 4-bit CLA)")
    d.mono(src("cla4", "top_cla4_scope.v"))
    d.p("<b>boolean.xdc</b>, lines used by top_cla4_scope_direct (the file is the board master XDC with the PmodB "
        "pins added; its create_clock line is commented out)")
    d.mono(used_xdc(os.path.join(RUN, "cla4", "boolean.xdc"),
                    {"clk", "sw", "led", "btn", "p1", "p2", "p3", "p4", "p7", "p8", "p9"}))
    d.p("<b>SIMD.v</b> (Part II adder; the d_ff, pg_block, cla_gen and sum modules are the same as in 4-BitCLA.v and "
        "are not repeated)")
    simd = src("simd8", "SIMD.v")
    d.mono(simd[simd.index("module cla_4bit_comb"):] if "module cla_4bit_comb" in simd else simd)
    d.p("<b>top_simd_scope.v</b> (board wrapper of the SIMD adder)")
    d.mono(src("simd8", "top_simd_scope.v"))
    d.p("<b>boolean_simd_clean.xdc</b>")
    d.mono(src("simd8", "boolean_simd_clean.xdc"))

    d.h2("Simulation before programming")
    d.bullets([
        f"<b>Directed testbenches</b> of the board designs (4-BitCLA_tb.v, SIMD_tb.v, Icarus Verilog): "
        f"{sim['user_tb_cla4']['pass']}/{sim['user_tb_cla4']['cases']} and "
        f"{sim['user_tb_simd8']['pass']}/{sim['user_tb_simd8']['cases']} results equal to the expected values, "
        "including the worst-case carry 0xFF + 0x00 + 1 in both modes (Figures below).",
        f"<b>Exhaustive check</b> of the combinational cores (tb_board_check_cla4.v, tb_board_check_simd.v, written for "
        f"this report): cla_4bit_comb {sim['exhaustive_cla4_core']['vectors']} vectors, "
        f"{sim['exhaustive_cla4_core']['errors']} errors; simd_cla_8bit_comb "
        f"{sim['exhaustive_simd8_core']['vectors']} vectors (a, b, cin, simd_mode), "
        f"{sim['exhaustive_simd8_core']['errors']} errors.",
        f"<b>Board top levels</b> (counter shortened to 5 bits, debounce to 3 bits): "
        f"{sim['board_top_cla4']['checks']} and {sim['board_top_simd8']['checks']} checks, 0 errors. The board "
        "vectors of the photographs give the same sums, and the PMOD sum follows the sync edge after exactly "
        f"<b>{sim['board_top_simd8']['latency_clocks']} clock edges = 20 ns</b> (one edge for the input register, "
        "one for the output register).",
    ])
    d.mono(log_tail("tb_board_check_simd.log", 9))
    d.figure(WV("P3_Q2_board_cla4_tb.png"),
             "Board 4-bit design, 4-BitCLA_tb.v: each vector is captured into a_q, b_q at one rising edge and the "
             "registered sum appears one clock later (3 + 4 = 7, 15 + 0 + 1 = 16, 7 + 8 = 15, 9 + 9 = 18, 15 + 15 + 1 = 31).")
    d.figure(WV("P3_Q2_board_simd8_tb.png"),
             "Board SIMD design, SIMD_tb.v: 0xFF + 0x00 + 1 gives 0x00 with cout = 1 in mode 0 and 0xF0 (carry blocked, "
             "cout_low = 1) in mode 1; 0x2F + 0x31 gives 0x60 in mode 0 and 0x50 in mode 1.")
    d.figure(WV("P3_Q2_board_latency_sim.png"),
             "top_simd_scope in scope mode with the switch vector of photo 2 (a = 0x06, b = 0x11): sync rises, the "
             "input registers capture the vector at the next edge and the output register at the edge after that, "
             "so the PMOD sum changes 20 ns after sync.")
    d.p("<b>Vivado behavioural simulation.</b> The same testbenches were also run in the Vivado simulator "
        "(Behavioral Simulation, sim_1) before synthesis. Both waveforms match the Icarus results above.")
    d.figure(VS("P3_Q2_vivado_sim_simd8.png"),
             "Vivado behavioural simulation of the 8-bit SIMD adder (tb_simd_cla_8bit, SIMD_tb.v). The registered sum "
             "follows one clock after each vector: 0xFF + 0x00 + 1 gives 0x00 with cout = 1 in mode 0 and 0xF0 with "
             "cout_low = 1, cout = 0 in mode 1 (carry blocked between the lanes); 0x2F + 0x31 gives 0x60 (mode 0) and "
             "0x50 (mode 1); 0x99 + 0x99 gives 0x22 (mode 1, both lanes carry out) and 0x32 with cout = 1 (mode 0).",
             width_mm=170)
    d.figure(VS("P3_Q2_vivado_sim_cla4.png"),
             "Vivado behavioural simulation of the 4-bit CLA (tb_cla_4bit_sync, 4-BitCLA_tb.v). Sum and cout appear one "
             "clock after the inputs: 3 + 4 = 7, 15 + 0 + 1 = 0 with cout = 1, 7 + 8 = 15, 9 + 9 = 2 with cout = 1, "
             "15 + 15 + 1 = 15 with cout = 1, then 0.", width_mm=170)

    d.h2("Vivado implementation")
    d.p("Each design was synthesised, placed, routed and turned into a bitstream in Vivado for xc7s50csga324-1, and "
        "the board was programmed over the PROG/UART USB port (J15 = USB power, J13 = JTAG). The green DONE LED "
        "(LD21) is lit in every photograph, which shows that the FPGA is configured.")
    d.p("<b>Resource use.</b> The Vivado utilization and timing report files were not among the returned files, so "
        "the resource counts below come from Yosys synth_xilinx (7-series cell library) on the same sources. They "
        "are an estimate: Vivado's packing can differ by a few LUTs.")
    rows = [["Resource", "4-bit design", "SIMD design", "XC7S50 total", "SIMD design (%)"]]
    for k, tot in (("LUT", "LUT"), ("FF", "FF"), ("CARRY4", "CARRY4"), ("BUFG", "BUFG")):
        rows.append([k if k != "FF" else "Flip-flops (FDCE + FDRE)", y["cla4"][k], y["simd8"][k], XC7S50[tot],
                     f"{y['simd8'][k] / XC7S50[tot] * 100:.2f}"])
    rows.append(["I/O buffers (IBUF + OBUF)", y["cla4"]["IBUF"] + y["cla4"]["OBUF"],
                 y["simd8"]["IBUF"] + y["simd8"]["OBUF"], XC7S50["IOB"],
                 f"{(y['simd8']['IBUF'] + y['simd8']['OBUF']) / XC7S50['IOB'] * 100:.1f}"])
    rows.append(["LUT levels in the adder core", y["cla4"]["adder_lut_levels"], y["simd8"]["adder_lut_levels"], "-", "-"])
    d.table(rows, "Estimated resource use (Yosys synth_xilinx, flattened).")
    d.p("The adder itself is small: the 4-bit core is 2 LUT levels deep, the 8-bit SIMD core 3 levels deep (one of "
        "them a MUXF7/MUXF8 wide function). Most flip-flops belong to the scope-mode counter (16 bits) and to the "
        "three debounce counters of the SIMD top level (20 bits each), not to the adder (14 flip-flops for the 4-bit "
        "design, 26 for the SIMD design).")
    d.p("<b>Timing.</b> boolean_simd_clean.xdc constrains the 100 MHz clock (create_clock -period 10) and declares "
        "the switches, buttons and LEDs as false paths, so Vivado checks every register-to-register path of the SIMD "
        "design against 10 ns. In boolean.xdc the create_clock line is commented out (and names the port clk_100MHz "
        "instead of clk), so the 4-bit design is implemented without a timing constraint. Both designs work on the "
        "board at 100 MHz, which shows that the register-to-register path is shorter than 10 ns. For a timing report "
        "of the 4-bit design, the line should read: create_clock -period 10.000 -name sys_clk [get_ports clk].")

    d.h2("Hardware results")
    d.p("Photos 1 to 6 were taken with the SIMD design on the board: the mode switch and the mode LED (LD11) exist "
        "only in that design, and photo 2 uses an 8-bit operand (b = 0x11). In mode 1 the lower lane of this design "
        "is the 4-bit CLA of Part I. Photos 7 and 8 are extra captures, and the design loaded for them cannot be "
        "read from the photographs. The oscilloscope is a Keysight EDUX1052A (50 MHz, 1 GSa/s). "
        "CH1 (yellow) is the sync output, CH2 (green) a sum output, and both probe grounds are on PmodB pin 5.")
    d.table([["Photo", "Mode", "cin", "a (switches)", "b (switches)", "Expected", "LEDs", "Result"],
             ["2", "0 (8-bit)", "0", "0x06 (SW2, SW1)", "0x11 (SW12, SW8)", "sum = 0x17 = 23, couts 0",
              "LD4, LD2, LD1, LD0 = 0x17; LD8 to LD12 off", "correct"],
             ["3", "1 (dual 4-bit)", "0", "0x08 (SW3)", "0x01 (SW8)", "sum = 0x09 (8 + 1)",
              "LD3, LD0 = 0x09; LD11 (mode) on", "correct"],
             ["4 to 6", "1", "1", "switch vector", "switch vector", "-",
              "LD10 (cin) and LD11 (mode) on; scope captures below", "scope"]],
            "Board vectors read from the LEDs (hold mode off, so the LEDs alternate with 0 every 655 us and look dimmer).")
    d.figure(PH("P3_Q2_board_mode0_leds_crop.png"),
             "Photo 2, mode 0: switches SW12, SW8 (b = 0x11) and SW2, SW1 (a = 0x06) up; LEDs LD4, LD2, LD1, LD0 "
             "show sum = 0x17 = 23.", width_mm=165)
    d.figure(PH("P3_Q2_board_mode1_cin0_leds_crop.png"),
             "Photo 3, mode 1, cin 0, 8 + 1: SW8 (b = 1) and SW3 (a = 8) up; LD3 and LD0 show 9 and LD11 shows "
             "simd_mode = 1.", width_mm=165)
    d.table([["Photo", "Setting", "Time base", "Reading", "Expected", "Meaning"],
             ["1", "mode 0", "44 ns/div", f"Delay(CH1 rise to CH2 rise) = {sc['photo1_delay_sync_to_sum_ns']} ns",
              "2 clocks = 20 ns", "the vector passes the input and the output register"],
             ["4", "mode 1, cin 1", "44 ns/div", "Delay = 2?.3 ns (second digit blurred: the reading changed during "
              "the exposure)", "20 ns + output skew", "again two clock periods, plus a few ns of difference "
              "between the sync and sum output paths"],
             ["5", "mode 1, cin 1", "500 us/div", f"Freq(1) = Freq(2) = {sc['sync_frequency_Hz']} Hz",
              f"100 MHz / 2^17 = {sc['sync_frequency_expected_Hz']:.2f} Hz",
              "the sum bit toggles with sync; the board clock is 100 MHz (0.001 % error)"],
             ["7", "extra", "500 us/div", f"Delay = {sc['half_period_us']} us; CH2 no edges",
              f"half period 2^16 x 10 ns = {sc['half_period_expected_us']} us",
              "CH2 probes a sum bit that is 0 in both phases; the delay is measured to the previous edge"],
             ["8", "extra", "100 ns/div", f"Pk-Pk(2) = {sc['output_pk_pk_V']} V", "3.3 V LVCMOS33",
              "full-swing output (3.3 V plus probe ringing)"]],
            "Oscilloscope readings.")
    d.figure(PH("P3_Q2_scope_mode0_latency_screen.png"),
             "Photo 1 (mode 0), oscilloscope screen: CH1 = sync (2 V/div), CH2 = sum bit (3.3 V/div), 44 ns/div. "
             "The sum rises 19.9 ns after sync, i.e. two periods of the 100 MHz clock.", width_mm=140)
    d.figure(PH("P3_Q2_scope_mode1_cin1_latency_screen.png"),
             "Photo 4 (mode 1, cin 1), same settings. The sum edge again follows the sync edge by about two clock "
             "periods (the second digit of the delay reading is blurred).", width_mm=140)
    d.figure(PH("P3_Q2_scope_mode1_cin1_square_screen.png"),
             "Photo 5 (mode 1, cin 1), 500 us/div: sync and a sum bit as square waves of 762.95 Hz = 100 MHz / "
             "2<super>17</super>; the sum is 1 while the switch vector is applied and 0 in the 0 + 0 + 0 phase.",
             width_mm=140)
    d.h2("Observations")
    d.bullets([
        "The hardware gives the same sums as the simulations and as the transistor-level adders: 0x06 + 0x11 = 0x17 "
        "in mode 0, 8 + 1 = 9 in mode 1, and in simulation the carry out of the lower nibble is blocked in mode 1 "
        "(0xFF + 0x00 + 1 gives 0xF0 instead of 0x00).",
        "The measured sync-to-sum delay of 19.9 ns equals two periods of the 100 MHz clock, as the register-in / "
        "register-out structure of Fig. 1(i) requires. The adder delay itself is shorter than the 10 ns period and cannot be seen "
        "on the pins, because the output register only updates on clock edges.",
        "The sync frequency of 762.95 Hz agrees with 100 MHz / 2<super>17</super> = 762.94 Hz to 0.001 %, which "
        "confirms the clock frequency the design runs at.",
        "FPGA versus custom CMOS: the FPGA design was run at the 100 MHz board clock and its adder maps to 2 to 3 LUT "
        "levels; its own maximum frequency needs the Vivado timing report. The custom 180 nm design of iteration 4 "
        "reaches 935 MHz post-layout, but needed transistor sizing, a custom flip-flop and a hand-made layout, while "
        "the FPGA version was obtained from the same function in minutes.",
    ])

    d.figure(PH("P3_Q2_setup_mode1_cin1.jpg"),
             "Photo 6: measurement set-up (Boolean board, Keysight EDUX1052A oscilloscope, probes on PmodB) in "
             "mode 1 with cin = 1.", width_mm=150)
    d.figure(PH("P3_Q2_scope_extra_100ns.jpg"),
             "Photo 8 (extra): 100 ns/div; Pk-Pk(2) = 3.54 V, the LVCMOS33 output swing.", width_mm=110, max_h_mm=150)


def part3_q2_short(d):
    """Concise Part III Q2 for the short final report (no code listings)."""
    sim, y, hw = R["simulation"], R["yosys_xc7_estimate"], R["hardware"]
    sc = hw["scope"]
    d.h1("Q2. Synthesis and FPGA implementation on the Boolean board")
    d.p("Board: Real Digital Boolean, AMD Spartan-7 XC7S50-1CSGA324C, 100 MHz clock. Two Vivado projects were built "
        "(part xc7s50csga324-1): <b>top_cla4_scope_direct</b> (4-bit CLA of Part I, 4-BitCLA.v + top_cla4_scope.v + "
        "boolean.xdc) and <b>top_simd_scope</b> (SIMD adder of Part II, SIMD.v + top_simd_scope.v + "
        "boolean_simd_clean.xdc). Both register the inputs and the outputs as in Fig. 1(i). The operands come from "
        "the slide switches, the sum goes to the LEDs, and a scope mode on PmodB alternates the switch vector with "
        "0 + 0 + 0 every 2<super>16</super> clocks and outputs a sync pulse, so the board can be measured with an "
        "oscilloscope.")
    d.p("<b>Simulation before programming.</b> Icarus Verilog: the board testbenches give "
        f"{sim['user_tb_cla4']['pass']}/{sim['user_tb_cla4']['cases']} and "
        f"{sim['user_tb_simd8']['pass']}/{sim['user_tb_simd8']['cases']} correct results; exhaustive checks of the "
        f"board adder cores give 0 errors in {sim['exhaustive_cla4_core']['vectors']} (4-bit) and "
        f"{sim['exhaustive_simd8_core']['vectors']} (SIMD) vectors; the board top levels put the sum on the PMOD "
        f"{sim['board_top_simd8']['latency_clocks']} clock edges (20 ns) after sync. The same testbenches were also run "
        "in the Vivado simulator:")
    d.figure(VS("P3_Q2_vivado_sim_simd8.png"),
             "Vivado behavioural simulation, 8-bit SIMD adder (tb_simd_cla_8bit). One clock after each vector: "
             "0xFF + 0x00 + 1 gives 0x00, cout = 1 (mode 0) and 0xF0, cout_low = 1, cout = 0 (mode 1, carry blocked); "
             "0x2F + 0x31 gives 0x60 (mode 0) and 0x50 (mode 1); 0x99 + 0x99 gives 0x22 (mode 1) and 0x32, "
             "cout = 1 (mode 0).", width_mm=165, max_h_mm=100)
    d.figure(VS("P3_Q2_vivado_sim_cla4.png"),
             "Vivado behavioural simulation, 4-bit CLA (tb_cla_4bit_sync). One clock after the inputs: 3 + 4 = 7, "
             "15 + 0 + 1 = 0 with cout = 1, 7 + 8 = 15, 9 + 9 = 2 with cout = 1, 15 + 15 + 1 = 15 with cout = 1.",
             width_mm=165, max_h_mm=100)
    d.p("<b>Implementation.</b> Both designs were synthesised, placed and routed in Vivado and the bitstreams "
        "loaded over JTAG; the DONE LED is lit in every photograph. The Vivado utilisation and timing reports were "
        "not among the returned files, so the resource counts are a Yosys synth_xilinx estimate on the same sources:")
    rows = [["Resource", "4-bit design", "SIMD design", "XC7S50 total"]]
    for k in ("LUT", "FF", "CARRY4"):
        rows.append([k if k != "FF" else "Flip-flops", y["cla4"][k], y["simd8"][k], XC7S50[k]])
    rows.append(["I/O buffers", y["cla4"]["IBUF"] + y["cla4"]["OBUF"], y["simd8"]["IBUF"] + y["simd8"]["OBUF"],
                 XC7S50["IOB"]])
    rows.append(["LUT levels in the adder", y["cla4"]["adder_lut_levels"], y["simd8"]["adder_lut_levels"], "-"])
    d.table(rows, "Estimated FPGA resources (Yosys synth_xilinx). Most flip-flops belong to the scope counter and "
            "the debounce counters, not to the adder.")
    d.p("<b>Board results.</b> Photos 1 to 6 were taken with the SIMD design (the mode switch and the mode LED LD11 "
        "exist only in it, and photo 2 uses an 8-bit operand). In mode 1 its lower lane is the 4-bit CLA of Part I. "
        "Photos 7 and 8 are extra captures; the design loaded for them cannot be read from the photographs. "
        "Oscilloscope: Keysight EDUX1052A, CH1 = sync, CH2 = a sum bit.")
    d.table([["Photo", "Setting", "Inputs", "Expected", "Measured", "Result"],
             ["2", "mode 0, cin 0", "a = 0x06, b = 0x11", "sum = 0x17", "LEDs LD4, LD2, LD1, LD0 = 0x17", "correct"],
             ["3", "mode 1, cin 0", "a = 8, b = 1", "sum = 9", "LEDs LD3, LD0 = 9; LD11 (mode) on", "correct"],
             ["1", "mode 0", "switch vector", "2 clocks = 20 ns", f"sync -> sum delay {sc['photo1_delay_sync_to_sum_ns']} ns",
              "correct"],
             ["4", "mode 1, cin 1", "switch vector", "20 ns + output skew", "delay 2?.3 ns (digit blurred)", "consistent"],
             ["5", "mode 1, cin 1", "switch vector", f"100 MHz / 2<super>17</super> = {sc['sync_frequency_expected_Hz']:.2f} Hz",
              f"{sc['sync_frequency_Hz']} Hz", "correct"],
             ["8", "extra", "-", "3.3 V LVCMOS33", f"Pk-Pk {sc['output_pk_pk_V']} V", "full swing"]],
            "Board and oscilloscope results.")
    d.figure(PH("P3_Q2_board_mode0_leds_crop.png"),
             "Photo 2, mode 0: a = 0x06, b = 0x11; the LEDs show 0x17 = 23.", width_mm=150, max_h_mm=80)
    d.figure(PH("P3_Q2_board_mode1_cin0_leds_crop.png"),
             "Photo 3, mode 1, cin 0: 8 + 1; LD3 and LD0 show 9, LD11 shows mode = 1.", width_mm=150, max_h_mm=80)
    d.figure(PH("P3_Q2_scope_mode0_latency_screen.png"),
             "Photo 1 (mode 0): the sum (CH2) rises 19.9 ns after sync (CH1), two periods of the 100 MHz clock.",
             width_mm=120, max_h_mm=80)
    d.figure(PH("P3_Q2_scope_mode1_cin1_square_screen.png"),
             "Photo 5 (mode 1, cin 1), 500 us/div: sync and a sum bit at 762.95 Hz = 100 MHz / 2<super>17</super>.",
             width_mm=120, max_h_mm=80)
    d.p("<b>Observations.</b> The board gives the same sums as the Verilog and transistor-level simulations. The "
        "19.9 ns sync-to-sum delay is exactly the two register stages of Fig. 1(i); the adder delay itself is shorter "
        "than the 10 ns period and cannot be seen on the pins. The sync frequency matches 100 MHz / 2<super>17</super> "
        "to 0.001 %. The FPGA adder maps to 2 to 3 LUT levels and was ready in minutes, while the custom 180 nm design "
        "reaches 935 MHz post-layout but needed sizing, a custom flip-flop and a hand-made layout.")


if __name__ == "__main__":
    print(json.dumps(R, indent=1))
