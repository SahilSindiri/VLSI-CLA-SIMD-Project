"""Copies the iteration 4 (TSPC flip-flop + speed-oriented layout) design files from build_iteration4/ into the per-part folders
Part1_4bit_CLA/... and Part2_SIMD8/... (subfolder iteration4_tspc), next to iterations 1 and 2.
Scratch experiments stay in build_iteration4/scratch only."""
import glob, os, shutil

FV = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
B = os.path.join(FV, "build_iteration4")
P2KEYS = ("simd8", "base8", "gate", "P2_")
SKIP = ("viewer", "wv_", "sz_")


def part(name):
    return "Part2_SIMD8" if any(k in name for k in P2KEYS) else "Part1_4bit_CLA"


def copy(src, sub):
    n = os.path.basename(src)
    if any(n.startswith(k) for k in SKIP) or n.endswith(".raw"):
        return 0
    dst = os.path.join(FV, part(n), sub)
    os.makedirs(dst, exist_ok=True)
    shutil.copy2(src, dst)
    return 1


def main():
    cnt = {}
    model = os.path.join(B, "spice", "TSMC_180nm.txt")
    for kind, sub in (("spice", "prelayout"), ("post", "postlayout")):
        for f in glob.glob(os.path.join(B, kind, "*")):
            if os.path.isfile(f) and (f.endswith(".cir") or f.endswith(".log") and "tb_" in f):
                cnt[sub] = cnt.get(sub, 0) + copy(f, f"ngspice/iteration4_tspc/{sub}")
        for p in ("Part1_4bit_CLA", "Part2_SIMD8"):
            d = os.path.join(FV, p, "ngspice", "iteration4_tspc", sub)
            if os.path.isdir(d) and os.path.exists(model):
                shutil.copy2(model, d)
    for f in glob.glob(os.path.join(B, "magic", "*")):
        if os.path.isfile(f):
            n = os.path.basename(f)
            if n.endswith(".tech27") or n.endswith(".tcl"):
                for p in ("Part1_4bit_CLA", "Part2_SIMD8"):
                    os.makedirs(os.path.join(FV, p, "magic", "iteration4_tspc"), exist_ok=True)
                    shutil.copy2(f, os.path.join(FV, p, "magic", "iteration4_tspc"))
            else:
                cnt["magic"] = cnt.get("magic", 0) + copy(f, "magic/iteration4_tspc")
    for f in glob.glob(os.path.join(B, "shots", "*.png")):
        cnt["plots"] = cnt.get("plots", 0) + copy(f, "plots_and_screenshots/iteration4_tspc")
    for f in glob.glob(os.path.join(B, "shots", "stick", "*.png")):
        cnt["stick"] = cnt.get("stick", 0) + copy(f, "stick_diagrams/iteration4_tspc")
    # results (json) of iteration 4 next to the other iterations
    dst = os.path.join(FV, "results", "iteration4_tspc")
    os.makedirs(dst, exist_ok=True)
    for f in glob.glob(os.path.join(B, "results", "*.json")):
        shutil.copy2(f, dst)
    print(cnt)


if __name__ == "__main__":
    main()
