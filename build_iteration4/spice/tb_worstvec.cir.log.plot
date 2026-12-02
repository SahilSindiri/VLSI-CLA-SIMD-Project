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

load tb_worstvec.raw
Loading raw data file ("tb_worstvec.raw") ...
done.
Title:  cla worst vector
Name: Transient Analysis
Date: Wed Dec  2 11:35:20  2026

Here are the vectors currently active:

Title: cla worst vector
Name: tran1 (Transient Analysis)
Date: Wed Dec  2 11:35:20  2026

    i(va0)              : current, real, 6020 long
    i(va1)              : current, real, 6020 long
    i(va2)              : current, real, 6020 long
    i(va3)              : current, real, 6020 long
    i(vb0)              : current, real, 6020 long
    i(vb1)              : current, real, 6020 long
    i(vb2)              : current, real, 6020 long
    i(vb3)              : current, real, 6020 long
    i(vc0)              : current, real, 6020 long
    i(vdd)              : current, real, 6020 long
    time                : time, real, 6020 long [default scale]
    v(a0)               : voltage, real, 6020 long
    v(a1)               : voltage, real, 6020 long
    v(a2)               : voltage, real, 6020 long
    v(a3)               : voltage, real, 6020 long
    v(b0)               : voltage, real, 6020 long
    v(b1)               : voltage, real, 6020 long
    v(b2)               : voltage, real, 6020 long
    v(b3)               : voltage, real, 6020 long
    v(c0)               : voltage, real, 6020 long
    v(c4)               : voltage, real, 6020 long
    v(s0)               : voltage, real, 6020 long
    v(s1)               : voltage, real, 6020 long
    v(s2)               : voltage, real, 6020 long
    v(s3)               : voltage, real, 6020 long
    v(vdd)              : voltage, real, 6020 long
    v(xadd.lo0)         : voltage, real, 6020 long
    v(xadd.lo1)         : voltage, real, 6020 long
    v(xadd.lo2)         : voltage, real, 6020 long
    v(xadd.lo3)         : voltage, real, 6020 long
    v(xadd.xad.c1)      : voltage, real, 6020 long
    v(xadd.xad.c2)      : voltage, real, 6020 long
    v(xadd.xad.c3)      : voltage, real, 6020 long
    v(xadd.xad.g0)      : voltage, real, 6020 long
    v(xadd.xad.g1)      : voltage, real, 6020 long
    v(xadd.xad.g2)      : voltage, real, 6020 long
    v(xadd.xad.g3)      : voltage, real, 6020 long
    v(xadd.xad.gb0)     : voltage, real, 6020 long
    v(xadd.xad.gb1)     : voltage, real, 6020 long
    v(xadd.xad.gb2)     : voltage, real, 6020 long
    v(xadd.xad.gb3)     : voltage, real, 6020 long
    v(xadd.xad.p0)      : voltage, real, 6020 long
    v(xadd.xad.p1)      : voltage, real, 6020 long
    v(xadd.xad.p2)      : voltage, real, 6020 long
    v(xadd.xad.p3)      : voltage, real, 6020 long
    v(xadd.xad.xcl.t10) : voltage, real, 6020 long
    v(xadd.xad.xcl.t20) : voltage, real, 6020 long
    v(xadd.xad.xcl.t21) : voltage, real, 6020 long
    v(xadd.xad.xcl.t30) : voltage, real, 6020 long
    v(xadd.xad.xcl.t31) : voltage, real, 6020 long
    v(xadd.xad.xcl.t32) : voltage, real, 6020 long
    v(xadd.xad.xcl.t40) : voltage, real, 6020 long
    v(xadd.xad.xcl.t41) : voltage, real, 6020 long
    v(xadd.xad.xcl.t42) : voltage, real, 6020 long
    v(xadd.xad.xcl.t43) : voltage, real, 6020 long
    v(xadd.xad.xcl.xo1.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xo2.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xo2.ns2): voltage, real, 6020 long
    v(xadd.xad.xcl.xo3.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xo3.ns2): voltage, real, 6020 long
    v(xadd.xad.xcl.xo3.ns3): voltage, real, 6020 long
    v(xadd.xad.xcl.xo4.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xo4.ns2): voltage, real, 6020 long
    v(xadd.xad.xcl.xo4.ns3): voltage, real, 6020 long
    v(xadd.xad.xcl.xo4.ns4): voltage, real, 6020 long
    v(xadd.xad.xcl.xt10.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xt20.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xt20.ns2): voltage, real, 6020 long
    v(xadd.xad.xcl.xt21.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xt30.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xt30.ns2): voltage, real, 6020 long
    v(xadd.xad.xcl.xt30.ns3): voltage, real, 6020 long
    v(xadd.xad.xcl.xt31.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xt31.ns2): voltage, real, 6020 long
    v(xadd.xad.xcl.xt32.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xt40.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xt40.ns2): voltage, real, 6020 long
    v(xadd.xad.xcl.xt40.ns3): voltage, real, 6020 long
    v(xadd.xad.xcl.xt40.ns4): voltage, real, 6020 long
    v(xadd.xad.xcl.xt41.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xt41.ns2): voltage, real, 6020 long
    v(xadd.xad.xcl.xt41.ns3): voltage, real, 6020 long
    v(xadd.xad.xcl.xt42.ns1): voltage, real, 6020 long
    v(xadd.xad.xcl.xt42.ns2): voltage, real, 6020 long
    v(xadd.xad.xcl.xt43.ns1): voltage, real, 6020 long
    v(xadd.xad.xpg.xb0.an): voltage, real, 6020 long
    v(xadd.xad.xpg.xb0.bn): voltage, real, 6020 long
    v(xadd.xad.xpg.xb0.xn.ns1): voltage, real, 6020 long
    v(xadd.xad.xpg.xb0.xx.nn1): voltage, real, 6020 long
    v(xadd.xad.xpg.xb0.xx.nn2): voltage, real, 6020 long
    v(xadd.xad.xpg.xb0.xx.px): voltage, real, 6020 long
    v(xadd.xad.xpg.xb1.an): voltage, real, 6020 long
    v(xadd.xad.xpg.xb1.bn): voltage, real, 6020 long
    v(xadd.xad.xpg.xb1.xn.ns1): voltage, real, 6020 long
    v(xadd.xad.xpg.xb1.xx.nn1): voltage, real, 6020 long
    v(xadd.xad.xpg.xb1.xx.nn2): voltage, real, 6020 long
    v(xadd.xad.xpg.xb1.xx.px): voltage, real, 6020 long
    v(xadd.xad.xpg.xb2.an): voltage, real, 6020 long
    v(xadd.xad.xpg.xb2.bn): voltage, real, 6020 long
    v(xadd.xad.xpg.xb2.xn.ns1): voltage, real, 6020 long
    v(xadd.xad.xpg.xb2.xx.nn1): voltage, real, 6020 long
    v(xadd.xad.xpg.xb2.xx.nn2): voltage, real, 6020 long
    v(xadd.xad.xpg.xb2.xx.px): voltage, real, 6020 long
    v(xadd.xad.xpg.xb3.an): voltage, real, 6020 long
    v(xadd.xad.xpg.xb3.bn): voltage, real, 6020 long
    v(xadd.xad.xpg.xb3.xn.ns1): voltage, real, 6020 long
    v(xadd.xad.xpg.xb3.xx.nn1): voltage, real, 6020 long
    v(xadd.xad.xpg.xb3.xx.nn2): voltage, real, 6020 long
    v(xadd.xad.xpg.xb3.xx.px): voltage, real, 6020 long
    v(xadd.xad.xsm.xx0.an): voltage, real, 6020 long
    v(xadd.xad.xsm.xx0.bn): voltage, real, 6020 long
    v(xadd.xad.xsm.xx0.xx.nn1): voltage, real, 6020 long
    v(xadd.xad.xsm.xx0.xx.nn2): voltage, real, 6020 long
    v(xadd.xad.xsm.xx0.xx.px): voltage, real, 6020 long
    v(xadd.xad.xsm.xx1.an): voltage, real, 6020 long
    v(xadd.xad.xsm.xx1.bn): voltage, real, 6020 long
    v(xadd.xad.xsm.xx1.xx.nn1): voltage, real, 6020 long
    v(xadd.xad.xsm.xx1.xx.nn2): voltage, real, 6020 long
    v(xadd.xad.xsm.xx1.xx.px): voltage, real, 6020 long
    v(xadd.xad.xsm.xx2.an): voltage, real, 6020 long
    v(xadd.xad.xsm.xx2.bn): voltage, real, 6020 long
    v(xadd.xad.xsm.xx2.xx.nn1): voltage, real, 6020 long
    v(xadd.xad.xsm.xx2.xx.nn2): voltage, real, 6020 long
    v(xadd.xad.xsm.xx2.xx.px): voltage, real, 6020 long
    v(xadd.xad.xsm.xx3.an): voltage, real, 6020 long
    v(xadd.xad.xsm.xx3.bn): voltage, real, 6020 long
    v(xadd.xad.xsm.xx3.xx.nn1): voltage, real, 6020 long
    v(xadd.xad.xsm.xx3.xx.nn2): voltage, real, 6020 long
    v(xadd.xad.xsm.xx3.xx.px): voltage, real, 6020 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT4_P1_Q9_worstvec_pr<itle=SahilSindiri_2025102065_IT4_P1_Q9_worstvec_pre                         
ngspice 113 -> plot v(a3)+12 v(b3)+10 v(c4)+8 v(s3)+6 v(s2)+4 v(s1)+2 v(s0) x<2 v(b3)+10 v(c4)+8 v(s3)+6 v(s2)+4 v(s1)+2 v(s0) xl                         imit 1.5n 6n
ngspice 114 -> 