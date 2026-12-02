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

load tb_sum_pre.raw
Loading raw data file ("tb_sum_pre.raw") ...
done.
Title:  domino sum pre
Name: Transient Analysis
Date: Mon Nov 30 15:59:19  2026

Here are the vectors currently active:

Title: domino sum pre
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 15:59:19  2026

    i(vcf0)             : current, real, 16143 long
    i(vcf1)             : current, real, 16143 long
    i(vcf2)             : current, real, 16143 long
    i(vcf3)             : current, real, 16143 long
    i(vck)              : current, real, 16143 long
    i(vct0)             : current, real, 16143 long
    i(vct1)             : current, real, 16143 long
    i(vct2)             : current, real, 16143 long
    i(vct3)             : current, real, 16143 long
    i(vdd)              : current, real, 16143 long
    i(vpf0)             : current, real, 16143 long
    i(vpf1)             : current, real, 16143 long
    i(vpf2)             : current, real, 16143 long
    i(vpf3)             : current, real, 16143 long
    i(vpt0)             : current, real, 16143 long
    i(vpt1)             : current, real, 16143 long
    i(vpt2)             : current, real, 16143 long
    i(vpt3)             : current, real, 16143 long
    time                : time, real, 16143 long [default scale]
    v(cf0)              : voltage, real, 16143 long
    v(cf1)              : voltage, real, 16143 long
    v(cf2)              : voltage, real, 16143 long
    v(cf3)              : voltage, real, 16143 long
    v(ck)               : voltage, real, 16143 long
    v(ct0)              : voltage, real, 16143 long
    v(ct1)              : voltage, real, 16143 long
    v(ct2)              : voltage, real, 16143 long
    v(ct3)              : voltage, real, 16143 long
    v(pf0)              : voltage, real, 16143 long
    v(pf1)              : voltage, real, 16143 long
    v(pf2)              : voltage, real, 16143 long
    v(pf3)              : voltage, real, 16143 long
    v(pt0)              : voltage, real, 16143 long
    v(pt1)              : voltage, real, 16143 long
    v(pt2)              : voltage, real, 16143 long
    v(pt3)              : voltage, real, 16143 long
    v(s0)               : voltage, real, 16143 long
    v(s1)               : voltage, real, 16143 long
    v(s2)               : voltage, real, 16143 long
    v(s3)               : voltage, real, 16143 long
    v(vdd)              : voltage, real, 16143 long
    v(xs.x0x)           : voltage, real, 16143 long
    v(xs.x1x)           : voltage, real, 16143 long
    v(xs.x2x)           : voltage, real, 16143 long
    v(xs.x3x)           : voltage, real, 16143 long
    v(xs.xx0d.nf)       : voltage, real, 16143 long
    v(xs.xx0d.nm1)      : voltage, real, 16143 long
    v(xs.xx0d.nm2)      : voltage, real, 16143 long
    v(xs.xx1d.nf)       : voltage, real, 16143 long
    v(xs.xx1d.nm1)      : voltage, real, 16143 long
    v(xs.xx1d.nm2)      : voltage, real, 16143 long
    v(xs.xx2d.nf)       : voltage, real, 16143 long
    v(xs.xx2d.nm1)      : voltage, real, 16143 long
    v(xs.xx2d.nm2)      : voltage, real, 16143 long
    v(xs.xx3d.nf)       : voltage, real, 16143 long
    v(xs.xx3d.nm1)      : voltage, real, 16143 long
    v(xs.xx3d.nm2)      : voltage, real, 16143 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q3_SUM_bit0
ngspice 113 -> plot v(ck)+6 v(pt0)+4 v(ct0)+2 v(s0)
ngspice 114 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q3_SUM_all
ngspice 115 -> plot v(ck)+8 v(s3)+6 v(s2)+4 v(s1)+2 v(s0)
ngspice 116 -> 