load ldinv -force
select top cell
erase *
box 0 0 0 0
box 0 0 0 0
getcell invl
box 0 78 30 135
paint nwell
box 0 0 30 6
paint metal1
box 0 126 30 132
paint metal1
box -12 -2 4 6
paint metal1
box -12 126 4 133
paint metal1
box -12 -2 -7 3
paint m2contact
box -12 128 -7 133
paint m2contact
box 9 69 12 72
paint metal2
box 10 70 10 70
label a c metal2
port make
box 19 69 22 72
paint metal2
box 20 70 20 70
label y c metal2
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
save ldinv
select top cell
expand
drc check
drc catchup
puts "DRCCOUNT ldinv [drc listall count total]"
extract all
ext2spice format ngspice
ext2spice scale off
ext2spice cthresh 0
ext2spice rthresh 0
ext2spice hierarchy off
ext2spice subcircuits descend off
ext2spice
quit -noprompt
