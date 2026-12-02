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

load tb_gate.raw
Loading raw data file ("tb_gate.raw") ...
done.
Title:  carry gating cell test
Name: Transient Analysis
Date: Wed Dec  2 11:31:03  2026

Here are the vectors currently active:

Title: carry gating cell test
Name: tran1 (Transient Analysis)
Date: Wed Dec  2 11:31:03  2026

    i(vc4)              : current, real, 16050 long
    i(vdd)              : current, real, 16050 long
    i(vmode)            : current, real, 16050 long
    time                : time, real, 16050 long [default scale]
    v(c4)               : voltage, real, 16050 long
    v(cin1)             : voltage, real, 16050 long
    v(mode)             : voltage, real, 16050 long
    v(vdd)              : voltage, real, 16050 long
    v(xg.inv_0/y)       : voltage, real, 16050 long
    v(xg.inv_1/a1)      : voltage, real, 16050 long
    v(xg.nand2_0/a_14_18#): voltage, real, 16050 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT4_P2_Q2_gate_post
ngspice 113 -> plot v(mode)+4 v(c4)+2 v(cin1)
ngspice 114 -> 