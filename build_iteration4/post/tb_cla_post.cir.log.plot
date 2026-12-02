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

load tb_cla_post.raw
Loading raw data file ("tb_cla_post.raw") ...
done.
Title:  cla_post test
Name: Transient Analysis
Date: Wed Dec  2 11:28:39  2026

Here are the vectors currently active:

Title: cla_post test
Name: tran1 (Transient Analysis)
Date: Wed Dec  2 11:28:39  2026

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
    v(xcla.nand2_0/a_14_18#): voltage, real, 16050 long
    v(xcla.nand2_0/y)   : voltage, real, 16050 long
    v(xcla.nand2_1/a_14_18#): voltage, real, 16050 long
    v(xcla.nand2_2/a_14_18#): voltage, real, 16050 long
    v(xcla.nand2_2/y)   : voltage, real, 16050 long
    v(xcla.nand2_3/a_14_18#): voltage, real, 16050 long
    v(xcla.nand2_3/y)   : voltage, real, 16050 long
    v(xcla.nand2_4/a_14_18#): voltage, real, 16050 long
    v(xcla.nand2_4/y)   : voltage, real, 16050 long
    v(xcla.nand3_0/a_14_18#): voltage, real, 16050 long
    v(xcla.nand3_0/a_24_18#): voltage, real, 16050 long
    v(xcla.nand3_0/y)   : voltage, real, 16050 long
    v(xcla.nand3_1/a_14_18#): voltage, real, 16050 long
    v(xcla.nand3_1/a_24_18#): voltage, real, 16050 long
    v(xcla.nand3_2/a_14_18#): voltage, real, 16050 long
    v(xcla.nand3_2/a_24_18#): voltage, real, 16050 long
    v(xcla.nand3_2/y)   : voltage, real, 16050 long
    v(xcla.nand3_3/a_14_18#): voltage, real, 16050 long
    v(xcla.nand3_3/a_24_18#): voltage, real, 16050 long
    v(xcla.nand3_3/y)   : voltage, real, 16050 long
    v(xcla.nand4_0/a_14_18#): voltage, real, 16050 long
    v(xcla.nand4_0/a_24_18#): voltage, real, 16050 long
    v(xcla.nand4_0/a_34_18#): voltage, real, 16050 long
    v(xcla.nand4_0/y)   : voltage, real, 16050 long
    v(xcla.nand4_1/a_14_18#): voltage, real, 16050 long
    v(xcla.nand4_1/a_24_18#): voltage, real, 16050 long
    v(xcla.nand4_1/a_34_18#): voltage, real, 16050 long
    v(xcla.nand4_2/a_14_18#): voltage, real, 16050 long
    v(xcla.nand4_2/a_24_18#): voltage, real, 16050 long
    v(xcla.nand4_2/a_34_18#): voltage, real, 16050 long
    v(xcla.nand4_2/y)   : voltage, real, 16050 long
    v(xcla.nand5_0/a_14_18#): voltage, real, 16050 long
    v(xcla.nand5_0/a_24_18#): voltage, real, 16050 long
    v(xcla.nand5_0/a_34_18#): voltage, real, 16050 long
    v(xcla.nand5_0/a_44_18#): voltage, real, 16050 long
    v(xcla.nand5_0/y)   : voltage, real, 16050 long
    v(xcla.nand5_1/a_14_18#): voltage, real, 16050 long
    v(xcla.nand5_1/a_24_18#): voltage, real, 16050 long
    v(xcla.nand5_1/a_34_18#): voltage, real, 16050 long
    v(xcla.nand5_1/a_44_18#): voltage, real, 16050 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT4_P1_Q5_CLA_post
ngspice 113 -> plot v(c0)+8 v(c1)+6 v(c2)+4 v(c3)+2 v(c4)
ngspice 114 -> 