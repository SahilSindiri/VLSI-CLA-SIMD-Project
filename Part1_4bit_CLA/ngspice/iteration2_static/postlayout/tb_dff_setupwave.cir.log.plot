******
** ngspice-45.2 : Circuit level simulation program
** Compiled with KLU Direct Linear Solver
** The U. C. Berkeley CAD Group
** Copyright 1985-1994, Regents of the University of California.
** Copyright 2001-2025, The ngspice team.
** Please get your ngspice manual from https://ngspice.sourceforge.io/docs.html
** Please file your bug-reports at http://ngspice.sourceforge.net/bugrep.html
** Creation Date: Fri Sep 12 11:58:13 UTC 2025
******

Note: No compatibility mode selected!


Circuit: viewer

load tb_dff_setupwave.raw
Loading raw data file ("tb_dff_setupwave.raw") ...
done.
Title:  dff setup waveforms
Name: Transient Analysis
Date: Thu Nov 12 15:43:10  2026

Here are the vectors currently active:

Title: dff setup waveforms
Name: tran1 (Transient Analysis)
Date: Thu Nov 12 15:43:10  2026

    i(vclk)             : current, real, 8044 long
    i(vd)               : current, real, 8044 long
    i(vd2)              : current, real, 8044 long
    i(vd3)              : current, real, 8044 long
    i(vdd)              : current, real, 8044 long
    time                : time, real, 8044 long [default scale]
    v(clk)              : voltage, real, 8044 long
    v(d)                : voltage, real, 8044 long
    v(d2)               : voltage, real, 8044 long
    v(d3)               : voltage, real, 8044 long
    v(q)                : voltage, real, 8044 long
    v(q2)               : voltage, real, 8044 long
    v(q3)               : voltage, real, 8044 long
    v(qb)               : voltage, real, 8044 long
    v(qb2)              : voltage, real, 8044 long
    v(qb3)              : voltage, real, 8044 long
    v(vdd)              : voltage, real, 8044 long
    v(x1.nand2_0/a_14_18#): voltage, real, 8044 long
    v(x1.nand2_0/y)     : voltage, real, 8044 long
    v(x1.nand2_1/a_14_18#): voltage, real, 8044 long
    v(x1.nand2_1/y)     : voltage, real, 8044 long
    v(x1.nand2_2/a_14_18#): voltage, real, 8044 long
    v(x1.nand2_2/y)     : voltage, real, 8044 long
    v(x1.nand2_3/a_14_18#): voltage, real, 8044 long
    v(x1.nand2_4/a_14_18#): voltage, real, 8044 long
    v(x1.nand3_0/a_14_18#): voltage, real, 8044 long
    v(x1.nand3_0/a_24_18#): voltage, real, 8044 long
    v(x1.nand3_0/y)     : voltage, real, 8044 long
    v(x2.nand2_0/a_14_18#): voltage, real, 8044 long
    v(x2.nand2_0/y)     : voltage, real, 8044 long
    v(x2.nand2_1/a_14_18#): voltage, real, 8044 long
    v(x2.nand2_1/y)     : voltage, real, 8044 long
    v(x2.nand2_2/a_14_18#): voltage, real, 8044 long
    v(x2.nand2_2/y)     : voltage, real, 8044 long
    v(x2.nand2_3/a_14_18#): voltage, real, 8044 long
    v(x2.nand2_4/a_14_18#): voltage, real, 8044 long
    v(x2.nand3_0/a_14_18#): voltage, real, 8044 long
    v(x2.nand3_0/a_24_18#): voltage, real, 8044 long
    v(x2.nand3_0/y)     : voltage, real, 8044 long
    v(x3.nand2_0/a_14_18#): voltage, real, 8044 long
    v(x3.nand2_0/y)     : voltage, real, 8044 long
    v(x3.nand2_1/a_14_18#): voltage, real, 8044 long
    v(x3.nand2_1/y)     : voltage, real, 8044 long
    v(x3.nand2_2/a_14_18#): voltage, real, 8044 long
    v(x3.nand2_2/y)     : voltage, real, 8044 long
    v(x3.nand2_3/a_14_18#): voltage, real, 8044 long
    v(x3.nand2_4/a_14_18#): voltage, real, 8044 long
    v(x3.nand3_0/a_14_18#): voltage, real, 8044 long
    v(x3.nand3_0/a_24_18#): voltage, real, 8044 long
    v(x3.nand3_0/y)     : voltage, real, 8044 long
ngspice 111 -> set curplottitle=SahilSindiri_2025102065_P1_Q5_DFF_setup_wave_<itle=SahilSindiri_2025102065_P1_Q5_DFF_setup_wave_p                         ost
ngspice 112 -> plot v(clk)+12 v(d)+10 v(q)+8 v(d2)+6 v(q2)+4 v(d3)+2 v(q3) xl<12 v(d)+10 v(q)+8 v(d2)+6 v(q2)+4 v(d3)+2 v(q3) xli                         mit 5.5n 7n
ngspice 113 -> 