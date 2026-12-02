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
Title:  cla_pre test
Name: Transient Analysis
Date: Wed Dec  2 11:28:32  2026

Here are the vectors currently active:

Title: cla_pre test
Name: tran1 (Transient Analysis)
Date: Wed Dec  2 11:28:32  2026

    i(vc0)              : current, real, 16050 long
    i(vdd)              : current, real, 16050 long
    i(vg0)              : current, real, 16050 long
    i(vg1)              : current, real, 16050 long
    i(vg2)              : current, real, 16050 long
    i(vgb0)             : current, real, 16050 long
    i(vgb1)             : current, real, 16050 long
    i(vgb2)             : current, real, 16050 long
    i(vgb3)             : current, real, 16050 long
    i(vp0)              : current, real, 16050 long
    i(vp1)              : current, real, 16050 long
    i(vp2)              : current, real, 16050 long
    i(vp3)              : current, real, 16050 long
    time                : time, real, 16050 long [default scale]
    v(c0)               : voltage, real, 16050 long
    v(c1)               : voltage, real, 16050 long
    v(c2)               : voltage, real, 16050 long
    v(c3)               : voltage, real, 16050 long
    v(c4)               : voltage, real, 16050 long
    v(g0)               : voltage, real, 16050 long
    v(g1)               : voltage, real, 16050 long
    v(g2)               : voltage, real, 16050 long
    v(gb0)              : voltage, real, 16050 long
    v(gb1)              : voltage, real, 16050 long
    v(gb2)              : voltage, real, 16050 long
    v(gb3)              : voltage, real, 16050 long
    v(p0)               : voltage, real, 16050 long
    v(p1)               : voltage, real, 16050 long
    v(p2)               : voltage, real, 16050 long
    v(p3)               : voltage, real, 16050 long
    v(vdd)              : voltage, real, 16050 long
    v(xcla.t10)         : voltage, real, 16050 long
    v(xcla.t20)         : voltage, real, 16050 long
    v(xcla.t21)         : voltage, real, 16050 long
    v(xcla.t30)         : voltage, real, 16050 long
    v(xcla.t31)         : voltage, real, 16050 long
    v(xcla.t32)         : voltage, real, 16050 long
    v(xcla.t40)         : voltage, real, 16050 long
    v(xcla.t41)         : voltage, real, 16050 long
    v(xcla.t42)         : voltage, real, 16050 long
    v(xcla.t43)         : voltage, real, 16050 long
    v(xcla.xo1.ns1)     : voltage, real, 16050 long
    v(xcla.xo2.ns1)     : voltage, real, 16050 long
    v(xcla.xo2.ns2)     : voltage, real, 16050 long
    v(xcla.xo3.ns1)     : voltage, real, 16050 long
    v(xcla.xo3.ns2)     : voltage, real, 16050 long
    v(xcla.xo3.ns3)     : voltage, real, 16050 long
    v(xcla.xo4.ns1)     : voltage, real, 16050 long
    v(xcla.xo4.ns2)     : voltage, real, 16050 long
    v(xcla.xo4.ns3)     : voltage, real, 16050 long
    v(xcla.xo4.ns4)     : voltage, real, 16050 long
    v(xcla.xt10.ns1)    : voltage, real, 16050 long
    v(xcla.xt20.ns1)    : voltage, real, 16050 long
    v(xcla.xt20.ns2)    : voltage, real, 16050 long
    v(xcla.xt21.ns1)    : voltage, real, 16050 long
    v(xcla.xt30.ns1)    : voltage, real, 16050 long
    v(xcla.xt30.ns2)    : voltage, real, 16050 long
    v(xcla.xt30.ns3)    : voltage, real, 16050 long
    v(xcla.xt31.ns1)    : voltage, real, 16050 long
    v(xcla.xt31.ns2)    : voltage, real, 16050 long
    v(xcla.xt32.ns1)    : voltage, real, 16050 long
    v(xcla.xt40.ns1)    : voltage, real, 16050 long
    v(xcla.xt40.ns2)    : voltage, real, 16050 long
    v(xcla.xt40.ns3)    : voltage, real, 16050 long
    v(xcla.xt40.ns4)    : voltage, real, 16050 long
    v(xcla.xt41.ns1)    : voltage, real, 16050 long
    v(xcla.xt41.ns2)    : voltage, real, 16050 long
    v(xcla.xt41.ns3)    : voltage, real, 16050 long
    v(xcla.xt42.ns1)    : voltage, real, 16050 long
    v(xcla.xt42.ns2)    : voltage, real, 16050 long
    v(xcla.xt43.ns1)    : voltage, real, 16050 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT4_P1_Q3_CLA
ngspice 113 -> plot v(c0)+8 v(c1)+6 v(c2)+4 v(c3)+2 v(c4)
ngspice 114 -> 