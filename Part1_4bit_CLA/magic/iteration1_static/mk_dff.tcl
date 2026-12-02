load dff -force
select top cell
erase *
box 0 0 0 0
box 0 0 0 0
getcell nand2
box 36 0 36 0
getcell nand2
box 72 0 72 0
getcell nand3
box 118 0 118 0
getcell nand2
box 154 0 154 0
getcell nand2
box 190 0 190 0
getcell nand2
box 9 44 12 105
paint metal2
box 91 44 94 105
paint metal2
box 146 44 149 105
paint metal2
box 19 44 22 114
paint metal2
box 64 44 67 114
paint metal2
box 81 44 84 114
paint metal2
box 173 44 176 114
paint metal2
box 28 44 31 123
paint metal2
box 45 44 48 123
paint metal2
box 55 44 58 132
paint metal2
box 101 44 104 132
paint metal2
box 110 44 113 123
paint metal2
box 127 44 130 123
paint metal2
box 209 44 212 123
paint metal2
box 137 44 140 132
paint metal2
box 163 44 166 105
paint metal2
box 218 44 221 105
paint metal2
box 182 44 185 132
paint metal2
box 199 44 202 132
paint metal2
box 8 104 150 109
paint metal3
box 18 113 177 118
paint metal3
box 27 122 49 127
paint metal3
box 54 131 117 136
paint metal3
box 109 122 213 127
paint metal3
box 136 131 153 136
paint metal3
box 162 104 234 109
paint metal3
box 181 131 215 136
paint metal3
box 8 104 13 109
paint m3contact
box 90 104 95 109
paint m3contact
box 145 104 150 109
paint m3contact
box 18 113 23 118
paint m3contact
box 63 113 68 118
paint m3contact
box 80 113 85 118
paint m3contact
box 172 113 177 118
paint m3contact
box 27 122 32 127
paint m3contact
box 44 122 49 127
paint m3contact
box 54 131 59 136
paint m3contact
box 100 131 105 136
paint m3contact
box 109 122 114 127
paint m3contact
box 126 122 131 127
paint m3contact
box 208 122 213 127
paint m3contact
box 136 131 141 136
paint m3contact
box 162 104 167 109
paint m3contact
box 217 104 222 109
paint m3contact
box 181 131 186 136
paint m3contact
box 198 131 203 136
paint m3contact
box 147 133 147 133
label d c metal3
port make
box 111 133 111 133
label clk c metal3
port make
box 209 133 209 133
label q c metal3
port make
box 228 106 228 106
label qb c metal3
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
