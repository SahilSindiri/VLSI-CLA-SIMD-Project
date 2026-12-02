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

load tb_pg_pre.raw
Loading raw data file ("tb_pg_pre.raw") ...
done.
Title:  pg_pre test
Name: Transient Analysis
Date: Wed Dec  2 11:28:18  2026

Here are the vectors currently active:

Title: pg_pre test
Name: tran1 (Transient Analysis)
Date: Wed Dec  2 11:28:18  2026

    i(va0)              : current, real, 16050 long
    i(va1)              : current, real, 16050 long
    i(va2)              : current, real, 16050 long
    i(va3)              : current, real, 16050 long
    i(vb0)              : current, real, 16050 long
    i(vb1)              : current, real, 16050 long
    i(vb2)              : current, real, 16050 long
    i(vb3)              : current, real, 16050 long
    i(vdd)              : current, real, 16050 long
    time                : time, real, 16050 long [default scale]
    v(a0)               : voltage, real, 16050 long
    v(a1)               : voltage, real, 16050 long
    v(a2)               : voltage, real, 16050 long
    v(a3)               : voltage, real, 16050 long
    v(b0)               : voltage, real, 16050 long
    v(b1)               : voltage, real, 16050 long
    v(b2)               : voltage, real, 16050 long
    v(b3)               : voltage, real, 16050 long
    v(g0)               : voltage, real, 16050 long
    v(g1)               : voltage, real, 16050 long
    v(g2)               : voltage, real, 16050 long
    v(g3)               : voltage, real, 16050 long
    v(gb0)              : voltage, real, 16050 long
    v(gb1)              : voltage, real, 16050 long
    v(gb2)              : voltage, real, 16050 long
    v(gb3)              : voltage, real, 16050 long
    v(p0)               : voltage, real, 16050 long
    v(p1)               : voltage, real, 16050 long
    v(p2)               : voltage, real, 16050 long
    v(p3)               : voltage, real, 16050 long
    v(vdd)              : voltage, real, 16050 long
    v(xpg.xb0.an)       : voltage, real, 16050 long
    v(xpg.xb0.bn)       : voltage, real, 16050 long
    v(xpg.xb0.xn.ns1)   : voltage, real, 16050 long
    v(xpg.xb0.xx.nn1)   : voltage, real, 16050 long
    v(xpg.xb0.xx.nn2)   : voltage, real, 16050 long
    v(xpg.xb0.xx.px)    : voltage, real, 16050 long
    v(xpg.xb1.an)       : voltage, real, 16050 long
    v(xpg.xb1.bn)       : voltage, real, 16050 long
    v(xpg.xb1.xn.ns1)   : voltage, real, 16050 long
    v(xpg.xb1.xx.nn1)   : voltage, real, 16050 long
    v(xpg.xb1.xx.nn2)   : voltage, real, 16050 long
    v(xpg.xb1.xx.px)    : voltage, real, 16050 long
    v(xpg.xb2.an)       : voltage, real, 16050 long
    v(xpg.xb2.bn)       : voltage, real, 16050 long
    v(xpg.xb2.xn.ns1)   : voltage, real, 16050 long
    v(xpg.xb2.xx.nn1)   : voltage, real, 16050 long
    v(xpg.xb2.xx.nn2)   : voltage, real, 16050 long
    v(xpg.xb2.xx.px)    : voltage, real, 16050 long
    v(xpg.xb3.an)       : voltage, real, 16050 long
    v(xpg.xb3.bn)       : voltage, real, 16050 long
    v(xpg.xb3.xn.ns1)   : voltage, real, 16050 long
    v(xpg.xb3.xx.nn1)   : voltage, real, 16050 long
    v(xpg.xb3.xx.nn2)   : voltage, real, 16050 long
    v(xpg.xb3.xx.px)    : voltage, real, 16050 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT4_P1_Q3_PG_bit0
ngspice 113 -> plot v(a0)+6 v(b0)+4 v(p0)+2 v(g0)
ngspice 114 -> set curplottitle=SahilSindiri_2025102065_IT4_P1_Q3_PG_all
ngspice 115 -> plot v(p3)+14 v(p2)+12 v(p1)+10 v(p0)+8 v(g3)+6 v(g2)+4 v(g1)+<4 v(p2)+12 v(p1)+10 v(p0)+8 v(g3)+6 v(g2)+4 v(g1)+2                          v(g0)
ngspice 116 -> 