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

load tb_cla_pre.raw
Loading raw data file ("tb_cla_pre.raw") ...
done.
Title:  domino carry look-ahead pre
Name: Transient Analysis
Date: Mon Nov 30 15:59:11  2026

Here are the vectors currently active:

Title: domino carry look-ahead pre
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 15:59:11  2026

    i(vc0f)             : current, real, 18161 long
    i(vc0t)             : current, real, 18161 long
    i(vck)              : current, real, 18161 long
    i(vdd)              : current, real, 18161 long
    i(vg0)              : current, real, 18161 long
    i(vg1)              : current, real, 18161 long
    i(vg2)              : current, real, 18161 long
    i(vg3)              : current, real, 18161 long
    i(vk0)              : current, real, 18161 long
    i(vk1)              : current, real, 18161 long
    i(vk2)              : current, real, 18161 long
    i(vk3)              : current, real, 18161 long
    i(vpt0)             : current, real, 18161 long
    i(vpt1)             : current, real, 18161 long
    i(vpt2)             : current, real, 18161 long
    i(vpt3)             : current, real, 18161 long
    time                : time, real, 18161 long [default scale]
    v(c0f)              : voltage, real, 18161 long
    v(c0t)              : voltage, real, 18161 long
    v(c1f)              : voltage, real, 18161 long
    v(c1t)              : voltage, real, 18161 long
    v(c2f)              : voltage, real, 18161 long
    v(c2t)              : voltage, real, 18161 long
    v(c3f)              : voltage, real, 18161 long
    v(c3t)              : voltage, real, 18161 long
    v(c4f)              : voltage, real, 18161 long
    v(c4t)              : voltage, real, 18161 long
    v(ck)               : voltage, real, 18161 long
    v(g0)               : voltage, real, 18161 long
    v(g1)               : voltage, real, 18161 long
    v(g2)               : voltage, real, 18161 long
    v(g3)               : voltage, real, 18161 long
    v(k0)               : voltage, real, 18161 long
    v(k1)               : voltage, real, 18161 long
    v(k2)               : voltage, real, 18161 long
    v(k3)               : voltage, real, 18161 long
    v(pt0)              : voltage, real, 18161 long
    v(pt1)              : voltage, real, 18161 long
    v(pt2)              : voltage, real, 18161 long
    v(pt3)              : voltage, real, 18161 long
    v(vdd)              : voltage, real, 18161 long
    v(xcla.f1x)         : voltage, real, 18161 long
    v(xcla.f2x)         : voltage, real, 18161 long
    v(xcla.f3x)         : voltage, real, 18161 long
    v(xcla.f4x)         : voltage, real, 18161 long
    v(xcla.t1x)         : voltage, real, 18161 long
    v(xcla.t2x)         : voltage, real, 18161 long
    v(xcla.t3x)         : voltage, real, 18161 long
    v(xcla.t4x)         : voltage, real, 18161 long
    v(xcla.xf1d.nf)     : voltage, real, 18161 long
    v(xcla.xf1d.nm1)    : voltage, real, 18161 long
    v(xcla.xf2d.nf)     : voltage, real, 18161 long
    v(xcla.xf2d.nm1)    : voltage, real, 18161 long
    v(xcla.xf2d.nm2)    : voltage, real, 18161 long
    v(xcla.xf2d.nm3)    : voltage, real, 18161 long
    v(xcla.xf3d.nf)     : voltage, real, 18161 long
    v(xcla.xf3d.nm1)    : voltage, real, 18161 long
    v(xcla.xf3d.nm2)    : voltage, real, 18161 long
    v(xcla.xf3d.nm3)    : voltage, real, 18161 long
    v(xcla.xf3d.nm4)    : voltage, real, 18161 long
    v(xcla.xf3d.nm5)    : voltage, real, 18161 long
    v(xcla.xf3d.nm6)    : voltage, real, 18161 long
    v(xcla.xf4d.nf)     : voltage, real, 18161 long
    v(xcla.xf4d.nm1)    : voltage, real, 18161 long
    v(xcla.xf4d.nm10)   : voltage, real, 18161 long
    v(xcla.xf4d.nm2)    : voltage, real, 18161 long
    v(xcla.xf4d.nm3)    : voltage, real, 18161 long
    v(xcla.xf4d.nm4)    : voltage, real, 18161 long
    v(xcla.xf4d.nm5)    : voltage, real, 18161 long
    v(xcla.xf4d.nm6)    : voltage, real, 18161 long
    v(xcla.xf4d.nm7)    : voltage, real, 18161 long
    v(xcla.xf4d.nm8)    : voltage, real, 18161 long
    v(xcla.xf4d.nm9)    : voltage, real, 18161 long
    v(xcla.xt1d.nf)     : voltage, real, 18161 long
    v(xcla.xt1d.nm1)    : voltage, real, 18161 long
    v(xcla.xt2d.nf)     : voltage, real, 18161 long
    v(xcla.xt2d.nm1)    : voltage, real, 18161 long
    v(xcla.xt2d.nm2)    : voltage, real, 18161 long
    v(xcla.xt2d.nm3)    : voltage, real, 18161 long
    v(xcla.xt3d.nf)     : voltage, real, 18161 long
    v(xcla.xt3d.nm1)    : voltage, real, 18161 long
    v(xcla.xt3d.nm2)    : voltage, real, 18161 long
    v(xcla.xt3d.nm3)    : voltage, real, 18161 long
    v(xcla.xt3d.nm4)    : voltage, real, 18161 long
    v(xcla.xt3d.nm5)    : voltage, real, 18161 long
    v(xcla.xt3d.nm6)    : voltage, real, 18161 long
    v(xcla.xt4d.nf)     : voltage, real, 18161 long
    v(xcla.xt4d.nm1)    : voltage, real, 18161 long
    v(xcla.xt4d.nm10)   : voltage, real, 18161 long
    v(xcla.xt4d.nm2)    : voltage, real, 18161 long
    v(xcla.xt4d.nm3)    : voltage, real, 18161 long
    v(xcla.xt4d.nm4)    : voltage, real, 18161 long
    v(xcla.xt4d.nm5)    : voltage, real, 18161 long
    v(xcla.xt4d.nm6)    : voltage, real, 18161 long
    v(xcla.xt4d.nm7)    : voltage, real, 18161 long
    v(xcla.xt4d.nm8)    : voltage, real, 18161 long
    v(xcla.xt4d.nm9)    : voltage, real, 18161 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q3_CLA
ngspice 113 -> plot v(ck)+18 v(c0t)+16 v(c4t)+14 v(c3t)+12 v(c2t)+10 v(c1t)+8<8 v(c0t)+16 v(c4t)+14 v(c3t)+12 v(c2t)+10 v(c1t)+8                          v(c4f)+6 v(c3f)+4 v(c2f)+<t)+12 v(c2t)+10 v(c1t)+8 v(c4f)+6 v(c3f)+4 v(c2f)+2                          v(c1f)
ngspice 114 -> 