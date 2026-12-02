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

load tb_dff.raw
Loading raw data file ("tb_dff.raw") ...
done.
Title:  dff functional test
Name: Transient Analysis
Date: Wed Dec  2 11:28:18  2026

Here are the vectors currently active:

Title: dff functional test
Name: tran1 (Transient Analysis)
Date: Wed Dec  2 11:28:18  2026

    i(vclk)             : current, real, 36146 long
    i(vd)               : current, real, 36146 long
    i(vdd)              : current, real, 36146 long
    time                : time, real, 36146 long [default scale]
    v(clk)              : voltage, real, 36146 long
    v(d)                : voltage, real, 36146 long
    v(q)                : voltage, real, 36146 long
    v(qb)               : voltage, real, 36146 long
    v(vdd)              : voltage, real, 36146 long
    v(x1.x)             : voltage, real, 36146 long
    v(x1.xs1.ps1)       : voltage, real, 36146 long
    v(x1.xs2.ns1)       : voltage, real, 36146 long
    v(x1.xs3.ns1)       : voltage, real, 36146 long
    v(x1.y)             : voltage, real, 36146 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT4_P1_Q3_DFF
ngspice 113 -> plot v(clk)+4 v(d)+2 v(q)
ngspice 114 -> 