#!/bin/sh
# Iteration 4 simulation pipeline (iteration 2 scripts, run on the iteration 4 netlists/layouts)
cd "$(dirname "$0")/tools"
R=../results
( python3 p1_blocks.py pg cla sum adder critical > $R/jobA_blocks.log 2>&1 &&
  python3 p1_worst.py > $R/jobA_worst.log 2>&1 &&
  python3 p1_blocks.py worstvec > $R/jobA_wv.log 2>&1; echo A_DONE > $R/A.done ) &
( python3 p1_dff.py > $R/jobB_dff.log 2>&1; echo B_DONE > $R/B.done ) &
( python3 p2.py gate func tpd search > $R/jobC_p2.log 2>&1; echo C_DONE > $R/C.done ) &
wait
python3 p1_top.py > $R/jobD_top.log 2>&1
python3 p2.py power > $R/jobE_p2pow.log 2>&1
echo ALL_DONE > $R/all.done
