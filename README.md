# VLSI Design course project: final submission

Sahil Sindiri · 2025102065 · VLSI Design, Monsoon 2026, IIIT Hyderabad

This folder holds the complete project: the 4-bit carry look-ahead adder (Part I), the SIMD-reconfigurable 8-bit adder (Part II) and the Verilog/FPGA part (Part III). It includes all four design iterations:

| Iteration | Logic style | Status |
|---|---|---|
| 1 | static CMOS, XOR from four NAND2, minimum-size gates | mid-submission |
| 2 | static CMOS, XOR = INV + AOI22, gates sized for speed | mid-submission |
| 3 | dual-rail footed domino with a self-generated precharge pulse | after the mid-submission; slower and higher power than iteration 2 |
| 4 | iteration 2 adder + TSPC flip-flop + speed-oriented layout (capacitance-aware routing, bit-sliced floor plan) | after the mid-submission, **final design** |

Decision rule (fixed before iteration 3 was started): a later iteration replaces iteration 2 only if it is better (verified post-layout f_max decides).

- Iteration 3 is not: 637 MHz vs 800 MHz, and about 1.8 times the power (5.83 mW vs 3.32 mW).
- Iteration 4 is: **935 MHz vs 800 MHz (+16.8 %)**, with 28 % less energy per cycle (2.97 pJ vs 4.14 pJ), 398 instead of 580 transistors and 27 % less layout area. The TSPC flip-flop cuts t_clk-q + t_setup from 382 ps to 230 ps; the layout changes cut the worst adder delay only from 791 ps to 784 ps.

**Iteration 4 is therefore the final design.**

## Where things are

| Folder | Contents |
|---|---|
| `final_report/` | **Final report (PDF, 29 pages, final design + comparisons)**, the **full report supplement** (`*_FullReport_Supplement.pdf`, every iteration in full) and **presentation (PDF, Beamer, same style as the mid-submission; source in `presentation_src/`)**; an editable .pptx version is also kept |
| `midsubmission/` | The mid-submission exactly as submitted: report PDF, and the Part 1 / Part 2 MAGIC, NGSPICE and Verilog files |
| `Part1_4bit_CLA/` | `ngspice/<iteration>/{prelayout,postlayout}` netlists and testbenches, `magic/<iteration>` layouts (.mag/.ext/.spice), `plots_and_screenshots/<iteration>`, `stick_diagrams/<iteration>` |
| `Part2_SIMD8/` | Same structure for the SIMD adder, the baseline 8-bit adder and the carry-gating cell |
| `Part3_Verilog_FPGA/` | `verilog/` (RTL, testbenches, VCDs, GTKWave scripts), `waveforms/`, **`boolean_board_run/`** (the designs that were programmed on the Boolean board: `cla4/` and `simd8/` sources and XDC, `pinmap/`, `photos/` of the board and oscilloscope, `sim/` exhaustive and board-level checks, `results_board.json`, the original `vivado_original.zip`), `vivado_boolean_board/` (earlier prepared top level and Tcl scripts, not used on the board) |
| `comparison/` | Four-iteration comparison graphs (`graphs/*.png`) and all compared numbers (`compare_data.json`) |
| `results/` | Raw result JSON files of every iteration |
| `build_iteration3/` | The complete iteration 3 working flow: `tools/` (cell generator, layout placer/router, LVS, simulations), `magic/`, `spice/`, `post/`, `results/`, `shots/` |
| `build_iteration4/` | The complete iteration 4 working flow (same structure; `run_it4.sh` runs every simulation, `scratch/` holds the layout experiments) |
| `build_compare/iteration2/` | Copies of the iteration 2 shots/results used to build the final report |
| `previous_reports/` | Earlier full reports of iterations 1 and 2 |
| `tools/` | Report, presentation and comparison builders; copies of the iteration 1 and 2 flows |

Every MAGIC layout is DRC clean (DRC = 0). Every NGSPICE plot is titled `SahilSindiri_2025102065_<question>`; iteration 3 and 4 plots carry the prefixes `IT3_` and `IT4_`.

## Rebuilding

```bash
cd ~/final_vlsi
python3 tools/compare_iterations.py          # comparison graphs + compare_data.json
python3 tools/build_concise_report.py       # final_report/SahilSindiri_2025102065_FinalReport.pdf (concise, < 50 pages)
python3 tools/make_final_builder.py && python3 tools/build_final_report.py          # final_report/SahilSindiri_2025102065_FullReport_Supplement.pdf
python3 tools/build_beamer.py                # final_report/SahilSindiri_2025102065_FinalPresentation.pdf (Beamer)
.venv_pptx/bin/python tools/build_ppt.py     # optional .pptx version
python3 tools/organize_it3.py                # copy iteration 3 files into the Part folders
python3 tools/organize_it4.py                # copy iteration 4 files into the Part folders
```

The iteration 3 simulations are run with `build_iteration3/tools/it3.py {blocks|critical|search|top|fmax|power|p2|p2power} [pre post]`.

## Part III Q2 (FPGA)

Done on the Boolean board with `top_cla4_scope_direct` (4-bit CLA) and `top_simd_scope` (SIMD adder). Vivado behavioural simulation screenshots are in `boolean_board_run/vivado_sim/` (originals in `raw/`, cropped to the Vivado window). Photos 1-6 show the SIMD design: 0x06 + 0x11 = 0x17 in mode 0, 8 + 1 = 9 in mode 1, sync-to-sum delay 19.9 ns (two 100 MHz clocks), sync frequency 762.95 Hz (100 MHz / 2^17). The Vivado utilization/timing report files were not returned, so the report gives a Yosys resource estimate. Re-run the checks with:

```bash
cd ~/final_vlsi/Part3_Verilog_FPGA/boolean_board_run/sim
iverilog -g2012 -o chk_simd.vvp ../simd8/SIMD.v ../simd8/top_simd_scope.v tb_board_check_simd.v && vvp -n chk_simd.vvp
iverilog -g2012 -o chk_cla4.vvp ../cla4/4-BitCLA.v ../cla4/top_cla4_scope.v tb_board_check_cla4.v && vvp -n chk_cla4.vvp
python3 ~/final_vlsi/tools/plot_vcd_board.py
```

## Transmission-gate gating cell (Part II Q4)

`build_iteration4/scratch/tg_gate/run_tg.py` replaces the NAND2 + INV of the gating cell in the extracted SIMD netlist by a transmission gate plus pull-down and re-runs the Q3/Q4 testbenches (`tg_results.json`): power penalty +0.6 % (TG) vs +5.9 % (static AND), delay penalty +20.0 % vs +21.9 %, mode 1 delay 288 vs 271 ps. The final design keeps the static AND.
