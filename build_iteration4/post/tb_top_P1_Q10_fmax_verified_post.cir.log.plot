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

load tb_top_P1_Q10_fmax_verified_post.raw
Loading raw data file ("tb_top_P1_Q10_fmax_verified_post.raw") ...
done.
Title:  top_p1_q10_fmax_verified_post registered cla adder
Name: Transient Analysis
Date: Wed Dec  2 11:49:30  2026

Here are the vectors currently active:

Title: top_p1_q10_fmax_verified_post registered cla adder
Name: tran1 (Transient Analysis)
Date: Wed Dec  2 11:49:30  2026

    i(va0)              : current, real, 12986 long
    i(va1)              : current, real, 12986 long
    i(va2)              : current, real, 12986 long
    i(va3)              : current, real, 12986 long
    i(vb0)              : current, real, 12986 long
    i(vb1)              : current, real, 12986 long
    i(vb2)              : current, real, 12986 long
    i(vb3)              : current, real, 12986 long
    i(vcin)             : current, real, 12986 long
    i(vclk)             : current, real, 12986 long
    i(vdd)              : current, real, 12986 long
    time                : time, real, 12986 long [default scale]
    v(a0)               : voltage, real, 12986 long
    v(a1)               : voltage, real, 12986 long
    v(a2)               : voltage, real, 12986 long
    v(a3)               : voltage, real, 12986 long
    v(b0)               : voltage, real, 12986 long
    v(b1)               : voltage, real, 12986 long
    v(b2)               : voltage, real, 12986 long
    v(b3)               : voltage, real, 12986 long
    v(cin)              : voltage, real, 12986 long
    v(clk)              : voltage, real, 12986 long
    v(cq4)              : voltage, real, 12986 long
    v(sq0)              : voltage, real, 12986 long
    v(sq1)              : voltage, real, 12986 long
    v(sq2)              : voltage, real, 12986 long
    v(sq3)              : voltage, real, 12986 long
    v(vdd)              : voltage, real, 12986 long
    v(xtop.ad_c1)       : voltage, real, 12986 long
    v(xtop.ad_c2)       : voltage, real, 12986 long
    v(xtop.ad_c3)       : voltage, real, 12986 long
    v(xtop.ad_cl_t10)   : voltage, real, 12986 long
    v(xtop.ad_cl_t20)   : voltage, real, 12986 long
    v(xtop.ad_cl_t21)   : voltage, real, 12986 long
    v(xtop.ad_cl_t30)   : voltage, real, 12986 long
    v(xtop.ad_cl_t31)   : voltage, real, 12986 long
    v(xtop.ad_cl_t32)   : voltage, real, 12986 long
    v(xtop.ad_cl_t40)   : voltage, real, 12986 long
    v(xtop.ad_cl_t41)   : voltage, real, 12986 long
    v(xtop.ad_cl_t42)   : voltage, real, 12986 long
    v(xtop.ad_cl_t43)   : voltage, real, 12986 long
    v(xtop.ad_g0)       : voltage, real, 12986 long
    v(xtop.ad_g1)       : voltage, real, 12986 long
    v(xtop.ad_g2)       : voltage, real, 12986 long
    v(xtop.ad_g3)       : voltage, real, 12986 long
    v(xtop.ad_gb0)      : voltage, real, 12986 long
    v(xtop.ad_gb1)      : voltage, real, 12986 long
    v(xtop.ad_gb2)      : voltage, real, 12986 long
    v(xtop.ad_gb3)      : voltage, real, 12986 long
    v(xtop.ad_p0)       : voltage, real, 12986 long
    v(xtop.ad_p1)       : voltage, real, 12986 long
    v(xtop.ad_p2)       : voltage, real, 12986 long
    v(xtop.ad_p3)       : voltage, real, 12986 long
    v(xtop.ad_pg_b0_an) : voltage, real, 12986 long
    v(xtop.ad_pg_b0_bn) : voltage, real, 12986 long
    v(xtop.ad_pg_b1_an) : voltage, real, 12986 long
    v(xtop.ad_pg_b1_bn) : voltage, real, 12986 long
    v(xtop.ad_pg_b2_an) : voltage, real, 12986 long
    v(xtop.ad_pg_b2_bn) : voltage, real, 12986 long
    v(xtop.ad_pg_b3_an) : voltage, real, 12986 long
    v(xtop.ad_pg_b3_bn) : voltage, real, 12986 long
    v(xtop.ad_sm_x0_an) : voltage, real, 12986 long
    v(xtop.ad_sm_x0_bn) : voltage, real, 12986 long
    v(xtop.ad_sm_x1_an) : voltage, real, 12986 long
    v(xtop.ad_sm_x1_bn) : voltage, real, 12986 long
    v(xtop.ad_sm_x2_an) : voltage, real, 12986 long
    v(xtop.ad_sm_x2_bn) : voltage, real, 12986 long
    v(xtop.ad_sm_x3_an) : voltage, real, 12986 long
    v(xtop.ad_sm_x3_bn) : voltage, real, 12986 long
    v(xtop.aoi22_0/a_14_84#): voltage, real, 12986 long
    v(xtop.aoi22_0/a_34_18#): voltage, real, 12986 long
    v(xtop.aoi22_0/a_6_18#): voltage, real, 12986 long
    v(xtop.aoi22_1/a_14_84#): voltage, real, 12986 long
    v(xtop.aoi22_1/a_34_18#): voltage, real, 12986 long
    v(xtop.aoi22_1/a_6_18#): voltage, real, 12986 long
    v(xtop.aoi22_2/a_14_84#): voltage, real, 12986 long
    v(xtop.aoi22_2/a_34_18#): voltage, real, 12986 long
    v(xtop.aoi22_2/a_6_18#): voltage, real, 12986 long
    v(xtop.aoi22_3/a_14_84#): voltage, real, 12986 long
    v(xtop.aoi22_3/a_34_18#): voltage, real, 12986 long
    v(xtop.aoi22_3/a_6_18#): voltage, real, 12986 long
    v(xtop.aoi22_4/a_14_84#): voltage, real, 12986 long
    v(xtop.aoi22_4/a_34_18#): voltage, real, 12986 long
    v(xtop.aoi22_4/a_6_18#): voltage, real, 12986 long
    v(xtop.aoi22_5/a_14_84#): voltage, real, 12986 long
    v(xtop.aoi22_5/a_34_18#): voltage, real, 12986 long
    v(xtop.aoi22_5/a_6_18#): voltage, real, 12986 long
    v(xtop.aoi22_6/a_14_84#): voltage, real, 12986 long
    v(xtop.aoi22_6/a_34_18#): voltage, real, 12986 long
    v(xtop.aoi22_6/a_6_18#): voltage, real, 12986 long
    v(xtop.aoi22_7/a_14_84#): voltage, real, 12986 long
    v(xtop.aoi22_7/a_34_18#): voltage, real, 12986 long
    v(xtop.aoi22_7/a_6_18#): voltage, real, 12986 long
    v(xtop.c4)          : voltage, real, 12986 long
    v(xtop.cqb4)        : voltage, real, 12986 long
    v(xtop.fa0_x)       : voltage, real, 12986 long
    v(xtop.fa0_y)       : voltage, real, 12986 long
    v(xtop.fa1_x)       : voltage, real, 12986 long
    v(xtop.fa1_y)       : voltage, real, 12986 long
    v(xtop.fa2_x)       : voltage, real, 12986 long
    v(xtop.fa2_y)       : voltage, real, 12986 long
    v(xtop.fa3_x)       : voltage, real, 12986 long
    v(xtop.fa3_y)       : voltage, real, 12986 long
    v(xtop.fb0_x)       : voltage, real, 12986 long
    v(xtop.fb0_y)       : voltage, real, 12986 long
    v(xtop.fb1_x)       : voltage, real, 12986 long
    v(xtop.fb1_y)       : voltage, real, 12986 long
    v(xtop.fb2_x)       : voltage, real, 12986 long
    v(xtop.fb2_y)       : voltage, real, 12986 long
    v(xtop.fb3_x)       : voltage, real, 12986 long
    v(xtop.fb3_y)       : voltage, real, 12986 long
    v(xtop.fc_x)        : voltage, real, 12986 long
    v(xtop.fc_y)        : voltage, real, 12986 long
    v(xtop.fci_x)       : voltage, real, 12986 long
    v(xtop.fci_y)       : voltage, real, 12986 long
    v(xtop.fs0_x)       : voltage, real, 12986 long
    v(xtop.fs0_y)       : voltage, real, 12986 long
    v(xtop.fs1_x)       : voltage, real, 12986 long
    v(xtop.fs1_y)       : voltage, real, 12986 long
    v(xtop.fs2_x)       : voltage, real, 12986 long
    v(xtop.fs2_y)       : voltage, real, 12986 long
    v(xtop.fs3_x)       : voltage, real, 12986 long
    v(xtop.fs3_y)       : voltage, real, 12986 long
    v(xtop.lo0)         : voltage, real, 12986 long
    v(xtop.lo1)         : voltage, real, 12986 long
    v(xtop.lo2)         : voltage, real, 12986 long
    v(xtop.lo3)         : voltage, real, 12986 long
    v(xtop.nand2_0/a_14_18#): voltage, real, 12986 long
    v(xtop.nand2_1/a_14_18#): voltage, real, 12986 long
    v(xtop.nand2_2/a_14_18#): voltage, real, 12986 long
    v(xtop.nand2_3/a_14_18#): voltage, real, 12986 long
    v(xtop.nand2_4/a_14_18#): voltage, real, 12986 long
    v(xtop.nand2_5/a_14_18#): voltage, real, 12986 long
    v(xtop.nand2_6/a_14_18#): voltage, real, 12986 long
    v(xtop.nand2_7/a_14_18#): voltage, real, 12986 long
    v(xtop.nand2_8/a_14_18#): voltage, real, 12986 long
    v(xtop.nand3_0/a_14_18#): voltage, real, 12986 long
    v(xtop.nand3_0/a_24_18#): voltage, real, 12986 long
    v(xtop.nand3_1/a_14_18#): voltage, real, 12986 long
    v(xtop.nand3_1/a_24_18#): voltage, real, 12986 long
    v(xtop.nand3_2/a_14_18#): voltage, real, 12986 long
    v(xtop.nand3_2/a_24_18#): voltage, real, 12986 long
    v(xtop.nand3_3/a_14_18#): voltage, real, 12986 long
    v(xtop.nand3_3/a_24_18#): voltage, real, 12986 long
    v(xtop.nand4_0/a_14_18#): voltage, real, 12986 long
    v(xtop.nand4_0/a_24_18#): voltage, real, 12986 long
    v(xtop.nand4_0/a_34_18#): voltage, real, 12986 long
    v(xtop.nand4_1/a_14_18#): voltage, real, 12986 long
    v(xtop.nand4_1/a_24_18#): voltage, real, 12986 long
    v(xtop.nand4_1/a_34_18#): voltage, real, 12986 long
    v(xtop.nand4_2/a_14_18#): voltage, real, 12986 long
    v(xtop.nand4_2/a_24_18#): voltage, real, 12986 long
    v(xtop.nand4_2/a_34_18#): voltage, real, 12986 long
    v(xtop.nand5_0/a_14_18#): voltage, real, 12986 long
    v(xtop.nand5_0/a_24_18#): voltage, real, 12986 long
    v(xtop.nand5_0/a_34_18#): voltage, real, 12986 long
    v(xtop.nand5_0/a_44_18#): voltage, real, 12986 long
    v(xtop.nand5_1/a_14_18#): voltage, real, 12986 long
    v(xtop.nand5_1/a_24_18#): voltage, real, 12986 long
    v(xtop.nand5_1/a_34_18#): voltage, real, 12986 long
    v(xtop.nand5_1/a_44_18#): voltage, real, 12986 long
    v(xtop.ra0)         : voltage, real, 12986 long
    v(xtop.ra1)         : voltage, real, 12986 long
    v(xtop.ra2)         : voltage, real, 12986 long
    v(xtop.ra3)         : voltage, real, 12986 long
    v(xtop.rab0)        : voltage, real, 12986 long
    v(xtop.rab1)        : voltage, real, 12986 long
    v(xtop.rab2)        : voltage, real, 12986 long
    v(xtop.rab3)        : voltage, real, 12986 long
    v(xtop.rb0)         : voltage, real, 12986 long
    v(xtop.rb1)         : voltage, real, 12986 long
    v(xtop.rb2)         : voltage, real, 12986 long
    v(xtop.rb3)         : voltage, real, 12986 long
    v(xtop.rbb0)        : voltage, real, 12986 long
    v(xtop.rbb1)        : voltage, real, 12986 long
    v(xtop.rbb2)        : voltage, real, 12986 long
    v(xtop.rbb3)        : voltage, real, 12986 long
    v(xtop.rc0)         : voltage, real, 12986 long
    v(xtop.rcb0)        : voltage, real, 12986 long
    v(xtop.s0)          : voltage, real, 12986 long
    v(xtop.s1)          : voltage, real, 12986 long
    v(xtop.s2)          : voltage, real, 12986 long
    v(xtop.s3)          : voltage, real, 12986 long
    v(xtop.sqb0)        : voltage, real, 12986 long
    v(xtop.sqb1)        : voltage, real, 12986 long
    v(xtop.sqb2)        : voltage, real, 12986 long
    v(xtop.sqb3)        : voltage, real, 12986 long
    v(xtop.ts1_0/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_1/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_10/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_11/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_12/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_13/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_2/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_3/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_4/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_5/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_6/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_7/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_8/a_14_84#): voltage, real, 12986 long
    v(xtop.ts1_9/a_14_84#): voltage, real, 12986 long
    v(xtop.ts2_0/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_1/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_10/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_11/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_12/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_13/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_2/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_3/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_4/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_5/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_6/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_7/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_8/a_14_18#): voltage, real, 12986 long
    v(xtop.ts2_9/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_0/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_1/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_10/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_11/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_12/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_13/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_2/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_3/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_4/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_5/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_6/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_7/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_8/a_14_18#): voltage, real, 12986 long
    v(xtop.ts3_9/a_14_18#): voltage, real, 12986 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT4_P1_Q10_fmax_verif<itle=SahilSindiri_2025102065_IT4_P1_Q10_fmax_verifi                         ed_post
ngspice 113 -> plot v(clk)+16 v(cin)+14 v(a3)+12 v(b3)+10 v(cq4)+8 v(sq3)+6 v<16 v(cin)+14 v(a3)+12 v(b3)+10 v(cq4)+8 v(sq3)+6 v(                         sq2)+4 v(sq1)+2 v(sq0)
ngspice 114 -> 