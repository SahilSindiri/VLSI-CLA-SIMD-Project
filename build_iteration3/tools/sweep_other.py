"""Same verified-fmax bisection (it3.fmax_sweep, same vectors) applied to the iteration-2 netlists,
so that all iterations are compared with one method."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import it3
root, kind = sys.argv[1], sys.argv[2]
it3.ROOT = root
r = it3.fmax_sweep(kind)
json.dump(r, open(os.path.join(root, "results", f"fmax_sweep_{kind}.json"), "w"), indent=1)
print(r)
