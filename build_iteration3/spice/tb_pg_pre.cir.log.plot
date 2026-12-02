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
Title:  domino pg pre
Name: Transient Analysis
Date: Mon Nov 30 15:59:03  2026

Here are the vectors currently active:

Title: domino pg pre
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 15:59:03  2026

    i(vaf0)             : current, real, 18161 long
    i(vaf1)             : current, real, 18161 long
    i(vaf2)             : current, real, 18161 long
    i(vaf3)             : current, real, 18161 long
    i(vat0)             : current, real, 18161 long
    i(vat1)             : current, real, 18161 long
    i(vat2)             : current, real, 18161 long
    i(vat3)             : current, real, 18161 long
    i(vbf0)             : current, real, 18161 long
    i(vbf1)             : current, real, 18161 long
    i(vbf2)             : current, real, 18161 long
    i(vbf3)             : current, real, 18161 long
    i(vbt0)             : current, real, 18161 long
    i(vbt1)             : current, real, 18161 long
    i(vbt2)             : current, real, 18161 long
    i(vbt3)             : current, real, 18161 long
    i(vck)              : current, real, 18161 long
    i(vdd)              : current, real, 18161 long
    time                : time, real, 18161 long [default scale]
    v(af0)              : voltage, real, 18161 long
    v(af1)              : voltage, real, 18161 long
    v(af2)              : voltage, real, 18161 long
    v(af3)              : voltage, real, 18161 long
    v(at0)              : voltage, real, 18161 long
    v(at1)              : voltage, real, 18161 long
    v(at2)              : voltage, real, 18161 long
    v(at3)              : voltage, real, 18161 long
    v(bf0)              : voltage, real, 18161 long
    v(bf1)              : voltage, real, 18161 long
    v(bf2)              : voltage, real, 18161 long
    v(bf3)              : voltage, real, 18161 long
    v(bt0)              : voltage, real, 18161 long
    v(bt1)              : voltage, real, 18161 long
    v(bt2)              : voltage, real, 18161 long
    v(bt3)              : voltage, real, 18161 long
    v(ck)               : voltage, real, 18161 long
    v(g0)               : voltage, real, 18161 long
    v(g1)               : voltage, real, 18161 long
    v(g2)               : voltage, real, 18161 long
    v(g3)               : voltage, real, 18161 long
    v(k0)               : voltage, real, 18161 long
    v(k1)               : voltage, real, 18161 long
    v(k2)               : voltage, real, 18161 long
    v(k3)               : voltage, real, 18161 long
    v(pf0)              : voltage, real, 18161 long
    v(pf1)              : voltage, real, 18161 long
    v(pf2)              : voltage, real, 18161 long
    v(pf3)              : voltage, real, 18161 long
    v(pt0)              : voltage, real, 18161 long
    v(pt1)              : voltage, real, 18161 long
    v(pt2)              : voltage, real, 18161 long
    v(pt3)              : voltage, real, 18161 long
    v(vdd)              : voltage, real, 18161 long
    v(xpg.xb0.fx)       : voltage, real, 18161 long
    v(xpg.xb0.gx)       : voltage, real, 18161 long
    v(xpg.xb0.kx)       : voltage, real, 18161 long
    v(xpg.xb0.tx)       : voltage, real, 18161 long
    v(xpg.xb0.xfd.nf)   : voltage, real, 18161 long
    v(xpg.xb0.xfd.nm1)  : voltage, real, 18161 long
    v(xpg.xb0.xfd.nm2)  : voltage, real, 18161 long
    v(xpg.xb0.xgd.nf)   : voltage, real, 18161 long
    v(xpg.xb0.xgd.nm1)  : voltage, real, 18161 long
    v(xpg.xb0.xkd.nf)   : voltage, real, 18161 long
    v(xpg.xb0.xkd.nm1)  : voltage, real, 18161 long
    v(xpg.xb0.xtd.nf)   : voltage, real, 18161 long
    v(xpg.xb0.xtd.nm1)  : voltage, real, 18161 long
    v(xpg.xb0.xtd.nm2)  : voltage, real, 18161 long
    v(xpg.xb1.fx)       : voltage, real, 18161 long
    v(xpg.xb1.gx)       : voltage, real, 18161 long
    v(xpg.xb1.kx)       : voltage, real, 18161 long
    v(xpg.xb1.tx)       : voltage, real, 18161 long
    v(xpg.xb1.xfd.nf)   : voltage, real, 18161 long
    v(xpg.xb1.xfd.nm1)  : voltage, real, 18161 long
    v(xpg.xb1.xfd.nm2)  : voltage, real, 18161 long
    v(xpg.xb1.xgd.nf)   : voltage, real, 18161 long
    v(xpg.xb1.xgd.nm1)  : voltage, real, 18161 long
    v(xpg.xb1.xkd.nf)   : voltage, real, 18161 long
    v(xpg.xb1.xkd.nm1)  : voltage, real, 18161 long
    v(xpg.xb1.xtd.nf)   : voltage, real, 18161 long
    v(xpg.xb1.xtd.nm1)  : voltage, real, 18161 long
    v(xpg.xb1.xtd.nm2)  : voltage, real, 18161 long
    v(xpg.xb2.fx)       : voltage, real, 18161 long
    v(xpg.xb2.gx)       : voltage, real, 18161 long
    v(xpg.xb2.kx)       : voltage, real, 18161 long
    v(xpg.xb2.tx)       : voltage, real, 18161 long
    v(xpg.xb2.xfd.nf)   : voltage, real, 18161 long
    v(xpg.xb2.xfd.nm1)  : voltage, real, 18161 long
    v(xpg.xb2.xfd.nm2)  : voltage, real, 18161 long
    v(xpg.xb2.xgd.nf)   : voltage, real, 18161 long
    v(xpg.xb2.xgd.nm1)  : voltage, real, 18161 long
    v(xpg.xb2.xkd.nf)   : voltage, real, 18161 long
    v(xpg.xb2.xkd.nm1)  : voltage, real, 18161 long
    v(xpg.xb2.xtd.nf)   : voltage, real, 18161 long
    v(xpg.xb2.xtd.nm1)  : voltage, real, 18161 long
    v(xpg.xb2.xtd.nm2)  : voltage, real, 18161 long
    v(xpg.xb3.fx)       : voltage, real, 18161 long
    v(xpg.xb3.gx)       : voltage, real, 18161 long
    v(xpg.xb3.kx)       : voltage, real, 18161 long
    v(xpg.xb3.tx)       : voltage, real, 18161 long
    v(xpg.xb3.xfd.nf)   : voltage, real, 18161 long
    v(xpg.xb3.xfd.nm1)  : voltage, real, 18161 long
    v(xpg.xb3.xfd.nm2)  : voltage, real, 18161 long
    v(xpg.xb3.xgd.nf)   : voltage, real, 18161 long
    v(xpg.xb3.xgd.nm1)  : voltage, real, 18161 long
    v(xpg.xb3.xkd.nf)   : voltage, real, 18161 long
    v(xpg.xb3.xkd.nm1)  : voltage, real, 18161 long
    v(xpg.xb3.xtd.nf)   : voltage, real, 18161 long
    v(xpg.xb3.xtd.nm1)  : voltage, real, 18161 long
    v(xpg.xb3.xtd.nm2)  : voltage, real, 18161 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q3_PG_bit0
ngspice 113 -> plot v(ck)+12 v(at0)+10 v(bt0)+8 v(g0)+6 v(k0)+4 v(pt0)+2 v(pf<2 v(at0)+10 v(bt0)+8 v(g0)+6 v(k0)+4 v(pt0)+2 v(pf0                         )
ngspice 114 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q3_PG_all
ngspice 115 -> plot v(ck)+16 v(pt3)+14 v(pt2)+12 v(pt1)+10 v(pt0)+8 v(g3)+6 v<6 v(pt3)+14 v(pt2)+12 v(pt1)+10 v(pt0)+8 v(g3)+6 v(                         g2)+4 v(g1)+2 v(g0)
ngspice 116 -> 