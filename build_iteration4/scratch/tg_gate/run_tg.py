"""Transmission-gate carry-gating cell as an alternative to the static CMOS AND (INV + NAND2 + INV).

The iteration 4 post-layout SIMD netlist (post/simd8_ext.cir) is copied and only the gating cell is changed:
the NAND2 (nand2_9) and the output inverter (inv_21) are removed and replaced by
    a transmission gate c4 -> cin1   (NMOS gate = NOT mode, PMOS gate = mode)
    an NMOS pull-down on cin1        (gate = mode) that forces cin1 = 0 in SIMD mode.
The mode inverter inv_20 is kept. All wiring parasitics of the extracted layout stay as they are, so the result
is "post-layout except for the new cell". The same testbenches as iteration 4 are re-run (delay with the
specified vector 0xFF + 0x00, c0 toggling; power with 10 random vectors at Tc = 1.34 ns; functional vectors).

python3 run_tg.py   -> tg_results.json
"""
import json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
POST = os.path.join(HERE, "..", "..", "post")
REMOVE = {"M1028", "M1029", "M1030", "M1031", "M1044", "M1045"}       # nand2_9 and inv_21 of the gating cell
C4, CIN1, MODEB = "nand5_1/Y", "inv_21/Y", "inv_20/Y"
SIZES = {"tg1": (1.44, 2.88, 0.72), "tg2": (2.88, 5.76, 0.72)}       # (W TG nmos, W TG pmos, W pull-down) in um
P_BASE8, P_SIMD_CMOS, T_BASE8, T_SIMD_CMOS = 1.9318428e-3, 2.0451798e-3, 6.516607e-10, 7.940837e-10  # p2.json


def netlist(tag, wn, wp, wpd):
    src = open(os.path.join(POST, "simd8_ext.cir")).read()
    lines, out, skip = src.splitlines(), [], False
    for l in lines:
        if l.startswith("M"):
            skip = l.split()[0] in REMOVE
        elif not l.startswith("+"):
            skip = False
        if not skip:
            out.append(l)
    end = max(i for i, l in enumerate(out) if l.strip().lower().startswith(".ends"))
    ad = lambda w: f"ad={w * 0.54:.4f}p pd={2 * w + 1.08:.2f}u as={w * 0.54:.4f}p ps={2 * w + 1.08:.2f}u"
    cell = [f"* --- transmission-gate carry-gating cell ({tag}) ---",
            f"MTGN {CIN1} {MODEB} {C4} Gnd CMOSN w={wn}u l=0.18u {ad(wn)}",
            f"MTGP {CIN1} mode {C4} vdd CMOSP w={wp}u l=0.18u {ad(wp)}",
            f"MTPD {CIN1} mode gnd Gnd CMOSN w={wpd}u l=0.18u {ad(wpd)}"]
    out[end:end] = cell
    path = os.path.join(HERE, f"simd8_{tag}_ext.cir")
    open(path, "w").write("\n".join(out) + "\n")
    return os.path.basename(path)


def run(tb, inc, tag):
    txt = open(os.path.join(HERE, f"orig_{tb}.cir")).read().replace(".include simd8_ext.cir", f".include {inc}")
    txt = re.sub(r"write \S+", "", txt)
    cir = os.path.join(HERE, f"{tb}_{tag}.cir")
    open(cir, "w").write(txt)
    r = subprocess.run(["ngspice", "-b", cir], cwd=HERE, capture_output=True, text=True, timeout=3000)
    open(cir + ".log", "w").write(r.stdout + r.stderr)
    m = {}
    for k, v in re.findall(r"^\s*(\w+)\s*=\s*([-+0-9.eE]+)", r.stdout, re.M):
        try:
            m[k.lower()] = float(v)
        except ValueError:
            pass
    return m


def main():
    res = {"cmos_and": {"pavg_m0": P_SIMD_CMOS, "tpd_s7": T_SIMD_CMOS,
                        "delay_pct": (T_SIMD_CMOS - T_BASE8) / T_BASE8 * 100,
                        "power_pct": (P_SIMD_CMOS - P_BASE8) / P_BASE8 * 100},
           "base8": {"pavg": P_BASE8, "tpd_s7": T_BASE8}, "Tc": 1.34e-9}
    func_exp = [0, 16, 0, 256, 240, 96, 80, 273, 257, 256, 240, 0]
    for tag, (wn, wp, wpd) in SIZES.items():
        inc = netlist(tag, wn, wp, wpd)
        d0 = run("tb_simd8_tpd_m0", inc, tag)
        d1 = run("tb_simd8_tpd_m1", inc, tag)
        p0 = run("tb_simd8_pow_m0", inc, tag)
        p1 = run("tb_simd8_pow_m1", inc, tag)
        fu = run("tb_simd8_func", inc, tag)
        outs = [f"s{i}" for i in range(8)] + ["c8"]
        got = [sum((1 << i) for i, o in enumerate(outs) if (fu.get(f"{o}_{k}") or 0) > 0.9) for k in range(12)]
        ts7 = max(d0.get("r_s7") or 0, d0.get("f_s7") or 0)
        pm0 = -1.8 * p0["iavg"] if "iavg" in p0 else None
        pm1 = -1.8 * p1["iavg"] if "iavg" in p1 else None
        res[tag] = dict(w_tg_n=wn, w_tg_p=wp, w_pd=wpd, tpd_s7=ts7,
                        tpd_max_m0=max(v for k, v in d0.items() if k[:2] in ("r_", "f_")),
                        tpd_max_m1=max(v for k, v in d1.items() if k[:2] in ("r_", "f_")),
                        min_upper_m1=[d1.get(f"min_s{i}") for i in range(4, 8)],
                        pavg_m0=pm0, pavg_m1=pm1, func_got=got, func_ok=got == func_exp,
                        delay_pct=(ts7 - T_BASE8) / T_BASE8 * 100,
                        power_pct=(pm0 - P_BASE8) / P_BASE8 * 100 if pm0 else None)
        print(tag, json.dumps(res[tag]))
    json.dump(res, open(os.path.join(HERE, "tg_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
