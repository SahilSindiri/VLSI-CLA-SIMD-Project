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

load tb_critical.raw
Loading raw data file ("tb_critical.raw") ...
done.
Title:  domino cla critical path (hint vector)
Name: Transient Analysis
Date: Mon Nov 30 16:18:01  2026

Here are the vectors currently active:

Title: domino cla critical path (hint vector)
Name: tran1 (Transient Analysis)
Date: Mon Nov 30 16:18:01  2026

    i(vaf0)             : current, real, 11086 long
    i(vaf1)             : current, real, 11086 long
    i(vaf2)             : current, real, 11086 long
    i(vaf3)             : current, real, 11086 long
    i(vat0)             : current, real, 11086 long
    i(vat1)             : current, real, 11086 long
    i(vat2)             : current, real, 11086 long
    i(vat3)             : current, real, 11086 long
    i(vbf0)             : current, real, 11086 long
    i(vbf1)             : current, real, 11086 long
    i(vbf2)             : current, real, 11086 long
    i(vbf3)             : current, real, 11086 long
    i(vbt0)             : current, real, 11086 long
    i(vbt1)             : current, real, 11086 long
    i(vbt2)             : current, real, 11086 long
    i(vbt3)             : current, real, 11086 long
    i(vc0f)             : current, real, 11086 long
    i(vc0t)             : current, real, 11086 long
    i(vclk)             : current, real, 11086 long
    i(vdd)              : current, real, 11086 long
    time                : time, real, 11086 long [default scale]
    v(af0)              : voltage, real, 11086 long
    v(af1)              : voltage, real, 11086 long
    v(af2)              : voltage, real, 11086 long
    v(af3)              : voltage, real, 11086 long
    v(at0)              : voltage, real, 11086 long
    v(at1)              : voltage, real, 11086 long
    v(at2)              : voltage, real, 11086 long
    v(at3)              : voltage, real, 11086 long
    v(bf0)              : voltage, real, 11086 long
    v(bf1)              : voltage, real, 11086 long
    v(bf2)              : voltage, real, 11086 long
    v(bf3)              : voltage, real, 11086 long
    v(bt0)              : voltage, real, 11086 long
    v(bt1)              : voltage, real, 11086 long
    v(bt2)              : voltage, real, 11086 long
    v(bt3)              : voltage, real, 11086 long
    v(c0f)              : voltage, real, 11086 long
    v(c0t)              : voltage, real, 11086 long
    v(c4f)              : voltage, real, 11086 long
    v(c4t)              : voltage, real, 11086 long
    v(clk)              : voltage, real, 11086 long
    v(s0)               : voltage, real, 11086 long
    v(s1)               : voltage, real, 11086 long
    v(s2)               : voltage, real, 11086 long
    v(s3)               : voltage, real, 11086 long
    v(vdd)              : voltage, real, 11086 long
    v(xadd.ck)          : voltage, real, 11086 long
    v(xadd.dand2_0/a_14_18#): voltage, real, 11086 long
    v(xadd.dand2_0/a_24_18#): voltage, real, 11086 long
    v(xadd.dand2_1/a_14_18#): voltage, real, 11086 long
    v(xadd.dand2_1/a_24_18#): voltage, real, 11086 long
    v(xadd.dand2_2/a_14_18#): voltage, real, 11086 long
    v(xadd.dand2_2/a_24_18#): voltage, real, 11086 long
    v(xadd.dand2_3/a_14_18#): voltage, real, 11086 long
    v(xadd.dand2_3/a_24_18#): voltage, real, 11086 long
    v(xadd.dand2_4/a_14_18#): voltage, real, 11086 long
    v(xadd.dand2_4/a_24_18#): voltage, real, 11086 long
    v(xadd.dand2_5/a_14_18#): voltage, real, 11086 long
    v(xadd.dand2_5/a_24_18#): voltage, real, 11086 long
    v(xadd.dand2_6/a_14_18#): voltage, real, 11086 long
    v(xadd.dand2_6/a_24_18#): voltage, real, 11086 long
    v(xadd.dand2_7/a_14_18#): voltage, real, 11086 long
    v(xadd.dand2_7/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_0/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_0/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_0/a_54_18#): voltage, real, 11086 long
    v(xadd.dao22_1/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_1/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_1/a_54_18#): voltage, real, 11086 long
    v(xadd.dao22_10/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_10/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_10/a_54_18#): voltage, real, 11086 long
    v(xadd.dao22_11/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_11/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_11/a_54_18#): voltage, real, 11086 long
    v(xadd.dao22_2/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_2/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_2/a_54_18#): voltage, real, 11086 long
    v(xadd.dao22_3/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_3/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_3/a_54_18#): voltage, real, 11086 long
    v(xadd.dao22_4/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_4/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_4/a_54_18#): voltage, real, 11086 long
    v(xadd.dao22_5/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_5/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_5/a_54_18#): voltage, real, 11086 long
    v(xadd.dao22_6/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_6/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_6/a_54_18#): voltage, real, 11086 long
    v(xadd.dao22_7/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_7/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_7/a_54_18#): voltage, real, 11086 long
    v(xadd.dao22_8/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_8/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_8/a_54_18#): voltage, real, 11086 long
    v(xadd.dao22_9/a_14_18#): voltage, real, 11086 long
    v(xadd.dao22_9/a_24_18#): voltage, real, 11086 long
    v(xadd.dao22_9/a_54_18#): voltage, real, 11086 long
    v(xadd.dc1_0/a_14_18#): voltage, real, 11086 long
    v(xadd.dc1_0/a_44_18#): voltage, real, 11086 long
    v(xadd.dc1_0/y)     : voltage, real, 11086 long
    v(xadd.dc1_1/a_14_18#): voltage, real, 11086 long
    v(xadd.dc1_1/a_44_18#): voltage, real, 11086 long
    v(xadd.dc1_1/y)     : voltage, real, 11086 long
    v(xadd.dc2_0/a_14_18#): voltage, real, 11086 long
    v(xadd.dc2_0/a_44_18#): voltage, real, 11086 long
    v(xadd.dc2_0/a_64_18#): voltage, real, 11086 long
    v(xadd.dc2_0/a_74_18#): voltage, real, 11086 long
    v(xadd.dc2_0/y)     : voltage, real, 11086 long
    v(xadd.dc2_1/a6)    : voltage, real, 11086 long
    v(xadd.dc2_1/a_14_18#): voltage, real, 11086 long
    v(xadd.dc2_1/a_44_18#): voltage, real, 11086 long
    v(xadd.dc2_1/a_64_18#): voltage, real, 11086 long
    v(xadd.dc2_1/a_74_18#): voltage, real, 11086 long
    v(xadd.dc2_1/y)     : voltage, real, 11086 long
    v(xadd.dc3_0/a_104_18#): voltage, real, 11086 long
    v(xadd.dc3_0/a_114_18#): voltage, real, 11086 long
    v(xadd.dc3_0/a_124_18#): voltage, real, 11086 long
    v(xadd.dc3_0/a_14_18#): voltage, real, 11086 long
    v(xadd.dc3_0/a_44_18#): voltage, real, 11086 long
    v(xadd.dc3_0/a_64_18#): voltage, real, 11086 long
    v(xadd.dc3_0/a_74_18#): voltage, real, 11086 long
    v(xadd.dc3_0/y)     : voltage, real, 11086 long
    v(xadd.dc3_1/a9)    : voltage, real, 11086 long
    v(xadd.dc3_1/a_104_18#): voltage, real, 11086 long
    v(xadd.dc3_1/a_114_18#): voltage, real, 11086 long
    v(xadd.dc3_1/a_124_18#): voltage, real, 11086 long
    v(xadd.dc3_1/a_14_18#): voltage, real, 11086 long
    v(xadd.dc3_1/a_44_18#): voltage, real, 11086 long
    v(xadd.dc3_1/a_64_18#): voltage, real, 11086 long
    v(xadd.dc3_1/a_74_18#): voltage, real, 11086 long
    v(xadd.dc3_1/y)     : voltage, real, 11086 long
    v(xadd.dc4_0/a_104_18#): voltage, real, 11086 long
    v(xadd.dc4_0/a_114_18#): voltage, real, 11086 long
    v(xadd.dc4_0/a_124_18#): voltage, real, 11086 long
    v(xadd.dc4_0/a_144_18#): voltage, real, 11086 long
    v(xadd.dc4_0/a_14_18#): voltage, real, 11086 long
    v(xadd.dc4_0/a_154_18#): voltage, real, 11086 long
    v(xadd.dc4_0/a_164_18#): voltage, real, 11086 long
    v(xadd.dc4_0/a_174_18#): voltage, real, 11086 long
    v(xadd.dc4_0/a_44_18#): voltage, real, 11086 long
    v(xadd.dc4_0/a_64_18#): voltage, real, 11086 long
    v(xadd.dc4_0/a_74_18#): voltage, real, 11086 long
    v(xadd.dc4_0/y)     : voltage, real, 11086 long
    v(xadd.dc4_1/a2)    : voltage, real, 11086 long
    v(xadd.dc4_1/a8)    : voltage, real, 11086 long
    v(xadd.dc4_1/a9)    : voltage, real, 11086 long
    v(xadd.dc4_1/a_104_18#): voltage, real, 11086 long
    v(xadd.dc4_1/a_114_18#): voltage, real, 11086 long
    v(xadd.dc4_1/a_124_18#): voltage, real, 11086 long
    v(xadd.dc4_1/a_144_18#): voltage, real, 11086 long
    v(xadd.dc4_1/a_14_18#): voltage, real, 11086 long
    v(xadd.dc4_1/a_154_18#): voltage, real, 11086 long
    v(xadd.dc4_1/a_164_18#): voltage, real, 11086 long
    v(xadd.dc4_1/a_174_18#): voltage, real, 11086 long
    v(xadd.dc4_1/a_44_18#): voltage, real, 11086 long
    v(xadd.dc4_1/a_64_18#): voltage, real, 11086 long
    v(xadd.dc4_1/a_74_18#): voltage, real, 11086 long
    v(xadd.dc4_1/y)     : voltage, real, 11086 long
    v(xadd.inv_0/y)     : voltage, real, 11086 long
    v(xadd.inv_1/y)     : voltage, real, 11086 long
    v(xadd.inv_2/y)     : voltage, real, 11086 long
    v(xadd.inv_3/y)     : voltage, real, 11086 long
    v(xadd.inv_4/y)     : voltage, real, 11086 long
    v(xadd.inv_5/y)     : voltage, real, 11086 long
    v(xadd.inv_6/y)     : voltage, real, 11086 long
    v(xadd.invc_1/a2)   : voltage, real, 11086 long
    v(xadd.invc_1/y)    : voltage, real, 11086 long
    v(xadd.invd_0/y)    : voltage, real, 11086 long
    v(xadd.invd_1/y)    : voltage, real, 11086 long
    v(xadd.invd_11/y)   : voltage, real, 11086 long
    v(xadd.invd_12/y)   : voltage, real, 11086 long
    v(xadd.invd_13/y)   : voltage, real, 11086 long
    v(xadd.invd_14/y)   : voltage, real, 11086 long
    v(xadd.invd_15/y)   : voltage, real, 11086 long
    v(xadd.invd_16/y)   : voltage, real, 11086 long
    v(xadd.invd_17/y)   : voltage, real, 11086 long
    v(xadd.invd_2/y)    : voltage, real, 11086 long
    v(xadd.invd_3/y)    : voltage, real, 11086 long
    v(xadd.invd_4/y)    : voltage, real, 11086 long
    v(xadd.invd_5/y)    : voltage, real, 11086 long
    v(xadd.invd_6/y)    : voltage, real, 11086 long
    v(xadd.invd_7/y)    : voltage, real, 11086 long
    v(xadd.invd_8/y)    : voltage, real, 11086 long
    v(xadd.invd_9/y)    : voltage, real, 11086 long
    v(xadd.invl_0/y)    : voltage, real, 11086 long
    v(xadd.invl_1/y)    : voltage, real, 11086 long
    v(xadd.invl_2/y)    : voltage, real, 11086 long
    v(xadd.invl_3/y)    : voltage, real, 11086 long
    v(xadd.keep_0/y)    : voltage, real, 11086 long
    v(xadd.keep_1/y)    : voltage, real, 11086 long
    v(xadd.keep_10/y)   : voltage, real, 11086 long
    v(xadd.keep_11/y)   : voltage, real, 11086 long
    v(xadd.keep_12/y)   : voltage, real, 11086 long
    v(xadd.keep_13/y)   : voltage, real, 11086 long
    v(xadd.keep_14/y)   : voltage, real, 11086 long
    v(xadd.keep_15/y)   : voltage, real, 11086 long
    v(xadd.keep_2/y)    : voltage, real, 11086 long
    v(xadd.keep_24/y)   : voltage, real, 11086 long
    v(xadd.keep_25/y)   : voltage, real, 11086 long
    v(xadd.keep_26/y)   : voltage, real, 11086 long
    v(xadd.keep_27/y)   : voltage, real, 11086 long
    v(xadd.keep_3/y)    : voltage, real, 11086 long
    v(xadd.keep_4/y)    : voltage, real, 11086 long
    v(xadd.keep_5/y)    : voltage, real, 11086 long
    v(xadd.keep_6/y)    : voltage, real, 11086 long
    v(xadd.keep_7/y)    : voltage, real, 11086 long
    v(xadd.keep_8/y)    : voltage, real, 11086 long
    v(xadd.keep_9/y)    : voltage, real, 11086 long
    v(xadd.nand2c_0/a_14_18#): voltage, real, 11086 long
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT3_P1_Q9_critical_po<itle=SahilSindiri_2025102065_IT3_P1_Q9_critical_pos                         t
ngspice 113 -> plot v(clk)+14 v(xadd.ck)+12 v(c0t)+10 v(c4t)+8 v(s3)+6 v(s2)+<14 v(xadd.ck)+12 v(c0t)+10 v(c4t)+8 v(s3)+6 v(s2)+4                          v(s1)+2 v(s0) xlimit 470< v(c4t)+8 v(s3)+6 v(s2)+4 v(s1)+2 v(s0) xlimit 4700                         p 9000p
ngspice 114 -> 