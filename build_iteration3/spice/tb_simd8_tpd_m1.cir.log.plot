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

load tb_simd8_tpd_m1.raw
Loading raw data file ("tb_simd8_tpd_m1.raw") ...
done.
Title:  simd8 worst carry (domino)
Name: Transient Analysis
Date: Mon Nov 30 16:22:24  2026

Here are the vectors currently active:

Title: simd8 worst carry (domino)
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 16:22:24  2026

    i(va0)              : current, real, 16586 long
    i(va1)              : current, real, 16586 long
    i(va2)              : current, real, 16586 long
    i(va3)              : current, real, 16586 long
    i(va4)              : current, real, 16586 long
    i(va5)              : current, real, 16586 long
    i(va6)              : current, real, 16586 long
    i(va7)              : current, real, 16586 long
    i(vb0)              : current, real, 16586 long
    i(vb1)              : current, real, 16586 long
    i(vb2)              : current, real, 16586 long
    i(vb3)              : current, real, 16586 long
    i(vb4)              : current, real, 16586 long
    i(vb5)              : current, real, 16586 long
    i(vb6)              : current, real, 16586 long
    i(vb7)              : current, real, 16586 long
    i(vc0)              : current, real, 16586 long
    i(vclk)             : current, real, 16586 long
    i(vdd)              : current, real, 16586 long
    i(vmode)            : current, real, 16586 long
    time                : time, real, 16586 long [default scale]
    v(a0)               : voltage, real, 16586 long
    v(a1)               : voltage, real, 16586 long
    v(a2)               : voltage, real, 16586 long
    v(a3)               : voltage, real, 16586 long
    v(a4)               : voltage, real, 16586 long
    v(a5)               : voltage, real, 16586 long
    v(a6)               : voltage, real, 16586 long
    v(a7)               : voltage, real, 16586 long
    v(b0)               : voltage, real, 16586 long
    v(b1)               : voltage, real, 16586 long
    v(b2)               : voltage, real, 16586 long
    v(b3)               : voltage, real, 16586 long
    v(b4)               : voltage, real, 16586 long
    v(b5)               : voltage, real, 16586 long
    v(b6)               : voltage, real, 16586 long
    v(b7)               : voltage, real, 16586 long
    v(c0)               : voltage, real, 16586 long
    v(c8)               : voltage, real, 16586 long
    v(clk)              : voltage, real, 16586 long
    v(mode)             : voltage, real, 16586 long
    v(s0)               : voltage, real, 16586 long
    v(s1)               : voltage, real, 16586 long
    v(s2)               : voltage, real, 16586 long
    v(s3)               : voltage, real, 16586 long
    v(s4)               : voltage, real, 16586 long
    v(s5)               : voltage, real, 16586 long
    v(s6)               : voltage, real, 16586 long
    v(s7)               : voltage, real, 16586 long
    v(vdd)              : voltage, real, 16586 long
    v(x1.af0)           : voltage, real, 16586 long
    v(x1.af1)           : voltage, real, 16586 long
    v(x1.af2)           : voltage, real, 16586 long
    v(x1.af3)           : voltage, real, 16586 long
    v(x1.af4)           : voltage, real, 16586 long
    v(x1.af5)           : voltage, real, 16586 long
    v(x1.af6)           : voltage, real, 16586 long
    v(x1.af7)           : voltage, real, 16586 long
    v(x1.bf0)           : voltage, real, 16586 long
    v(x1.bf1)           : voltage, real, 16586 long
    v(x1.bf2)           : voltage, real, 16586 long
    v(x1.bf3)           : voltage, real, 16586 long
    v(x1.bf4)           : voltage, real, 16586 long
    v(x1.bf5)           : voltage, real, 16586 long
    v(x1.bf6)           : voltage, real, 16586 long
    v(x1.bf7)           : voltage, real, 16586 long
    v(x1.c0f)           : voltage, real, 16586 long
    v(x1.c4)            : voltage, real, 16586 long
    v(x1.c4f)           : voltage, real, 16586 long
    v(x1.c8f)           : voltage, real, 16586 long
    v(x1.cin1)          : voltage, real, 16586 long
    v(x1.cin1f)         : voltage, real, 16586 long
    v(x1.lo0)           : voltage, real, 16586 long
    v(x1.lo1)           : voltage, real, 16586 long
    v(x1.lo2)           : voltage, real, 16586 long
    v(x1.lo3)           : voltage, real, 16586 long
    v(x1.lo4)           : voltage, real, 16586 long
    v(x1.lo5)           : voltage, real, 16586 long
    v(x1.lo6)           : voltage, real, 16586 long
    v(x1.lo7)           : voltage, real, 16586 long
    v(x1.xg.gfb)        : voltage, real, 16586 long
    v(x1.xg.gtb)        : voltage, real, 16586 long
    v(x1.xg.modeb)      : voltage, real, 16586 long
    v(x1.xg.xgn.ns1)    : voltage, real, 16586 long
    v(x1.xg.xgr.ps1)    : voltage, real, 16586 long
    v(x1.xhi.c1f)       : voltage, real, 16586 long
    v(x1.xhi.c1t)       : voltage, real, 16586 long
    v(x1.xhi.c2f)       : voltage, real, 16586 long
    v(x1.xhi.c2t)       : voltage, real, 16586 long
    v(x1.xhi.c3f)       : voltage, real, 16586 long
    v(x1.xhi.c3t)       : voltage, real, 16586 long
    v(x1.xhi.ck)        : voltage, real, 16586 long
    v(x1.xhi.g0)        : voltage, real, 16586 long
    v(x1.xhi.g1)        : voltage, real, 16586 long
    v(x1.xhi.g2)        : voltage, real, 16586 long
    v(x1.xhi.g3)        : voltage, real, 16586 long
    v(x1.xhi.k0)        : voltage, real, 16586 long
    v(x1.xhi.k1)        : voltage, real, 16586 long
    v(x1.xhi.k2)        : voltage, real, 16586 long
    v(x1.xhi.k3)        : voltage, real, 16586 long
    v(x1.xhi.pf0)       : voltage, real, 16586 long
    v(x1.xhi.pf1)       : voltage, real, 16586 long
    v(x1.xhi.pf2)       : voltage, real, 16586 long
    v(x1.xhi.pf3)       : voltage, real, 16586 long
    v(x1.xhi.pt0)       : voltage, real, 16586 long
    v(x1.xhi.pt1)       : voltage, real, 16586 long
    v(x1.xhi.pt2)       : voltage, real, 16586 long
    v(x1.xhi.pt3)       : voltage, real, 16586 long
    v(x1.xhi.xcl.f1x)   : voltage, real, 16586 long
    v(x1.xhi.xcl.f2x)   : voltage, real, 16586 long
    v(x1.xhi.xcl.f3x)   : voltage, real, 16586 long
    v(x1.xhi.xcl.f4x)   : voltage, real, 16586 long
    v(x1.xhi.xcl.t1x)   : voltage, real, 16586 long
    v(x1.xhi.xcl.t2x)   : voltage, real, 16586 long
    v(x1.xhi.xcl.t3x)   : voltage, real, 16586 long
    v(x1.xhi.xcl.t4x)   : voltage, real, 16586 long
    v(x1.xhi.xcl.xf1d.nf): voltage, real, 16586 long
    v(x1.xhi.xcl.xf1d.nm1): voltage, real, 16586 long
    v(x1.xhi.xcl.xf2d.nf): voltage, real, 16586 long
    v(x1.xhi.xcl.xf2d.nm1): voltage, real, 16586 long
    v(x1.xhi.xcl.xf2d.nm2): voltage, real, 16586 long
    v(x1.xhi.xcl.xf2d.nm3): voltage, real, 16586 long
    v(x1.xhi.xcl.xf3d.nf): voltage, real, 16586 long
    v(x1.xhi.xcl.xf3d.nm1): voltage, real, 16586 long
    v(x1.xhi.xcl.xf3d.nm2): voltage, real, 16586 long
    v(x1.xhi.xcl.xf3d.nm3): voltage, real, 16586 long
    v(x1.xhi.xcl.xf3d.nm4): voltage, real, 16586 long
    v(x1.xhi.xcl.xf3d.nm5): voltage, real, 16586 long
    v(x1.xhi.xcl.xf3d.nm6): voltage, real, 16586 long
    v(x1.xhi.xcl.xf4d.nf): voltage, real, 16586 long
    v(x1.xhi.xcl.xf4d.nm1): voltage, real, 16586 long
    v(x1.xhi.xcl.xf4d.nm10): voltage, real, 16586 long
    v(x1.xhi.xcl.xf4d.nm2): voltage, real, 16586 long
    v(x1.xhi.xcl.xf4d.nm3): voltage, real, 16586 long
    v(x1.xhi.xcl.xf4d.nm4): voltage, real, 16586 long
    v(x1.xhi.xcl.xf4d.nm5): voltage, real, 16586 long
    v(x1.xhi.xcl.xf4d.nm6): voltage, real, 16586 long
    v(x1.xhi.xcl.xf4d.nm7): voltage, real, 16586 long
    v(x1.xhi.xcl.xf4d.nm8): voltage, real, 16586 long
    v(x1.xhi.xcl.xf4d.nm9): voltage, real, 16586 long
    v(x1.xhi.xcl.xt1d.nf): voltage, real, 16586 long
    v(x1.xhi.xcl.xt1d.nm1): voltage, real, 16586 long
    v(x1.xhi.xcl.xt2d.nf): voltage, real, 16586 long
    v(x1.xhi.xcl.xt2d.nm1): voltage, real, 16586 long
    v(x1.xhi.xcl.xt2d.nm2): voltage, real, 16586 long
    v(x1.xhi.xcl.xt2d.nm3): voltage, real, 16586 long
    v(x1.xhi.xcl.xt3d.nf): voltage, real, 16586 long
    v(x1.xhi.xcl.xt3d.nm1): voltage, real, 16586 long
    v(x1.xhi.xcl.xt3d.nm2): voltage, real, 16586 long
    v(x1.xhi.xcl.xt3d.nm3): voltage, real, 16586 long
    v(x1.xhi.xcl.xt3d.nm4): voltage, real, 16586 long
    v(x1.xhi.xcl.xt3d.nm5): voltage, real, 16586 long
    v(x1.xhi.xcl.xt3d.nm6): voltage, real, 16586 long
    v(x1.xhi.xcl.xt4d.nf): voltage, real, 16586 long
    v(x1.xhi.xcl.xt4d.nm1): voltage, real, 16586 long
    v(x1.xhi.xcl.xt4d.nm10): voltage, real, 16586 long
    v(x1.xhi.xcl.xt4d.nm2): voltage, real, 16586 long
    v(x1.xhi.xcl.xt4d.nm3): voltage, real, 16586 long
    v(x1.xhi.xcl.xt4d.nm4): voltage, real, 16586 long
    v(x1.xhi.xcl.xt4d.nm5): voltage, real, 16586 long
    v(x1.xhi.xcl.xt4d.nm6): voltage, real, 16586 long
    v(x1.xhi.xcl.xt4d.nm7): voltage, real, 16586 long
    v(x1.xhi.xcl.xt4d.nm8): voltage, real, 16586 long
    v(x1.xhi.xcl.xt4d.nm9): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.fx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.gx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.kx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.tx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.xfd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.xfd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.xfd.nm2): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.xgd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.xgd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.xkd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.xkd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.xtd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.xtd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb0.xtd.nm2): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.fx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.gx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.kx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.tx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.xfd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.xfd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.xfd.nm2): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.xgd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.xgd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.xkd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.xkd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.xtd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.xtd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb1.xtd.nm2): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.fx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.gx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.kx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.tx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.xfd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.xfd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.xfd.nm2): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.xgd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.xgd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.xkd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.xkd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.xtd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.xtd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb2.xtd.nm2): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.fx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.gx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.kx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.tx): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.xfd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.xfd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.xfd.nm2): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.xgd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.xgd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.xkd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.xkd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.xtd.nf): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.xtd.nm1): voltage, real, 16586 long
    v(x1.xhi.xpg.xb3.xtd.nm2): voltage, real, 16586 long
    v(x1.xhi.xpz.d0)    : voltage, real, 16586 long
    v(x1.xhi.xpz.d1)    : voltage, real, 16586 long
    v(x1.xhi.xpz.d2)    : voltage, real, 16586 long
    v(x1.xhi.xpz.d3)    : voltage, real, 16586 long
    v(x1.xhi.xpz.d4)    : voltage, real, 16586 long
    v(x1.xhi.xpz.d5)    : voltage, real, 16586 long
    v(x1.xhi.xpz.d6)    : voltage, real, 16586 long
    v(x1.xhi.xpz.pb)    : voltage, real, 16586 long
    v(x1.xhi.xpz.pbb)   : voltage, real, 16586 long
    v(x1.xhi.xpz.xpn.ns1): voltage, real, 16586 long
    v(x1.xhi.xsm.x0x)   : voltage, real, 16586 long
    v(x1.xhi.xsm.x1x)   : voltage, real, 16586 long
    v(x1.xhi.xsm.x2x)   : voltage, real, 16586 long
    v(x1.xhi.xsm.x3x)   : voltage, real, 16586 long
    v(x1.xhi.xsm.xx0d.nf): voltage, real, 16586 long
    v(x1.xhi.xsm.xx0d.nm1): voltage, real, 16586 long
    v(x1.xhi.xsm.xx0d.nm2): voltage, real, 16586 long
    v(x1.xhi.xsm.xx1d.nf): voltage, real, 16586 long
    v(x1.xhi.xsm.xx1d.nm1): voltage, real, 16586 long
    v(x1.xhi.xsm.xx1d.nm2): voltage, real, 16586 long
    v(x1.xhi.xsm.xx2d.nf): voltage, real, 16586 long
    v(x1.xhi.xsm.xx2d.nm1): voltage, real, 16586 long
    v(x1.xhi.xsm.xx2d.nm2): voltage, real, 16586 long
    v(x1.xhi.xsm.xx3d.nf): voltage, real, 16586 long
    v(x1.xhi.xsm.xx3d.nm1): voltage, real, 16586 long
    v(x1.xhi.xsm.xx3d.nm2): voltage, real, 16586 long
    v(x1.xlo.c1f)       : voltage, real, 16586 long
    v(x1.xlo.c1t)       : voltage, real, 16586 long
    v(x1.xlo.c2f)       : voltage, real, 16586 long
    v(x1.xlo.c2t)       : voltage, real, 16586 long
    v(x1.xlo.c3f)       : voltage, real, 16586 long
    v(x1.xlo.c3t)       : voltage, real, 16586 long
    v(x1.xlo.ck)        : voltage, real, 16586 long
    v(x1.xlo.g0)        : voltage, real, 16586 long
    v(x1.xlo.g1)        : voltage, real, 16586 long
    v(x1.xlo.g2)        : voltage, real, 16586 long
    v(x1.xlo.g3)        : voltage, real, 16586 long
    v(x1.xlo.k0)        : voltage, real, 16586 long
    v(x1.xlo.k1)        : voltage, real, 16586 long
    v(x1.xlo.k2)        : voltage, real, 16586 long
    v(x1.xlo.k3)        : voltage, real, 16586 long
    v(x1.xlo.pf0)       : voltage, real, 16586 long
    v(x1.xlo.pf1)       : voltage, real, 16586 long
    v(x1.xlo.pf2)       : voltage, real, 16586 long
    v(x1.xlo.pf3)       : voltage, real, 16586 long
    v(x1.xlo.pt0)       : voltage, real, 16586 long
    v(x1.xlo.pt1)       : voltage, real, 16586 long
    v(x1.xlo.pt2)       : voltage, real, 16586 long
    v(x1.xlo.pt3)       : voltage, real, 16586 long
    v(x1.xlo.xcl.f1x)   : voltage, real, 16586 long
    v(x1.xlo.xcl.f2x)   : voltage, real, 16586 long
    v(x1.xlo.xcl.f3x)   : voltage, real, 16586 long
    v(x1.xlo.xcl.f4x)   : voltage, real, 16586 long
    v(x1.xlo.xcl.t1x)   : voltage, real, 16586 long
    v(x1.xlo.xcl.t2x)   : voltage, real, 16586 long
    v(x1.xlo.xcl.t3x)   : voltage, real, 16586 long
    v(x1.xlo.xcl.t4x)   : voltage, real, 16586 long
    v(x1.xlo.xcl.xf1d.nf): voltage, real, 16586 long
    v(x1.xlo.xcl.xf1d.nm1): voltage, real, 16586 long
    v(x1.xlo.xcl.xf2d.nf): voltage, real, 16586 long
    v(x1.xlo.xcl.xf2d.nm1): voltage, real, 16586 long
    v(x1.xlo.xcl.xf2d.nm2): voltage, real, 16586 long
    v(x1.xlo.xcl.xf2d.nm3): voltage, real, 16586 long
    v(x1.xlo.xcl.xf3d.nf): voltage, real, 16586 long
    v(x1.xlo.xcl.xf3d.nm1): voltage, real, 16586 long
    v(x1.xlo.xcl.xf3d.nm2): voltage, real, 16586 long
    v(x1.xlo.xcl.xf3d.nm3): voltage, real, 16586 long
    v(x1.xlo.xcl.xf3d.nm4): voltage, real, 16586 long
    v(x1.xlo.xcl.xf3d.nm5): voltage, real, 16586 long
    v(x1.xlo.xcl.xf3d.nm6): voltage, real, 16586 long
    v(x1.xlo.xcl.xf4d.nf): voltage, real, 16586 long
    v(x1.xlo.xcl.xf4d.nm1): voltage, real, 16586 long
    v(x1.xlo.xcl.xf4d.nm10): voltage, real, 16586 long
    v(x1.xlo.xcl.xf4d.nm2): voltage, real, 16586 long
    v(x1.xlo.xcl.xf4d.nm3): voltage, real, 16586 long
    v(x1.xlo.xcl.xf4d.nm4): voltage, real, 16586 long
    v(x1.xlo.xcl.xf4d.nm5): voltage, real, 16586 long
    v(x1.xlo.xcl.xf4d.nm6): voltage, real, 16586 long
    v(x1.xlo.xcl.xf4d.nm7): voltage, real, 16586 long
    v(x1.xlo.xcl.xf4d.nm8): voltage, real, 16586 long
    v(x1.xlo.xcl.xf4d.nm9): voltage, real, 16586 long
    v(x1.xlo.xcl.xt1d.nf): voltage, real, 16586 long
    v(x1.xlo.xcl.xt1d.nm1): voltage, real, 16586 long
    v(x1.xlo.xcl.xt2d.nf): voltage, real, 16586 long
    v(x1.xlo.xcl.xt2d.nm1): voltage, real, 16586 long
    v(x1.xlo.xcl.xt2d.nm2): voltage, real, 16586 long
    v(x1.xlo.xcl.xt2d.nm3): voltage, real, 16586 long
    v(x1.xlo.xcl.xt3d.nf): voltage, real, 16586 long
    v(x1.xlo.xcl.xt3d.nm1): voltage, real, 16586 long
    v(x1.xlo.xcl.xt3d.nm2): voltage, real, 16586 long
    v(x1.xlo.xcl.xt3d.nm3): voltage, real, 16586 long
    v(x1.xlo.xcl.xt3d.nm4): voltage, real, 16586 long
    v(x1.xlo.xcl.xt3d.nm5): voltage, real, 16586 long
    v(x1.xlo.xcl.xt3d.nm6): voltage, real, 16586 long
    v(x1.xlo.xcl.xt4d.nf): voltage, real, 16586 long
    v(x1.xlo.xcl.xt4d.nm1): voltage, real, 16586 long
    v(x1.xlo.xcl.xt4d.nm10): voltage, real, 16586 long
    v(x1.xlo.xcl.xt4d.nm2): voltage, real, 16586 long
    v(x1.xlo.xcl.xt4d.nm3): voltage, real, 16586 long
    v(x1.xlo.xcl.xt4d.nm4): voltage, real, 16586 long
    v(x1.xlo.xcl.xt4d.nm5): voltage, real, 16586 long
    v(x1.xlo.xcl.xt4d.nm6): voltage, real, 16586 long
    v(x1.xlo.xcl.xt4d.nm7): voltage, real, 16586 long
    v(x1.xlo.xcl.xt4d.nm8): voltage, real, 16586 long
    v(x1.xlo.xcl.xt4d.nm9): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.fx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.gx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.kx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.tx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.xfd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.xfd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.xfd.nm2): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.xgd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.xgd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.xkd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.xkd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.xtd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.xtd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb0.xtd.nm2): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.fx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.gx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.kx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.tx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.xfd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.xfd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.xfd.nm2): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.xgd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.xgd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.xkd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.xkd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.xtd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.xtd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb1.xtd.nm2): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.fx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.gx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.kx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.tx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.xfd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.xfd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.xfd.nm2): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.xgd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.xgd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.xkd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.xkd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.xtd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.xtd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb2.xtd.nm2): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.fx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.gx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.kx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.tx): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.xfd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.xfd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.xfd.nm2): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.xgd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.xgd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.xkd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.xkd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.xtd.nf): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.xtd.nm1): voltage, real, 16586 long
    v(x1.xlo.xpg.xb3.xtd.nm2): voltage, real, 16586 long
    v(x1.xlo.xpz.d0)    : voltage, real, 16586 long
    v(x1.xlo.xpz.d1)    : voltage, real, 16586 long
    v(x1.xlo.xpz.d2)    : voltage, real, 16586 long
    v(x1.xlo.xpz.d3)    : voltage, real, 16586 long
    v(x1.xlo.xpz.d4)    : voltage, real, 16586 long
    v(x1.xlo.xpz.d5)    : voltage, real, 16586 long
    v(x1.xlo.xpz.d6)    : voltage, real, 16586 long
    v(x1.xlo.xpz.pb)    : voltage, real, 16586 long
    v(x1.xlo.xpz.pbb)   : voltage, real, 16586 long
    v(x1.xlo.xpz.xpn.ns1): voltage, real, 16586 long
    v(x1.xlo.xsm.x0x)   : voltage, real, 16586 long
    v(x1.xlo.xsm.x1x)   : voltage, real, 16586 long
    v(x1.xlo.xsm.x2x)   : voltage, real, 16586 long
    v(x1.xlo.xsm.x3x)   : voltage, real, 16586 long
    v(x1.xlo.xsm.xx0d.nf): voltage, real, 16586 long
    v(x1.xlo.xsm.xx0d.nm1): voltage, real, 16586 long
    v(x1.xlo.xsm.xx0d.nm2): voltage, real, 16586 long
    v(x1.xlo.xsm.xx1d.nf): voltage, real, 16586 long
    v(x1.xlo.xsm.xx1d.nm1): voltage, real, 16586 long
    v(x1.xlo.xsm.xx1d.nm2): voltage, real, 16586 long
    v(x1.xlo.xsm.xx2d.nf): voltage, real, 16586 long
    v(x1.xlo.xsm.xx2d.nm1): voltage, real, 16586 long
    v(x1.xlo.xsm.xx2d.nm2): voltage, real, 16586 long
    v(x1.xlo.xsm.xx3d.nf): voltage, real, 16586 long
    v(x1.xlo.xsm.xx3d.nm1): voltage, real, 16586 long
    v(x1.xlo.xsm.xx3d.nm2): voltage, real, 16586 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P2_Q3_simd8_mode1<itle=SahilSindiri_2025102065_IT3_P2_Q3_simd8_mode1_                         pre
ngspice 113 -> plot v(clk)+18 v(x1.xlo.ck)+16 v(c0)+14 v(c8)+12 v(s7)+10 v(s6<18 v(x1.xlo.ck)+16 v(c0)+14 v(c8)+12 v(s7)+10 v(s6)                         +8 v(s5)+6 v(s4)+4 v(s3)+<4 v(c8)+12 v(s7)+10 v(s6)+8 v(s5)+6 v(s4)+4 v(s3)+2                          v(s0) xlimit 7200p 13500<8 v(s5)+6 v(s4)+4 v(s3)+2 v(s0) xlimit 7200p 13500p                         
ngspice 114 -> 