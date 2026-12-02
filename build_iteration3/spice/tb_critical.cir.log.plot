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

load tb_critical.raw
Loading raw data file ("tb_critical.raw") ...
done.
Title:  domino cla critical path (hint vector)
Name: Transient Analysis
Date: Mon Nov 30 16:05:38  2026

Here are the vectors currently active:

Title: domino cla critical path (hint vector)
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 16:05:38  2026

    i(vaf0)             : current, real, 11086 long
    i(vaf1)             : current, real, 11086 long
    i(vaf2)             : current, real, 11086 long
    i(vaf3)             : current, real, 11086 long
    i(vat0)             : current, real, 11086 long
    i(vat1)             : current, real, 11086 long
    i(vat2)             : current, real, 11086 long
    i(vat3)             : current, real, 11086 long
    i(vbf0)             : current, real, 11086 long
    i(vbf1)             : current, real, 11086 long
    i(vbf2)             : current, real, 11086 long
    i(vbf3)             : current, real, 11086 long
    i(vbt0)             : current, real, 11086 long
    i(vbt1)             : current, real, 11086 long
    i(vbt2)             : current, real, 11086 long
    i(vbt3)             : current, real, 11086 long
    i(vc0f)             : current, real, 11086 long
    i(vc0t)             : current, real, 11086 long
    i(vclk)             : current, real, 11086 long
    i(vdd)              : current, real, 11086 long
    time                : time, real, 11086 long [default scale]
    v(af0)              : voltage, real, 11086 long
    v(af1)              : voltage, real, 11086 long
    v(af2)              : voltage, real, 11086 long
    v(af3)              : voltage, real, 11086 long
    v(at0)              : voltage, real, 11086 long
    v(at1)              : voltage, real, 11086 long
    v(at2)              : voltage, real, 11086 long
    v(at3)              : voltage, real, 11086 long
    v(bf0)              : voltage, real, 11086 long
    v(bf1)              : voltage, real, 11086 long
    v(bf2)              : voltage, real, 11086 long
    v(bf3)              : voltage, real, 11086 long
    v(bt0)              : voltage, real, 11086 long
    v(bt1)              : voltage, real, 11086 long
    v(bt2)              : voltage, real, 11086 long
    v(bt3)              : voltage, real, 11086 long
    v(c0f)              : voltage, real, 11086 long
    v(c0t)              : voltage, real, 11086 long
    v(c4f)              : voltage, real, 11086 long
    v(c4t)              : voltage, real, 11086 long
    v(clk)              : voltage, real, 11086 long
    v(s0)               : voltage, real, 11086 long
    v(s1)               : voltage, real, 11086 long
    v(s2)               : voltage, real, 11086 long
    v(s3)               : voltage, real, 11086 long
    v(vdd)              : voltage, real, 11086 long
    v(xadd.lo0)         : voltage, real, 11086 long
    v(xadd.lo1)         : voltage, real, 11086 long
    v(xadd.lo2)         : voltage, real, 11086 long
    v(xadd.lo3)         : voltage, real, 11086 long
    v(xadd.xad.c1f)     : voltage, real, 11086 long
    v(xadd.xad.c1t)     : voltage, real, 11086 long
    v(xadd.xad.c2f)     : voltage, real, 11086 long
    v(xadd.xad.c2t)     : voltage, real, 11086 long
    v(xadd.xad.c3f)     : voltage, real, 11086 long
    v(xadd.xad.c3t)     : voltage, real, 11086 long
    v(xadd.xad.ck)      : voltage, real, 11086 long
    v(xadd.xad.g0)      : voltage, real, 11086 long
    v(xadd.xad.g1)      : voltage, real, 11086 long
    v(xadd.xad.g2)      : voltage, real, 11086 long
    v(xadd.xad.g3)      : voltage, real, 11086 long
    v(xadd.xad.k0)      : voltage, real, 11086 long
    v(xadd.xad.k1)      : voltage, real, 11086 long
    v(xadd.xad.k2)      : voltage, real, 11086 long
    v(xadd.xad.k3)      : voltage, real, 11086 long
    v(xadd.xad.pf0)     : voltage, real, 11086 long
    v(xadd.xad.pf1)     : voltage, real, 11086 long
    v(xadd.xad.pf2)     : voltage, real, 11086 long
    v(xadd.xad.pf3)     : voltage, real, 11086 long
    v(xadd.xad.pt0)     : voltage, real, 11086 long
    v(xadd.xad.pt1)     : voltage, real, 11086 long
    v(xadd.xad.pt2)     : voltage, real, 11086 long
    v(xadd.xad.pt3)     : voltage, real, 11086 long
    v(xadd.xad.xcl.f1x) : voltage, real, 11086 long
    v(xadd.xad.xcl.f2x) : voltage, real, 11086 long
    v(xadd.xad.xcl.f3x) : voltage, real, 11086 long
    v(xadd.xad.xcl.f4x) : voltage, real, 11086 long
    v(xadd.xad.xcl.t1x) : voltage, real, 11086 long
    v(xadd.xad.xcl.t2x) : voltage, real, 11086 long
    v(xadd.xad.xcl.t3x) : voltage, real, 11086 long
    v(xadd.xad.xcl.t4x) : voltage, real, 11086 long
    v(xadd.xad.xcl.xf1d.nf): voltage, real, 11086 long
    v(xadd.xad.xcl.xf1d.nm1): voltage, real, 11086 long
    v(xadd.xad.xcl.xf2d.nf): voltage, real, 11086 long
    v(xadd.xad.xcl.xf2d.nm1): voltage, real, 11086 long
    v(xadd.xad.xcl.xf2d.nm2): voltage, real, 11086 long
    v(xadd.xad.xcl.xf2d.nm3): voltage, real, 11086 long
    v(xadd.xad.xcl.xf3d.nf): voltage, real, 11086 long
    v(xadd.xad.xcl.xf3d.nm1): voltage, real, 11086 long
    v(xadd.xad.xcl.xf3d.nm2): voltage, real, 11086 long
    v(xadd.xad.xcl.xf3d.nm3): voltage, real, 11086 long
    v(xadd.xad.xcl.xf3d.nm4): voltage, real, 11086 long
    v(xadd.xad.xcl.xf3d.nm5): voltage, real, 11086 long
    v(xadd.xad.xcl.xf3d.nm6): voltage, real, 11086 long
    v(xadd.xad.xcl.xf4d.nf): voltage, real, 11086 long
    v(xadd.xad.xcl.xf4d.nm1): voltage, real, 11086 long
    v(xadd.xad.xcl.xf4d.nm10): voltage, real, 11086 long
    v(xadd.xad.xcl.xf4d.nm2): voltage, real, 11086 long
    v(xadd.xad.xcl.xf4d.nm3): voltage, real, 11086 long
    v(xadd.xad.xcl.xf4d.nm4): voltage, real, 11086 long
    v(xadd.xad.xcl.xf4d.nm5): voltage, real, 11086 long
    v(xadd.xad.xcl.xf4d.nm6): voltage, real, 11086 long
    v(xadd.xad.xcl.xf4d.nm7): voltage, real, 11086 long
    v(xadd.xad.xcl.xf4d.nm8): voltage, real, 11086 long
    v(xadd.xad.xcl.xf4d.nm9): voltage, real, 11086 long
    v(xadd.xad.xcl.xt1d.nf): voltage, real, 11086 long
    v(xadd.xad.xcl.xt1d.nm1): voltage, real, 11086 long
    v(xadd.xad.xcl.xt2d.nf): voltage, real, 11086 long
    v(xadd.xad.xcl.xt2d.nm1): voltage, real, 11086 long
    v(xadd.xad.xcl.xt2d.nm2): voltage, real, 11086 long
    v(xadd.xad.xcl.xt2d.nm3): voltage, real, 11086 long
    v(xadd.xad.xcl.xt3d.nf): voltage, real, 11086 long
    v(xadd.xad.xcl.xt3d.nm1): voltage, real, 11086 long
    v(xadd.xad.xcl.xt3d.nm2): voltage, real, 11086 long
    v(xadd.xad.xcl.xt3d.nm3): voltage, real, 11086 long
    v(xadd.xad.xcl.xt3d.nm4): voltage, real, 11086 long
    v(xadd.xad.xcl.xt3d.nm5): voltage, real, 11086 long
    v(xadd.xad.xcl.xt3d.nm6): voltage, real, 11086 long
    v(xadd.xad.xcl.xt4d.nf): voltage, real, 11086 long
    v(xadd.xad.xcl.xt4d.nm1): voltage, real, 11086 long
    v(xadd.xad.xcl.xt4d.nm10): voltage, real, 11086 long
    v(xadd.xad.xcl.xt4d.nm2): voltage, real, 11086 long
    v(xadd.xad.xcl.xt4d.nm3): voltage, real, 11086 long
    v(xadd.xad.xcl.xt4d.nm4): voltage, real, 11086 long
    v(xadd.xad.xcl.xt4d.nm5): voltage, real, 11086 long
    v(xadd.xad.xcl.xt4d.nm6): voltage, real, 11086 long
    v(xadd.xad.xcl.xt4d.nm7): voltage, real, 11086 long
    v(xadd.xad.xcl.xt4d.nm8): voltage, real, 11086 long
    v(xadd.xad.xcl.xt4d.nm9): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.fx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.gx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.kx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.tx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.xfd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.xfd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.xfd.nm2): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.xgd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.xgd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.xkd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.xkd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.xtd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.xtd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb0.xtd.nm2): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.fx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.gx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.kx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.tx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.xfd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.xfd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.xfd.nm2): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.xgd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.xgd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.xkd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.xkd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.xtd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.xtd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb1.xtd.nm2): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.fx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.gx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.kx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.tx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.xfd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.xfd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.xfd.nm2): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.xgd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.xgd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.xkd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.xkd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.xtd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.xtd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb2.xtd.nm2): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.fx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.gx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.kx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.tx): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.xfd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.xfd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.xfd.nm2): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.xgd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.xgd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.xkd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.xkd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.xtd.nf): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.xtd.nm1): voltage, real, 11086 long
    v(xadd.xad.xpg.xb3.xtd.nm2): voltage, real, 11086 long
    v(xadd.xad.xpz.d0)  : voltage, real, 11086 long
    v(xadd.xad.xpz.d1)  : voltage, real, 11086 long
    v(xadd.xad.xpz.d2)  : voltage, real, 11086 long
    v(xadd.xad.xpz.d3)  : voltage, real, 11086 long
    v(xadd.xad.xpz.d4)  : voltage, real, 11086 long
    v(xadd.xad.xpz.d5)  : voltage, real, 11086 long
    v(xadd.xad.xpz.d6)  : voltage, real, 11086 long
    v(xadd.xad.xpz.pb)  : voltage, real, 11086 long
    v(xadd.xad.xpz.pbb) : voltage, real, 11086 long
    v(xadd.xad.xpz.xpn.ns1): voltage, real, 11086 long
    v(xadd.xad.xsm.x0x) : voltage, real, 11086 long
    v(xadd.xad.xsm.x1x) : voltage, real, 11086 long
    v(xadd.xad.xsm.x2x) : voltage, real, 11086 long
    v(xadd.xad.xsm.x3x) : voltage, real, 11086 long
    v(xadd.xad.xsm.xx0d.nf): voltage, real, 11086 long
    v(xadd.xad.xsm.xx0d.nm1): voltage, real, 11086 long
    v(xadd.xad.xsm.xx0d.nm2): voltage, real, 11086 long
    v(xadd.xad.xsm.xx1d.nf): voltage, real, 11086 long
    v(xadd.xad.xsm.xx1d.nm1): voltage, real, 11086 long
    v(xadd.xad.xsm.xx1d.nm2): voltage, real, 11086 long
    v(xadd.xad.xsm.xx2d.nf): voltage, real, 11086 long
    v(xadd.xad.xsm.xx2d.nm1): voltage, real, 11086 long
    v(xadd.xad.xsm.xx2d.nm2): voltage, real, 11086 long
    v(xadd.xad.xsm.xx3d.nf): voltage, real, 11086 long
    v(xadd.xad.xsm.xx3d.nm1): voltage, real, 11086 long
    v(xadd.xad.xsm.xx3d.nm2): voltage, real, 11086 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q9_critical_pr<itle=SahilSindiri_2025102065_IT3_P1_Q9_critical_pre                         
ngspice 113 -> plot v(clk)+14 v(xadd.xad.ck)+12 v(c0t)+10 v(c4t)+8 v(s3)+6 v(<14 v(xadd.xad.ck)+12 v(c0t)+10 v(c4t)+8 v(s3)+6 v(s                         2)+4 v(s1)+2 v(s0) xlimit<)+10 v(c4t)+8 v(s3)+6 v(s2)+4 v(s1)+2 v(s0) xlimit                          4700p 9000p
ngspice 114 -> 