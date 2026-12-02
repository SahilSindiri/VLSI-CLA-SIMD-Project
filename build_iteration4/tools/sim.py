"""ngspice driver: testbench writing, batch measurement and plot capture."""
import os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import xgrab
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SHOTS = os.path.join(ROOT, "shots")
NAME = "SahilSindiri_2025102065"
VDD = 1.8
TR = 50e-12
XRES = os.path.join(ROOT, "tools", "ngspice.Xresources")
PREFIX = os.environ.get("PLOT_PREFIX", "IT4_")


def fmt(t):
    return f"{t * 1e12:.6g}p"


def pwl(src, node, bits, T, t0=0.0, tr=TR, inv=False):
    """Piece-wise linear source: bit k holds from t0 + k*T."""
    lv = lambda b: (VDD if (b ^ inv) else 0.0)
    pts = [(0.0, lv(bits[0]))]
    for k in range(1, len(bits)):
        if bits[k] != bits[k - 1]:
            t = t0 + k * T
            pts += [(t, lv(bits[k - 1])), (t + tr, lv(bits[k]))]
    body = " ".join(f"{fmt(t)} {v:g}" for t, v in pts)
    words = body.split(" ")
    lines, cur = [], f"{src} {node} 0 PWL("
    for i in range(0, len(words), 2):
        piece = f"{words[i]} {words[i + 1]}"
        if len(cur) + len(piece) > 90:
            lines.append(cur)
            cur = "+ "
        cur += ("" if cur.endswith("(") or cur == "+ " else " ") + piece
    lines.append(cur + ")")
    return "\n".join(lines)


def bus(prefix, values, width, T, t0=0.0, src="V"):
    return "\n".join(pwl(f"{src}{prefix}{i}", f"{prefix}{i}", [(v >> i) & 1 for v in values], T, t0)
                     for i in range(width))


def write(path, title, include, body, tran, meas=()):
    txt = [title, ".include TSMC_180nm.txt", f".include {include}", "Vdd vdd 0 1.8"]
    txt += [body, f".tran {tran}"]
    txt += list(meas)
    raw = os.path.splitext(os.path.basename(path))[0] + ".raw"
    txt += [".control", "run", f"write {raw}", ".endc", ".end"]
    open(path, "w").write("\n".join(txt) + "\n")
    return path


def parse(log):
    res = {}
    for m in re.finditer(r"^(\w+)\s*=\s*([-+0-9.eE]+)", log, re.M):
        try:
            res[m.group(1).lower()] = float(m.group(2))
        except ValueError:
            pass
    for m in re.finditer(r"^(\w+)\s*=\s*failed", log, re.M):
        res[m.group(1).lower()] = None
    return res


def crop(path):
    im = Image.open(path)
    w, h = im.size
    im.crop((50, 50, w - 50, h - 50)).save(path)


def run(cir, plots=(), timeout=600, keep_raw=False):
    """Run a testbench. plots = [(suffix, plot-args)]; returns (meas dict, log)."""
    d = os.path.dirname(cir)
    logf = cir + ".log"
    if not plots:
        out = subprocess.run(["ngspice", "-b", os.path.basename(cir)], cwd=d, capture_output=True,
                             text=True, timeout=timeout)
        log = out.stdout + out.stderr
        open(logf, "w").write(log)
        if not keep_raw:
            raw = os.path.splitext(cir)[0] + ".raw"
            if os.path.exists(raw):
                os.remove(raw)
        return parse(log), log
    # iteration 4: every plot title / shot file carries the prefix IT4_
    plots = [(PREFIX + it[0],) + tuple(it[1:]) for it in plots]
    raw = os.path.splitext(cir)[0] + ".raw"
    if os.path.exists(raw):
        os.remove(raw)
    meas, log = run(cir, (), timeout, keep_raw=True)
    env = dict(os.environ, XENVIRONMENT=XRES)
    with open(logf + ".plot", "w") as lf:
        raw = os.path.splitext(cir)[0] + ".raw"
        viewer = os.path.join(ROOT, "tools", "viewer.cir")
        argv = ["ngspice", "-i", viewer] if os.path.exists(raw) else ["ngspice", "-i", os.path.basename(cir)]
        p = subprocess.Popen(argv, cwd=d, stdin=subprocess.PIPE,
                             stdout=lf, stderr=subprocess.STDOUT, text=True, env=env)
        if os.path.exists(raw):
            p.stdin.write(f"load {os.path.basename(raw)}\n")
        for item in plots:
            suffix, args = item[0], item[1]
            for c in (item[2] if len(item) > 2 else ()):
                p.stdin.write(c + "\n")
            p.stdin.write(f"set curplottitle={NAME}_{suffix}\nplot {args}\n")
        p.stdin.flush()
        for item in plots:
            suffix = item[0]
            out = os.path.join(SHOTS, f"{suffix}.png")
            ok = xgrab.grab(f"{NAME}_{suffix}", out, timeout=min(timeout, 240))
            if ok:
                crop(out)
        time.sleep(0.3)
        p.kill()
        p.wait()
    if os.path.exists(raw):
        os.remove(raw)
    return meas, log


def stack(sigs, step=2.0):
    """Plot args with traces offset vertically, top of list drawn highest."""
    n = len(sigs)
    out = []
    for i, s in enumerate(sigs):
        off = (n - 1 - i) * step
        out.append(f"v({s})+{off:g}" if off else f"v({s})")
    return " ".join(out)


def settle_control(outs, nvec, T):
    """ngspice .control lines: for every input period k, the last 50 % crossing of each output
    after the input change; dly_ps[k] = slowest output delay, who[k] = its index in outs."""
    t = f"{T * 1e9:g}e-9"
    c = ["run", f"let nvec = {nvec}", f"let dly_ps = vector({nvec})*0", f"let who = vector({nvec})*0",
         "let k = 1", "while k < nvec", f"  let t0 = k*{t}", f"  let t1 = (k+1)*{t} - 1e-12", "  let j = 0",
         "  foreach o " + " ".join(outs),
         "    let tl = -1",
         "    meas tran tl when v($o)=0.9 cross=last from=$&t0 to=$&t1",
         "    if tl > 0",
         "      let dd = (tl - t0 - 25e-12)*1e12",
         "      if dd > dly_ps[k]",
         "        let dly_ps[k] = dd",
         "        let who[k] = j",
         "      end",
         "    end",
         "    let j = j + 1",
         "  end",
         "  let k = k + 1",
         "end",
         "let wmax = 0", "let wk = 0", "let i = 0",
         "while i < nvec",
         "  if dly_ps[i] > wmax",
         "    let wmax = dly_ps[i]",
         "    let wk = i",
         "  end",
         "  let i = i + 1",
         "end",
         "print dly_ps who",
         'echo "WORST_PS $&wmax PERIOD $&wk"']
    return c


def parse_settle(log, vec, outs):
    sect = log[log.index("dly_ps          who"):log.index("WORST_PS")]
    rows = re.findall(r"^(\d+)\t[-0-9.e+]+\t([-0-9.e+]+)\t([-0-9.e+]+)", sect, re.M)
    res = []
    for k, d, w in rows:
        k, d = int(k), float(d)
        if k >= 1 and d > 0:
            res.append((d * 1e-12, vec[k - 1], vec[k], outs[int(float(w))]))
    res.sort(reverse=True)
    return res
