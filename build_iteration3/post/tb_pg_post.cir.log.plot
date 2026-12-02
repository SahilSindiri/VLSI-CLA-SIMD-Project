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

load tb_pg_post.raw
Loading raw data file ("tb_pg_post.raw") ...
done.
Title:  domino pg post
Name: Transient Analysis
Date: Mon Nov 30 16:20:48  2026

Here are the vectors currently active:

Title: domino pg post
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 16:20:48  2026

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
    v(xpg.dand2_0/a_14_18#): voltage, real, 18161 long
    v(xpg.dand2_0/a_24_18#): voltage, real, 18161 long
    v(xpg.dand2_1/a_14_18#): voltage, real, 18161 long
    v(xpg.dand2_1/a_24_18#): voltage, real, 18161 long
    v(xpg.dand2_2/a_14_18#): voltage, real, 18161 long
    v(xpg.dand2_2/a_24_18#): voltage, real, 18161 long
    v(xpg.dand2_3/a_14_18#): voltage, real, 18161 long
    v(xpg.dand2_3/a_24_18#): voltage, real, 18161 long
    v(xpg.dand2_4/a_14_18#): voltage, real, 18161 long
    v(xpg.dand2_4/a_24_18#): voltage, real, 18161 long
    v(xpg.dand2_5/a_14_18#): voltage, real, 18161 long
    v(xpg.dand2_5/a_24_18#): voltage, real, 18161 long
    v(xpg.dand2_6/a_14_18#): voltage, real, 18161 long
    v(xpg.dand2_6/a_24_18#): voltage, real, 18161 long
    v(xpg.dand2_7/a_14_18#): voltage, real, 18161 long
    v(xpg.dand2_7/a_24_18#): voltage, real, 18161 long
    v(xpg.dao22_0/a_14_18#): voltage, real, 18161 long
    v(xpg.dao22_0/a_24_18#): voltage, real, 18161 long
    v(xpg.dao22_0/a_54_18#): voltage, real, 18161 long
    v(xpg.dao22_1/a_14_18#): voltage, real, 18161 long
    v(xpg.dao22_1/a_24_18#): voltage, real, 18161 long
    v(xpg.dao22_1/a_54_18#): voltage, real, 18161 long
    v(xpg.dao22_2/a_14_18#): voltage, real, 18161 long
    v(xpg.dao22_2/a_24_18#): voltage, real, 18161 long
    v(xpg.dao22_2/a_54_18#): voltage, real, 18161 long
    v(xpg.dao22_3/a_14_18#): voltage, real, 18161 long
    v(xpg.dao22_3/a_24_18#): voltage, real, 18161 long
    v(xpg.dao22_3/a_54_18#): voltage, real, 18161 long
    v(xpg.dao22_4/a_14_18#): voltage, real, 18161 long
    v(xpg.dao22_4/a_24_18#): voltage, real, 18161 long
    v(xpg.dao22_4/a_54_18#): voltage, real, 18161 long
    v(xpg.dao22_5/a_14_18#): voltage, real, 18161 long
    v(xpg.dao22_5/a_24_18#): voltage, real, 18161 long
    v(xpg.dao22_5/a_54_18#): voltage, real, 18161 long
    v(xpg.dao22_6/a_14_18#): voltage, real, 18161 long
    v(xpg.dao22_6/a_24_18#): voltage, real, 18161 long
    v(xpg.dao22_6/a_54_18#): voltage, real, 18161 long
    v(xpg.dao22_7/a_14_18#): voltage, real, 18161 long
    v(xpg.dao22_7/a_24_18#): voltage, real, 18161 long
    v(xpg.dao22_7/a_54_18#): voltage, real, 18161 long
    v(xpg.keep_0/y)     : voltage, real, 18161 long
    v(xpg.keep_1/y)     : voltage, real, 18161 long
    v(xpg.keep_10/y)    : voltage, real, 18161 long
    v(xpg.keep_11/y)    : voltage, real, 18161 long
    v(xpg.keep_12/y)    : voltage, real, 18161 long
    v(xpg.keep_13/y)    : voltage, real, 18161 long
    v(xpg.keep_14/y)    : voltage, real, 18161 long
    v(xpg.keep_15/y)    : voltage, real, 18161 long
    v(xpg.keep_2/y)     : voltage, real, 18161 long
    v(xpg.keep_3/y)     : voltage, real, 18161 long
    v(xpg.keep_4/y)     : voltage, real, 18161 long
    v(xpg.keep_5/y)     : voltage, real, 18161 long
    v(xpg.keep_6/y)     : voltage, real, 18161 long
    v(xpg.keep_7/y)     : voltage, real, 18161 long
    v(xpg.keep_8/y)     : voltage, real, 18161 long
    v(xpg.keep_9/y)     : voltage, real, 18161 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q5_PG_post_bit<itle=SahilSindiri_2025102065_IT3_P1_Q5_PG_post_bit0                         
ngspice 113 -> plot v(ck)+12 v(at0)+10 v(bt0)+8 v(g0)+6 v(k0)+4 v(pt0)+2 v(pf<2 v(at0)+10 v(bt0)+8 v(g0)+6 v(k0)+4 v(pt0)+2 v(pf0                         )
ngspice 114 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q5_PG_post_all
ngspice 115 -> plot v(ck)+16 v(pt3)+14 v(pt2)+12 v(pt1)+10 v(pt0)+8 v(g3)+6 v<6 v(pt3)+14 v(pt2)+12 v(pt1)+10 v(pt0)+8 v(g3)+6 v(                         g2)+4 v(g1)+2 v(g0)
ngspice 116 -> 