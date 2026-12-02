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

load tb_top_clk2out_pre.raw
Loading raw data file ("tb_top_clk2out_pre.raw") ...
done.
Title:  top_clk2out_pre registered domino cla adder
Name: Transient Analysis
Date: Mon Nov 30 16:11:49  2026

Here are the vectors currently active:

Title: top_clk2out_pre registered domino cla adder
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 16:11:49  2026

    i(va0)              : current, real, 10586 long
    i(va1)              : current, real, 10586 long
    i(va2)              : current, real, 10586 long
    i(va3)              : current, real, 10586 long
    i(vb0)              : current, real, 10586 long
    i(vb1)              : current, real, 10586 long
    i(vb2)              : current, real, 10586 long
    i(vb3)              : current, real, 10586 long
    i(vcin)             : current, real, 10586 long
    i(vclk)             : current, real, 10586 long
    i(vdd)              : current, real, 10586 long
    time                : time, real, 10586 long [default scale]
    v(a0)               : voltage, real, 10586 long
    v(a1)               : voltage, real, 10586 long
    v(a2)               : voltage, real, 10586 long
    v(a3)               : voltage, real, 10586 long
    v(b0)               : voltage, real, 10586 long
    v(b1)               : voltage, real, 10586 long
    v(b2)               : voltage, real, 10586 long
    v(b3)               : voltage, real, 10586 long
    v(cin)              : voltage, real, 10586 long
    v(clk)              : voltage, real, 10586 long
    v(cq4)              : voltage, real, 10586 long
    v(sq0)              : voltage, real, 10586 long
    v(sq1)              : voltage, real, 10586 long
    v(sq2)              : voltage, real, 10586 long
    v(sq3)              : voltage, real, 10586 long
    v(vdd)              : voltage, real, 10586 long
    v(xtop.c4)          : voltage, real, 10586 long
    v(xtop.c4f)         : voltage, real, 10586 long
    v(xtop.cqb4)        : voltage, real, 10586 long
    v(xtop.lo0)         : voltage, real, 10586 long
    v(xtop.lo1)         : voltage, real, 10586 long
    v(xtop.lo2)         : voltage, real, 10586 long
    v(xtop.lo3)         : voltage, real, 10586 long
    v(xtop.ra0)         : voltage, real, 10586 long
    v(xtop.ra1)         : voltage, real, 10586 long
    v(xtop.ra2)         : voltage, real, 10586 long
    v(xtop.ra3)         : voltage, real, 10586 long
    v(xtop.rab0)        : voltage, real, 10586 long
    v(xtop.rab1)        : voltage, real, 10586 long
    v(xtop.rab2)        : voltage, real, 10586 long
    v(xtop.rab3)        : voltage, real, 10586 long
    v(xtop.rb0)         : voltage, real, 10586 long
    v(xtop.rb1)         : voltage, real, 10586 long
    v(xtop.rb2)         : voltage, real, 10586 long
    v(xtop.rb3)         : voltage, real, 10586 long
    v(xtop.rbb0)        : voltage, real, 10586 long
    v(xtop.rbb1)        : voltage, real, 10586 long
    v(xtop.rbb2)        : voltage, real, 10586 long
    v(xtop.rbb3)        : voltage, real, 10586 long
    v(xtop.rc0)         : voltage, real, 10586 long
    v(xtop.rcb0)        : voltage, real, 10586 long
    v(xtop.s0)          : voltage, real, 10586 long
    v(xtop.s1)          : voltage, real, 10586 long
    v(xtop.s2)          : voltage, real, 10586 long
    v(xtop.s3)          : voltage, real, 10586 long
    v(xtop.sqb0)        : voltage, real, 10586 long
    v(xtop.sqb1)        : voltage, real, 10586 long
    v(xtop.sqb2)        : voltage, real, 10586 long
    v(xtop.sqb3)        : voltage, real, 10586 long
    v(xtop.xad.c1f)     : voltage, real, 10586 long
    v(xtop.xad.c1t)     : voltage, real, 10586 long
    v(xtop.xad.c2f)     : voltage, real, 10586 long
    v(xtop.xad.c2t)     : voltage, real, 10586 long
    v(xtop.xad.c3f)     : voltage, real, 10586 long
    v(xtop.xad.c3t)     : voltage, real, 10586 long
    v(xtop.xad.ck)      : voltage, real, 10586 long
    v(xtop.xad.g0)      : voltage, real, 10586 long
    v(xtop.xad.g1)      : voltage, real, 10586 long
    v(xtop.xad.g2)      : voltage, real, 10586 long
    v(xtop.xad.g3)      : voltage, real, 10586 long
    v(xtop.xad.k0)      : voltage, real, 10586 long
    v(xtop.xad.k1)      : voltage, real, 10586 long
    v(xtop.xad.k2)      : voltage, real, 10586 long
    v(xtop.xad.k3)      : voltage, real, 10586 long
    v(xtop.xad.pf0)     : voltage, real, 10586 long
    v(xtop.xad.pf1)     : voltage, real, 10586 long
    v(xtop.xad.pf2)     : voltage, real, 10586 long
    v(xtop.xad.pf3)     : voltage, real, 10586 long
    v(xtop.xad.pt0)     : voltage, real, 10586 long
    v(xtop.xad.pt1)     : voltage, real, 10586 long
    v(xtop.xad.pt2)     : voltage, real, 10586 long
    v(xtop.xad.pt3)     : voltage, real, 10586 long
    v(xtop.xad.xcl.f1x) : voltage, real, 10586 long
    v(xtop.xad.xcl.f2x) : voltage, real, 10586 long
    v(xtop.xad.xcl.f3x) : voltage, real, 10586 long
    v(xtop.xad.xcl.f4x) : voltage, real, 10586 long
    v(xtop.xad.xcl.t1x) : voltage, real, 10586 long
    v(xtop.xad.xcl.t2x) : voltage, real, 10586 long
    v(xtop.xad.xcl.t3x) : voltage, real, 10586 long
    v(xtop.xad.xcl.t4x) : voltage, real, 10586 long
    v(xtop.xad.xcl.xf1d.nf): voltage, real, 10586 long
    v(xtop.xad.xcl.xf1d.nm1): voltage, real, 10586 long
    v(xtop.xad.xcl.xf2d.nf): voltage, real, 10586 long
    v(xtop.xad.xcl.xf2d.nm1): voltage, real, 10586 long
    v(xtop.xad.xcl.xf2d.nm2): voltage, real, 10586 long
    v(xtop.xad.xcl.xf2d.nm3): voltage, real, 10586 long
    v(xtop.xad.xcl.xf3d.nf): voltage, real, 10586 long
    v(xtop.xad.xcl.xf3d.nm1): voltage, real, 10586 long
    v(xtop.xad.xcl.xf3d.nm2): voltage, real, 10586 long
    v(xtop.xad.xcl.xf3d.nm3): voltage, real, 10586 long
    v(xtop.xad.xcl.xf3d.nm4): voltage, real, 10586 long
    v(xtop.xad.xcl.xf3d.nm5): voltage, real, 10586 long
    v(xtop.xad.xcl.xf3d.nm6): voltage, real, 10586 long
    v(xtop.xad.xcl.xf4d.nf): voltage, real, 10586 long
    v(xtop.xad.xcl.xf4d.nm1): voltage, real, 10586 long
    v(xtop.xad.xcl.xf4d.nm10): voltage, real, 10586 long
    v(xtop.xad.xcl.xf4d.nm2): voltage, real, 10586 long
    v(xtop.xad.xcl.xf4d.nm3): voltage, real, 10586 long
    v(xtop.xad.xcl.xf4d.nm4): voltage, real, 10586 long
    v(xtop.xad.xcl.xf4d.nm5): voltage, real, 10586 long
    v(xtop.xad.xcl.xf4d.nm6): voltage, real, 10586 long
    v(xtop.xad.xcl.xf4d.nm7): voltage, real, 10586 long
    v(xtop.xad.xcl.xf4d.nm8): voltage, real, 10586 long
    v(xtop.xad.xcl.xf4d.nm9): voltage, real, 10586 long
    v(xtop.xad.xcl.xt1d.nf): voltage, real, 10586 long
    v(xtop.xad.xcl.xt1d.nm1): voltage, real, 10586 long
    v(xtop.xad.xcl.xt2d.nf): voltage, real, 10586 long
    v(xtop.xad.xcl.xt2d.nm1): voltage, real, 10586 long
    v(xtop.xad.xcl.xt2d.nm2): voltage, real, 10586 long
    v(xtop.xad.xcl.xt2d.nm3): voltage, real, 10586 long
    v(xtop.xad.xcl.xt3d.nf): voltage, real, 10586 long
    v(xtop.xad.xcl.xt3d.nm1): voltage, real, 10586 long
    v(xtop.xad.xcl.xt3d.nm2): voltage, real, 10586 long
    v(xtop.xad.xcl.xt3d.nm3): voltage, real, 10586 long
    v(xtop.xad.xcl.xt3d.nm4): voltage, real, 10586 long
    v(xtop.xad.xcl.xt3d.nm5): voltage, real, 10586 long
    v(xtop.xad.xcl.xt3d.nm6): voltage, real, 10586 long
    v(xtop.xad.xcl.xt4d.nf): voltage, real, 10586 long
    v(xtop.xad.xcl.xt4d.nm1): voltage, real, 10586 long
    v(xtop.xad.xcl.xt4d.nm10): voltage, real, 10586 long
    v(xtop.xad.xcl.xt4d.nm2): voltage, real, 10586 long
    v(xtop.xad.xcl.xt4d.nm3): voltage, real, 10586 long
    v(xtop.xad.xcl.xt4d.nm4): voltage, real, 10586 long
    v(xtop.xad.xcl.xt4d.nm5): voltage, real, 10586 long
    v(xtop.xad.xcl.xt4d.nm6): voltage, real, 10586 long
    v(xtop.xad.xcl.xt4d.nm7): voltage, real, 10586 long
    v(xtop.xad.xcl.xt4d.nm8): voltage, real, 10586 long
    v(xtop.xad.xcl.xt4d.nm9): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.fx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.gx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.kx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.tx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.xfd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.xfd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.xfd.nm2): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.xgd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.xgd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.xkd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.xkd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.xtd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.xtd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb0.xtd.nm2): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.fx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.gx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.kx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.tx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.xfd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.xfd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.xfd.nm2): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.xgd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.xgd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.xkd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.xkd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.xtd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.xtd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb1.xtd.nm2): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.fx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.gx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.kx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.tx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.xfd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.xfd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.xfd.nm2): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.xgd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.xgd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.xkd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.xkd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.xtd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.xtd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb2.xtd.nm2): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.fx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.gx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.kx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.tx): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.xfd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.xfd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.xfd.nm2): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.xgd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.xgd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.xkd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.xkd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.xtd.nf): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.xtd.nm1): voltage, real, 10586 long
    v(xtop.xad.xpg.xb3.xtd.nm2): voltage, real, 10586 long
    v(xtop.xad.xpz.d0)  : voltage, real, 10586 long
    v(xtop.xad.xpz.d1)  : voltage, real, 10586 long
    v(xtop.xad.xpz.d2)  : voltage, real, 10586 long
    v(xtop.xad.xpz.d3)  : voltage, real, 10586 long
    v(xtop.xad.xpz.d4)  : voltage, real, 10586 long
    v(xtop.xad.xpz.d5)  : voltage, real, 10586 long
    v(xtop.xad.xpz.d6)  : voltage, real, 10586 long
    v(xtop.xad.xpz.pb)  : voltage, real, 10586 long
    v(xtop.xad.xpz.pbb) : voltage, real, 10586 long
    v(xtop.xad.xpz.xpn.ns1): voltage, real, 10586 long
    v(xtop.xad.xsm.x0x) : voltage, real, 10586 long
    v(xtop.xad.xsm.x1x) : voltage, real, 10586 long
    v(xtop.xad.xsm.x2x) : voltage, real, 10586 long
    v(xtop.xad.xsm.x3x) : voltage, real, 10586 long
    v(xtop.xad.xsm.xx0d.nf): voltage, real, 10586 long
    v(xtop.xad.xsm.xx0d.nm1): voltage, real, 10586 long
    v(xtop.xad.xsm.xx0d.nm2): voltage, real, 10586 long
    v(xtop.xad.xsm.xx1d.nf): voltage, real, 10586 long
    v(xtop.xad.xsm.xx1d.nm1): voltage, real, 10586 long
    v(xtop.xad.xsm.xx1d.nm2): voltage, real, 10586 long
    v(xtop.xad.xsm.xx2d.nf): voltage, real, 10586 long
    v(xtop.xad.xsm.xx2d.nm1): voltage, real, 10586 long
    v(xtop.xad.xsm.xx2d.nm2): voltage, real, 10586 long
    v(xtop.xad.xsm.xx3d.nf): voltage, real, 10586 long
    v(xtop.xad.xsm.xx3d.nm1): voltage, real, 10586 long
    v(xtop.xad.xsm.xx3d.nm2): voltage, real, 10586 long
    v(xtop.xfa0.n1)     : voltage, real, 10586 long
    v(xtop.xfa0.n2)     : voltage, real, 10586 long
    v(xtop.xfa0.n3)     : voltage, real, 10586 long
    v(xtop.xfa0.n4)     : voltage, real, 10586 long
    v(xtop.xfa0.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfa0.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfa0.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfa0.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfa0.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfa0.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfa0.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfa1.n1)     : voltage, real, 10586 long
    v(xtop.xfa1.n2)     : voltage, real, 10586 long
    v(xtop.xfa1.n3)     : voltage, real, 10586 long
    v(xtop.xfa1.n4)     : voltage, real, 10586 long
    v(xtop.xfa1.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfa1.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfa1.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfa1.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfa1.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfa1.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfa1.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfa2.n1)     : voltage, real, 10586 long
    v(xtop.xfa2.n2)     : voltage, real, 10586 long
    v(xtop.xfa2.n3)     : voltage, real, 10586 long
    v(xtop.xfa2.n4)     : voltage, real, 10586 long
    v(xtop.xfa2.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfa2.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfa2.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfa2.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfa2.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfa2.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfa2.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfa3.n1)     : voltage, real, 10586 long
    v(xtop.xfa3.n2)     : voltage, real, 10586 long
    v(xtop.xfa3.n3)     : voltage, real, 10586 long
    v(xtop.xfa3.n4)     : voltage, real, 10586 long
    v(xtop.xfa3.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfa3.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfa3.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfa3.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfa3.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfa3.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfa3.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfb0.n1)     : voltage, real, 10586 long
    v(xtop.xfb0.n2)     : voltage, real, 10586 long
    v(xtop.xfb0.n3)     : voltage, real, 10586 long
    v(xtop.xfb0.n4)     : voltage, real, 10586 long
    v(xtop.xfb0.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfb0.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfb0.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfb0.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfb0.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfb0.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfb0.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfb1.n1)     : voltage, real, 10586 long
    v(xtop.xfb1.n2)     : voltage, real, 10586 long
    v(xtop.xfb1.n3)     : voltage, real, 10586 long
    v(xtop.xfb1.n4)     : voltage, real, 10586 long
    v(xtop.xfb1.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfb1.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfb1.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfb1.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfb1.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfb1.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfb1.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfb2.n1)     : voltage, real, 10586 long
    v(xtop.xfb2.n2)     : voltage, real, 10586 long
    v(xtop.xfb2.n3)     : voltage, real, 10586 long
    v(xtop.xfb2.n4)     : voltage, real, 10586 long
    v(xtop.xfb2.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfb2.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfb2.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfb2.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfb2.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfb2.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfb2.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfb3.n1)     : voltage, real, 10586 long
    v(xtop.xfb3.n2)     : voltage, real, 10586 long
    v(xtop.xfb3.n3)     : voltage, real, 10586 long
    v(xtop.xfb3.n4)     : voltage, real, 10586 long
    v(xtop.xfb3.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfb3.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfb3.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfb3.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfb3.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfb3.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfb3.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfc.n1)      : voltage, real, 10586 long
    v(xtop.xfc.n2)      : voltage, real, 10586 long
    v(xtop.xfc.n3)      : voltage, real, 10586 long
    v(xtop.xfc.n4)      : voltage, real, 10586 long
    v(xtop.xfc.xg1.ns1) : voltage, real, 10586 long
    v(xtop.xfc.xg2.ns1) : voltage, real, 10586 long
    v(xtop.xfc.xg3.ns1) : voltage, real, 10586 long
    v(xtop.xfc.xg3.ns2) : voltage, real, 10586 long
    v(xtop.xfc.xg4.ns1) : voltage, real, 10586 long
    v(xtop.xfc.xg5.ns1) : voltage, real, 10586 long
    v(xtop.xfc.xg6.ns1) : voltage, real, 10586 long
    v(xtop.xfci.n1)     : voltage, real, 10586 long
    v(xtop.xfci.n2)     : voltage, real, 10586 long
    v(xtop.xfci.n3)     : voltage, real, 10586 long
    v(xtop.xfci.n4)     : voltage, real, 10586 long
    v(xtop.xfci.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfci.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfci.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfci.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfci.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfci.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfci.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfs0.n1)     : voltage, real, 10586 long
    v(xtop.xfs0.n2)     : voltage, real, 10586 long
    v(xtop.xfs0.n3)     : voltage, real, 10586 long
    v(xtop.xfs0.n4)     : voltage, real, 10586 long
    v(xtop.xfs0.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfs0.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfs0.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfs0.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfs0.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfs0.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfs0.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfs1.n1)     : voltage, real, 10586 long
    v(xtop.xfs1.n2)     : voltage, real, 10586 long
    v(xtop.xfs1.n3)     : voltage, real, 10586 long
    v(xtop.xfs1.n4)     : voltage, real, 10586 long
    v(xtop.xfs1.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfs1.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfs1.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfs1.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfs1.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfs1.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfs1.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfs2.n1)     : voltage, real, 10586 long
    v(xtop.xfs2.n2)     : voltage, real, 10586 long
    v(xtop.xfs2.n3)     : voltage, real, 10586 long
    v(xtop.xfs2.n4)     : voltage, real, 10586 long
    v(xtop.xfs2.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfs2.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfs2.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfs2.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfs2.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfs2.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfs2.xg6.ns1): voltage, real, 10586 long
    v(xtop.xfs3.n1)     : voltage, real, 10586 long
    v(xtop.xfs3.n2)     : voltage, real, 10586 long
    v(xtop.xfs3.n3)     : voltage, real, 10586 long
    v(xtop.xfs3.n4)     : voltage, real, 10586 long
    v(xtop.xfs3.xg1.ns1): voltage, real, 10586 long
    v(xtop.xfs3.xg2.ns1): voltage, real, 10586 long
    v(xtop.xfs3.xg3.ns1): voltage, real, 10586 long
    v(xtop.xfs3.xg3.ns2): voltage, real, 10586 long
    v(xtop.xfs3.xg4.ns1): voltage, real, 10586 long
    v(xtop.xfs3.xg5.ns1): voltage, real, 10586 long
    v(xtop.xfs3.xg6.ns1): voltage, real, 10586 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q6_clk_to_out_<itle=SahilSindiri_2025102065_IT3_P1_Q6_clk_to_out_p                         re
ngspice 113 -> plot v(clk)+14 v(xtop.xad.ck)+12 v(xtop.rc0)+10 v(xtop.c4)+8 v<14 v(xtop.xad.ck)+12 v(xtop.rc0)+10 v(xtop.c4)+8 v(                         xtop.s3)+6 v(xtop.s2)+4 v<p.rc0)+10 v(xtop.c4)+8 v(xtop.s3)+6 v(xtop.s2)+4 v(                         xtop.s1)+2 v(xtop.s0) xli<top.s3)+6 v(xtop.s2)+4 v(xtop.s1)+2 v(xtop.s0) xlim                         it 7200p 13500p
ngspice 114 -> 