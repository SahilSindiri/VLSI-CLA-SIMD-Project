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
load ts1 -force
select top cell
erase *
edit
box 0 78 47 135
paint nwell
box 6 18 20 30
paint ndiffusion
box 6 84 40 116
paint pdiffusion
box 12 15 14 119
paint polysilicon
box 9 62 14 66
paint polysilicon
box 32 15 34 119
paint polysilicon
box 29 62 34 66
paint polysilicon
box 6 18 10 30
paint ndcontact
box 16 18 20 30
paint ndcontact
box 6 84 10 116
paint pdcontact
box 36 84 40 116
paint pdcontact
box 9 62 13 66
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
box 28 61 33 73
paint metal1
box 6 6 10 18
paint metal1
box 6 116 10 126
paint metal1
box 16 30 20 80
paint metal1
box 36 76 40 84
paint metal1
box 36 67 43 80
paint metal1
box 16 76 40 80
paint metal1
box 8 68 13 73
paint m2contact
box 28 68 33 73
paint m2contact
box 38 68 43 73
paint m2contact
box 10 70 10 70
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
save ts1
select top cell
drc check
drc catchup
puts "DRC ts1: [drc listall why]"
load ts2 -force
select top cell
erase *
edit
box 0 78 37 135
paint nwell
box 6 18 30 42
paint ndiffusion
box 6 84 20 92
paint pdiffusion
box 12 15 14 95
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 95
paint polysilicon
box 19 62 24 66
paint polysilicon
box 6 18 10 42
paint ndcontact
box 26 18 30 42
paint ndcontact
box 6 84 10 92
paint pdcontact
box 16 84 20 92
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
box 6 92 10 126
paint metal1
box 16 76 20 84
paint metal1
box 26 42 30 80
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
save ts2
select top cell
drc check
drc catchup
puts "DRC ts2: [drc listall why]"
load ts3 -force
select top cell
erase *
edit
box 0 78 37 135
paint nwell
box 6 18 30 34
paint ndiffusion
box 16 84 30 108
paint pdiffusion
box 12 15 14 111
paint polysilicon
box 9 62 14 66
paint polysilicon
box 22 15 24 111
paint polysilicon
box 19 62 24 66
paint polysilicon
box 6 18 10 34
paint ndcontact
box 26 18 30 34
paint ndcontact
box 16 84 20 108
paint pdcontact
box 26 84 30 108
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
box 16 108 20 126
paint metal1
box 26 34 30 80
paint metal1
box 26 76 30 84
paint metal1
box 26 67 33 74
paint metal1
box 26 76 30 80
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
save ts3
select top cell
drc check
drc catchup
puts "DRC ts3: [drc listall why]"
load inv2 -force
select top cell
erase *
edit
box 0 78 57 135
paint nwell
box 6 18 40 34
paint ndiffusion
box 6 84 40 112
paint pdiffusion
box 12 15 14 115
paint polysilicon
box 9 62 14 66
paint polysilicon
box 32 15 34 115
paint polysilicon
box 29 62 34 66
paint polysilicon
box 6 18 10 34
paint ndcontact
box 16 18 20 34
paint ndcontact
box 36 18 40 34
paint ndcontact
box 6 84 10 112
paint pdcontact
box 16 84 20 112
paint pdcontact
box 36 84 40 112
paint pdcontact
box 9 62 13 66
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
box 28 61 33 73
paint metal1
box 6 6 10 18
paint metal1
box 6 112 10 126
paint metal1
box 16 34 20 80
paint metal1
box 16 76 20 84
paint metal1
box 36 6 40 18
paint metal1
box 36 112 40 126
paint metal1
box 46 67 53 80
paint metal1
box 16 76 52 80
paint metal1
box 8 68 13 73
paint m2contact
box 28 68 33 73
paint m2contact
box 48 68 53 73
paint m2contact
box 10 70 10 70
label A1 c metal2
port make
box 30 70 30 70
label A2 c metal2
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
save inv2
select top cell
drc check
drc catchup
puts "DRC inv2: [drc listall why]"
quit -noprompt
