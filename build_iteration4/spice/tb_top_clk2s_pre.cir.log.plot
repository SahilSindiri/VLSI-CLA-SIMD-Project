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

load tb_top_clk2s_pre.raw
Loading raw data file ("tb_top_clk2s_pre.raw") ...
done.
Title:  top_clk2s_pre registered cla adder
Name: Transient Analysis
Date: Wed Dec  2 11:47:12  2026

Here are the vectors currently active:

Title: top_clk2s_pre registered cla adder
Name: tran1 (Transient Analysis)
Date: Wed Dec  2 11:47:12  2026

    i(va0)              : current, real, 28086 long
    i(va1)              : current, real, 28086 long
    i(va2)              : current, real, 28086 long
    i(va3)              : current, real, 28086 long
    i(vb0)              : current, real, 28086 long
    i(vb1)              : current, real, 28086 long
    i(vb2)              : current, real, 28086 long
    i(vb3)              : current, real, 28086 long
    i(vcin)             : current, real, 28086 long
    i(vclk)             : current, real, 28086 long
    i(vdd)              : current, real, 28086 long
    time                : time, real, 28086 long [default scale]
    v(a0)               : voltage, real, 28086 long
    v(a1)               : voltage, real, 28086 long
    v(a2)               : voltage, real, 28086 long
    v(a3)               : voltage, real, 28086 long
    v(b0)               : voltage, real, 28086 long
    v(b1)               : voltage, real, 28086 long
    v(b2)               : voltage, real, 28086 long
    v(b3)               : voltage, real, 28086 long
    v(cin)              : voltage, real, 28086 long
    v(clk)              : voltage, real, 28086 long
    v(cq4)              : voltage, real, 28086 long
    v(sq0)              : voltage, real, 28086 long
    v(sq1)              : voltage, real, 28086 long
    v(sq2)              : voltage, real, 28086 long
    v(sq3)              : voltage, real, 28086 long
    v(vdd)              : voltage, real, 28086 long
    v(xtop.c4)          : voltage, real, 28086 long
    v(xtop.cqb4)        : voltage, real, 28086 long
    v(xtop.lo0)         : voltage, real, 28086 long
    v(xtop.lo1)         : voltage, real, 28086 long
    v(xtop.lo2)         : voltage, real, 28086 long
    v(xtop.lo3)         : voltage, real, 28086 long
    v(xtop.ra0)         : voltage, real, 28086 long
    v(xtop.ra1)         : voltage, real, 28086 long
    v(xtop.ra2)         : voltage, real, 28086 long
    v(xtop.ra3)         : voltage, real, 28086 long
    v(xtop.rab0)        : voltage, real, 28086 long
    v(xtop.rab1)        : voltage, real, 28086 long
    v(xtop.rab2)        : voltage, real, 28086 long
    v(xtop.rab3)        : voltage, real, 28086 long
    v(xtop.rb0)         : voltage, real, 28086 long
    v(xtop.rb1)         : voltage, real, 28086 long
    v(xtop.rb2)         : voltage, real, 28086 long
    v(xtop.rb3)         : voltage, real, 28086 long
    v(xtop.rbb0)        : voltage, real, 28086 long
    v(xtop.rbb1)        : voltage, real, 28086 long
    v(xtop.rbb2)        : voltage, real, 28086 long
    v(xtop.rbb3)        : voltage, real, 28086 long
    v(xtop.rc0)         : voltage, real, 28086 long
    v(xtop.rcb0)        : voltage, real, 28086 long
    v(xtop.s0)          : voltage, real, 28086 long
    v(xtop.s1)          : voltage, real, 28086 long
    v(xtop.s2)          : voltage, real, 28086 long
    v(xtop.s3)          : voltage, real, 28086 long
    v(xtop.sqb0)        : voltage, real, 28086 long
    v(xtop.sqb1)        : voltage, real, 28086 long
    v(xtop.sqb2)        : voltage, real, 28086 long
    v(xtop.sqb3)        : voltage, real, 28086 long
    v(xtop.xad.c1)      : voltage, real, 28086 long
    v(xtop.xad.c2)      : voltage, real, 28086 long
    v(xtop.xad.c3)      : voltage, real, 28086 long
    v(xtop.xad.g0)      : voltage, real, 28086 long
    v(xtop.xad.g1)      : voltage, real, 28086 long
    v(xtop.xad.g2)      : voltage, real, 28086 long
    v(xtop.xad.g3)      : voltage, real, 28086 long
    v(xtop.xad.gb0)     : voltage, real, 28086 long
    v(xtop.xad.gb1)     : voltage, real, 28086 long
    v(xtop.xad.gb2)     : voltage, real, 28086 long
    v(xtop.xad.gb3)     : voltage, real, 28086 long
    v(xtop.xad.p0)      : voltage, real, 28086 long
    v(xtop.xad.p1)      : voltage, real, 28086 long
    v(xtop.xad.p2)      : voltage, real, 28086 long
    v(xtop.xad.p3)      : voltage, real, 28086 long
    v(xtop.xad.xcl.t10) : voltage, real, 28086 long
    v(xtop.xad.xcl.t20) : voltage, real, 28086 long
    v(xtop.xad.xcl.t21) : voltage, real, 28086 long
    v(xtop.xad.xcl.t30) : voltage, real, 28086 long
    v(xtop.xad.xcl.t31) : voltage, real, 28086 long
    v(xtop.xad.xcl.t32) : voltage, real, 28086 long
    v(xtop.xad.xcl.t40) : voltage, real, 28086 long
    v(xtop.xad.xcl.t41) : voltage, real, 28086 long
    v(xtop.xad.xcl.t42) : voltage, real, 28086 long
    v(xtop.xad.xcl.t43) : voltage, real, 28086 long
    v(xtop.xad.xcl.xo1.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xo2.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xo2.ns2): voltage, real, 28086 long
    v(xtop.xad.xcl.xo3.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xo3.ns2): voltage, real, 28086 long
    v(xtop.xad.xcl.xo3.ns3): voltage, real, 28086 long
    v(xtop.xad.xcl.xo4.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xo4.ns2): voltage, real, 28086 long
    v(xtop.xad.xcl.xo4.ns3): voltage, real, 28086 long
    v(xtop.xad.xcl.xo4.ns4): voltage, real, 28086 long
    v(xtop.xad.xcl.xt10.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xt20.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xt20.ns2): voltage, real, 28086 long
    v(xtop.xad.xcl.xt21.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xt30.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xt30.ns2): voltage, real, 28086 long
    v(xtop.xad.xcl.xt30.ns3): voltage, real, 28086 long
    v(xtop.xad.xcl.xt31.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xt31.ns2): voltage, real, 28086 long
    v(xtop.xad.xcl.xt32.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xt40.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xt40.ns2): voltage, real, 28086 long
    v(xtop.xad.xcl.xt40.ns3): voltage, real, 28086 long
    v(xtop.xad.xcl.xt40.ns4): voltage, real, 28086 long
    v(xtop.xad.xcl.xt41.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xt41.ns2): voltage, real, 28086 long
    v(xtop.xad.xcl.xt41.ns3): voltage, real, 28086 long
    v(xtop.xad.xcl.xt42.ns1): voltage, real, 28086 long
    v(xtop.xad.xcl.xt42.ns2): voltage, real, 28086 long
    v(xtop.xad.xcl.xt43.ns1): voltage, real, 28086 long
    v(xtop.xad.xpg.xb0.an): voltage, real, 28086 long
    v(xtop.xad.xpg.xb0.bn): voltage, real, 28086 long
    v(xtop.xad.xpg.xb0.xn.ns1): voltage, real, 28086 long
    v(xtop.xad.xpg.xb0.xx.nn1): voltage, real, 28086 long
    v(xtop.xad.xpg.xb0.xx.nn2): voltage, real, 28086 long
    v(xtop.xad.xpg.xb0.xx.px): voltage, real, 28086 long
    v(xtop.xad.xpg.xb1.an): voltage, real, 28086 long
    v(xtop.xad.xpg.xb1.bn): voltage, real, 28086 long
    v(xtop.xad.xpg.xb1.xn.ns1): voltage, real, 28086 long
    v(xtop.xad.xpg.xb1.xx.nn1): voltage, real, 28086 long
    v(xtop.xad.xpg.xb1.xx.nn2): voltage, real, 28086 long
    v(xtop.xad.xpg.xb1.xx.px): voltage, real, 28086 long
    v(xtop.xad.xpg.xb2.an): voltage, real, 28086 long
    v(xtop.xad.xpg.xb2.bn): voltage, real, 28086 long
    v(xtop.xad.xpg.xb2.xn.ns1): voltage, real, 28086 long
    v(xtop.xad.xpg.xb2.xx.nn1): voltage, real, 28086 long
    v(xtop.xad.xpg.xb2.xx.nn2): voltage, real, 28086 long
    v(xtop.xad.xpg.xb2.xx.px): voltage, real, 28086 long
    v(xtop.xad.xpg.xb3.an): voltage, real, 28086 long
    v(xtop.xad.xpg.xb3.bn): voltage, real, 28086 long
    v(xtop.xad.xpg.xb3.xn.ns1): voltage, real, 28086 long
    v(xtop.xad.xpg.xb3.xx.nn1): voltage, real, 28086 long
    v(xtop.xad.xpg.xb3.xx.nn2): voltage, real, 28086 long
    v(xtop.xad.xpg.xb3.xx.px): voltage, real, 28086 long
    v(xtop.xad.xsm.xx0.an): voltage, real, 28086 long
    v(xtop.xad.xsm.xx0.bn): voltage, real, 28086 long
    v(xtop.xad.xsm.xx0.xx.nn1): voltage, real, 28086 long
    v(xtop.xad.xsm.xx0.xx.nn2): voltage, real, 28086 long
    v(xtop.xad.xsm.xx0.xx.px): voltage, real, 28086 long
    v(xtop.xad.xsm.xx1.an): voltage, real, 28086 long
    v(xtop.xad.xsm.xx1.bn): voltage, real, 28086 long
    v(xtop.xad.xsm.xx1.xx.nn1): voltage, real, 28086 long
    v(xtop.xad.xsm.xx1.xx.nn2): voltage, real, 28086 long
    v(xtop.xad.xsm.xx1.xx.px): voltage, real, 28086 long
    v(xtop.xad.xsm.xx2.an): voltage, real, 28086 long
    v(xtop.xad.xsm.xx2.bn): voltage, real, 28086 long
    v(xtop.xad.xsm.xx2.xx.nn1): voltage, real, 28086 long
    v(xtop.xad.xsm.xx2.xx.nn2): voltage, real, 28086 long
    v(xtop.xad.xsm.xx2.xx.px): voltage, real, 28086 long
    v(xtop.xad.xsm.xx3.an): voltage, real, 28086 long
    v(xtop.xad.xsm.xx3.bn): voltage, real, 28086 long
    v(xtop.xad.xsm.xx3.xx.nn1): voltage, real, 28086 long
    v(xtop.xad.xsm.xx3.xx.nn2): voltage, real, 28086 long
    v(xtop.xad.xsm.xx3.xx.px): voltage, real, 28086 long
    v(xtop.xfa0.x)      : voltage, real, 28086 long
    v(xtop.xfa0.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfa0.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfa0.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfa0.y)      : voltage, real, 28086 long
    v(xtop.xfa1.x)      : voltage, real, 28086 long
    v(xtop.xfa1.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfa1.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfa1.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfa1.y)      : voltage, real, 28086 long
    v(xtop.xfa2.x)      : voltage, real, 28086 long
    v(xtop.xfa2.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfa2.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfa2.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfa2.y)      : voltage, real, 28086 long
    v(xtop.xfa3.x)      : voltage, real, 28086 long
    v(xtop.xfa3.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfa3.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfa3.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfa3.y)      : voltage, real, 28086 long
    v(xtop.xfb0.x)      : voltage, real, 28086 long
    v(xtop.xfb0.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfb0.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfb0.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfb0.y)      : voltage, real, 28086 long
    v(xtop.xfb1.x)      : voltage, real, 28086 long
    v(xtop.xfb1.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfb1.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfb1.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfb1.y)      : voltage, real, 28086 long
    v(xtop.xfb2.x)      : voltage, real, 28086 long
    v(xtop.xfb2.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfb2.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfb2.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfb2.y)      : voltage, real, 28086 long
    v(xtop.xfb3.x)      : voltage, real, 28086 long
    v(xtop.xfb3.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfb3.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfb3.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfb3.y)      : voltage, real, 28086 long
    v(xtop.xfc.x)       : voltage, real, 28086 long
    v(xtop.xfc.xs1.ps1) : voltage, real, 28086 long
    v(xtop.xfc.xs2.ns1) : voltage, real, 28086 long
    v(xtop.xfc.xs3.ns1) : voltage, real, 28086 long
    v(xtop.xfc.y)       : voltage, real, 28086 long
    v(xtop.xfci.x)      : voltage, real, 28086 long
    v(xtop.xfci.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfci.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfci.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfci.y)      : voltage, real, 28086 long
    v(xtop.xfs0.x)      : voltage, real, 28086 long
    v(xtop.xfs0.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfs0.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfs0.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfs0.y)      : voltage, real, 28086 long
    v(xtop.xfs1.x)      : voltage, real, 28086 long
    v(xtop.xfs1.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfs1.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfs1.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfs1.y)      : voltage, real, 28086 long
    v(xtop.xfs2.x)      : voltage, real, 28086 long
    v(xtop.xfs2.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfs2.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfs2.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfs2.y)      : voltage, real, 28086 long
    v(xtop.xfs3.x)      : voltage, real, 28086 long
    v(xtop.xfs3.xs1.ps1): voltage, real, 28086 long
    v(xtop.xfs3.xs2.ns1): voltage, real, 28086 long
    v(xtop.xfs3.xs3.ns1): voltage, real, 28086 long
    v(xtop.xfs3.y)      : voltage, real, 28086 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT4_P1_Q6_clk_to_sum_<itle=SahilSindiri_2025102065_IT4_P1_Q6_clk_to_sum_p                         re
ngspice 113 -> plot v(clk)+8 v(xtop.s3)+6 v(xtop.s2)+4 v(xtop.s1)+2 v(xtop.s0<8 v(xtop.s3)+6 v(xtop.s2)+4 v(xtop.s1)+2 v(xtop.s0)                          xlimit 9725p 12025p
ngspice 114 -> 