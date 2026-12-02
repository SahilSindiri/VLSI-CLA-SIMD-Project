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

load tb_top_clk2out_post.raw
Loading raw data file ("tb_top_clk2out_post.raw") ...
done.
Title:  top_clk2out_post registered domino cla adder
Name: Transient Analysis
Date: Mon Nov 30 16:20:01  2026

Here are the vectors currently active:

Title: top_clk2out_post registered domino cla adder
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 16:20:01  2026

    i(va0)              : current, real, 10586 long
    i(va1)              : current, real, 10586 long
    i(va2)              : current, real, 10586 long
    i(va3)              : current, real, 10586 long
    i(vb0)              : current, real, 10586 long
    i(vb1)              : current, real, 10586 long
    i(vb2)              : current, real, 10586 long
    i(vb3)              : current, real, 10586 long
    i(vcin)             : current, real, 10586 long
    i(vclk)             : current, real, 10586 long
    i(vdd)              : current, real, 10586 long
    time                : time, real, 10586 long [default scale]
    v(a0)               : voltage, real, 10586 long
    v(a1)               : voltage, real, 10586 long
    v(a2)               : voltage, real, 10586 long
    v(a3)               : voltage, real, 10586 long
    v(b0)               : voltage, real, 10586 long
    v(b1)               : voltage, real, 10586 long
    v(b2)               : voltage, real, 10586 long
    v(b3)               : voltage, real, 10586 long
    v(cin)              : voltage, real, 10586 long
    v(clk)              : voltage, real, 10586 long
    v(cq4)              : voltage, real, 10586 long
    v(sq0)              : voltage, real, 10586 long
    v(sq1)              : voltage, real, 10586 long
    v(sq2)              : voltage, real, 10586 long
    v(sq3)              : voltage, real, 10586 long
    v(vdd)              : voltage, real, 10586 long
    v(xtop.ad_c1f)      : voltage, real, 10586 long
    v(xtop.ad_c1t)      : voltage, real, 10586 long
    v(xtop.ad_c2f)      : voltage, real, 10586 long
    v(xtop.ad_c2t)      : voltage, real, 10586 long
    v(xtop.ad_c3f)      : voltage, real, 10586 long
    v(xtop.ad_c3t)      : voltage, real, 10586 long
    v(xtop.ad_ck)       : voltage, real, 10586 long
    v(xtop.ad_cl_f1x)   : voltage, real, 10586 long
    v(xtop.ad_cl_f2x)   : voltage, real, 10586 long
    v(xtop.ad_cl_f3x)   : voltage, real, 10586 long
    v(xtop.ad_cl_f4x)   : voltage, real, 10586 long
    v(xtop.ad_cl_t1x)   : voltage, real, 10586 long
    v(xtop.ad_cl_t2x)   : voltage, real, 10586 long
    v(xtop.ad_cl_t3x)   : voltage, real, 10586 long
    v(xtop.ad_cl_t4x)   : voltage, real, 10586 long
    v(xtop.ad_g0)       : voltage, real, 10586 long
    v(xtop.ad_g1)       : voltage, real, 10586 long
    v(xtop.ad_g2)       : voltage, real, 10586 long
    v(xtop.ad_g3)       : voltage, real, 10586 long
    v(xtop.ad_k0)       : voltage, real, 10586 long
    v(xtop.ad_k1)       : voltage, real, 10586 long
    v(xtop.ad_k2)       : voltage, real, 10586 long
    v(xtop.ad_k3)       : voltage, real, 10586 long
    v(xtop.ad_pf0)      : voltage, real, 10586 long
    v(xtop.ad_pf1)      : voltage, real, 10586 long
    v(xtop.ad_pf2)      : voltage, real, 10586 long
    v(xtop.ad_pf3)      : voltage, real, 10586 long
    v(xtop.ad_pg_b0_fx) : voltage, real, 10586 long
    v(xtop.ad_pg_b0_gx) : voltage, real, 10586 long
    v(xtop.ad_pg_b0_kx) : voltage, real, 10586 long
    v(xtop.ad_pg_b0_tx) : voltage, real, 10586 long
    v(xtop.ad_pg_b1_fx) : voltage, real, 10586 long
    v(xtop.ad_pg_b1_gx) : voltage, real, 10586 long
    v(xtop.ad_pg_b1_kx) : voltage, real, 10586 long
    v(xtop.ad_pg_b1_tx) : voltage, real, 10586 long
    v(xtop.ad_pg_b2_fx) : voltage, real, 10586 long
    v(xtop.ad_pg_b2_gx) : voltage, real, 10586 long
    v(xtop.ad_pg_b2_kx) : voltage, real, 10586 long
    v(xtop.ad_pg_b2_tx) : voltage, real, 10586 long
    v(xtop.ad_pg_b3_fx) : voltage, real, 10586 long
    v(xtop.ad_pg_b3_gx) : voltage, real, 10586 long
    v(xtop.ad_pg_b3_kx) : voltage, real, 10586 long
    v(xtop.ad_pg_b3_tx) : voltage, real, 10586 long
    v(xtop.ad_pt0)      : voltage, real, 10586 long
    v(xtop.ad_pt1)      : voltage, real, 10586 long
    v(xtop.ad_pt2)      : voltage, real, 10586 long
    v(xtop.ad_pt3)      : voltage, real, 10586 long
    v(xtop.ad_pz_d0)    : voltage, real, 10586 long
    v(xtop.ad_pz_d1)    : voltage, real, 10586 long
    v(xtop.ad_pz_d2)    : voltage, real, 10586 long
    v(xtop.ad_pz_d3)    : voltage, real, 10586 long
    v(xtop.ad_pz_d4)    : voltage, real, 10586 long
    v(xtop.ad_pz_d5)    : voltage, real, 10586 long
    v(xtop.ad_pz_d6)    : voltage, real, 10586 long
    v(xtop.ad_pz_pb)    : voltage, real, 10586 long
    v(xtop.ad_pz_pbb)   : voltage, real, 10586 long
    v(xtop.ad_sm_x0x)   : voltage, real, 10586 long
    v(xtop.ad_sm_x1x)   : voltage, real, 10586 long
    v(xtop.ad_sm_x2x)   : voltage, real, 10586 long
    v(xtop.ad_sm_x3x)   : voltage, real, 10586 long
    v(xtop.c4)          : voltage, real, 10586 long
    v(xtop.c4f)         : voltage, real, 10586 long
    v(xtop.cqb4)        : voltage, real, 10586 long
    v(xtop.dand2_0/a_14_18#): voltage, real, 10586 long
    v(xtop.dand2_0/a_24_18#): voltage, real, 10586 long
    v(xtop.dand2_1/a_14_18#): voltage, real, 10586 long
    v(xtop.dand2_1/a_24_18#): voltage, real, 10586 long
    v(xtop.dand2_2/a_14_18#): voltage, real, 10586 long
    v(xtop.dand2_2/a_24_18#): voltage, real, 10586 long
    v(xtop.dand2_3/a_14_18#): voltage, real, 10586 long
    v(xtop.dand2_3/a_24_18#): voltage, real, 10586 long
    v(xtop.dand2_4/a_14_18#): voltage, real, 10586 long
    v(xtop.dand2_4/a_24_18#): voltage, real, 10586 long
    v(xtop.dand2_5/a_14_18#): voltage, real, 10586 long
    v(xtop.dand2_5/a_24_18#): voltage, real, 10586 long
    v(xtop.dand2_6/a_14_18#): voltage, real, 10586 long
    v(xtop.dand2_6/a_24_18#): voltage, real, 10586 long
    v(xtop.dand2_7/a_14_18#): voltage, real, 10586 long
    v(xtop.dand2_7/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_0/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_0/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_0/a_54_18#): voltage, real, 10586 long
    v(xtop.dao22_1/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_1/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_1/a_54_18#): voltage, real, 10586 long
    v(xtop.dao22_10/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_10/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_10/a_54_18#): voltage, real, 10586 long
    v(xtop.dao22_11/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_11/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_11/a_54_18#): voltage, real, 10586 long
    v(xtop.dao22_2/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_2/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_2/a_54_18#): voltage, real, 10586 long
    v(xtop.dao22_3/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_3/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_3/a_54_18#): voltage, real, 10586 long
    v(xtop.dao22_4/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_4/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_4/a_54_18#): voltage, real, 10586 long
    v(xtop.dao22_5/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_5/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_5/a_54_18#): voltage, real, 10586 long
    v(xtop.dao22_6/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_6/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_6/a_54_18#): voltage, real, 10586 long
    v(xtop.dao22_7/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_7/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_7/a_54_18#): voltage, real, 10586 long
    v(xtop.dao22_8/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_8/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_8/a_54_18#): voltage, real, 10586 long
    v(xtop.dao22_9/a_14_18#): voltage, real, 10586 long
    v(xtop.dao22_9/a_24_18#): voltage, real, 10586 long
    v(xtop.dao22_9/a_54_18#): voltage, real, 10586 long
    v(xtop.dc1_0/a_14_18#): voltage, real, 10586 long
    v(xtop.dc1_0/a_44_18#): voltage, real, 10586 long
    v(xtop.dc1_1/a_14_18#): voltage, real, 10586 long
    v(xtop.dc1_1/a_44_18#): voltage, real, 10586 long
    v(xtop.dc2_0/a_14_18#): voltage, real, 10586 long
    v(xtop.dc2_0/a_44_18#): voltage, real, 10586 long
    v(xtop.dc2_0/a_64_18#): voltage, real, 10586 long
    v(xtop.dc2_0/a_74_18#): voltage, real, 10586 long
    v(xtop.dc2_1/a_14_18#): voltage, real, 10586 long
    v(xtop.dc2_1/a_44_18#): voltage, real, 10586 long
    v(xtop.dc2_1/a_64_18#): voltage, real, 10586 long
    v(xtop.dc2_1/a_74_18#): voltage, real, 10586 long
    v(xtop.dc3_0/a_104_18#): voltage, real, 10586 long
    v(xtop.dc3_0/a_114_18#): voltage, real, 10586 long
    v(xtop.dc3_0/a_124_18#): voltage, real, 10586 long
    v(xtop.dc3_0/a_14_18#): voltage, real, 10586 long
    v(xtop.dc3_0/a_44_18#): voltage, real, 10586 long
    v(xtop.dc3_0/a_64_18#): voltage, real, 10586 long
    v(xtop.dc3_0/a_74_18#): voltage, real, 10586 long
    v(xtop.dc3_1/a_104_18#): voltage, real, 10586 long
    v(xtop.dc3_1/a_114_18#): voltage, real, 10586 long
    v(xtop.dc3_1/a_124_18#): voltage, real, 10586 long
    v(xtop.dc3_1/a_14_18#): voltage, real, 10586 long
    v(xtop.dc3_1/a_44_18#): voltage, real, 10586 long
    v(xtop.dc3_1/a_64_18#): voltage, real, 10586 long
    v(xtop.dc3_1/a_74_18#): voltage, real, 10586 long
    v(xtop.dc4_0/a_104_18#): voltage, real, 10586 long
    v(xtop.dc4_0/a_114_18#): voltage, real, 10586 long
    v(xtop.dc4_0/a_124_18#): voltage, real, 10586 long
    v(xtop.dc4_0/a_144_18#): voltage, real, 10586 long
    v(xtop.dc4_0/a_14_18#): voltage, real, 10586 long
    v(xtop.dc4_0/a_154_18#): voltage, real, 10586 long
    v(xtop.dc4_0/a_164_18#): voltage, real, 10586 long
    v(xtop.dc4_0/a_174_18#): voltage, real, 10586 long
    v(xtop.dc4_0/a_44_18#): voltage, real, 10586 long
    v(xtop.dc4_0/a_64_18#): voltage, real, 10586 long
    v(xtop.dc4_0/a_74_18#): voltage, real, 10586 long
    v(xtop.dc4_1/a_104_18#): voltage, real, 10586 long
    v(xtop.dc4_1/a_114_18#): voltage, real, 10586 long
    v(xtop.dc4_1/a_124_18#): voltage, real, 10586 long
    v(xtop.dc4_1/a_144_18#): voltage, real, 10586 long
    v(xtop.dc4_1/a_14_18#): voltage, real, 10586 long
    v(xtop.dc4_1/a_154_18#): voltage, real, 10586 long
    v(xtop.dc4_1/a_164_18#): voltage, real, 10586 long
    v(xtop.dc4_1/a_174_18#): voltage, real, 10586 long
    v(xtop.dc4_1/a_44_18#): voltage, real, 10586 long
    v(xtop.dc4_1/a_64_18#): voltage, real, 10586 long
    v(xtop.dc4_1/a_74_18#): voltage, real, 10586 long
    v(xtop.fa0_n1)      : voltage, real, 10586 long
    v(xtop.fa0_n2)      : voltage, real, 10586 long
    v(xtop.fa0_n3)      : voltage, real, 10586 long
    v(xtop.fa0_n4)      : voltage, real, 10586 long
    v(xtop.fa1_n1)      : voltage, real, 10586 long
    v(xtop.fa1_n2)      : voltage, real, 10586 long
    v(xtop.fa1_n3)      : voltage, real, 10586 long
    v(xtop.fa1_n4)      : voltage, real, 10586 long
    v(xtop.fa2_n1)      : voltage, real, 10586 long
    v(xtop.fa2_n2)      : voltage, real, 10586 long
    v(xtop.fa2_n3)      : voltage, real, 10586 long
    v(xtop.fa2_n4)      : voltage, real, 10586 long
    v(xtop.fa3_n1)      : voltage, real, 10586 long
    v(xtop.fa3_n2)      : voltage, real, 10586 long
    v(xtop.fa3_n3)      : voltage, real, 10586 long
    v(xtop.fa3_n4)      : voltage, real, 10586 long
    v(xtop.fb0_n1)      : voltage, real, 10586 long
    v(xtop.fb0_n2)      : voltage, real, 10586 long
    v(xtop.fb0_n3)      : voltage, real, 10586 long
    v(xtop.fb0_n4)      : voltage, real, 10586 long
    v(xtop.fb1_n1)      : voltage, real, 10586 long
    v(xtop.fb1_n2)      : voltage, real, 10586 long
    v(xtop.fb1_n3)      : voltage, real, 10586 long
    v(xtop.fb1_n4)      : voltage, real, 10586 long
    v(xtop.fb2_n1)      : voltage, real, 10586 long
    v(xtop.fb2_n2)      : voltage, real, 10586 long
    v(xtop.fb2_n3)      : voltage, real, 10586 long
    v(xtop.fb2_n4)      : voltage, real, 10586 long
    v(xtop.fb3_n1)      : voltage, real, 10586 long
    v(xtop.fb3_n2)      : voltage, real, 10586 long
    v(xtop.fb3_n3)      : voltage, real, 10586 long
    v(xtop.fb3_n4)      : voltage, real, 10586 long
    v(xtop.fc_n1)       : voltage, real, 10586 long
    v(xtop.fc_n2)       : voltage, real, 10586 long
    v(xtop.fc_n3)       : voltage, real, 10586 long
    v(xtop.fc_n4)       : voltage, real, 10586 long
    v(xtop.fci_n1)      : voltage, real, 10586 long
    v(xtop.fci_n2)      : voltage, real, 10586 long
    v(xtop.fci_n3)      : voltage, real, 10586 long
    v(xtop.fci_n4)      : voltage, real, 10586 long
    v(xtop.fs0_n1)      : voltage, real, 10586 long
    v(xtop.fs0_n2)      : voltage, real, 10586 long
    v(xtop.fs0_n3)      : voltage, real, 10586 long
    v(xtop.fs0_n4)      : voltage, real, 10586 long
    v(xtop.fs1_n1)      : voltage, real, 10586 long
    v(xtop.fs1_n2)      : voltage, real, 10586 long
    v(xtop.fs1_n3)      : voltage, real, 10586 long
    v(xtop.fs1_n4)      : voltage, real, 10586 long
    v(xtop.fs2_n1)      : voltage, real, 10586 long
    v(xtop.fs2_n2)      : voltage, real, 10586 long
    v(xtop.fs2_n3)      : voltage, real, 10586 long
    v(xtop.fs2_n4)      : voltage, real, 10586 long
    v(xtop.fs3_n1)      : voltage, real, 10586 long
    v(xtop.fs3_n2)      : voltage, real, 10586 long
    v(xtop.fs3_n3)      : voltage, real, 10586 long
    v(xtop.fs3_n4)      : voltage, real, 10586 long
    v(xtop.lo0)         : voltage, real, 10586 long
    v(xtop.lo1)         : voltage, real, 10586 long
    v(xtop.lo2)         : voltage, real, 10586 long
    v(xtop.lo3)         : voltage, real, 10586 long
    v(xtop.nand2_0/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_1/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_10/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_11/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_12/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_13/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_14/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_15/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_16/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_17/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_18/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_19/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_2/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_20/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_21/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_22/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_23/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_24/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_25/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_26/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_27/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_28/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_29/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_3/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_30/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_31/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_32/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_33/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_34/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_35/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_36/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_37/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_38/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_39/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_4/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_40/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_41/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_42/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_43/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_44/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_45/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_46/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_47/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_48/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_49/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_5/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_50/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_51/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_52/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_53/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_54/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_55/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_56/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_57/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_58/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_59/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_6/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_60/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_61/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_62/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_63/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_64/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_65/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_66/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_67/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_68/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_69/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_7/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_8/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2_9/a_14_18#): voltage, real, 10586 long
    v(xtop.nand2c_0/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_0/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_0/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_1/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_1/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_10/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_10/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_11/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_11/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_12/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_12/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_13/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_13/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_2/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_2/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_3/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_3/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_4/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_4/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_5/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_5/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_6/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_6/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_7/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_7/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_8/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_8/a_24_18#): voltage, real, 10586 long
    v(xtop.nand3_9/a_14_18#): voltage, real, 10586 long
    v(xtop.nand3_9/a_24_18#): voltage, real, 10586 long
    v(xtop.ra0)         : voltage, real, 10586 long
    v(xtop.ra1)         : voltage, real, 10586 long
    v(xtop.ra2)         : voltage, real, 10586 long
    v(xtop.ra3)         : voltage, real, 10586 long
    v(xtop.rab0)        : voltage, real, 10586 long
    v(xtop.rab1)        : voltage, real, 10586 long
    v(xtop.rab2)        : voltage, real, 10586 long
    v(xtop.rab3)        : voltage, real, 10586 long
    v(xtop.rb0)         : voltage, real, 10586 long
    v(xtop.rb1)         : voltage, real, 10586 long
    v(xtop.rb2)         : voltage, real, 10586 long
    v(xtop.rb3)         : voltage, real, 10586 long
    v(xtop.rbb0)        : voltage, real, 10586 long
    v(xtop.rbb1)        : voltage, real, 10586 long
    v(xtop.rbb2)        : voltage, real, 10586 long
    v(xtop.rbb3)        : voltage, real, 10586 long
    v(xtop.rc0)         : voltage, real, 10586 long
    v(xtop.rcb0)        : voltage, real, 10586 long
    v(xtop.s0)          : voltage, real, 10586 long
    v(xtop.s1)          : voltage, real, 10586 long
    v(xtop.s2)          : voltage, real, 10586 long
    v(xtop.s3)          : voltage, real, 10586 long
    v(xtop.sqb0)        : voltage, real, 10586 long
    v(xtop.sqb1)        : voltage, real, 10586 long
    v(xtop.sqb2)        : voltage, real, 10586 long
    v(xtop.sqb3)        : voltage, real, 10586 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q8_clk_to_out_<itle=SahilSindiri_2025102065_IT3_P1_Q8_clk_to_out_p                         ost
ngspice 113 -> plot v(clk)+14 v(xtop.ad_ck)+12 v(xtop.rc0)+10 v(xtop.c4)+8 v(<14 v(xtop.ad_ck)+12 v(xtop.rc0)+10 v(xtop.c4)+8 v(x                         top.s3)+6 v(xtop.s2)+4 v(<.rc0)+10 v(xtop.c4)+8 v(xtop.s3)+6 v(xtop.s2)+4 v(x                         top.s1)+2 v(xtop.s0) xlim<op.s3)+6 v(xtop.s2)+4 v(xtop.s1)+2 v(xtop.s0) xlimi                         t 7200p 13500p
ngspice 114 -> 