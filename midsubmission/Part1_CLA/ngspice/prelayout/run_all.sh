#!/bin/bash
cd "$(dirname "$0")"
mkdir -p logs
for f in ${1:-tb_*.cir}; do echo "$f"; ngspice -b "$f" > "logs/${f%.cir}.log" 2>&1; done
rm -f *.raw
