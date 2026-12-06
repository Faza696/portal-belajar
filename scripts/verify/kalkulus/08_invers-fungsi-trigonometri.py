"""Verifikasi Kalkulus 8.5: invers fungsi trigonometri (Batch 8)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    # ex1: arcsin(1/2) = pi/6
    assert abs(float(sp.asin(sp.Rational(1, 2))) - 0.5236) < 5e-5
    # ex2: d/dx arcsin x di 1/2 = 1/sqrt(1 - 1/4) = 2/sqrt(3)
    v = sp.diff(sp.asin(x), x).subs(x, sp.Rational(1, 2))
    assert sp.simplify(v - 2/sp.sqrt(3)) == 0 and abs(float(v) - 1.1547) < 5e-5
    # ex3: d/dx arctan(x^2) di 1 = 2x/(1+x^4) = 1
    assert sp.diff(sp.atan(x**2), x).subs(x, 1) == 1
    # rumus lain: arccos, arcsec
    assert sp.simplify(sp.diff(sp.acos(x), x) + 1/sp.sqrt(1 - x**2)) == 0
    assert sp.simplify(sp.diff(sp.atan(x), x) - 1/(1 + x**2)) == 0
    # soal: cos(2 arcsin(1/3)) = 1 - 2/9 = 7/9
    assert sp.simplify(sp.cos(2*sp.asin(sp.Rational(1, 3))) - sp.Rational(7, 9)) == 0
    # soal: cos(arctan x) = 1/sqrt(1+x^2) (pemeriksaan di x=1: 1/sqrt2)
    assert abs(float(sp.cos(sp.atan(1))) - float(1/sp.sqrt(2))) < 1e-12
    return {
        "ex-kal-08-05-001": "0.5236",
        "ex-kal-08-05-002": "1.1547",
        "ex-kal-08-05-003": "1",
        "kal-08-05-005": "7/9",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(-1, 1, 300)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, np.arcsin(xs), color="#1264a3", lw=2.4, label="$y = \\arcsin x$")
    ax.plot(xs, np.arctan(xs) * 1.0, color="#2e7d32", lw=2.0, label="$y = \\arctan x$ (domain semua real, diplot sebagian)")
    ax.axhline(0, color="#37465b", lw=1.1); ax.axvline(0, color="#37465b", lw=1)
    ax.plot([0.5], [np.arcsin(0.5)], "o", color="#b91c1c", ms=6)
    ax.annotate("arcsin(1/2) = pi/6", (0.52, 0.35), fontsize=9.5)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.legend(fontsize=8.5)
    ax.set_title("Invers trigonometri adalah sudut pada cabang terbatas: arcsin hidup di [-pi/2, pi/2]")
    ax.grid(alpha=0.25)
    fig.savefig(out/"invers-trig-grafik.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
