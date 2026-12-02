import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mkflat, cells
mod = sys.argv[1]
cells_, rows, boxes = mkflat.place(mod)
fig, ax = plt.subplots(figsize=(12, 9))
for k, x, y, w, h in boxes:
    ax.add_patch(plt.Rectangle((x, y), w, h, fill=False))
    ax.text(x + 3, y + h / 2, k.replace("ad_", ""), fontsize=7)
pins = {}
for t, name, nets, x, y in cells_:
    for net, px in zip(nets, cells.pin_x(t)):
        pins.setdefault(net, []).append((x + px, y + cells.Y_PIN))
for n, col in (("ad_p0", "r"), ("ad_p1", "g"), ("ad_p2", "b"), ("ad_p3", "m"), ("c0", "k"), ("ad_c3", "c")):
    if n in pins:
        xs, ys = zip(*pins[n]); ax.plot(xs, ys, "o-", color=col, ms=3, lw=0.8, label=n)
ax.legend(); ax.set_aspect("equal"); ax.autoscale()
fig.savefig(sys.argv[2], dpi=70)
