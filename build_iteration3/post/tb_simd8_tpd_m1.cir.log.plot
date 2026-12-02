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

load tb_simd8_tpd_m1.raw
Loading raw data file ("tb_simd8_tpd_m1.raw") ...
done.
Title:  simd8 worst carry (domino)
Name: Transient Analysis
Date: Mon Nov 30 16:25:24  2026

Here are the vectors currently active:

Title: simd8 worst carry (domino)
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 16:25:24  2026

    i(va0)              : current, real, 16586 long
    i(va1)              : current, real, 16586 long
    i(va2)              : current, real, 16586 long
    i(va3)              : current, real, 16586 long
    i(va4)              : current, real, 16586 long
    i(va5)              : current, real, 16586 long
    i(va6)              : current, real, 16586 long
    i(va7)              : current, real, 16586 long
    i(vb0)              : current, real, 16586 long
    i(vb1)              : current, real, 16586 long
    i(vb2)              : current, real, 16586 long
    i(vb3)              : current, real, 16586 long
    i(vb4)              : current, real, 16586 long
    i(vb5)              : current, real, 16586 long
    i(vb6)              : current, real, 16586 long
    i(vb7)              : current, real, 16586 long
    i(vc0)              : current, real, 16586 long
    i(vclk)             : current, real, 16586 long
    i(vdd)              : current, real, 16586 long
    i(vmode)            : current, real, 16586 long
    time                : time, real, 16586 long [default scale]
    v(a0)               : voltage, real, 16586 long
    v(a1)               : voltage, real, 16586 long
    v(a2)               : voltage, real, 16586 long
    v(a3)               : voltage, real, 16586 long
    v(a4)               : voltage, real, 16586 long
    v(a5)               : voltage, real, 16586 long
    v(a6)               : voltage, real, 16586 long
    v(a7)               : voltage, real, 16586 long
    v(b0)               : voltage, real, 16586 long
    v(b1)               : voltage, real, 16586 long
    v(b2)               : voltage, real, 16586 long
    v(b3)               : voltage, real, 16586 long
    v(b4)               : voltage, real, 16586 long
    v(b5)               : voltage, real, 16586 long
    v(b6)               : voltage, real, 16586 long
    v(b7)               : voltage, real, 16586 long
    v(c0)               : voltage, real, 16586 long
    v(c8)               : voltage, real, 16586 long
    v(clk)              : voltage, real, 16586 long
    v(mode)             : voltage, real, 16586 long
    v(s0)               : voltage, real, 16586 long
    v(s1)               : voltage, real, 16586 long
    v(s2)               : voltage, real, 16586 long
    v(s3)               : voltage, real, 16586 long
    v(s4)               : voltage, real, 16586 long
    v(s5)               : voltage, real, 16586 long
    v(s6)               : voltage, real, 16586 long
    v(s7)               : voltage, real, 16586 long
    v(vdd)              : voltage, real, 16586 long
    v(x1.ck_hi)         : voltage, real, 16586 long
    v(x1.ck_lo)         : voltage, real, 16586 long
    v(x1.dand2_0/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_0/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_1/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_1/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_10/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_10/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_11/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_11/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_12/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_12/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_13/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_13/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_14/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_14/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_15/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_15/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_2/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_2/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_3/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_3/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_4/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_4/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_5/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_5/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_6/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_6/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_7/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_7/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_8/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_8/a_24_18#): voltage, real, 16586 long
    v(x1.dand2_9/a_14_18#): voltage, real, 16586 long
    v(x1.dand2_9/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_0/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_0/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_0/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_1/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_1/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_1/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_10/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_10/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_10/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_11/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_11/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_11/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_12/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_12/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_12/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_13/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_13/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_13/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_14/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_14/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_14/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_15/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_15/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_15/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_16/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_16/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_16/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_17/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_17/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_17/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_18/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_18/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_18/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_19/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_19/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_19/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_2/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_2/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_2/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_20/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_20/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_20/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_21/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_21/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_21/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_22/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_22/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_22/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_23/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_23/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_23/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_3/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_3/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_3/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_4/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_4/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_4/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_5/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_5/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_5/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_6/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_6/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_6/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_7/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_7/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_7/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_8/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_8/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_8/a_54_18#): voltage, real, 16586 long
    v(x1.dao22_9/a_14_18#): voltage, real, 16586 long
    v(x1.dao22_9/a_24_18#): voltage, real, 16586 long
    v(x1.dao22_9/a_54_18#): voltage, real, 16586 long
    v(x1.dc1_0/a_14_18#): voltage, real, 16586 long
    v(x1.dc1_0/a_44_18#): voltage, real, 16586 long
    v(x1.dc1_0/y)       : voltage, real, 16586 long
    v(x1.dc1_1/a_14_18#): voltage, real, 16586 long
    v(x1.dc1_1/a_44_18#): voltage, real, 16586 long
    v(x1.dc1_1/y)       : voltage, real, 16586 long
    v(x1.dc1_2/a_14_18#): voltage, real, 16586 long
    v(x1.dc1_2/a_44_18#): voltage, real, 16586 long
    v(x1.dc1_2/y)       : voltage, real, 16586 long
    v(x1.dc1_3/a_14_18#): voltage, real, 16586 long
    v(x1.dc1_3/a_44_18#): voltage, real, 16586 long
    v(x1.dc1_3/y)       : voltage, real, 16586 long
    v(x1.dc2_0/a_14_18#): voltage, real, 16586 long
    v(x1.dc2_0/a_44_18#): voltage, real, 16586 long
    v(x1.dc2_0/a_64_18#): voltage, real, 16586 long
    v(x1.dc2_0/a_74_18#): voltage, real, 16586 long
    v(x1.dc2_0/y)       : voltage, real, 16586 long
    v(x1.dc2_1/a6)      : voltage, real, 16586 long
    v(x1.dc2_1/a_14_18#): voltage, real, 16586 long
    v(x1.dc2_1/a_44_18#): voltage, real, 16586 long
    v(x1.dc2_1/a_64_18#): voltage, real, 16586 long
    v(x1.dc2_1/a_74_18#): voltage, real, 16586 long
    v(x1.dc2_1/y)       : voltage, real, 16586 long
    v(x1.dc2_2/a_14_18#): voltage, real, 16586 long
    v(x1.dc2_2/a_44_18#): voltage, real, 16586 long
    v(x1.dc2_2/a_64_18#): voltage, real, 16586 long
    v(x1.dc2_2/a_74_18#): voltage, real, 16586 long
    v(x1.dc2_2/y)       : voltage, real, 16586 long
    v(x1.dc2_3/a6)      : voltage, real, 16586 long
    v(x1.dc2_3/a_14_18#): voltage, real, 16586 long
    v(x1.dc2_3/a_44_18#): voltage, real, 16586 long
    v(x1.dc2_3/a_64_18#): voltage, real, 16586 long
    v(x1.dc2_3/a_74_18#): voltage, real, 16586 long
    v(x1.dc2_3/y)       : voltage, real, 16586 long
    v(x1.dc3_0/a_104_18#): voltage, real, 16586 long
    v(x1.dc3_0/a_114_18#): voltage, real, 16586 long
    v(x1.dc3_0/a_124_18#): voltage, real, 16586 long
    v(x1.dc3_0/a_14_18#): voltage, real, 16586 long
    v(x1.dc3_0/a_44_18#): voltage, real, 16586 long
    v(x1.dc3_0/a_64_18#): voltage, real, 16586 long
    v(x1.dc3_0/a_74_18#): voltage, real, 16586 long
    v(x1.dc3_0/y)       : voltage, real, 16586 long
    v(x1.dc3_1/a9)      : voltage, real, 16586 long
    v(x1.dc3_1/a_104_18#): voltage, real, 16586 long
    v(x1.dc3_1/a_114_18#): voltage, real, 16586 long
    v(x1.dc3_1/a_124_18#): voltage, real, 16586 long
    v(x1.dc3_1/a_14_18#): voltage, real, 16586 long
    v(x1.dc3_1/a_44_18#): voltage, real, 16586 long
    v(x1.dc3_1/a_64_18#): voltage, real, 16586 long
    v(x1.dc3_1/a_74_18#): voltage, real, 16586 long
    v(x1.dc3_1/y)       : voltage, real, 16586 long
    v(x1.dc3_2/a5)      : voltage, real, 16586 long
    v(x1.dc3_2/a_104_18#): voltage, real, 16586 long
    v(x1.dc3_2/a_114_18#): voltage, real, 16586 long
    v(x1.dc3_2/a_124_18#): voltage, real, 16586 long
    v(x1.dc3_2/a_14_18#): voltage, real, 16586 long
    v(x1.dc3_2/a_44_18#): voltage, real, 16586 long
    v(x1.dc3_2/a_64_18#): voltage, real, 16586 long
    v(x1.dc3_2/a_74_18#): voltage, real, 16586 long
    v(x1.dc3_2/y)       : voltage, real, 16586 long
    v(x1.dc3_3/a5)      : voltage, real, 16586 long
    v(x1.dc3_3/a9)      : voltage, real, 16586 long
    v(x1.dc3_3/a_104_18#): voltage, real, 16586 long
    v(x1.dc3_3/a_114_18#): voltage, real, 16586 long
    v(x1.dc3_3/a_124_18#): voltage, real, 16586 long
    v(x1.dc3_3/a_14_18#): voltage, real, 16586 long
    v(x1.dc3_3/a_44_18#): voltage, real, 16586 long
    v(x1.dc3_3/a_64_18#): voltage, real, 16586 long
    v(x1.dc3_3/a_74_18#): voltage, real, 16586 long
    v(x1.dc3_3/y)       : voltage, real, 16586 long
    v(x1.dc4_0/a_104_18#): voltage, real, 16586 long
    v(x1.dc4_0/a_114_18#): voltage, real, 16586 long
    v(x1.dc4_0/a_124_18#): voltage, real, 16586 long
    v(x1.dc4_0/a_144_18#): voltage, real, 16586 long
    v(x1.dc4_0/a_14_18#): voltage, real, 16586 long
    v(x1.dc4_0/a_154_18#): voltage, real, 16586 long
    v(x1.dc4_0/a_164_18#): voltage, real, 16586 long
    v(x1.dc4_0/a_174_18#): voltage, real, 16586 long
    v(x1.dc4_0/a_44_18#): voltage, real, 16586 long
    v(x1.dc4_0/a_64_18#): voltage, real, 16586 long
    v(x1.dc4_0/a_74_18#): voltage, real, 16586 long
    v(x1.dc4_0/y)       : voltage, real, 16586 long
    v(x1.dc4_1/a2)      : voltage, real, 16586 long
    v(x1.dc4_1/a8)      : voltage, real, 16586 long
    v(x1.dc4_1/a9)      : voltage, real, 16586 long
    v(x1.dc4_1/a_104_18#): voltage, real, 16586 long
    v(x1.dc4_1/a_114_18#): voltage, real, 16586 long
    v(x1.dc4_1/a_124_18#): voltage, real, 16586 long
    v(x1.dc4_1/a_144_18#): voltage, real, 16586 long
    v(x1.dc4_1/a_14_18#): voltage, real, 16586 long
    v(x1.dc4_1/a_154_18#): voltage, real, 16586 long
    v(x1.dc4_1/a_164_18#): voltage, real, 16586 long
    v(x1.dc4_1/a_174_18#): voltage, real, 16586 long
    v(x1.dc4_1/a_44_18#): voltage, real, 16586 long
    v(x1.dc4_1/a_64_18#): voltage, real, 16586 long
    v(x1.dc4_1/a_74_18#): voltage, real, 16586 long
    v(x1.dc4_1/y)       : voltage, real, 16586 long
    v(x1.dc4_2/a2)      : voltage, real, 16586 long
    v(x1.dc4_2/a4)      : voltage, real, 16586 long
    v(x1.dc4_2/a5)      : voltage, real, 16586 long
    v(x1.dc4_2/a_104_18#): voltage, real, 16586 long
    v(x1.dc4_2/a_114_18#): voltage, real, 16586 long
    v(x1.dc4_2/a_124_18#): voltage, real, 16586 long
    v(x1.dc4_2/a_144_18#): voltage, real, 16586 long
    v(x1.dc4_2/a_14_18#): voltage, real, 16586 long
    v(x1.dc4_2/a_154_18#): voltage, real, 16586 long
    v(x1.dc4_2/a_164_18#): voltage, real, 16586 long
    v(x1.dc4_2/a_174_18#): voltage, real, 16586 long
    v(x1.dc4_2/a_44_18#): voltage, real, 16586 long
    v(x1.dc4_2/a_64_18#): voltage, real, 16586 long
    v(x1.dc4_2/a_74_18#): voltage, real, 16586 long
    v(x1.dc4_2/y)       : voltage, real, 16586 long
    v(x1.dc4_3/a2)      : voltage, real, 16586 long
    v(x1.dc4_3/a4)      : voltage, real, 16586 long
    v(x1.dc4_3/a5)      : voltage, real, 16586 long
    v(x1.dc4_3/a8)      : voltage, real, 16586 long
    v(x1.dc4_3/a9)      : voltage, real, 16586 long
    v(x1.dc4_3/a_104_18#): voltage, real, 16586 long
    v(x1.dc4_3/a_114_18#): voltage, real, 16586 long
    v(x1.dc4_3/a_124_18#): voltage, real, 16586 long
    v(x1.dc4_3/a_144_18#): voltage, real, 16586 long
    v(x1.dc4_3/a_14_18#): voltage, real, 16586 long
    v(x1.dc4_3/a_154_18#): voltage, real, 16586 long
    v(x1.dc4_3/a_164_18#): voltage, real, 16586 long
    v(x1.dc4_3/a_174_18#): voltage, real, 16586 long
    v(x1.dc4_3/a_44_18#): voltage, real, 16586 long
    v(x1.dc4_3/a_64_18#): voltage, real, 16586 long
    v(x1.dc4_3/a_74_18#): voltage, real, 16586 long
    v(x1.dc4_3/y)       : voltage, real, 16586 long
    v(x1.inv_0/y)       : voltage, real, 16586 long
    v(x1.inv_1/y)       : voltage, real, 16586 long
    v(x1.inv_10/y)      : voltage, real, 16586 long
    v(x1.inv_11/y)      : voltage, real, 16586 long
    v(x1.inv_12/y)      : voltage, real, 16586 long
    v(x1.inv_13/y)      : voltage, real, 16586 long
    v(x1.inv_14/y)      : voltage, real, 16586 long
    v(x1.inv_15/y)      : voltage, real, 16586 long
    v(x1.inv_16/y)      : voltage, real, 16586 long
    v(x1.inv_17/y)      : voltage, real, 16586 long
    v(x1.inv_18/y)      : voltage, real, 16586 long
    v(x1.inv_19/y)      : voltage, real, 16586 long
    v(x1.inv_2/y)       : voltage, real, 16586 long
    v(x1.inv_20/y)      : voltage, real, 16586 long
    v(x1.inv_21/y)      : voltage, real, 16586 long
    v(x1.inv_22/y)      : voltage, real, 16586 long
    v(x1.inv_23/y)      : voltage, real, 16586 long
    v(x1.inv_24/y)      : voltage, real, 16586 long
    v(x1.inv_25/y)      : voltage, real, 16586 long
    v(x1.inv_26/y)      : voltage, real, 16586 long
    v(x1.inv_27/y)      : voltage, real, 16586 long
    v(x1.inv_28/y)      : voltage, real, 16586 long
    v(x1.inv_29/y)      : voltage, real, 16586 long
    v(x1.inv_3/y)       : voltage, real, 16586 long
    v(x1.inv_30/y)      : voltage, real, 16586 long
    v(x1.inv_31/y)      : voltage, real, 16586 long
    v(x1.inv_32/y)      : voltage, real, 16586 long
    v(x1.inv_33/y)      : voltage, real, 16586 long
    v(x1.inv_4/y)       : voltage, real, 16586 long
    v(x1.inv_5/y)       : voltage, real, 16586 long
    v(x1.inv_6/y)       : voltage, real, 16586 long
    v(x1.inv_7/y)       : voltage, real, 16586 long
    v(x1.inv_8/y)       : voltage, real, 16586 long
    v(x1.inv_9/y)       : voltage, real, 16586 long
    v(x1.invc_1/a2)     : voltage, real, 16586 long
    v(x1.invc_1/y)      : voltage, real, 16586 long
    v(x1.invc_6/a2)     : voltage, real, 16586 long
    v(x1.invc_6/y)      : voltage, real, 16586 long
    v(x1.invd_0/y)      : voltage, real, 16586 long
    v(x1.invd_1/y)      : voltage, real, 16586 long
    v(x1.invd_11/y)     : voltage, real, 16586 long
    v(x1.invd_12/y)     : voltage, real, 16586 long
    v(x1.invd_13/y)     : voltage, real, 16586 long
    v(x1.invd_14/y)     : voltage, real, 16586 long
    v(x1.invd_15/y)     : voltage, real, 16586 long
    v(x1.invd_16/y)     : voltage, real, 16586 long
    v(x1.invd_17/y)     : voltage, real, 16586 long
    v(x1.invd_18/y)     : voltage, real, 16586 long
    v(x1.invd_2/y)      : voltage, real, 16586 long
    v(x1.invd_26/y)     : voltage, real, 16586 long
    v(x1.invd_29/y)     : voltage, real, 16586 long
    v(x1.invd_3/y)      : voltage, real, 16586 long
    v(x1.invd_32/y)     : voltage, real, 16586 long
    v(x1.invd_35/y)     : voltage, real, 16586 long
    v(x1.invd_36/y)     : voltage, real, 16586 long
    v(x1.invd_37/y)     : voltage, real, 16586 long
    v(x1.invd_38/y)     : voltage, real, 16586 long
    v(x1.invd_39/y)     : voltage, real, 16586 long
    v(x1.invd_4/y)      : voltage, real, 16586 long
    v(x1.invd_40/y)     : voltage, real, 16586 long
    v(x1.invd_41/y)     : voltage, real, 16586 long
    v(x1.invd_43/y)     : voltage, real, 16586 long
    v(x1.invd_5/y)      : voltage, real, 16586 long
    v(x1.invd_6/y)      : voltage, real, 16586 long
    v(x1.invd_7/y)      : voltage, real, 16586 long
    v(x1.invd_8/y)      : voltage, real, 16586 long
    v(x1.invd_9/y)      : voltage, real, 16586 long
    v(x1.invl_0/y)      : voltage, real, 16586 long
    v(x1.invl_1/y)      : voltage, real, 16586 long
    v(x1.invl_2/y)      : voltage, real, 16586 long
    v(x1.invl_3/y)      : voltage, real, 16586 long
    v(x1.invl_4/y)      : voltage, real, 16586 long
    v(x1.invl_5/y)      : voltage, real, 16586 long
    v(x1.invl_6/y)      : voltage, real, 16586 long
    v(x1.invl_7/y)      : voltage, real, 16586 long
    v(x1.keep_0/y)      : voltage, real, 16586 long
    v(x1.keep_1/y)      : voltage, real, 16586 long
    v(x1.keep_10/y)     : voltage, real, 16586 long
    v(x1.keep_11/y)     : voltage, real, 16586 long
    v(x1.keep_12/y)     : voltage, real, 16586 long
    v(x1.keep_13/y)     : voltage, real, 16586 long
    v(x1.keep_14/y)     : voltage, real, 16586 long
    v(x1.keep_15/y)     : voltage, real, 16586 long
    v(x1.keep_2/y)      : voltage, real, 16586 long
    v(x1.keep_24/y)     : voltage, real, 16586 long
    v(x1.keep_25/y)     : voltage, real, 16586 long
    v(x1.keep_26/y)     : voltage, real, 16586 long
    v(x1.keep_27/y)     : voltage, real, 16586 long
    v(x1.keep_28/y)     : voltage, real, 16586 long
    v(x1.keep_29/y)     : voltage, real, 16586 long
    v(x1.keep_3/y)      : voltage, real, 16586 long
    v(x1.keep_30/y)     : voltage, real, 16586 long
    v(x1.keep_31/y)     : voltage, real, 16586 long
    v(x1.keep_32/y)     : voltage, real, 16586 long
    v(x1.keep_33/y)     : voltage, real, 16586 long
    v(x1.keep_34/y)     : voltage, real, 16586 long
    v(x1.keep_35/y)     : voltage, real, 16586 long
    v(x1.keep_36/y)     : voltage, real, 16586 long
    v(x1.keep_37/y)     : voltage, real, 16586 long
    v(x1.keep_38/y)     : voltage, real, 16586 long
    v(x1.keep_39/y)     : voltage, real, 16586 long
    v(x1.keep_4/y)      : voltage, real, 16586 long
    v(x1.keep_40/y)     : voltage, real, 16586 long
    v(x1.keep_41/y)     : voltage, real, 16586 long
    v(x1.keep_42/y)     : voltage, real, 16586 long
    v(x1.keep_43/y)     : voltage, real, 16586 long
    v(x1.keep_5/y)      : voltage, real, 16586 long
    v(x1.keep_52/y)     : voltage, real, 16586 long
    v(x1.keep_53/y)     : voltage, real, 16586 long
    v(x1.keep_54/y)     : voltage, real, 16586 long
    v(x1.keep_55/y)     : voltage, real, 16586 long
    v(x1.keep_6/y)      : voltage, real, 16586 long
    v(x1.keep_7/y)      : voltage, real, 16586 long
    v(x1.keep_8/y)      : voltage, real, 16586 long
    v(x1.keep_9/y)      : voltage, real, 16586 long
    v(x1.nand2_0/a_14_18#): voltage, real, 16586 long
    v(x1.nand2_0/y)     : voltage, real, 16586 long
    v(x1.nand2c_0/a_14_18#): voltage, real, 16586 long
    v(x1.nand2c_1/a_14_18#): voltage, real, 16586 long
    v(x1.nor2_0/a2)     : voltage, real, 16586 long
    v(x1.nor2_0/a_24_84#): voltage, real, 16586 long
    v(x1.nor2_0/y)      : voltage, real, 16586 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P2_Q3_simd8_mode1<itle=SahilSindiri_2025102065_IT3_P2_Q3_simd8_mode1_                         post
ngspice 113 -> plot v(clk)+18 v(x1.ck_lo)+16 v(c0)+14 v(c8)+12 v(s7)+10 v(s6)<18 v(x1.ck_lo)+16 v(c0)+14 v(c8)+12 v(s7)+10 v(s6)+                         8 v(s5)+6 v(s4)+4 v(s3)+2< v(c8)+12 v(s7)+10 v(s6)+8 v(s5)+6 v(s4)+4 v(s3)+2                          v(s0) xlimit 7200p 13500p
ngspice 114 -> 