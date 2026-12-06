"""Verifikasi Kalkulus 8.1: fungsi invers dan turunannya (Batch 7)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    # ex1: f(x) = 2x + 3, f^-1(7) = 2
    assert (7 - 3) / 2 == 2
    # ex2: f(x) = x^3 + 2x, f(1) = 3, (f^-1)'(3) = 1/f'(1) = 1/5
    f = x**3 + 2*x
    assert f.subs(x, 1) == 3 and sp.diff(f, x).subs(x, 1) == 5
    # ex3: f(x) = x^2 (x>=0), invers sqrt; (f^-1)'(4) = 1/(2*2) = 1/4
    assert sp.Rational(1, 2 * 2) == sp.Rational(1, 4)
    # soal: f(x) = 3x - 2 -> f^-1(10) = 4
    assert (10 + 2) / 3 == 4
    # soal: f(x) = x^5 + x, f(1) = 2, (f^-1)'(2) = 1/6
    g = x**5 + x
    assert g.subs(x, 1) == 2 and sp.diff(g, x).subs(x, 1) == 6
    return {
        "ex-kal-08-01-001": "2",
        "ex-kal-08-01-002": "0.2",
        "ex-kal-08-01-003": "0.25",
        "kal-08-01-001": "4",
        "kal-08-01-005": "1/6",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(0, 1.45, 300)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, xs**3 + 2*xs, color="#1264a3", lw=2.4, label="$f(x) = x^3 + 2x$")
    tt = np.linspace(0, 3.4, 10)
    ax.plot(tt, tt, color="#9ca3af", lw=1.2, ls="--", label="$y = x$ (garis cermin)")
    seg = np.linspace(0.75, 1.25, 10)
    ax.plot(seg, 3 + 5*(seg - 1), color="#b91c1c", lw=1.8, label="singgung f di (1, 3): miring 5")
    seg2 = np.linspace(2.5, 3.5, 10)
    ax.plot(seg2, 1 + (seg2 - 3)/5, color="#2e7d32", lw=1.8, label="singgung invers di (3, 1): miring 1/5")
    ax.plot([1, 3], [3, 1], "o", color="#37465b", ms=6)
    ax.annotate("(1, 3)", (1.03, 3.15), fontsize=10)
    ax.annotate("(3, 1)", (3.03, 0.72), fontsize=10)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_xlim(0, 3.6); ax.set_ylim(0, 4.6); ax.legend(fontsize=8.5)
    ax.set_title("Contoh 2: titik cermin dan kemiringan singgung yang saling berkebalikan")
    ax.grid(alpha=0.25)
    fig.savefig(out/"invers-turunan-cermin.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
