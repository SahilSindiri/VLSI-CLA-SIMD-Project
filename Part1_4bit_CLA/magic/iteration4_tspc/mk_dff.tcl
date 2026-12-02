load dff -force
select top cell
erase *
box 0 0 0 0
box 0 0 0 0
getcell ts1
box 50 0 50 0
getcell ts2
box 90 0 90 0
getcell ts3
box 130 0 130 0
getcell inv2
box 0 78 190 135
paint nwell
box 0 0 190 6
paint metal1
box 0 126 190 132
paint metal1
box -12 -2 4 6
paint metal1
box -12 126 4 133
paint metal1
box 69 59 72 72
paint metal2
box 39 59 42 72
paint metal2
box 109 59 112 72
paint metal2
box 79 59 82 72
paint metal2
box 139 59 142 72
paint metal2
box 119 59 122 72
paint metal2
box 159 59 162 72
paint metal2
box 59 69 62 82
paint metal2
box 29 69 32 82
paint metal2
box 99 69 102 82
paint metal2
box 69 69 72 72
paint metal2
box 69 59 72 62
paint metal2
box 39 59 42 62
paint metal2
box 39 69 42 72
paint metal2
box 109 69 112 72
paint metal2
box 109 59 112 62
paint metal2
box 79 59 82 62
paint metal2
box 79 69 82 72
paint metal2
box 139 69 142 72
paint metal2
box 139 59 142 62
paint metal2
box 119 59 122 62
paint metal2
box 119 69 122 72
paint metal2
box 159 69 162 72
paint metal2
box 159 59 162 62
paint metal2
box 59 69 62 72
paint metal2
box 59 79 62 82
paint metal2
box 29 79 32 82
paint metal2
box 29 69 32 72
paint metal2
box 99 69 102 72
paint metal2
box 99 79 102 82
paint metal2
box -12 -2 -7 3
paint m2contact
box -12 128 -7 133
paint m2contact
box 59 59 72 62
paint metal3
box 49 59 62 62
paint metal3
box 39 59 52 62
paint metal3
box 99 59 112 62
paint metal3
box 89 59 102 62
paint metal3
box 79 59 92 62
paint metal3
box 129 59 142 62
paint metal3
box 119 59 132 62
paint metal3
box 149 59 162 62
paint metal3
box 139 59 152 62
paint metal3
box 49 79 62 82
paint metal3
box 39 79 52 82
paint metal3
box 29 79 42 82
paint metal3
box 89 79 102 82
paint metal3
box 79 79 92 82
paint metal3
box 69 79 82 82
paint metal3
box 59 79 72 82
paint metal3
box 69 59 72 62
paint metal3
box 59 59 62 62
paint metal3
box 49 59 52 62
paint metal3
box 39 59 42 62
paint metal3
box 109 59 112 62
paint metal3
box 99 59 102 62
paint metal3
box 89 59 92 62
paint metal3
box 79 59 82 62
paint metal3
box 139 59 142 62
paint metal3
box 129 59 132 62
paint metal3
box 119 59 122 62
paint metal3
box 159 59 162 62
paint metal3
box 149 59 152 62
paint metal3
box 59 79 62 82
paint metal3
box 49 79 52 82
paint metal3
box 39 79 42 82
paint metal3
box 29 79 32 82
paint metal3
box 99 79 102 82
paint metal3
box 89 79 92 82
paint metal3
box 79 79 82 82
paint metal3
box 69 79 72 82
paint metal3
box 68 58 73 63
paint m3contact
box 38 58 43 63
paint m3contact
box 108 58 113 63
paint m3contact
box 78 58 83 63
paint m3contact
box 138 58 143 63
paint m3contact
box 118 58 123 63
paint m3contact
box 158 58 163 63
paint m3contact
box 58 78 63 83
paint m3contact
box 28 78 33 83
paint m3contact
box 98 78 103 83
paint m3contact
box 9 69 12 72
paint metal2
box 10 70 10 70
label d c metal2
port make
box 29 69 32 72
paint metal2
box 30 70 30 70
label clk c metal2
port make
box 179 69 182 72
paint metal2
box 180 70 180 70
label q c metal2
port make
box 119 69 122 72
paint metal2
box 120 70 120 70
label qb c metal2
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
save dff
select top cell
expand
drc check
drc catchup
puts "DRCCOUNT dff [drc listall count total]"
extract all
ext2spice format ngspice
ext2spice scale off
ext2spice cthresh 0
ext2spice rthresh 0
ext2spice hierarchy off
ext2spice subcircuits descend off
ext2spice
quit -noprompt
