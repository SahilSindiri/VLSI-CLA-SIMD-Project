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

load tb_simd8_func.raw
Loading raw data file ("tb_simd8_func.raw") ...
done.
Title:  simd8 functional
Name: Transient Analysis
Date: Wed Dec  2 11:31:08  2026

Here are the vectors currently active:

Title: simd8 functional
Name: tran1 (Transient Analysis)
Date: Wed Dec  2 11:31:08  2026

    i(va0)              : current, real, 36074 long
    i(va1)              : current, real, 36074 long
    i(va2)              : current, real, 36074 long
    i(va3)              : current, real, 36074 long
    i(va4)              : current, real, 36074 long
    i(va5)              : current, real, 36074 long
    i(va6)              : current, real, 36074 long
    i(va7)              : current, real, 36074 long
    i(vb0)              : current, real, 36074 long
    i(vb1)              : current, real, 36074 long
    i(vb2)              : current, real, 36074 long
    i(vb3)              : current, real, 36074 long
    i(vb4)              : current, real, 36074 long
    i(vb5)              : current, real, 36074 long
    i(vb6)              : current, real, 36074 long
    i(vb7)              : current, real, 36074 long
    i(vc0)              : current, real, 36074 long
    i(vdd)              : current, real, 36074 long
    i(vmode)            : current, real, 36074 long
    time                : time, real, 36074 long [default scale]
    v(a0)               : voltage, real, 36074 long
    v(a1)               : voltage, real, 36074 long
    v(a2)               : voltage, real, 36074 long
    v(a3)               : voltage, real, 36074 long
    v(a4)               : voltage, real, 36074 long
    v(a5)               : voltage, real, 36074 long
    v(a6)               : voltage, real, 36074 long
    v(a7)               : voltage, real, 36074 long
    v(b0)               : voltage, real, 36074 long
    v(b1)               : voltage, real, 36074 long
    v(b2)               : voltage, real, 36074 long
    v(b3)               : voltage, real, 36074 long
    v(b4)               : voltage, real, 36074 long
    v(b5)               : voltage, real, 36074 long
    v(b6)               : voltage, real, 36074 long
    v(b7)               : voltage, real, 36074 long
    v(c0)               : voltage, real, 36074 long
    v(c8)               : voltage, real, 36074 long
    v(mode)             : voltage, real, 36074 long
    v(s0)               : voltage, real, 36074 long
    v(s1)               : voltage, real, 36074 long
    v(s2)               : voltage, real, 36074 long
    v(s3)               : voltage, real, 36074 long
    v(s4)               : voltage, real, 36074 long
    v(s5)               : voltage, real, 36074 long
    v(s6)               : voltage, real, 36074 long
    v(s7)               : voltage, real, 36074 long
    v(vdd)              : voltage, real, 36074 long
    v(x1.aoi22_0/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_0/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_0/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_1/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_1/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_1/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_10/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_10/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_10/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_11/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_11/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_11/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_12/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_12/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_12/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_13/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_13/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_13/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_14/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_14/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_14/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_15/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_15/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_15/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_2/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_2/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_2/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_3/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_3/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_3/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_4/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_4/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_4/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_5/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_5/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_5/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_6/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_6/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_6/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_7/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_7/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_7/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_8/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_8/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_8/a_6_18#): voltage, real, 36074 long
    v(x1.aoi22_9/a_14_84#): voltage, real, 36074 long
    v(x1.aoi22_9/a_34_18#): voltage, real, 36074 long
    v(x1.aoi22_9/a_6_18#): voltage, real, 36074 long
    v(x1.inv_0/y)       : voltage, real, 36074 long
    v(x1.inv_1/a1)      : voltage, real, 36074 long
    v(x1.inv_1/y)       : voltage, real, 36074 long
    v(x1.inv_10/y)      : voltage, real, 36074 long
    v(x1.inv_11/y)      : voltage, real, 36074 long
    v(x1.inv_12/y)      : voltage, real, 36074 long
    v(x1.inv_13/y)      : voltage, real, 36074 long
    v(x1.inv_14/y)      : voltage, real, 36074 long
    v(x1.inv_15/y)      : voltage, real, 36074 long
    v(x1.inv_16/y)      : voltage, real, 36074 long
    v(x1.inv_17/y)      : voltage, real, 36074 long
    v(x1.inv_18/y)      : voltage, real, 36074 long
    v(x1.inv_19/y)      : voltage, real, 36074 long
    v(x1.inv_2/a1)      : voltage, real, 36074 long
    v(x1.inv_2/y)       : voltage, real, 36074 long
    v(x1.inv_20/y)      : voltage, real, 36074 long
    v(x1.inv_21/y)      : voltage, real, 36074 long
    v(x1.inv_22/y)      : voltage, real, 36074 long
    v(x1.inv_23/y)      : voltage, real, 36074 long
    v(x1.inv_24/a1)     : voltage, real, 36074 long
    v(x1.inv_24/y)      : voltage, real, 36074 long
    v(x1.inv_25/y)      : voltage, real, 36074 long
    v(x1.inv_26/y)      : voltage, real, 36074 long
    v(x1.inv_27/a1)     : voltage, real, 36074 long
    v(x1.inv_27/y)      : voltage, real, 36074 long
    v(x1.inv_28/y)      : voltage, real, 36074 long
    v(x1.inv_29/y)      : voltage, real, 36074 long
    v(x1.inv_3/a1)      : voltage, real, 36074 long
    v(x1.inv_3/y)       : voltage, real, 36074 long
    v(x1.inv_30/a1)     : voltage, real, 36074 long
    v(x1.inv_30/y)      : voltage, real, 36074 long
    v(x1.inv_31/y)      : voltage, real, 36074 long
    v(x1.inv_32/y)      : voltage, real, 36074 long
    v(x1.inv_33/a1)     : voltage, real, 36074 long
    v(x1.inv_33/y)      : voltage, real, 36074 long
    v(x1.inv_34/y)      : voltage, real, 36074 long
    v(x1.inv_35/a1)     : voltage, real, 36074 long
    v(x1.inv_35/y)      : voltage, real, 36074 long
    v(x1.inv_36/a1)     : voltage, real, 36074 long
    v(x1.inv_36/y)      : voltage, real, 36074 long
    v(x1.inv_37/a1)     : voltage, real, 36074 long
    v(x1.inv_37/y)      : voltage, real, 36074 long
    v(x1.inv_38/y)      : voltage, real, 36074 long
    v(x1.inv_39/a1)     : voltage, real, 36074 long
    v(x1.inv_39/y)      : voltage, real, 36074 long
    v(x1.inv_4/a1)      : voltage, real, 36074 long
    v(x1.inv_4/y)       : voltage, real, 36074 long
    v(x1.inv_40/y)      : voltage, real, 36074 long
    v(x1.inv_41/a1)     : voltage, real, 36074 long
    v(x1.inv_41/y)      : voltage, real, 36074 long
    v(x1.inv_5/a1)      : voltage, real, 36074 long
    v(x1.inv_5/y)       : voltage, real, 36074 long
    v(x1.inv_6/a1)      : voltage, real, 36074 long
    v(x1.inv_6/y)       : voltage, real, 36074 long
    v(x1.inv_7/a1)      : voltage, real, 36074 long
    v(x1.inv_7/y)       : voltage, real, 36074 long
    v(x1.inv_8/y)       : voltage, real, 36074 long
    v(x1.inv_9/y)       : voltage, real, 36074 long
    v(x1.invl_0/y)      : voltage, real, 36074 long
    v(x1.invl_1/y)      : voltage, real, 36074 long
    v(x1.invl_2/y)      : voltage, real, 36074 long
    v(x1.invl_3/y)      : voltage, real, 36074 long
    v(x1.invl_4/y)      : voltage, real, 36074 long
    v(x1.invl_5/y)      : voltage, real, 36074 long
    v(x1.invl_6/y)      : voltage, real, 36074 long
    v(x1.invl_7/y)      : voltage, real, 36074 long
    v(x1.nand2_0/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_0/y)     : voltage, real, 36074 long
    v(x1.nand2_1/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_1/y)     : voltage, real, 36074 long
    v(x1.nand2_10/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_10/y)    : voltage, real, 36074 long
    v(x1.nand2_11/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_12/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_13/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_14/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_15/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_16/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_17/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_18/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_2/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_2/y)     : voltage, real, 36074 long
    v(x1.nand2_3/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_3/y)     : voltage, real, 36074 long
    v(x1.nand2_4/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_4/y)     : voltage, real, 36074 long
    v(x1.nand2_5/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_6/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_6/y)     : voltage, real, 36074 long
    v(x1.nand2_7/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_7/y)     : voltage, real, 36074 long
    v(x1.nand2_8/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_8/y)     : voltage, real, 36074 long
    v(x1.nand2_9/a_14_18#): voltage, real, 36074 long
    v(x1.nand2_9/y)     : voltage, real, 36074 long
    v(x1.nand3_0/a_14_18#): voltage, real, 36074 long
    v(x1.nand3_0/a_24_18#): voltage, real, 36074 long
    v(x1.nand3_0/y)     : voltage, real, 36074 long
    v(x1.nand3_1/a_14_18#): voltage, real, 36074 long
    v(x1.nand3_1/a_24_18#): voltage, real, 36074 long
    v(x1.nand3_2/a_14_18#): voltage, real, 36074 long
    v(x1.nand3_2/a_24_18#): voltage, real, 36074 long
    v(x1.nand3_2/y)     : voltage, real, 36074 long
    v(x1.nand3_3/a_14_18#): voltage, real, 36074 long
    v(x1.nand3_3/a_24_18#): voltage, real, 36074 long
    v(x1.nand3_3/y)     : voltage, real, 36074 long
    v(x1.nand3_4/a_14_18#): voltage, real, 36074 long
    v(x1.nand3_4/a_24_18#): voltage, real, 36074 long
    v(x1.nand3_4/y)     : voltage, real, 36074 long
    v(x1.nand3_5/a2)    : voltage, real, 36074 long
    v(x1.nand3_5/a_14_18#): voltage, real, 36074 long
    v(x1.nand3_5/a_24_18#): voltage, real, 36074 long
    v(x1.nand3_5/y)     : voltage, real, 36074 long
    v(x1.nand3_6/a_14_18#): voltage, real, 36074 long
    v(x1.nand3_6/a_24_18#): voltage, real, 36074 long
    v(x1.nand3_6/y)     : voltage, real, 36074 long
    v(x1.nand3_7/a_14_18#): voltage, real, 36074 long
    v(x1.nand3_7/a_24_18#): voltage, real, 36074 long
    v(x1.nand3_7/y)     : voltage, real, 36074 long
    v(x1.nand4_0/a_14_18#): voltage, real, 36074 long
    v(x1.nand4_0/a_24_18#): voltage, real, 36074 long
    v(x1.nand4_0/a_34_18#): voltage, real, 36074 long
    v(x1.nand4_0/y)     : voltage, real, 36074 long
    v(x1.nand4_1/a_14_18#): voltage, real, 36074 long
    v(x1.nand4_1/a_24_18#): voltage, real, 36074 long
    v(x1.nand4_1/a_34_18#): voltage, real, 36074 long
    v(x1.nand4_2/a_14_18#): voltage, real, 36074 long
    v(x1.nand4_2/a_24_18#): voltage, real, 36074 long
    v(x1.nand4_2/a_34_18#): voltage, real, 36074 long
    v(x1.nand4_2/y)     : voltage, real, 36074 long
    v(x1.nand4_3/a_14_18#): voltage, real, 36074 long
    v(x1.nand4_3/a_24_18#): voltage, real, 36074 long
    v(x1.nand4_3/a_34_18#): voltage, real, 36074 long
    v(x1.nand4_3/y)     : voltage, real, 36074 long
    v(x1.nand4_4/a2)    : voltage, real, 36074 long
    v(x1.nand4_4/a_14_18#): voltage, real, 36074 long
    v(x1.nand4_4/a_24_18#): voltage, real, 36074 long
    v(x1.nand4_4/a_34_18#): voltage, real, 36074 long
    v(x1.nand4_4/y)     : voltage, real, 36074 long
    v(x1.nand4_5/a_14_18#): voltage, real, 36074 long
    v(x1.nand4_5/a_24_18#): voltage, real, 36074 long
    v(x1.nand4_5/a_34_18#): voltage, real, 36074 long
    v(x1.nand4_5/y)     : voltage, real, 36074 long
    v(x1.nand5_0/a_14_18#): voltage, real, 36074 long
    v(x1.nand5_0/a_24_18#): voltage, real, 36074 long
    v(x1.nand5_0/a_34_18#): voltage, real, 36074 long
    v(x1.nand5_0/a_44_18#): voltage, real, 36074 long
    v(x1.nand5_0/y)     : voltage, real, 36074 long
    v(x1.nand5_1/a_14_18#): voltage, real, 36074 long
    v(x1.nand5_1/a_24_18#): voltage, real, 36074 long
    v(x1.nand5_1/a_34_18#): voltage, real, 36074 long
    v(x1.nand5_1/a_44_18#): voltage, real, 36074 long
    v(x1.nand5_1/y)     : voltage, real, 36074 long
    v(x1.nand5_2/a_14_18#): voltage, real, 36074 long
    v(x1.nand5_2/a_24_18#): voltage, real, 36074 long
    v(x1.nand5_2/a_34_18#): voltage, real, 36074 long
    v(x1.nand5_2/a_44_18#): voltage, real, 36074 long
    v(x1.nand5_2/y)     : voltage, real, 36074 long
    v(x1.nand5_3/a2)    : voltage, real, 36074 long
    v(x1.nand5_3/a_14_18#): voltage, real, 36074 long
    v(x1.nand5_3/a_24_18#): voltage, real, 36074 long
    v(x1.nand5_3/a_34_18#): voltage, real, 36074 long
    v(x1.nand5_3/a_44_18#): voltage, real, 36074 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT4_P2_Q1_simd8_func_<itle=SahilSindiri_2025102065_IT4_P2_Q1_simd8_func_p                         ost
ngspice 113 -> plot v(mode)+20 v(c0)+18 v(c8)+16 v(s7)+14 v(s6)+12 v(s5)+10 v<+20 v(c0)+18 v(c8)+16 v(s7)+14 v(s6)+12 v(s5)+10 v(                         s4)+8 v(s3)+6 v(s2)+4 v(s<)+14 v(s6)+12 v(s5)+10 v(s4)+8 v(s3)+6 v(s2)+4 v(s1                         )+2 v(s0)
ngspice 114 -> 