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

load tb_dff_setup_sweep.raw
Loading raw data file ("tb_dff_setup_sweep.raw") ...
done.
Title:  Constant values
Name: constants
Date: Fri Sep 12 11:58:13 UTC 2025

Here are the vectors currently active:

Title: Constant values
Name: unknown1 (constants)
Date: Fri Sep 12 11:58:13 UTC 2025

    tcq_d_fall_ps       : notype, real, 87 long
    tcq_d_rise_ps       : notype, real, 87 long
    tsu_ps              : notype, real, 87 long
    yes                 : notype, real, 87 long [default scale]
ngspice 112 -> set curplottitle=SahilSindiri_2025102065_IT4_P1_Q5_DFF_setup_p<itle=SahilSindiri_2025102065_IT4_P1_Q5_DFF_setup_po                         st
ngspice 113 -> plot tcq_d_rise_ps tcq_d_fall_ps vs tsu_ps
ngspice 114 -> 