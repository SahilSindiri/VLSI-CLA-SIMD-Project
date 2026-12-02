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
Title:  dual-rail carry gating cell
Name: Transient Analysis
Date: Mon Nov 30 16:18:01  2026

Here are the vectors currently active:

Title: dual-rail carry gating cell
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 16:18:01  2026

    i(vc4f)             : current, real, 8050 long
    i(vc4t)             : current, real, 8050 long
    i(vdd)              : current, real, 8050 long
    i(vmode)            : current, real, 8050 long
    time                : time, real, 8050 long [default scale]
    v(c4f)              : voltage, real, 8050 long
    v(c4t)              : voltage, real, 8050 long
    v(cin1f)            : voltage, real, 8050 long
    v(cin1t)            : voltage, real, 8050 long
    v(mode)             : voltage, real, 8050 long
    v(vdd)              : voltage, real, 8050 long
    v(xg.inv_0/y)       : voltage, real, 8050 long
    v(xg.inv_1/a1)      : voltage, real, 8050 long
    v(xg.nand2_0/a_14_18#): voltage, real, 8050 long
    v(xg.nor2_0/a_24_84#): voltage, real, 8050 long
    v(xg.nor2_0/y)      : voltage, real, 8050 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P2_Q2_gate_post
ngspice 113 -> plot v(mode)+8 v(c4t)+6 v(c4f)+4 v(cin1t)+2 v(cin1f)
ngspice 114 -> 