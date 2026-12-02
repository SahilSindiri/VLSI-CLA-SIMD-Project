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
Date: Thu Nov 12 15:34:58  2026

Here are the vectors currently active:

Title: dff functional test
Name: tran1 (Transient Analysis)
Date: Thu Nov 12 15:34:58  2026

    i(vclk)             : current, real, 36146 long
    i(vd)               : current, real, 36146 long
    i(vdd)              : current, real, 36146 long
    time                : time, real, 36146 long [default scale]
    v(clk)              : voltage, real, 36146 long
    v(d)                : voltage, real, 36146 long
    v(q)                : voltage, real, 36146 long
    v(qb)               : voltage, real, 36146 long
    v(vdd)              : voltage, real, 36146 long
    v(x1.n1)            : voltage, real, 36146 long
    v(x1.n2)            : voltage, real, 36146 long
    v(x1.n3)            : voltage, real, 36146 long
    v(x1.n4)            : voltage, real, 36146 long
    v(x1.xg1.ns1)       : voltage, real, 36146 long
    v(x1.xg2.ns1)       : voltage, real, 36146 long
    v(x1.xg3.ns1)       : voltage, real, 36146 long
    v(x1.xg3.ns2)       : voltage, real, 36146 long
    v(x1.xg4.ns1)       : voltage, real, 36146 long
    v(x1.xg5.ns1)       : voltage, real, 36146 long
    v(x1.xg6.ns1)       : voltage, real, 36146 long
ngspice 111 -> set curplottitle=SahilSindiri_2025102065_P1_Q3_DFF
ngspice 112 -> plot v(clk)+4 v(d)+2 v(q)
ngspice 113 -> 