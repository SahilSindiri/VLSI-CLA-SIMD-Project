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
Title:  sum_post test
Name: Transient Analysis
Date: Wed Dec  2 11:28:55  2026

Here are the vectors currently active:

Title: sum_post test
Name: tran1 (Transient Analysis)
Date: Wed Dec  2 11:28:55  2026

    i(vc0)              : current, real, 16050 long
    i(vc1)              : current, real, 16050 long
    i(vc2)              : current, real, 16050 long
    i(vc3)              : current, real, 16050 long
    i(vdd)              : current, real, 16050 long
    i(vp0)              : current, real, 16050 long
    i(vp1)              : current, real, 16050 long
    i(vp2)              : current, real, 16050 long
    i(vp3)              : current, real, 16050 long
    time                : time, real, 16050 long [default scale]
    v(c0)               : voltage, real, 16050 long
    v(c1)               : voltage, real, 16050 long
    v(c2)               : voltage, real, 16050 long
    v(c3)               : voltage, real, 16050 long
    v(p0)               : voltage, real, 16050 long
    v(p1)               : voltage, real, 16050 long
    v(p2)               : voltage, real, 16050 long
    v(p3)               : voltage, real, 16050 long
    v(s0)               : voltage, real, 16050 long
    v(s1)               : voltage, real, 16050 long
    v(s2)               : voltage, real, 16050 long
    v(s3)               : voltage, real, 16050 long
    v(vdd)              : voltage, real, 16050 long
    v(xs.aoi22_0/a_14_84#): voltage, real, 16050 long
    v(xs.aoi22_0/a_34_18#): voltage, real, 16050 long
    v(xs.aoi22_0/a_6_18#): voltage, real, 16050 long
    v(xs.aoi22_1/a_14_84#): voltage, real, 16050 long
    v(xs.aoi22_1/a_34_18#): voltage, real, 16050 long
    v(xs.aoi22_1/a_6_18#): voltage, real, 16050 long
    v(xs.aoi22_2/a_14_84#): voltage, real, 16050 long
    v(xs.aoi22_2/a_34_18#): voltage, real, 16050 long
    v(xs.aoi22_2/a_6_18#): voltage, real, 16050 long
    v(xs.aoi22_3/a_14_84#): voltage, real, 16050 long
    v(xs.aoi22_3/a_34_18#): voltage, real, 16050 long
    v(xs.aoi22_3/a_6_18#): voltage, real, 16050 long
    v(xs.inv_0/y)       : voltage, real, 16050 long
    v(xs.inv_1/y)       : voltage, real, 16050 long
    v(xs.inv_2/y)       : voltage, real, 16050 long
    v(xs.inv_3/y)       : voltage, real, 16050 long
    v(xs.inv_4/y)       : voltage, real, 16050 long
    v(xs.inv_5/y)       : voltage, real, 16050 long
    v(xs.inv_6/y)       : voltage, real, 16050 long
    v(xs.inv_7/y)       : voltage, real, 16050 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT4_P1_Q5_SUM_post_bi<itle=SahilSindiri_2025102065_IT4_P1_Q5_SUM_post_bit                         0
ngspice 113 -> plot v(p0)+4 v(c0)+2 v(s0)
ngspice 114 -> set curplottitle=SahilSindiri_2025102065_IT4_P1_Q5_SUM_post_al<itle=SahilSindiri_2025102065_IT4_P1_Q5_SUM_post_all                         
ngspice 115 -> plot v(s3)+6 v(s2)+4 v(s1)+2 v(s0)
ngspice 116 -> 