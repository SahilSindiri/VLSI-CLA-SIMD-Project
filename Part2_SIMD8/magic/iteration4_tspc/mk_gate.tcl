load gate -force
select top cell
erase *
box 0 0 0 0
box 0 0 0 0
getcell inv
box 30 0 30 0
getcell nand2
box 70 0 70 0
getcell inv
box 0 78 100 135
paint nwell
box 0 0 100 6
paint metal1
box 0 126 100 132
paint metal1
box -12 -2 4 6
paint metal1
box -12 126 4 133
paint metal1
box 39 59 42 72
paint metal2
box 19 59 22 72
paint metal2
box 79 59 82 72
paint metal2
box 59 59 62 72
paint metal2
box 39 69 42 72
paint metal2
box 39 59 42 62
paint metal2
box 19 59 22 62
paint metal2
box 19 69 22 72
paint metal2
box 79 69 82 72
paint metal2
box 79 59 82 62
paint metal2
box 59 59 62 62
paint metal2
box 59 69 62 72
paint metal2
box -12 -2 -7 3
paint m2contact
box -12 128 -7 133
paint m2contact
box 29 59 42 62
paint metal3
box 19 59 32 62
paint metal3
box 69 59 82 62
paint metal3
box 59 59 72 62
paint metal3
box 39 59 42 62
paint metal3
box 29 59 32 62
paint metal3
box 19 59 22 62
paint metal3
box 79 59 82 62
paint metal3
box 69 59 72 62
paint metal3
box 59 59 62 62
paint metal3
box 38 58 43 63
paint m3contact
box 18 58 23 63
paint m3contact
box 78 58 83 63
paint m3contact
box 58 58 63 63
paint m3contact
box 49 69 52 72
paint metal2
box 50 70 50 70
label c4 c metal2
port make
box 9 69 12 72
paint metal2
box 10 70 10 70
label mode c metal2
port make
box 89 69 92 72
paint metal2
box 90 70 90 70
label cin1 c metal2
port make
box -11 129 -8 132
paint metal2
box -10 130 -10 130
label vdd c metal2
port make
box -11 -1 -8 2
paint metal2
box -10 0 -10 0
label gnd c metal2
port make
save gate
select top cell
expand
drc check
drc catchup
puts "DRCCOUNT gate [drc listall count total]"
extract all
ext2spice format ngspice
ext2spice scale off
ext2spice cthresh 0
ext2spice rthresh 0
ext2spice hierarchy off
ext2spice subcircuits descend off
ext2spice
quit -noprompt
