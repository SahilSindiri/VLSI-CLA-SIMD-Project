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

load tb_cell_invl.raw
Loading raw data file ("tb_cell_invl.raw") ...
done.
Title:  invl delay with fan-out of 4 inverters
Name: Transient Analysis
Date: Thu Nov 12 15:34:53  2026

Here are the vectors currently active:

Title: invl delay with fan-out of 4 inverters
Name: tran1 (Transient Analysis)
Date: Thu Nov 12 15:34:53  2026

    i(vdd)              : current, real, 4520 long
    i(vin)              : current, real, 4520 long
    time                : time, real, 4520 long [default scale]
    v(in)               : voltage, real, 4520 long
    v(l0)               : voltage, real, 4520 long
    v(l1)               : voltage, real, 4520 long
    v(l2)               : voltage, real, 4520 long
    v(l3)               : voltage, real, 4520 long
    v(vdd)              : voltage, real, 4520 long
    v(y)                : voltage, real, 4520 long
ngspice 111 -> set curplottitle=SahilSindiri_2025102065_P1_Q5_cell_invl_post
ngspice 112 -> plot v(in) v(y)
ngspice 113 -> 