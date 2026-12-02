load gate -force
select top cell
erase *
box 0 0 0 0
box 0 0 0 0
getcell inv
box 26 0 26 0
getcell nand2
box 62 0 62 0
getcell inv
box 9 44 12 105
paint metal2
box 18 44 21 114
paint metal2
box 35 44 38 114
paint metal2
box 45 44 48 105
paint metal2
box 54 44 57 114
paint metal2
box 71 44 74 114
paint metal2
box 80 44 83 105
paint metal2
box 8 104 25 109
paint metal3
box 17 113 39 118
paint metal3
box 44 104 61 109
paint metal3
box 53 113 75 118
paint metal3
box 79 104 96 109
paint metal3
box 8 104 13 109
paint m3contact
box 17 113 22 118
paint m3contact
box 34 113 39 118
paint m3contact
box 44 104 49 109
paint m3contact
box 53 113 58 118
paint m3contact
box 70 113 75 118
paint m3contact
box 79 104 84 109
paint m3contact
box 55 106 55 106
label c4 c metal3
port make
box 19 106 19 106
label mode c metal3
port make
box 90 106 90 106
label cin1 c metal3
port make
box 0 87 4 91
paint metal1
box 2 89 2 89
label vdd c metal1
port make
box 0 1 4 5
paint metal1
box 2 3 2 3
label gnd c metal1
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
