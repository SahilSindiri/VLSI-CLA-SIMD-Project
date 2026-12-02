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

load tb_top_P1_Q6_full_pre.raw
Loading raw data file ("tb_top_P1_Q6_full_pre.raw") ...
done.
Title:  top_p1_q6_full_pre registered cla adder
Name: Transient Analysis
Date: Thu Nov 12 15:48:24  2026

Here are the vectors currently active:

Title: top_p1_q6_full_pre registered cla adder
Name: tran1 (Transient Analysis)
Date: Thu Nov 12 15:48:24  2026

    i(va0)              : current, real, 48146 long
    i(va1)              : current, real, 48146 long
    i(va2)              : current, real, 48146 long
    i(va3)              : current, real, 48146 long
    i(vb0)              : current, real, 48146 long
    i(vb1)              : current, real, 48146 long
    i(vb2)              : current, real, 48146 long
    i(vb3)              : current, real, 48146 long
    i(vcin)             : current, real, 48146 long
    i(vclk)             : current, real, 48146 long
    i(vdd)              : current, real, 48146 long
    time                : time, real, 48146 long [default scale]
    v(a0)               : voltage, real, 48146 long
    v(a1)               : voltage, real, 48146 long
    v(a2)               : voltage, real, 48146 long
    v(a3)               : voltage, real, 48146 long
    v(b0)               : voltage, real, 48146 long
    v(b1)               : voltage, real, 48146 long
    v(b2)               : voltage, real, 48146 long
    v(b3)               : voltage, real, 48146 long
    v(cin)              : voltage, real, 48146 long
    v(clk)              : voltage, real, 48146 long
    v(cq4)              : voltage, real, 48146 long
    v(sq0)              : voltage, real, 48146 long
    v(sq1)              : voltage, real, 48146 long
    v(sq2)              : voltage, real, 48146 long
    v(sq3)              : voltage, real, 48146 long
    v(vdd)              : voltage, real, 48146 long
    v(xtop.c4)          : voltage, real, 48146 long
    v(xtop.cqb4)        : voltage, real, 48146 long
    v(xtop.lo0)         : voltage, real, 48146 long
    v(xtop.lo1)         : voltage, real, 48146 long
    v(xtop.lo2)         : voltage, real, 48146 long
    v(xtop.lo3)         : voltage, real, 48146 long
    v(xtop.ra0)         : voltage, real, 48146 long
    v(xtop.ra1)         : voltage, real, 48146 long
    v(xtop.ra2)         : voltage, real, 48146 long
    v(xtop.ra3)         : voltage, real, 48146 long
    v(xtop.rab0)        : voltage, real, 48146 long
    v(xtop.rab1)        : voltage, real, 48146 long
    v(xtop.rab2)        : voltage, real, 48146 long
    v(xtop.rab3)        : voltage, real, 48146 long
    v(xtop.rb0)         : voltage, real, 48146 long
    v(xtop.rb1)         : voltage, real, 48146 long
    v(xtop.rb2)         : voltage, real, 48146 long
    v(xtop.rb3)         : voltage, real, 48146 long
    v(xtop.rbb0)        : voltage, real, 48146 long
    v(xtop.rbb1)        : voltage, real, 48146 long
    v(xtop.rbb2)        : voltage, real, 48146 long
    v(xtop.rbb3)        : voltage, real, 48146 long
    v(xtop.rc0)         : voltage, real, 48146 long
    v(xtop.rcb0)        : voltage, real, 48146 long
    v(xtop.s0)          : voltage, real, 48146 long
    v(xtop.s1)          : voltage, real, 48146 long
    v(xtop.s2)          : voltage, real, 48146 long
    v(xtop.s3)          : voltage, real, 48146 long
    v(xtop.sqb0)        : voltage, real, 48146 long
    v(xtop.sqb1)        : voltage, real, 48146 long
    v(xtop.sqb2)        : voltage, real, 48146 long
    v(xtop.sqb3)        : voltage, real, 48146 long
    v(xtop.xad.c1)      : voltage, real, 48146 long
    v(xtop.xad.c2)      : voltage, real, 48146 long
    v(xtop.xad.c3)      : voltage, real, 48146 long
    v(xtop.xad.g0)      : voltage, real, 48146 long
    v(xtop.xad.g1)      : voltage, real, 48146 long
    v(xtop.xad.g2)      : voltage, real, 48146 long
    v(xtop.xad.g3)      : voltage, real, 48146 long
    v(xtop.xad.gb0)     : voltage, real, 48146 long
    v(xtop.xad.gb1)     : voltage, real, 48146 long
    v(xtop.xad.gb2)     : voltage, real, 48146 long
    v(xtop.xad.gb3)     : voltage, real, 48146 long
    v(xtop.xad.p0)      : voltage, real, 48146 long
    v(xtop.xad.p1)      : voltage, real, 48146 long
    v(xtop.xad.p2)      : voltage, real, 48146 long
    v(xtop.xad.p3)      : voltage, real, 48146 long
    v(xtop.xad.xcl.t10) : voltage, real, 48146 long
    v(xtop.xad.xcl.t20) : voltage, real, 48146 long
    v(xtop.xad.xcl.t21) : voltage, real, 48146 long
    v(xtop.xad.xcl.t30) : voltage, real, 48146 long
    v(xtop.xad.xcl.t31) : voltage, real, 48146 long
    v(xtop.xad.xcl.t32) : voltage, real, 48146 long
    v(xtop.xad.xcl.t40) : voltage, real, 48146 long
    v(xtop.xad.xcl.t41) : voltage, real, 48146 long
    v(xtop.xad.xcl.t42) : voltage, real, 48146 long
    v(xtop.xad.xcl.t43) : voltage, real, 48146 long
    v(xtop.xad.xcl.xo1.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xo2.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xo2.ns2): voltage, real, 48146 long
    v(xtop.xad.xcl.xo3.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xo3.ns2): voltage, real, 48146 long
    v(xtop.xad.xcl.xo3.ns3): voltage, real, 48146 long
    v(xtop.xad.xcl.xo4.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xo4.ns2): voltage, real, 48146 long
    v(xtop.xad.xcl.xo4.ns3): voltage, real, 48146 long
    v(xtop.xad.xcl.xo4.ns4): voltage, real, 48146 long
    v(xtop.xad.xcl.xt10.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xt20.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xt20.ns2): voltage, real, 48146 long
    v(xtop.xad.xcl.xt21.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xt30.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xt30.ns2): voltage, real, 48146 long
    v(xtop.xad.xcl.xt30.ns3): voltage, real, 48146 long
    v(xtop.xad.xcl.xt31.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xt31.ns2): voltage, real, 48146 long
    v(xtop.xad.xcl.xt32.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xt40.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xt40.ns2): voltage, real, 48146 long
    v(xtop.xad.xcl.xt40.ns3): voltage, real, 48146 long
    v(xtop.xad.xcl.xt40.ns4): voltage, real, 48146 long
    v(xtop.xad.xcl.xt41.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xt41.ns2): voltage, real, 48146 long
    v(xtop.xad.xcl.xt41.ns3): voltage, real, 48146 long
    v(xtop.xad.xcl.xt42.ns1): voltage, real, 48146 long
    v(xtop.xad.xcl.xt42.ns2): voltage, real, 48146 long
    v(xtop.xad.xcl.xt43.ns1): voltage, real, 48146 long
    v(xtop.xad.xpg.xb0.an): voltage, real, 48146 long
    v(xtop.xad.xpg.xb0.bn): voltage, real, 48146 long
    v(xtop.xad.xpg.xb0.xn.ns1): voltage, real, 48146 long
    v(xtop.xad.xpg.xb0.xx.nn1): voltage, real, 48146 long
    v(xtop.xad.xpg.xb0.xx.nn2): voltage, real, 48146 long
    v(xtop.xad.xpg.xb0.xx.px): voltage, real, 48146 long
    v(xtop.xad.xpg.xb1.an): voltage, real, 48146 long
    v(xtop.xad.xpg.xb1.bn): voltage, real, 48146 long
    v(xtop.xad.xpg.xb1.xn.ns1): voltage, real, 48146 long
    v(xtop.xad.xpg.xb1.xx.nn1): voltage, real, 48146 long
    v(xtop.xad.xpg.xb1.xx.nn2): voltage, real, 48146 long
    v(xtop.xad.xpg.xb1.xx.px): voltage, real, 48146 long
    v(xtop.xad.xpg.xb2.an): voltage, real, 48146 long
    v(xtop.xad.xpg.xb2.bn): voltage, real, 48146 long
    v(xtop.xad.xpg.xb2.xn.ns1): voltage, real, 48146 long
    v(xtop.xad.xpg.xb2.xx.nn1): voltage, real, 48146 long
    v(xtop.xad.xpg.xb2.xx.nn2): voltage, real, 48146 long
    v(xtop.xad.xpg.xb2.xx.px): voltage, real, 48146 long
    v(xtop.xad.xpg.xb3.an): voltage, real, 48146 long
    v(xtop.xad.xpg.xb3.bn): voltage, real, 48146 long
    v(xtop.xad.xpg.xb3.xn.ns1): voltage, real, 48146 long
    v(xtop.xad.xpg.xb3.xx.nn1): voltage, real, 48146 long
    v(xtop.xad.xpg.xb3.xx.nn2): voltage, real, 48146 long
    v(xtop.xad.xpg.xb3.xx.px): voltage, real, 48146 long
    v(xtop.xad.xsm.xx0.an): voltage, real, 48146 long
    v(xtop.xad.xsm.xx0.bn): voltage, real, 48146 long
    v(xtop.xad.xsm.xx0.xx.nn1): voltage, real, 48146 long
    v(xtop.xad.xsm.xx0.xx.nn2): voltage, real, 48146 long
    v(xtop.xad.xsm.xx0.xx.px): voltage, real, 48146 long
    v(xtop.xad.xsm.xx1.an): voltage, real, 48146 long
    v(xtop.xad.xsm.xx1.bn): voltage, real, 48146 long
    v(xtop.xad.xsm.xx1.xx.nn1): voltage, real, 48146 long
    v(xtop.xad.xsm.xx1.xx.nn2): voltage, real, 48146 long
    v(xtop.xad.xsm.xx1.xx.px): voltage, real, 48146 long
    v(xtop.xad.xsm.xx2.an): voltage, real, 48146 long
    v(xtop.xad.xsm.xx2.bn): voltage, real, 48146 long
    v(xtop.xad.xsm.xx2.xx.nn1): voltage, real, 48146 long
    v(xtop.xad.xsm.xx2.xx.nn2): voltage, real, 48146 long
    v(xtop.xad.xsm.xx2.xx.px): voltage, real, 48146 long
    v(xtop.xad.xsm.xx3.an): voltage, real, 48146 long
    v(xtop.xad.xsm.xx3.bn): voltage, real, 48146 long
    v(xtop.xad.xsm.xx3.xx.nn1): voltage, real, 48146 long
    v(xtop.xad.xsm.xx3.xx.nn2): voltage, real, 48146 long
    v(xtop.xad.xsm.xx3.xx.px): voltage, real, 48146 long
    v(xtop.xfa0.n1)     : voltage, real, 48146 long
    v(xtop.xfa0.n2)     : voltage, real, 48146 long
    v(xtop.xfa0.n3)     : voltage, real, 48146 long
    v(xtop.xfa0.n4)     : voltage, real, 48146 long
    v(xtop.xfa0.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfa0.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfa0.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfa0.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfa0.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfa0.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfa0.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfa1.n1)     : voltage, real, 48146 long
    v(xtop.xfa1.n2)     : voltage, real, 48146 long
    v(xtop.xfa1.n3)     : voltage, real, 48146 long
    v(xtop.xfa1.n4)     : voltage, real, 48146 long
    v(xtop.xfa1.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfa1.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfa1.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfa1.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfa1.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfa1.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfa1.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfa2.n1)     : voltage, real, 48146 long
    v(xtop.xfa2.n2)     : voltage, real, 48146 long
    v(xtop.xfa2.n3)     : voltage, real, 48146 long
    v(xtop.xfa2.n4)     : voltage, real, 48146 long
    v(xtop.xfa2.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfa2.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfa2.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfa2.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfa2.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfa2.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfa2.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfa3.n1)     : voltage, real, 48146 long
    v(xtop.xfa3.n2)     : voltage, real, 48146 long
    v(xtop.xfa3.n3)     : voltage, real, 48146 long
    v(xtop.xfa3.n4)     : voltage, real, 48146 long
    v(xtop.xfa3.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfa3.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfa3.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfa3.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfa3.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfa3.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfa3.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfb0.n1)     : voltage, real, 48146 long
    v(xtop.xfb0.n2)     : voltage, real, 48146 long
    v(xtop.xfb0.n3)     : voltage, real, 48146 long
    v(xtop.xfb0.n4)     : voltage, real, 48146 long
    v(xtop.xfb0.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfb0.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfb0.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfb0.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfb0.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfb0.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfb0.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfb1.n1)     : voltage, real, 48146 long
    v(xtop.xfb1.n2)     : voltage, real, 48146 long
    v(xtop.xfb1.n3)     : voltage, real, 48146 long
    v(xtop.xfb1.n4)     : voltage, real, 48146 long
    v(xtop.xfb1.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfb1.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfb1.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfb1.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfb1.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfb1.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfb1.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfb2.n1)     : voltage, real, 48146 long
    v(xtop.xfb2.n2)     : voltage, real, 48146 long
    v(xtop.xfb2.n3)     : voltage, real, 48146 long
    v(xtop.xfb2.n4)     : voltage, real, 48146 long
    v(xtop.xfb2.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfb2.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfb2.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfb2.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfb2.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfb2.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfb2.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfb3.n1)     : voltage, real, 48146 long
    v(xtop.xfb3.n2)     : voltage, real, 48146 long
    v(xtop.xfb3.n3)     : voltage, real, 48146 long
    v(xtop.xfb3.n4)     : voltage, real, 48146 long
    v(xtop.xfb3.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfb3.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfb3.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfb3.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfb3.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfb3.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfb3.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfc.n1)      : voltage, real, 48146 long
    v(xtop.xfc.n2)      : voltage, real, 48146 long
    v(xtop.xfc.n3)      : voltage, real, 48146 long
    v(xtop.xfc.n4)      : voltage, real, 48146 long
    v(xtop.xfc.xg1.ns1) : voltage, real, 48146 long
    v(xtop.xfc.xg2.ns1) : voltage, real, 48146 long
    v(xtop.xfc.xg3.ns1) : voltage, real, 48146 long
    v(xtop.xfc.xg3.ns2) : voltage, real, 48146 long
    v(xtop.xfc.xg4.ns1) : voltage, real, 48146 long
    v(xtop.xfc.xg5.ns1) : voltage, real, 48146 long
    v(xtop.xfc.xg6.ns1) : voltage, real, 48146 long
    v(xtop.xfci.n1)     : voltage, real, 48146 long
    v(xtop.xfci.n2)     : voltage, real, 48146 long
    v(xtop.xfci.n3)     : voltage, real, 48146 long
    v(xtop.xfci.n4)     : voltage, real, 48146 long
    v(xtop.xfci.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfci.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfci.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfci.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfci.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfci.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfci.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfs0.n1)     : voltage, real, 48146 long
    v(xtop.xfs0.n2)     : voltage, real, 48146 long
    v(xtop.xfs0.n3)     : voltage, real, 48146 long
    v(xtop.xfs0.n4)     : voltage, real, 48146 long
    v(xtop.xfs0.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfs0.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfs0.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfs0.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfs0.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfs0.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfs0.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfs1.n1)     : voltage, real, 48146 long
    v(xtop.xfs1.n2)     : voltage, real, 48146 long
    v(xtop.xfs1.n3)     : voltage, real, 48146 long
    v(xtop.xfs1.n4)     : voltage, real, 48146 long
    v(xtop.xfs1.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfs1.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfs1.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfs1.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfs1.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfs1.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfs1.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfs2.n1)     : voltage, real, 48146 long
    v(xtop.xfs2.n2)     : voltage, real, 48146 long
    v(xtop.xfs2.n3)     : voltage, real, 48146 long
    v(xtop.xfs2.n4)     : voltage, real, 48146 long
    v(xtop.xfs2.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfs2.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfs2.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfs2.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfs2.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfs2.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfs2.xg6.ns1): voltage, real, 48146 long
    v(xtop.xfs3.n1)     : voltage, real, 48146 long
    v(xtop.xfs3.n2)     : voltage, real, 48146 long
    v(xtop.xfs3.n3)     : voltage, real, 48146 long
    v(xtop.xfs3.n4)     : voltage, real, 48146 long
    v(xtop.xfs3.xg1.ns1): voltage, real, 48146 long
    v(xtop.xfs3.xg2.ns1): voltage, real, 48146 long
    v(xtop.xfs3.xg3.ns1): voltage, real, 48146 long
    v(xtop.xfs3.xg3.ns2): voltage, real, 48146 long
    v(xtop.xfs3.xg4.ns1): voltage, real, 48146 long
    v(xtop.xfs3.xg5.ns1): voltage, real, 48146 long
    v(xtop.xfs3.xg6.ns1): voltage, real, 48146 long
ngspice 111 -> set curplottitle=SahilSindiri_2025102065_P1_Q6_full_pre
ngspice 112 -> plot v(clk)+16 v(cin)+14 v(a3)+12 v(b3)+10 v(cq4)+8 v(sq3)+6 v<16 v(cin)+14 v(a3)+12 v(b3)+10 v(cq4)+8 v(sq3)+6 v(                         sq2)+4 v(sq1)+2 v(sq0)
ngspice 113 -> 