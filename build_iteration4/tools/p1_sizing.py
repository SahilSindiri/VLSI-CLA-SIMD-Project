"""Q2 inverter sizing study: Wp/Wn sweep, switching threshold (VTC) and FO4 delay, all in ngspice."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from sim import *

RATIOS = [1.0, 1.5, 2.0, 2.5, 3.0]
WN = 0.72


def netlist():
    L = ["Unit inverter sizing: Wp/Wn sweep, VTC and FO4 delay", ".include TSMC_180nm.txt",
         ".subckt inv in out vdd wp=1.44u wn=0.72u",
         "Mp out in vdd vdd CMOSP W={wp} L=0.18u AS={wp*0.45u} AD={wp*0.45u} PS={2*wp+0.9u} PD={2*wp+0.9u}",
         "Mn out in 0 0 CMOSN W={wn} L=0.18u AS={wn*0.45u} AD={wn*0.45u} PS={2*wn+0.9u} PD={2*wn+0.9u}",
         ".ends", "Vdd vdd 0 1.8", "Vin in 0 DC 0 PULSE(0 1.8 0.5n 50p 50p 1.95n 4n)"]
    for r in RATIOS:
        k = f"{int(r * 10)}"
        wp = WN * r
        L.append(f"X{k} in o{k} vdd inv wp={wp:.3f}u wn={WN}u")
        for f in range(4):
            L.append(f"XL{k}_{f} o{k} l{k}_{f} vdd inv wp={4 * wp / 4:.3f}u wn={WN}u")
    L += [".control", "dc Vin 0 1.8 0.002"]
    for r in RATIOS:
        k = f"{int(r * 10)}"
        L.append(f"meas dc vm_{k} when v(o{k})=v(in)")
    L += ["write tb_inv_sizing_vtc.raw " + " ".join(f"v(o{int(r * 10)})" for r in RATIOS),
          "tran 1p 4.5n"]
    for r in RATIOS:
        k = f"{int(r * 10)}"
        L.append(f"meas tran tphl_{k} trig v(in) val=0.9 rise=1 targ v(o{k}) val=0.9 fall=1")
        L.append(f"meas tran tplh_{k} trig v(in) val=0.9 fall=1 targ v(o{k}) val=0.9 rise=1")
    L += ["write tb_inv_sizing_tran.raw v(in) " + " ".join(f"v(o{int(r * 10)})" for r in RATIOS),
          ".endc", ".end"]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    d = os.path.join(ROOT, "spice")
    cir = os.path.join(d, "tb_inv_sizing.cir")
    open(cir, "w").write(netlist())
    m, log = run(cir, keep_raw=True)
    res = []
    for r in RATIOS:
        k = f"{int(r * 10)}"
        hl, lh = m[f"tphl_{k}"], m[f"tplh_{k}"]
        res.append(dict(ratio=r, vm=m[f"vm_{k}"], tphl=hl, tplh=lh, tavg=(hl + lh) / 2))
        print(f"Wp/Wn={r}: VM={m[f'vm_{k}']:.3f} V  tpHL={hl * 1e12:.1f}  tpLH={lh * 1e12:.1f}  avg={(hl + lh) / 2e-12:.1f} ps")
    json.dump(res, open(os.path.join(ROOT, "results", "sizing.json"), "w"), indent=1)
    names = " ".join(f"v(o{int(r * 10)})" for r in RATIOS)
    env = dict(os.environ, XENVIRONMENT=XRES)
    viewer = os.path.join(ROOT, "tools", "viewer.cir")
    for raw, tag, args in (("tb_inv_sizing_vtc.raw", "P1_Q2_inverter_VTC", f"{names}"),
                           ("tb_inv_sizing_tran.raw", "P1_Q2_inverter_FO4", f"v(in) {names} xlimit 0.3n 3.3n")):
        p = subprocess.Popen(["ngspice", "-i", viewer], cwd=d, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL, text=True, env=env)
        p.stdin.write(f"load {raw}\nset curplottitle={NAME}_{tag}\nplot {args}\n")
        p.stdin.flush()
        out = os.path.join(SHOTS, f"{tag}.png")
        if xgrab.grab(f"{NAME}_{tag}", out, timeout=120):
            crop(out)
        p.kill()
        p.wait()
    for raw in ("tb_inv_sizing_vtc.raw", "tb_inv_sizing_tran.raw"):
        if os.path.exists(os.path.join(d, raw)):
            os.remove(os.path.join(d, raw))
