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

load tb_sum_post.raw
Loading raw data file ("tb_sum_post.raw") ...
done.
Title:  domino sum post
Name: Transient Analysis
Date: Mon Nov 30 16:21:16  2026

Here are the vectors currently active:

Title: domino sum post
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 16:21:16  2026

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
    v(xs.dao22_0/a_14_18#): voltage, real, 16143 long
    v(xs.dao22_0/a_24_18#): voltage, real, 16143 long
    v(xs.dao22_0/a_54_18#): voltage, real, 16143 long
    v(xs.dao22_1/a_14_18#): voltage, real, 16143 long
    v(xs.dao22_1/a_24_18#): voltage, real, 16143 long
    v(xs.dao22_1/a_54_18#): voltage, real, 16143 long
    v(xs.dao22_2/a_14_18#): voltage, real, 16143 long
    v(xs.dao22_2/a_24_18#): voltage, real, 16143 long
    v(xs.dao22_2/a_54_18#): voltage, real, 16143 long
    v(xs.dao22_3/a_14_18#): voltage, real, 16143 long
    v(xs.dao22_3/a_24_18#): voltage, real, 16143 long
    v(xs.dao22_3/a_54_18#): voltage, real, 16143 long
    v(xs.keep_0/y)      : voltage, real, 16143 long
    v(xs.keep_1/y)      : voltage, real, 16143 long
    v(xs.keep_2/y)      : voltage, real, 16143 long
    v(xs.keep_3/y)      : voltage, real, 16143 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q5_SUM_post_bi<itle=SahilSindiri_2025102065_IT3_P1_Q5_SUM_post_bit                         0
ngspice 113 -> plot v(ck)+6 v(pt0)+4 v(ct0)+2 v(s0)
ngspice 114 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q5_SUM_post_al<itle=SahilSindiri_2025102065_IT3_P1_Q5_SUM_post_all                         
ngspice 115 -> plot v(ck)+8 v(s3)+6 v(s2)+4 v(s1)+2 v(s0)
ngspice 116 -> 