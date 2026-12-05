"""Verifikasi Kalkulus 8.4: logaritma umum dan diferensiasi logaritmik (Batch 8)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", positive=True)

def build_results():
    # ex1: turunan log_3(x) di x=9 -> 1/(9 ln 3)
    v = sp.diff(sp.log(x, 3), x).subs(x, 9)
    assert abs(float(v) - 0.1011) < 5e-5
    # ex2: y = x^x, y'(1) = 1
    y = x**x
    dydx = sp.diff(y, x)
    assert sp.simplify(dydx - x**x * (sp.log(x) + 1)) == 0
    assert dydx.subs(x, 1) == 1
    # ex3: y = x^(sin x) di pi/2 -> 1
    xs = sp.symbols("xs", real=True)
    y3 = xs**sp.sin(xs)
    d3 = sp.diff(sp.log(y3), xs)  # ln y derivative = y'/y
    val = (y3 * d3).subs(xs, sp.pi/2)
    assert sp.simplify(val - 1) == 0
    # soal: log_2 32 = 5
    assert sp.log(32, 2) == 5
    # soal: log_3 27 = 3
    assert sp.log(27, 3) == 3
    # soal: turunan 2^x adalah 2^x ln 2 (pemeriksaan bentuk)
    assert sp.simplify(sp.diff(2**x, x) - 2**x * sp.log(2)) == 0
    return {
        "ex-kal-08-04-001": "0.1011",
        "ex-kal-08-04-002": "1",
        "ex-kal-08-04-003": "1",
        "kal-08-04-003": "5",
        "kal-08-04-005": "3",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(0.05, 3, 300)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, xs**xs, color="#1264a3", lw=2.4, label="$y = x^x$")
    ax.plot([1], [1], "o", color="#b91c1c", ms=7)
    seg = np.linspace(0.6, 1.4, 10)
    ax.plot(seg, 1 + (seg - 1), color="#b91c1c", lw=1.6, label="singgung di (1, 1): kemiringan 1")
    ax.annotate("(1, 1)", (1.05, 0.82), fontsize=10)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_ylim(0.5, 3.2); ax.legend(fontsize=9)
    ax.set_title("Contoh 2: x pangkat x — bukan fungsi pangkat dan bukan eksponensial, diturunkan lewat logaritma")
    ax.grid(alpha=0.25)
    fig.savefig(out/"log-diff-x-pangkat-x.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
