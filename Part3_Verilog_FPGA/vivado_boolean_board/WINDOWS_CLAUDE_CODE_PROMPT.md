# Running the Vivado flow on Windows with Claude Code

Vivado is installed on your Windows machine and the rest of the project was built on Linux.
Copy the whole folder `final_vlsi/Part3_Verilog_FPGA/vivado_boolean_board` to Windows, for example to
`C:\vlsi\vivado_boolean_board`. Use a path without spaces, because Vivado's Tcl breaks on spaces.
Open Claude Code in that folder and paste the prompt below as one message.

Before you start:
- Install Vivado 2025.2 (ML Standard, Spartan-7 device support, cable drivers ticked) under `C:\Xilinx`.
- Plug the Boolean board into the **PROG/UART** micro-USB port.
- Set jumper J15 to USB and J13 to PROM. Switch the board on.

---

## Prompt to paste into Claude Code (Windows)

```text
You are helping me finish Part III Q2 (FPGA implementation) of my VLSI course project.
This folder contains everything needed: Verilog sources (cla4.v, simd8.v, reg_cla4.v, fpga_top.v,
boolean_top.v), testbenches (tb_boolean_top.v, tb_cla4.v, tb_simd8.v, base8.v), the constraints file
boolean_top.xdc (Boolean board, part xc7s50csga324-1), and two Vivado batch scripts:
build_boolean.tcl (project -> behavioural sim -> synthesis -> implementation -> post-implementation
timing sim -> bitstream, writes report_utilization.txt, report_timing.txt, report_io.txt,
sim_behavioral.log, sim_timing.log, boolean_top.bit) and program_boolean.tcl (programs the board
over USB). docs_Boolean_Board_and_Vivado.pdf is the professor's guide for this board.

Do the following, in order, and do not change the logic of the Verilog designs:

1. Find the Vivado 2025.2 install (normally C:\Xilinx\Vivado\2025.2 or C:\Xilinx\2025.2\Vivado).
   Use its bin\vivado.bat. Print the version with `vivado.bat -version`.
2. Before running anything, check that the current folder path has no spaces. If it does,
   stop and tell me.
3. Run the build in batch mode from this folder:
       <path-to>\vivado.bat -mode batch -source build_boolean.tcl -log build.log -journal build.jou
   This takes several minutes. Wait for it to finish.
4. If Vivado reports an error, read build.log, fix the cause (Tcl script, constraints or file
   lists only, never the adder logic), and run step 3 again. Typical issues: the xsim
   runtime property name, the post-implementation timing simulation needing
   `-type timing` support, or log paths under vivado_boolean\boolean_cla.sim. If
   post-implementation timing simulation is not supported by this Vivado version in batch mode,
   keep everything else and tell me exactly what failed.
5. When it succeeds, check and report to me:
   - sim_behavioral.log and sim_timing.log: the lines with "checks" and "errors"
     (I expect "BOOLEAN_TOP test: 49 checks, 0 errors").
   - report_timing.txt: WNS, TNS, WHS and THS, and whether all timing constraints are met.
   - report_utilization.txt: Slice LUTs, Slice Registers, Bonded IOB and BUFG counts.
   - report_io.txt: confirm that clk is on F14, sw[0] on V2, led[0] on G1, and pmod pins as in
     boolean_top.xdc.
   - That boolean_top.bit exists.
6. Also produce these extra outputs for my report, using Vivado batch Tcl (write a small extra Tcl
   script, e.g. extras.tcl, that opens vivado_boolean\boolean_cla.xpr):
   - open_run synth_1, then report_utilization -hierarchical -file report_utilization_hier.txt
   - open_run impl_1, then report_power -file report_power.txt
   - open_run impl_1, then report_drc -file report_drc.txt
   - Try `write_schematic -format pdf -orientation landscape rtl_schematic.pdf` after
     `synth_design -rtl -top boolean_top -part xc7s50csga324-1` (open elaborated design). If
     write_schematic is not available in batch mode, skip it and tell me.
7. Ask me before programming. When I say the board is connected, run:
       <path-to>\vivado.bat -mode batch -source program_boolean.tcl -log program.log
   and confirm "PROGRAMMED: xc7s50..." in the output. If the hardware target is not found, check
   the cable driver installation (C:\Xilinx\...\data\xicom\cable_drivers\nt64\install_drivers*)
   and tell me what to do; do not run driver installers without asking me.
8. Finally, create a folder named vivado_results and copy into it: build.log,
   report_utilization.txt, report_utilization_hier.txt, report_timing.txt, report_io.txt,
   report_power.txt, report_drc.txt, sim_behavioral.log, sim_timing.log, boolean_top.bit,
   program.log, and rtl_schematic.pdf if it was made. Then zip it as vivado_results.zip and give
   me a short summary table of all the numbers from step 5 and step 6.

Board control map (for my hardware tests, no action needed from you):
sw[3:0]=a, sw[7:4]=b, sw[8]=cin, sw[14]=SIMD_MODE, sw[15]=auto(1)/manual(0), btn[0]=reset.
led[4:0]=Part I {cout,sum}; led[15:8]=Part II sum8, led[7]=cout8, led[6]=cout_lo, led[5]=mode.
PmodA pin1 = divided clock 6.25 MHz, pin2 = trigger, pins 3,4,7,8 = Part I sum[0..3],
pin9 = Part I cout, pin10 = cout_lo; PmodB pins 1-4 = sum8[0..3], pins 7-10 = sum8[4..7];
pins 5/11 GND, 6/12 3V3.
```

---

## After it finishes

1. Do the four hardware scenarios and take photos or scope captures:
   - (a) Manual mode (sw15 = 0): set a, b and cin on the switches and photograph the LEDs, for example 1111 + 0001 + 0 and 0111 + 1000 + 1.
   - (b) Part I in auto mode (sw15 = 1): scope PmodA pin 2 (trigger) together with pins 3/4/7/8/9.
   - (c) Part II, mode 0 (sw14 = 0): scope PmodB pins and PmodA pin 10.
   - (d) Part II, mode 1 (sw14 = 1): same probes. The upper nibble no longer receives the lower carry.
2. Bring `vivado_results.zip` and the photos back to the Linux machine (or send them to me in the
   chat). Then Section 17 of the final report can be updated with the real numbers and captures.
