load inv -force
select top cell
erase *
edit
box 0 54 26 95
paint nwell
box 6 10 20 16
paint ndiffusion
box 6 60 20 72
paint pdiffusion
box 12 7 14 75
paint polysilicon
box 9 38 14 42
paint polysilicon
box 6 10 10 16
paint ndcontact
box 16 10 20 16
paint ndcontact
box 6 60 10 72
paint pdcontact
box 16 60 20 72
paint pdcontact
box 9 38 13 42
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 4 87 8 91
paint nsubstratencontact
box 12 87 16 91
paint nsubstratencontact
box 0 0 26 6
paint metal1
box 0 86 26 92
paint metal1
box 6 72 10 86
paint metal1
box 16 52 20 60
paint metal1
box 6 6 10 10
paint metal1
box 16 52 20 56
paint metal1
box 16 16 20 52
paint metal1
box 8 37 13 49
paint metal1
box 16 43 22 50
paint metal1
box 8 44 13 49
paint m2contact
box 17 44 22 49
paint m2contact
box 10 46 10 46
label A1 c metal2
port make
box 19 46 19 46
label Y c metal2
port make
box 1 89 1 89
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 26 92
save inv
select top cell
drc check
drc catchup
puts "DRC inv: [drc listall why]"
load invl -force
select top cell
erase *
edit
box 0 54 26 95
paint nwell
box 6 10 20 20
paint ndiffusion
box 6 60 20 80
paint pdiffusion
box 12 7 14 83
paint polysilicon
box 9 38 14 42
paint polysilicon
box 6 10 10 20
paint ndcontact
box 16 10 20 20
paint ndcontact
box 6 60 10 80
paint pdcontact
box 16 60 20 80
paint pdcontact
box 9 38 13 42
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 4 87 8 91
paint nsubstratencontact
box 12 87 16 91
paint nsubstratencontact
box 0 0 26 6
paint metal1
box 0 86 26 92
paint metal1
box 6 80 10 86
paint metal1
box 16 52 20 60
paint metal1
box 6 6 10 10
paint metal1
box 16 52 20 56
paint metal1
box 16 20 20 52
paint metal1
box 8 37 13 49
paint metal1
box 16 43 22 50
paint metal1
box 8 44 13 49
paint m2contact
box 17 44 22 49
paint m2contact
box 10 46 10 46
label A1 c metal2
port make
box 19 46 19 46
label Y c metal2
port make
box 1 89 1 89
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 26 92
save invl
select top cell
drc check
drc catchup
puts "DRC invl: [drc listall why]"
load nand2 -force
select top cell
erase *
edit
box 0 54 36 95
paint nwell
box 6 10 30 22
paint ndiffusion
box 6 60 30 72
paint pdiffusion
box 12 7 14 75
paint polysilicon
box 22 7 24 75
paint polysilicon
box 9 38 14 42
paint polysilicon
box 19 38 24 42
paint polysilicon
box 6 10 10 22
paint ndcontact
box 26 10 30 22
paint ndcontact
box 6 60 10 72
paint pdcontact
box 16 60 20 72
paint pdcontact
box 26 60 30 72
paint pdcontact
box 9 38 13 42
paint polycontact
box 19 38 23 42
paint polycontact
box 4 1 8 5
paint psubstratepcontact
box 12 1 16 5
paint psubstratepcontact
box 20 1 24 5
paint psubstratepcontact
box 28 1 32 5
paint psubstratepcontact
box 4 87 8 91
paint nsubstratencontact
box 12 87 16 91
paint nsubstratencontact
box 20 87 24 91
paint nsubstratencontact
box 28 87 32 91
paint nsubstratencontact
box 0 0 36 6
paint metal1
box 0 86 36 92
paint metal1
box 6 72 10 86
paint metal1
box 16 52 20 60
paint metal1
box 26 72 30 86
paint metal1
box 6 6 10 10
paint metal1
box 16 52 30 56
paint metal1
box 26 22 30 52
paint metal1
box 8 37 13 49
paint metal1
box 18 37 23 49
paint metal1
box 26 43 32 50
paint metal1
box 8 44 13 49
paint m2contact
box 18 44 23 49
paint m2contact
box 27 44 32 49
paint m2contact
box 10 46 10 46
label A1 c metal2
port make
box 20 46 20 46
label A2 c metal2
port make
box 29 46 29 46
label Y c metal2
port make
box 1 89 1 89
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 36 92
save nand2
select top cell
drc check
drc catchup
puts "DRC nand2: [drc listall why]"
load nand3 -force
select top cell
erase *
edit
box 0 54 46 95
paint nwell
box 6 10 40 28
paint ndiffusion
box 6 60 40 72
paint pdiffusion
box 12 7 14 75
paint polysilicon
box 22 7 24 75
paint polysilicon
box 32 7 34 75
paint polysilicon
box 9 38 14 42
paint polysilicon
box 19 38 24 42
paint polysilicon
box 29 38 34 42
paint polysilicon
box 6 10 10 28
paint ndcontact
box 36 10 40 28
paint ndcontact
box 6 60 10 72
paint pdcontact
box 16 60 20 72
paint pdcontact
box 26 60 30 72
paint pdcontact
box 36 60 40 72
paint pdcontact
box 9 38 13 42
paint polycontact
box 19 38 23 42
paint polycontact
box 29 38 33 42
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
box 4 87 8 91
paint nsubstratencontact
box 12 87 16 91
paint nsubstratencontact
box 20 87 24 91
paint nsubstratencontact
box 28 87 32 91
paint nsubstratencontact
box 36 87 40 91
paint nsubstratencontact
box 0 0 46 6
paint metal1
box 0 86 46 92
paint metal1
box 6 72 10 86
paint metal1
box 16 52 20 60
paint metal1
box 26 72 30 86
paint metal1
box 36 52 40 60
paint metal1
box 6 6 10 10
paint metal1
box 16 52 40 56
paint metal1
box 36 28 40 52
paint metal1
box 8 37 13 49
paint metal1
box 18 37 23 49
paint metal1
box 28 37 33 49
paint metal1
box 36 43 42 50
paint metal1
box 8 44 13 49
paint m2contact
box 18 44 23 49
paint m2contact
box 28 44 33 49
paint m2contact
box 37 44 42 49
paint m2contact
box 10 46 10 46
label A1 c metal2
port make
box 20 46 20 46
label A2 c metal2
port make
box 30 46 30 46
label A3 c metal2
port make
box 39 46 39 46
label Y c metal2
port make
box 1 89 1 89
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 46 92
save nand3
select top cell
drc check
drc catchup
puts "DRC nand3: [drc listall why]"
load nand4 -force
select top cell
erase *
edit
box 0 54 56 95
paint nwell
box 6 10 50 34
paint ndiffusion
box 6 60 50 72
paint pdiffusion
box 12 7 14 75
paint polysilicon
box 22 7 24 75
paint polysilicon
box 32 7 34 75
paint polysilicon
box 42 7 44 75
paint polysilicon
box 9 38 14 42
paint polysilicon
box 19 38 24 42
paint polysilicon
box 29 38 34 42
paint polysilicon
box 39 38 44 42
paint polysilicon
box 6 10 10 34
paint ndcontact
box 46 10 50 34
paint ndcontact
box 6 60 10 72
paint pdcontact
box 16 60 20 72
paint pdcontact
box 26 60 30 72
paint pdcontact
box 36 60 40 72
paint pdcontact
box 46 60 50 72
paint pdcontact
box 9 38 13 42
paint polycontact
box 19 38 23 42
paint polycontact
box 29 38 33 42
paint polycontact
box 39 38 43 42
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
box 4 87 8 91
paint nsubstratencontact
box 12 87 16 91
paint nsubstratencontact
box 20 87 24 91
paint nsubstratencontact
box 28 87 32 91
paint nsubstratencontact
box 36 87 40 91
paint nsubstratencontact
box 44 87 48 91
paint nsubstratencontact
box 0 0 56 6
paint metal1
box 0 86 56 92
paint metal1
box 6 72 10 86
paint metal1
box 16 52 20 60
paint metal1
box 26 72 30 86
paint metal1
box 36 52 40 60
paint metal1
box 46 72 50 86
paint metal1
box 6 6 10 10
paint metal1
box 16 52 50 56
paint metal1
box 46 34 50 52
paint metal1
box 8 37 13 49
paint metal1
box 18 37 23 49
paint metal1
box 28 37 33 49
paint metal1
box 38 37 43 49
paint metal1
box 46 43 52 50
paint metal1
box 8 44 13 49
paint m2contact
box 18 44 23 49
paint m2contact
box 28 44 33 49
paint m2contact
box 38 44 43 49
paint m2contact
box 47 44 52 49
paint m2contact
box 10 46 10 46
label A1 c metal2
port make
box 20 46 20 46
label A2 c metal2
port make
box 30 46 30 46
label A3 c metal2
port make
box 40 46 40 46
label A4 c metal2
port make
box 49 46 49 46
label Y c metal2
port make
box 1 89 1 89
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 56 92
save nand4
select top cell
drc check
drc catchup
puts "DRC nand4: [drc listall why]"
load nand5 -force
select top cell
erase *
edit
box 0 54 66 95
paint nwell
box 6 10 60 34
paint ndiffusion
box 6 60 60 72
paint pdiffusion
box 12 7 14 75
paint polysilicon
box 22 7 24 75
paint polysilicon
box 32 7 34 75
paint polysilicon
box 42 7 44 75
paint polysilicon
box 52 7 54 75
paint polysilicon
box 9 38 14 42
paint polysilicon
box 19 38 24 42
paint polysilicon
box 29 38 34 42
paint polysilicon
box 39 38 44 42
paint polysilicon
box 49 38 54 42
paint polysilicon
box 6 10 10 34
paint ndcontact
box 56 10 60 34
paint ndcontact
box 6 60 10 72
paint pdcontact
box 16 60 20 72
paint pdcontact
box 26 60 30 72
paint pdcontact
box 36 60 40 72
paint pdcontact
box 46 60 50 72
paint pdcontact
box 56 60 60 72
paint pdcontact
box 9 38 13 42
paint polycontact
box 19 38 23 42
paint polycontact
box 29 38 33 42
paint polycontact
box 39 38 43 42
paint polycontact
box 49 38 53 42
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
box 4 87 8 91
paint nsubstratencontact
box 12 87 16 91
paint nsubstratencontact
box 20 87 24 91
paint nsubstratencontact
box 28 87 32 91
paint nsubstratencontact
box 36 87 40 91
paint nsubstratencontact
box 44 87 48 91
paint nsubstratencontact
box 52 87 56 91
paint nsubstratencontact
box 0 0 66 6
paint metal1
box 0 86 66 92
paint metal1
box 6 72 10 86
paint metal1
box 16 52 20 60
paint metal1
box 26 72 30 86
paint metal1
box 36 52 40 60
paint metal1
box 46 72 50 86
paint metal1
box 56 52 60 60
paint metal1
box 6 6 10 10
paint metal1
box 16 52 60 56
paint metal1
box 56 34 60 52
paint metal1
box 8 37 13 49
paint metal1
box 18 37 23 49
paint metal1
box 28 37 33 49
paint metal1
box 38 37 43 49
paint metal1
box 48 37 53 49
paint metal1
box 56 43 62 50
paint metal1
box 8 44 13 49
paint m2contact
box 18 44 23 49
paint m2contact
box 28 44 33 49
paint m2contact
box 38 44 43 49
paint m2contact
box 48 44 53 49
paint m2contact
box 57 44 62 49
paint m2contact
box 10 46 10 46
label A1 c metal2
port make
box 20 46 20 46
label A2 c metal2
port make
box 30 46 30 46
label A3 c metal2
port make
box 40 46 40 46
label A4 c metal2
port make
box 50 46 50 46
label A5 c metal2
port make
box 59 46 59 46
label Y c metal2
port make
box 1 89 1 89
label vdd c metal1
port make
box 1 3 1 3
label gnd c metal1
port make
box 0 0 66 92
save nand5
select top cell
drc check
drc catchup
puts "DRC nand5: [drc listall why]"
quit -noprompt
