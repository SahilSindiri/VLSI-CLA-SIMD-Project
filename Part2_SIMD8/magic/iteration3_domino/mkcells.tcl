load inv -force
select top cell
erase *
edit
box 0 78 27 135
paint nwell
box 6 18 20 26
paint ndiffusion
box 6 84 20 100
paint pdiffusion
box 12 15 14 103
paint polysilicon
box 9 62 14 66
paint polysilicon
box 6 18 10 26
paint ndcontact
box 16 18 20 26
paint ndcontact
box 6 84 10 100
paint pdcontact
box 16 84 20 100
paint pdcontact
box 9 62 13 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 0 0 27 6
paint metal1
box 0 126 27 132
paint metal1
box 8 61 13 73
paint metal1
box 6 6 10 18
paint metal1
box 6 100 10 126
paint metal1
box 16 26 20 80
paint metal1
box 16 76 20 84
paint metal1
box 16 67 23 74
paint metal1
box 16 76 20 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 27 132
save inv
select top cell
drc check
drc catchup
puts "DRC inv: [drc listall why]"
load invl -force
select top cell
erase *
edit
box 0 78 27 135
paint nwell
box 6 18 20 28
paint ndiffusion
box 6 84 20 104
paint pdiffusion
box 12 15 14 107
paint polysilicon
box 9 62 14 66
paint polysilicon
box 6 18 10 28
paint ndcontact
box 16 18 20 28
paint ndcontact
box 6 84 10 104
paint pdcontact
box 16 84 20 104
paint pdcontact
box 9 62 13 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 0 0 27 6
paint metal1
box 0 126 27 132
paint metal1
box 8 61 13 73
paint metal1
box 6 6 10 18
paint metal1
box 6 104 10 126
paint metal1
box 16 28 20 80
paint metal1
box 16 76 20 84
paint metal1
box 16 67 23 74
paint metal1
box 16 76 20 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 27 132
save invl
select top cell
drc check
drc catchup
puts "DRC invl: [drc listall why]"
load nand2 -force
select top cell
erase *
edit
box 0 78 37 135
paint nwell
box 6 18 30 34
paint ndiffusion
box 6 84 30 100
paint pdiffusion
box 12 15 14 103
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 103
paint polysilicon
box 19 62 24 66
paint polysilicon
box 6 18 10 34
paint ndcontact
box 26 18 30 34
paint ndcontact
box 6 84 10 100
paint pdcontact
box 16 84 20 100
paint pdcontact
box 26 84 30 100
paint pdcontact
box 9 62 13 66
paint polycontact
box 19 62 23 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 0 0 37 6
paint metal1
box 0 126 37 132
paint metal1
box 8 61 13 73
paint metal1
box 18 61 23 73
paint metal1
box 6 6 10 18
paint metal1
box 6 100 10 126
paint metal1
box 16 76 20 84
paint metal1
box 26 34 30 80
paint metal1
box 26 100 30 126
paint metal1
box 26 67 33 74
paint metal1
box 16 76 30 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 28 68 33 73
paint m2contact
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label A2 c metal2
port make
box 30 70 30 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 37 132
save nand2
select top cell
drc check
drc catchup
puts "DRC nand2: [drc listall why]"
load nand3 -force
select top cell
erase *
edit
box 0 78 47 135
paint nwell
box 6 18 40 42
paint ndiffusion
box 6 84 40 100
paint pdiffusion
box 12 15 14 103
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 103
paint polysilicon
box 19 62 24 66
paint polysilicon
box 32 15 34 103
paint polysilicon
box 29 62 34 66
paint polysilicon
box 6 18 10 42
paint ndcontact
box 36 18 40 42
paint ndcontact
box 6 84 10 100
paint pdcontact
box 16 84 20 100
paint pdcontact
box 26 84 30 100
paint pdcontact
box 36 84 40 100
paint pdcontact
box 9 62 13 66
paint polycontact
box 19 62 23 66
paint polycontact
box 29 62 33 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 0 0 47 6
paint metal1
box 0 126 47 132
paint metal1
box 8 61 13 73
paint metal1
box 18 61 23 73
paint metal1
box 28 61 33 73
paint metal1
box 6 6 10 18
paint metal1
box 6 100 10 126
paint metal1
box 16 76 20 84
paint metal1
box 26 100 30 126
paint metal1
box 36 42 40 80
paint metal1
box 36 76 40 84
paint metal1
box 36 67 43 74
paint metal1
box 16 76 40 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 28 68 33 73
paint m2contact
box 38 68 43 73
paint m2contact
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label A2 c metal2
port make
box 30 70 30 70
label A3 c metal2
port make
box 40 70 40 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 47 132
save nand3
select top cell
drc check
drc catchup
puts "DRC nand3: [drc listall why]"
load nand4 -force
select top cell
erase *
edit
box 0 78 57 135
paint nwell
box 6 18 50 50
paint ndiffusion
box 6 84 50 100
paint pdiffusion
box 12 15 14 103
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 103
paint polysilicon
box 19 62 24 66
paint polysilicon
box 32 15 34 103
paint polysilicon
box 29 62 34 66
paint polysilicon
box 42 15 44 103
paint polysilicon
box 39 62 44 66
paint polysilicon
box 6 18 10 50
paint ndcontact
box 46 18 50 50
paint ndcontact
box 6 84 10 100
paint pdcontact
box 16 84 20 100
paint pdcontact
box 26 84 30 100
paint pdcontact
box 36 84 40 100
paint pdcontact
box 46 84 50 100
paint pdcontact
box 9 62 13 66
paint polycontact
box 19 62 23 66
paint polycontact
box 29 62 33 66
paint polycontact
box 39 62 43 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 44 1 48 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 44 127 48 131
paint nsubstratencontact
box 0 0 57 6
paint metal1
box 0 126 57 132
paint metal1
box 8 61 13 73
paint metal1
box 18 61 23 73
paint metal1
box 28 61 33 73
paint metal1
box 38 61 43 73
paint metal1
box 6 6 10 18
paint metal1
box 6 100 10 126
paint metal1
box 16 76 20 84
paint metal1
box 26 100 30 126
paint metal1
box 36 76 40 84
paint metal1
box 46 50 50 80
paint metal1
box 46 100 50 126
paint metal1
box 46 67 53 74
paint metal1
box 16 76 50 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 28 68 33 73
paint m2contact
box 38 68 43 73
paint m2contact
box 48 68 53 73
paint m2contact
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label A2 c metal2
port make
box 30 70 30 70
label A3 c metal2
port make
box 40 70 40 70
label A4 c metal2
port make
box 50 70 50 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 57 132
save nand4
select top cell
drc check
drc catchup
puts "DRC nand4: [drc listall why]"
load nand5 -force
select top cell
erase *
edit
box 0 78 67 135
paint nwell
box 6 18 60 58
paint ndiffusion
box 6 84 60 100
paint pdiffusion
box 12 15 14 103
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 103
paint polysilicon
box 19 62 24 66
paint polysilicon
box 32 15 34 103
paint polysilicon
box 29 62 34 66
paint polysilicon
box 42 15 44 103
paint polysilicon
box 39 62 44 66
paint polysilicon
box 52 15 54 103
paint polysilicon
box 49 62 54 66
paint polysilicon
box 6 18 10 58
paint ndcontact
box 56 18 60 58
paint ndcontact
box 6 84 10 100
paint pdcontact
box 16 84 20 100
paint pdcontact
box 26 84 30 100
paint pdcontact
box 36 84 40 100
paint pdcontact
box 46 84 50 100
paint pdcontact
box 56 84 60 100
paint pdcontact
box 9 62 13 66
paint polycontact
box 19 62 23 66
paint polycontact
box 29 62 33 66
paint polycontact
box 39 62 43 66
paint polycontact
box 49 62 53 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 44 1 48 5
paint psubstratepcontact
box 52 1 56 5
paint psubstratepcontact
box 60 1 64 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 44 127 48 131
paint nsubstratencontact
box 52 127 56 131
paint nsubstratencontact
box 60 127 64 131
paint nsubstratencontact
box 0 0 67 6
paint metal1
box 0 126 67 132
paint metal1
box 8 61 13 73
paint metal1
box 18 61 23 73
paint metal1
box 28 61 33 73
paint metal1
box 38 61 43 73
paint metal1
box 48 61 53 73
paint metal1
box 6 6 10 18
paint metal1
box 6 100 10 126
paint metal1
box 16 76 20 84
paint metal1
box 26 100 30 126
paint metal1
box 36 76 40 84
paint metal1
box 46 100 50 126
paint metal1
box 56 58 60 80
paint metal1
box 56 76 60 84
paint metal1
box 56 67 63 74
paint metal1
box 16 76 60 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 28 68 33 73
paint m2contact
box 38 68 43 73
paint m2contact
box 48 68 53 73
paint m2contact
box 58 68 63 73
paint m2contact
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label A2 c metal2
port make
box 30 70 30 70
label A3 c metal2
port make
box 40 70 40 70
label A4 c metal2
port make
box 50 70 50 70
label A5 c metal2
port make
box 60 70 60 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 67 132
save nand5
select top cell
drc check
drc catchup
puts "DRC nand5: [drc listall why]"
load aoi22 -force
select top cell
erase *
edit
box 0 78 77 135
paint nwell
box 6 18 60 34
paint ndiffusion
box 6 84 60 116
paint pdiffusion
box 12 15 14 119
paint polysilicon
box 9 62 14 66
paint polysilicon
box 32 15 34 119
paint polysilicon
box 29 62 34 66
paint polysilicon
box 42 15 44 119
paint polysilicon
box 39 62 44 66
paint polysilicon
box 52 15 54 119
paint polysilicon
box 49 62 54 66
paint polysilicon
box 6 18 10 34
paint ndcontact
box 16 18 20 34
paint ndcontact
box 46 18 50 34
paint ndcontact
box 56 18 60 34
paint ndcontact
box 6 84 10 116
paint pdcontact
box 16 84 20 116
paint pdcontact
box 36 84 40 116
paint pdcontact
box 46 84 50 116
paint pdcontact
box 56 84 60 116
paint pdcontact
box 9 62 13 66
paint polycontact
box 29 62 33 66
paint polycontact
box 39 62 43 66
paint polycontact
box 49 62 53 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 44 1 48 5
paint psubstratepcontact
box 52 1 56 5
paint psubstratepcontact
box 60 1 64 5
paint psubstratepcontact
box 68 1 72 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 44 127 48 131
paint nsubstratencontact
box 52 127 56 131
paint nsubstratencontact
box 60 127 64 131
paint nsubstratencontact
box 68 127 72 131
paint nsubstratencontact
box 0 0 77 6
paint metal1
box 0 126 77 132
paint metal1
box 8 61 13 73
paint metal1
box 28 61 33 73
paint metal1
box 38 61 43 73
paint metal1
box 48 61 53 73
paint metal1
box 6 9 11 18
paint metal1
box 6 116 10 126
paint metal1
box 16 34 20 80
paint metal1
box 16 116 20 123
paint metal1
box 36 76 40 84
paint metal1
box 46 6 50 18
paint metal1
box 46 116 50 123
paint metal1
box 56 9 61 18
paint metal1
box 56 116 60 126
paint metal1
box 66 67 73 80
paint metal1
box 16 76 72 80
paint metal1
box 16 119 50 123
paint metal1
box 8 68 13 73
paint m2contact
box 28 68 33 73
paint m2contact
box 38 68 43 73
paint m2contact
box 48 68 53 73
paint m2contact
box 6 9 11 14
paint m2contact
box 56 9 61 14
paint m2contact
box 68 68 73 73
paint m2contact
box 6 9 61 14
paint metal2
box 10 70 10 70
label A1 c metal2
port make
box 50 70 50 70
label A2 c metal2
port make
box 30 70 30 70
label A3 c metal2
port make
box 40 70 40 70
label A4 c metal2
port make
box 70 70 70 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 77 132
save aoi22
select top cell
drc check
drc catchup
puts "DRC aoi22: [drc listall why]"
load dand2 -force
select top cell
erase *
edit
box 0 78 47 135
paint nwell
box 6 18 40 42
paint ndiffusion
box 6 84 20 108
paint pdiffusion
box 12 15 14 111
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 67
paint polysilicon
box 19 62 24 66
paint polysilicon
box 32 15 34 67
paint polysilicon
box 29 62 34 66
paint polysilicon
box 6 18 10 42
paint ndcontact
box 36 18 40 42
paint ndcontact
box 6 84 10 108
paint pdcontact
box 16 84 20 108
paint pdcontact
box 9 62 13 66
paint polycontact
box 19 62 23 66
paint polycontact
box 29 62 33 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 0 0 47 6
paint metal1
box 0 126 47 132
paint metal1
box 8 61 13 73
paint metal1
box 18 61 23 73
paint metal1
box 28 61 33 73
paint metal1
box 6 6 10 18
paint metal1
box 6 108 10 126
paint metal1
box 16 76 20 84
paint metal1
box 36 42 40 80
paint metal1
box 36 67 43 74
paint metal1
box 16 76 40 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 28 68 33 73
paint m2contact
box 38 68 43 73
paint m2contact
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label A2 c metal2
port make
box 30 70 30 70
label A3 c metal2
port make
box 40 70 40 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 47 132
save dand2
select top cell
drc check
drc catchup
puts "DRC dand2: [drc listall why]"
load dao22 -force
select top cell
erase *
edit
box 0 78 87 135
paint nwell
box 6 18 70 42
paint ndiffusion
box 6 84 20 108
paint pdiffusion
box 12 15 14 111
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 67
paint polysilicon
box 19 62 24 66
paint polysilicon
box 32 15 34 67
paint polysilicon
box 29 62 34 66
paint polysilicon
box 52 15 54 67
paint polysilicon
box 49 62 54 66
paint polysilicon
box 62 15 64 67
paint polysilicon
box 59 62 64 66
paint polysilicon
box 6 18 10 42
paint ndcontact
box 16 18 20 42
paint ndcontact
box 36 18 40 42
paint ndcontact
box 66 18 70 42
paint ndcontact
box 6 84 10 108
paint pdcontact
box 16 84 20 108
paint pdcontact
box 9 62 13 66
paint polycontact
box 19 62 23 66
paint polycontact
box 29 62 33 66
paint polycontact
box 49 62 53 66
paint polycontact
box 59 62 63 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 44 1 48 5
paint psubstratepcontact
box 52 1 56 5
paint psubstratepcontact
box 60 1 64 5
paint psubstratepcontact
box 68 1 72 5
paint psubstratepcontact
box 76 1 80 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 44 127 48 131
paint nsubstratencontact
box 52 127 56 131
paint nsubstratencontact
box 60 127 64 131
paint nsubstratencontact
box 68 127 72 131
paint nsubstratencontact
box 76 127 80 131
paint nsubstratencontact
box 0 0 87 6
paint metal1
box 0 126 87 132
paint metal1
box 8 61 13 73
paint metal1
box 18 61 23 73
paint metal1
box 28 61 33 73
paint metal1
box 48 61 53 73
paint metal1
box 58 61 63 73
paint metal1
box 6 6 10 18
paint metal1
box 6 108 10 126
paint metal1
box 16 9 21 18
paint metal1
box 16 76 20 84
paint metal1
box 36 42 40 80
paint metal1
box 66 9 71 18
paint metal1
box 76 67 83 80
paint metal1
box 16 76 82 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 28 68 33 73
paint m2contact
box 48 68 53 73
paint m2contact
box 58 68 63 73
paint m2contact
box 16 9 21 14
paint m2contact
box 66 9 71 14
paint m2contact
box 78 68 83 73
paint m2contact
box 16 9 71 14
paint metal2
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label A2 c metal2
port make
box 30 70 30 70
label A3 c metal2
port make
box 50 70 50 70
label A4 c metal2
port make
box 60 70 60 70
label A5 c metal2
port make
box 80 70 80 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 87 132
save dao22
select top cell
drc check
drc catchup
puts "DRC dao22: [drc listall why]"
load dc1 -force
select top cell
erase *
edit
box 0 78 77 135
paint nwell
box 6 18 60 30
paint ndiffusion
box 6 84 20 108
paint pdiffusion
box 12 15 14 111
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 67
paint polysilicon
box 19 62 24 66
paint polysilicon
box 42 15 44 67
paint polysilicon
box 39 62 44 66
paint polysilicon
box 52 15 54 67
paint polysilicon
box 49 62 54 66
paint polysilicon
box 6 18 10 30
paint ndcontact
box 16 18 20 30
paint ndcontact
box 26 18 30 30
paint ndcontact
box 56 18 60 30
paint ndcontact
box 6 84 10 108
paint pdcontact
box 16 84 20 108
paint pdcontact
box 9 62 13 66
paint polycontact
box 19 62 23 66
paint polycontact
box 39 62 43 66
paint polycontact
box 49 62 53 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 44 1 48 5
paint psubstratepcontact
box 52 1 56 5
paint psubstratepcontact
box 60 1 64 5
paint psubstratepcontact
box 68 1 72 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 44 127 48 131
paint nsubstratencontact
box 52 127 56 131
paint nsubstratencontact
box 60 127 64 131
paint nsubstratencontact
box 68 127 72 131
paint nsubstratencontact
box 0 0 77 6
paint metal1
box 0 126 77 132
paint metal1
box 8 61 13 73
paint metal1
box 18 61 23 73
paint metal1
box 38 61 43 73
paint metal1
box 48 61 53 73
paint metal1
box 6 6 10 18
paint metal1
box 6 108 10 126
paint metal1
box 16 9 21 18
paint metal1
box 16 76 20 84
paint metal1
box 26 30 30 80
paint metal1
box 56 9 61 18
paint metal1
box 66 67 73 80
paint metal1
box 16 76 72 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 38 68 43 73
paint m2contact
box 48 68 53 73
paint m2contact
box 16 9 21 14
paint m2contact
box 56 9 61 14
paint m2contact
box 68 68 73 73
paint m2contact
box 16 9 61 14
paint metal2
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label A2 c metal2
port make
box 40 70 40 70
label A3 c metal2
port make
box 50 70 50 70
label A4 c metal2
port make
box 70 70 70 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 77 132
save dc1
select top cell
drc check
drc catchup
puts "DRC dc1: [drc listall why]"
load dc2 -force
select top cell
erase *
edit
box 0 78 97 135
paint nwell
box 6 18 90 34
paint ndiffusion
box 6 84 20 108
paint pdiffusion
box 12 15 14 111
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 67
paint polysilicon
box 19 62 24 66
paint polysilicon
box 42 15 44 67
paint polysilicon
box 39 62 44 66
paint polysilicon
box 52 15 54 67
paint polysilicon
box 49 62 54 66
paint polysilicon
box 62 15 64 67
paint polysilicon
box 59 62 64 66
paint polysilicon
box 72 15 74 67
paint polysilicon
box 69 62 74 66
paint polysilicon
box 82 15 84 67
paint polysilicon
box 79 62 84 66
paint polysilicon
box 6 18 10 34
paint ndcontact
box 16 18 20 34
paint ndcontact
box 26 18 30 34
paint ndcontact
box 56 18 60 34
paint ndcontact
box 86 18 90 34
paint ndcontact
box 6 84 10 108
paint pdcontact
box 16 84 20 108
paint pdcontact
box 9 62 13 66
paint polycontact
box 19 62 23 66
paint polycontact
box 39 62 43 66
paint polycontact
box 49 62 53 66
paint polycontact
box 59 62 63 66
paint polycontact
box 69 62 73 66
paint polycontact
box 79 62 83 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 44 1 48 5
paint psubstratepcontact
box 52 1 56 5
paint psubstratepcontact
box 60 1 64 5
paint psubstratepcontact
box 68 1 72 5
paint psubstratepcontact
box 76 1 80 5
paint psubstratepcontact
box 84 1 88 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 44 127 48 131
paint nsubstratencontact
box 52 127 56 131
paint nsubstratencontact
box 60 127 64 131
paint nsubstratencontact
box 68 127 72 131
paint nsubstratencontact
box 76 127 80 131
paint nsubstratencontact
box 84 127 88 131
paint nsubstratencontact
box 0 0 97 6
paint metal1
box 0 126 97 132
paint metal1
box 8 61 13 73
paint metal1
box 18 61 23 73
paint metal1
box 38 61 43 73
paint metal1
box 48 61 53 73
paint metal1
box 58 61 63 73
paint metal1
box 68 61 73 73
paint metal1
box 78 61 83 73
paint metal1
box 6 6 10 18
paint metal1
box 6 108 10 126
paint metal1
box 16 9 21 18
paint metal1
box 16 76 20 84
paint metal1
box 26 34 30 80
paint metal1
box 56 9 61 18
paint metal1
box 86 34 90 80
paint metal1
box 86 67 93 74
paint metal1
box 16 76 90 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 38 68 43 73
paint m2contact
box 48 68 53 73
paint m2contact
box 58 68 63 73
paint m2contact
box 68 68 73 73
paint m2contact
box 78 68 83 73
paint m2contact
box 16 9 21 14
paint m2contact
box 56 9 61 14
paint m2contact
box 88 68 93 73
paint m2contact
box 16 9 61 14
paint metal2
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label A2 c metal2
port make
box 40 70 40 70
label A3 c metal2
port make
box 50 70 50 70
label A4 c metal2
port make
box 60 70 60 70
label A5 c metal2
port make
box 70 70 70 70
label A6 c metal2
port make
box 80 70 80 70
label A7 c metal2
port make
box 90 70 90 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 97 132
save dc2
select top cell
drc check
drc catchup
puts "DRC dc2: [drc listall why]"
load dc3 -force
select top cell
erase *
edit
box 0 78 157 135
paint nwell
box 6 18 140 38
paint ndiffusion
box 6 84 20 108
paint pdiffusion
box 12 15 14 111
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 67
paint polysilicon
box 19 62 24 66
paint polysilicon
box 42 15 44 67
paint polysilicon
box 39 62 44 66
paint polysilicon
box 52 15 54 67
paint polysilicon
box 49 62 54 66
paint polysilicon
box 62 15 64 67
paint polysilicon
box 59 62 64 66
paint polysilicon
box 72 15 74 67
paint polysilicon
box 69 62 74 66
paint polysilicon
box 82 15 84 67
paint polysilicon
box 79 62 84 66
paint polysilicon
box 102 15 104 67
paint polysilicon
box 99 62 104 66
paint polysilicon
box 112 15 114 67
paint polysilicon
box 109 62 114 66
paint polysilicon
box 122 15 124 67
paint polysilicon
box 119 62 124 66
paint polysilicon
box 132 15 134 67
paint polysilicon
box 129 62 134 66
paint polysilicon
box 6 18 10 38
paint ndcontact
box 16 18 20 38
paint ndcontact
box 26 18 30 38
paint ndcontact
box 56 18 60 38
paint ndcontact
box 86 18 90 38
paint ndcontact
box 136 18 140 38
paint ndcontact
box 6 84 10 108
paint pdcontact
box 16 84 20 108
paint pdcontact
box 9 62 13 66
paint polycontact
box 19 62 23 66
paint polycontact
box 39 62 43 66
paint polycontact
box 49 62 53 66
paint polycontact
box 59 62 63 66
paint polycontact
box 69 62 73 66
paint polycontact
box 79 62 83 66
paint polycontact
box 99 62 103 66
paint polycontact
box 109 62 113 66
paint polycontact
box 119 62 123 66
paint polycontact
box 129 62 133 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 44 1 48 5
paint psubstratepcontact
box 52 1 56 5
paint psubstratepcontact
box 60 1 64 5
paint psubstratepcontact
box 68 1 72 5
paint psubstratepcontact
box 76 1 80 5
paint psubstratepcontact
box 84 1 88 5
paint psubstratepcontact
box 92 1 96 5
paint psubstratepcontact
box 100 1 104 5
paint psubstratepcontact
box 108 1 112 5
paint psubstratepcontact
box 116 1 120 5
paint psubstratepcontact
box 124 1 128 5
paint psubstratepcontact
box 132 1 136 5
paint psubstratepcontact
box 140 1 144 5
paint psubstratepcontact
box 148 1 152 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 44 127 48 131
paint nsubstratencontact
box 52 127 56 131
paint nsubstratencontact
box 60 127 64 131
paint nsubstratencontact
box 68 127 72 131
paint nsubstratencontact
box 76 127 80 131
paint nsubstratencontact
box 84 127 88 131
paint nsubstratencontact
box 92 127 96 131
paint nsubstratencontact
box 100 127 104 131
paint nsubstratencontact
box 108 127 112 131
paint nsubstratencontact
box 116 127 120 131
paint nsubstratencontact
box 124 127 128 131
paint nsubstratencontact
box 132 127 136 131
paint nsubstratencontact
box 140 127 144 131
paint nsubstratencontact
box 148 127 152 131
paint nsubstratencontact
box 0 0 157 6
paint metal1
box 0 126 157 132
paint metal1
box 8 61 13 73
paint metal1
box 18 61 23 73
paint metal1
box 38 61 43 73
paint metal1
box 48 61 53 73
paint metal1
box 58 61 63 73
paint metal1
box 68 61 73 73
paint metal1
box 78 61 83 73
paint metal1
box 98 61 103 73
paint metal1
box 108 61 113 73
paint metal1
box 118 61 123 73
paint metal1
box 128 61 133 73
paint metal1
box 6 6 10 18
paint metal1
box 6 108 10 126
paint metal1
box 16 9 21 18
paint metal1
box 16 76 20 84
paint metal1
box 26 38 30 80
paint metal1
box 56 9 61 18
paint metal1
box 86 38 90 80
paint metal1
box 136 9 141 18
paint metal1
box 146 67 153 80
paint metal1
box 16 76 152 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 38 68 43 73
paint m2contact
box 48 68 53 73
paint m2contact
box 58 68 63 73
paint m2contact
box 68 68 73 73
paint m2contact
box 78 68 83 73
paint m2contact
box 98 68 103 73
paint m2contact
box 108 68 113 73
paint m2contact
box 118 68 123 73
paint m2contact
box 128 68 133 73
paint m2contact
box 16 9 21 14
paint m2contact
box 56 9 61 14
paint m2contact
box 136 9 141 14
paint m2contact
box 148 68 153 73
paint m2contact
box 16 9 141 14
paint metal2
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label A2 c metal2
port make
box 40 70 40 70
label A3 c metal2
port make
box 50 70 50 70
label A4 c metal2
port make
box 60 70 60 70
label A5 c metal2
port make
box 70 70 70 70
label A6 c metal2
port make
box 80 70 80 70
label A7 c metal2
port make
box 100 70 100 70
label A8 c metal2
port make
box 110 70 110 70
label A9 c metal2
port make
box 120 70 120 70
label A10 c metal2
port make
box 130 70 130 70
label A11 c metal2
port make
box 150 70 150 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 157 132
save dc3
select top cell
drc check
drc catchup
puts "DRC dc3: [drc listall why]"
load dc4 -force
select top cell
erase *
edit
box 0 78 197 135
paint nwell
box 6 18 190 42
paint ndiffusion
box 6 84 20 108
paint pdiffusion
box 12 15 14 111
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 67
paint polysilicon
box 19 62 24 66
paint polysilicon
box 42 15 44 67
paint polysilicon
box 39 62 44 66
paint polysilicon
box 52 15 54 67
paint polysilicon
box 49 62 54 66
paint polysilicon
box 62 15 64 67
paint polysilicon
box 59 62 64 66
paint polysilicon
box 72 15 74 67
paint polysilicon
box 69 62 74 66
paint polysilicon
box 82 15 84 67
paint polysilicon
box 79 62 84 66
paint polysilicon
box 102 15 104 67
paint polysilicon
box 99 62 104 66
paint polysilicon
box 112 15 114 67
paint polysilicon
box 109 62 114 66
paint polysilicon
box 122 15 124 67
paint polysilicon
box 119 62 124 66
paint polysilicon
box 132 15 134 67
paint polysilicon
box 129 62 134 66
paint polysilicon
box 142 15 144 67
paint polysilicon
box 139 62 144 66
paint polysilicon
box 152 15 154 67
paint polysilicon
box 149 62 154 66
paint polysilicon
box 162 15 164 67
paint polysilicon
box 159 62 164 66
paint polysilicon
box 172 15 174 67
paint polysilicon
box 169 62 174 66
paint polysilicon
box 182 15 184 67
paint polysilicon
box 179 62 184 66
paint polysilicon
box 6 18 10 42
paint ndcontact
box 16 18 20 42
paint ndcontact
box 26 18 30 42
paint ndcontact
box 56 18 60 42
paint ndcontact
box 86 18 90 42
paint ndcontact
box 136 18 140 42
paint ndcontact
box 186 18 190 42
paint ndcontact
box 6 84 10 108
paint pdcontact
box 16 84 20 108
paint pdcontact
box 9 62 13 66
paint polycontact
box 19 62 23 66
paint polycontact
box 39 62 43 66
paint polycontact
box 49 62 53 66
paint polycontact
box 59 62 63 66
paint polycontact
box 69 62 73 66
paint polycontact
box 79 62 83 66
paint polycontact
box 99 62 103 66
paint polycontact
box 109 62 113 66
paint polycontact
box 119 62 123 66
paint polycontact
box 129 62 133 66
paint polycontact
box 139 62 143 66
paint polycontact
box 149 62 153 66
paint polycontact
box 159 62 163 66
paint polycontact
box 169 62 173 66
paint polycontact
box 179 62 183 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 44 1 48 5
paint psubstratepcontact
box 52 1 56 5
paint psubstratepcontact
box 60 1 64 5
paint psubstratepcontact
box 68 1 72 5
paint psubstratepcontact
box 76 1 80 5
paint psubstratepcontact
box 84 1 88 5
paint psubstratepcontact
box 92 1 96 5
paint psubstratepcontact
box 100 1 104 5
paint psubstratepcontact
box 108 1 112 5
paint psubstratepcontact
box 116 1 120 5
paint psubstratepcontact
box 124 1 128 5
paint psubstratepcontact
box 132 1 136 5
paint psubstratepcontact
box 140 1 144 5
paint psubstratepcontact
box 148 1 152 5
paint psubstratepcontact
box 156 1 160 5
paint psubstratepcontact
box 164 1 168 5
paint psubstratepcontact
box 172 1 176 5
paint psubstratepcontact
box 180 1 184 5
paint psubstratepcontact
box 188 1 192 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 44 127 48 131
paint nsubstratencontact
box 52 127 56 131
paint nsubstratencontact
box 60 127 64 131
paint nsubstratencontact
box 68 127 72 131
paint nsubstratencontact
box 76 127 80 131
paint nsubstratencontact
box 84 127 88 131
paint nsubstratencontact
box 92 127 96 131
paint nsubstratencontact
box 100 127 104 131
paint nsubstratencontact
box 108 127 112 131
paint nsubstratencontact
box 116 127 120 131
paint nsubstratencontact
box 124 127 128 131
paint nsubstratencontact
box 132 127 136 131
paint nsubstratencontact
box 140 127 144 131
paint nsubstratencontact
box 148 127 152 131
paint nsubstratencontact
box 156 127 160 131
paint nsubstratencontact
box 164 127 168 131
paint nsubstratencontact
box 172 127 176 131
paint nsubstratencontact
box 180 127 184 131
paint nsubstratencontact
box 188 127 192 131
paint nsubstratencontact
box 0 0 197 6
paint metal1
box 0 126 197 132
paint metal1
box 8 61 13 73
paint metal1
box 18 61 23 73
paint metal1
box 38 61 43 73
paint metal1
box 48 61 53 73
paint metal1
box 58 61 63 73
paint metal1
box 68 61 73 73
paint metal1
box 78 61 83 73
paint metal1
box 98 61 103 73
paint metal1
box 108 61 113 73
paint metal1
box 118 61 123 73
paint metal1
box 128 61 133 73
paint metal1
box 138 61 143 73
paint metal1
box 148 61 153 73
paint metal1
box 158 61 163 73
paint metal1
box 168 61 173 73
paint metal1
box 178 61 183 73
paint metal1
box 6 6 10 18
paint metal1
box 6 108 10 126
paint metal1
box 16 9 21 18
paint metal1
box 16 76 20 84
paint metal1
box 26 42 30 80
paint metal1
box 56 9 61 18
paint metal1
box 86 42 90 80
paint metal1
box 136 9 141 18
paint metal1
box 186 42 190 80
paint metal1
box 186 67 193 74
paint metal1
box 16 76 190 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 38 68 43 73
paint m2contact
box 48 68 53 73
paint m2contact
box 58 68 63 73
paint m2contact
box 68 68 73 73
paint m2contact
box 78 68 83 73
paint m2contact
box 98 68 103 73
paint m2contact
box 108 68 113 73
paint m2contact
box 118 68 123 73
paint m2contact
box 128 68 133 73
paint m2contact
box 138 68 143 73
paint m2contact
box 148 68 153 73
paint m2contact
box 158 68 163 73
paint m2contact
box 168 68 173 73
paint m2contact
box 178 68 183 73
paint m2contact
box 16 9 21 14
paint m2contact
box 56 9 61 14
paint m2contact
box 136 9 141 14
paint m2contact
box 188 68 193 73
paint m2contact
box 16 9 141 14
paint metal2
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label A2 c metal2
port make
box 40 70 40 70
label A3 c metal2
port make
box 50 70 50 70
label A4 c metal2
port make
box 60 70 60 70
label A5 c metal2
port make
box 70 70 70 70
label A6 c metal2
port make
box 80 70 80 70
label A7 c metal2
port make
box 100 70 100 70
label A8 c metal2
port make
box 110 70 110 70
label A9 c metal2
port make
box 120 70 120 70
label A10 c metal2
port make
box 130 70 130 70
label A11 c metal2
port make
box 140 70 140 70
label A12 c metal2
port make
box 150 70 150 70
label A13 c metal2
port make
box 160 70 160 70
label A14 c metal2
port make
box 170 70 170 70
label A15 c metal2
port make
box 180 70 180 70
label A16 c metal2
port make
box 190 70 190 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 197 132
save dc4
select top cell
drc check
drc catchup
puts "DRC dc4: [drc listall why]"
load keep -force
select top cell
erase *
edit
box 0 78 37 135
paint nwell
box 6 84 20 88
paint pdiffusion
box 12 61 14 91
paint polysilicon
box 9 62 14 66
paint polysilicon
box 6 84 10 88
paint pdcontact
box 16 84 20 88
paint pdcontact
box 9 62 13 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 0 0 37 6
paint metal1
box 0 126 37 132
paint metal1
box 8 61 13 73
paint metal1
box 6 88 10 126
paint metal1
box 16 76 20 84
paint metal1
box 26 67 33 80
paint metal1
box 16 76 32 80
paint metal1
box 8 68 13 73
paint m2contact
box 28 68 33 73
paint m2contact
box 10 70 10 70
label A1 c metal2
port make
box 30 70 30 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 37 132
save keep
select top cell
drc check
drc catchup
puts "DRC keep: [drc listall why]"
load invd -force
select top cell
erase *
edit
box 0 78 27 135
paint nwell
box 6 18 20 34
paint ndiffusion
box 6 84 20 108
paint pdiffusion
box 12 15 14 111
paint polysilicon
box 9 62 14 66
paint polysilicon
box 6 18 10 34
paint ndcontact
box 16 18 20 34
paint ndcontact
box 6 84 10 108
paint pdcontact
box 16 84 20 108
paint pdcontact
box 9 62 13 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 0 0 27 6
paint metal1
box 0 126 27 132
paint metal1
box 8 61 13 73
paint metal1
box 6 6 10 18
paint metal1
box 6 108 10 126
paint metal1
box 16 34 20 80
paint metal1
box 16 76 20 84
paint metal1
box 16 67 23 74
paint metal1
box 16 76 20 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 27 132
save invd
select top cell
drc check
drc catchup
puts "DRC invd: [drc listall why]"
load invdx -force
select top cell
erase *
edit
box 0 78 47 135
paint nwell
box 6 18 40 38
paint ndiffusion
box 6 84 40 116
paint pdiffusion
box 22 15 24 119
paint polysilicon
box 19 62 24 66
paint polysilicon
box 32 15 34 119
paint polysilicon
box 29 62 34 66
paint polysilicon
box 6 18 10 38
paint ndcontact
box 26 18 30 38
paint ndcontact
box 36 18 40 38
paint ndcontact
box 6 84 10 116
paint pdcontact
box 26 84 30 116
paint pdcontact
box 36 84 40 116
paint pdcontact
box 19 62 23 66
paint polycontact
box 29 62 33 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 0 0 47 6
paint metal1
box 0 126 47 132
paint metal1
box 18 61 23 73
paint metal1
box 28 61 33 73
paint metal1
box 6 38 10 80
paint metal1
box 6 76 10 84
paint metal1
box 26 6 30 18
paint metal1
box 26 116 30 126
paint metal1
box 36 38 40 80
paint metal1
box 36 76 40 84
paint metal1
box 36 67 43 74
paint metal1
box 6 76 40 80
paint metal1
box 18 68 23 73
paint m2contact
box 28 68 33 73
paint m2contact
box 38 68 43 73
paint m2contact
box 20 70 20 70
label A1 c metal2
port make
box 30 70 30 70
label A2 c metal2
port make
box 40 70 40 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 47 132
save invdx
select top cell
drc check
drc catchup
puts "DRC invdx: [drc listall why]"
load nand2c -force
select top cell
erase *
edit
box 0 78 37 135
paint nwell
box 6 18 30 58
paint ndiffusion
box 6 84 30 116
paint pdiffusion
box 12 15 14 119
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 119
paint polysilicon
box 19 62 24 66
paint polysilicon
box 6 18 10 58
paint ndcontact
box 26 18 30 58
paint ndcontact
box 6 84 10 116
paint pdcontact
box 16 84 20 116
paint pdcontact
box 26 84 30 116
paint pdcontact
box 9 62 13 66
paint polycontact
box 19 62 23 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 0 0 37 6
paint metal1
box 0 126 37 132
paint metal1
box 8 61 13 73
paint metal1
box 18 61 23 73
paint metal1
box 6 6 10 18
paint metal1
box 6 116 10 126
paint metal1
box 16 76 20 84
paint metal1
box 26 58 30 80
paint metal1
box 26 116 30 126
paint metal1
box 26 67 33 74
paint metal1
box 16 76 30 80
paint metal1
box 8 68 13 73
paint m2contact
box 18 68 23 73
paint m2contact
box 28 68 33 73
paint m2contact
box 10 70 10 70
label A1 c metal2
port make
box 20 70 20 70
label A2 c metal2
port make
box 30 70 30 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 37 132
save nand2c
select top cell
drc check
drc catchup
puts "DRC nand2c: [drc listall why]"
load invc -force
select top cell
erase *
edit
box 0 78 47 135
paint nwell
box 6 18 40 38
paint ndiffusion
box 6 84 40 116
paint pdiffusion
box 22 15 24 119
paint polysilicon
box 19 62 24 66
paint polysilicon
box 32 15 34 119
paint polysilicon
box 29 62 34 66
paint polysilicon
box 6 18 10 38
paint ndcontact
box 26 18 30 38
paint ndcontact
box 36 18 40 38
paint ndcontact
box 6 84 10 116
paint pdcontact
box 26 84 30 116
paint pdcontact
box 36 84 40 116
paint pdcontact
box 19 62 23 66
paint polycontact
box 29 62 33 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 0 0 47 6
paint metal1
box 0 126 47 132
paint metal1
box 18 61 23 73
paint metal1
box 28 61 33 73
paint metal1
box 6 38 10 80
paint metal1
box 6 76 10 84
paint metal1
box 26 6 30 18
paint metal1
box 26 116 30 126
paint metal1
box 36 38 40 80
paint metal1
box 36 76 40 84
paint metal1
box 36 67 43 74
paint metal1
box 6 76 40 80
paint metal1
box 18 68 23 73
paint m2contact
box 28 68 33 73
paint m2contact
box 38 68 43 73
paint m2contact
box 20 70 20 70
label A1 c metal2
port make
box 30 70 30 70
label A2 c metal2
port make
box 40 70 40 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 47 132
save invc
select top cell
drc check
drc catchup
puts "DRC invc: [drc listall why]"
load nor2 -force
select top cell
erase *
edit
box 0 78 47 135
paint nwell
box 6 18 40 26
paint ndiffusion
box 6 84 40 116
paint pdiffusion
box 22 15 24 119
paint polysilicon
box 19 62 24 66
paint polysilicon
box 32 15 34 119
paint polysilicon
box 29 62 34 66
paint polysilicon
box 6 18 10 26
paint ndcontact
box 26 18 30 26
paint ndcontact
box 36 18 40 26
paint ndcontact
box 6 84 10 116
paint pdcontact
box 36 84 40 116
paint pdcontact
box 19 62 23 66
paint polycontact
box 29 62 33 66
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 36 1 40 5
paint psubstratepcontact
box 4 127 8 131
paint nsubstratencontact
box 12 127 16 131
paint nsubstratencontact
box 20 127 24 131
paint nsubstratencontact
box 28 127 32 131
paint nsubstratencontact
box 36 127 40 131
paint nsubstratencontact
box 0 0 47 6
paint metal1
box 0 126 47 132
paint metal1
box 18 61 23 73
paint metal1
box 28 61 33 73
paint metal1
box 6 26 10 80
paint metal1
box 6 116 10 126
paint metal1
box 26 6 30 18
paint metal1
box 36 26 40 80
paint metal1
box 36 76 40 84
paint metal1
box 36 67 43 74
paint metal1
box 6 76 40 80
paint metal1
box 18 68 23 73
paint m2contact
box 28 68 33 73
paint m2contact
box 38 68 43 73
paint m2contact
box 20 70 20 70
label A1 c metal2
port make
box 30 70 30 70
label A2 c metal2
port make
box 40 70 40 70
label Y c metal2
port make
box 1 129 1 129
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 47 132
save nor2
select top cell
drc check
drc catchup
puts "DRC nor2: [drc listall why]"
quit -noprompt
