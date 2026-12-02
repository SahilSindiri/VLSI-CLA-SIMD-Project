import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import cells

MAG = os.path.join(os.path.dirname(__file__), "..", "magic")

script = []
for name in cells.CELLS:
    script.append(f"load {name} -force")
    script.append("select top cell")
    script.append("erase *")
    script.append(cells.tcl(name))
    script.append(f"save {name}")
    script.append("select top cell")
    script.append("drc check")
    script.append("drc catchup")
    script.append(f'puts "DRC {name}: [drc listall why]"')
script.append("quit -noprompt")
open(os.path.join(MAG, "mkcells.tcl"), "w").write("\n".join(script) + "\n")
out = subprocess.run(["magic", "-dnull", "-noconsole", "-T", "SCN6M_DEEP.09.tech27", "mkcells.tcl"],
                     cwd=MAG, capture_output=True, text=True)
for l in out.stdout.splitlines() + out.stderr.splitlines():
    if l.startswith("DRC") or "rror" in l:
        print(l)
