load xor2 -force
select top cell
erase *
box 0 0 0 0
box 0 0 0 0
getcell inv
box 30 0 30 0
getcell inv
box 60 0 60 0
getcell aoi22
box 0 78 140 135
paint nwell
box 0 0 140 6
paint metal1
box 0 126 140 132
paint metal1
box -12 -2 4 6
paint metal1
box -12 126 4 133
paint metal1
box 99 59 102 72
paint metal2
box 49 59 52 72
paint metal2
box 69 69 72 82
paint metal2
box 9 69 12 82
paint metal2
box 89 69 92 82
paint metal2
box 19 59 22 72
paint metal2
box 109 59 112 72
paint metal2
box 39 59 42 72
paint metal2
box 99 69 102 72
paint metal2
box 99 59 102 62
paint metal2
box 49 59 52 62
paint metal2
box 49 69 52 72
paint metal2
box 69 69 72 72
paint metal2
box 69 79 72 82
paint metal2
box 9 79 12 82
paint metal2
box 9 69 12 72
paint metal2
box 89 69 92 72
paint metal2
box 89 79 92 82
paint metal2
box 19 59 22 62
paint metal2
box 19 69 22 72
paint metal2
box 109 69 112 72
paint metal2
box 109 59 112 62
paint metal2
box 39 59 42 62
paint metal2
box 39 69 42 72
paint metal2
box -12 -2 -7 3
paint m2contact
box -12 128 -7 133
paint m2contact
box 89 59 102 62
paint metal3
box 79 59 92 62
paint metal3
box 69 59 82 62
paint metal3
box 59 59 72 62
paint metal3
box 49 59 62 62
paint metal3
box 59 79 72 82
paint metal3
box 49 79 62 82
paint metal3
box 39 79 52 82
paint metal3
box 29 79 42 82
paint metal3
box 19 79 32 82
paint metal3
box 9 79 22 82
paint metal3
box 79 79 92 82
paint metal3
box 79 69 82 82
paint metal3
box 69 69 82 72
paint metal3
box 59 69 72 72
paint metal3
box 49 69 62 72
paint metal3
box 39 69 52 72
paint metal3
box 29 69 42 72
paint metal3
box 19 69 32 72
paint metal3
box 19 59 22 72
paint metal3
box 109 49 112 62
paint metal3
box 99 49 112 52
paint metal3
box 89 49 102 52
paint metal3
box 79 49 92 52
paint metal3
box 69 49 82 52
paint metal3
box 59 49 72 52
paint metal3
box 49 49 62 52
paint metal3
box 39 49 52 52
paint metal3
box 39 49 42 62
paint metal3
box 99 59 102 62
paint metal3
box 89 59 92 62
paint metal3
box 79 59 82 62
paint metal3
box 69 59 72 62
paint metal3
box 59 59 62 62
paint metal3
box 49 59 52 62
paint metal3
box 69 79 72 82
paint metal3
box 59 79 62 82
paint metal3
box 49 79 52 82
paint metal3
box 39 79 42 82
paint metal3
box 29 79 32 82
paint metal3
box 19 79 22 82
paint metal3
box 9 79 12 82
paint metal3
box 89 79 92 82
paint metal3
box 79 79 82 82
paint metal3
box 79 69 82 72
paint metal3
box 69 69 72 72
paint metal3
box 59 69 62 72
paint metal3
box 49 69 52 72
paint metal3
box 39 69 42 72
paint metal3
box 29 69 32 72
paint metal3
box 19 69 22 72
paint metal3
box 19 59 22 62
paint metal3
box 109 59 112 62
paint metal3
box 109 49 112 52
paint metal3
box 99 49 102 52
paint metal3
box 89 49 92 52
paint metal3
box 79 49 82 52
paint metal3
box 69 49 72 52
paint metal3
box 59 49 62 52
paint metal3
box 49 49 52 52
paint metal3
box 39 49 42 52
paint metal3
box 39 59 42 62
paint metal3
box 98 58 103 63
paint m3contact
box 48 58 53 63
paint m3contact
box 68 78 73 83
paint m3contact
box 8 78 13 83
paint m3contact
box 88 78 93 83
paint m3contact
box 18 58 23 63
paint m3contact
box 108 58 113 63
paint m3contact
box 38 58 43 63
paint m3contact
box 9 69 12 72
paint metal2
box 10 70 10 70
label a c metal2
port make
box 39 69 42 72
paint metal2
box 40 70 40 70
label b c metal2
port make
box 129 69 132 72
paint metal2
box 130 70 130 70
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
save xor2
select top cell
expand
drc check
drc catchup
puts "DRCCOUNT xor2 [drc listall count total]"
extract all
ext2spice format ngspice
ext2spice scale off
ext2spice cthresh 0
ext2spice rthresh 0
ext2spice hierarchy off
ext2spice subcircuits descend off
ext2spice
quit -noprompt
