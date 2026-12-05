"""Verifikasi Kalkulus 3.1: definisi limit, limit satu sisi, teknik aljabar (A19, A22, A52-53, A68, A75; UTS)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    assert sp.limit((x**2 - 4)/(x - 2), x, 2) == 4                       # ex1
    assert sp.limit((sp.sqrt(x + 4) - 2)/x, x, 0) == sp.Rational(1, 4)   # ex2
    left = sp.limit(x**2 - 1, x, 1, dir="-")  # placeholder diganti di bawah
    f_left = (x**2 - 1)/(x - 1)
    assert sp.limit(f_left, x, 1, dir="-") == 2                            # ex3 kiri
    assert sp.limit(3*x + 2, x, 1, dir="+") == 5                           # ex3 kanan
    # soal
    assert sp.limit(2*x + 1, x, 3) == 7
    assert sp.limit((x**2 - 1)/(x + 1), x, -1) == -2
    assert sp.limit((x - 4)/(sp.sqrt(x) - 2), x, 4) == 4
    assert sp.limit(x**2 * sp.sin(1/x), x, 0) == 0
    return {
        "ex-kal-03-01-001": "4",
        "ex-kal-03-01-002": "0.25",
        "ex-kal-03-01-003": "2, 5",
        "kal-03-01-001": "7",
        "kal-03-01-002": "-2",
        "kal-03-01-003": "4",
        "kal-03-01-005": "0",
        "kal-03-01-006": "2, 5",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(0, 4, 400); xs = xs[np.abs(xs - 2) > 0.03]
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, (xs**2 - 4)/(xs - 2), color="#1264a3", lw=2.4)
    ax.plot([2],[4],"o", mfc="white", mec="#b91c1c", mew=2, ms=9)
    ax.annotate("lubang di (2, 4): f(2) tak terdefinisi,\ntetapi limitnya 4", (2,4), textcoords="offset points", xytext=(12,10), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$f(x)$"); ax.set_ylim(0, 8)
    ax.set_title("Limit peduli pada pendekatan, bukan pada nilai di titik: lubang tidak mengubah limit")
    ax.grid(alpha=0.25)
    fig.savefig(out/"limit-lubang-pendekatan.png", dpi=200); plt.close(fig)
    xs2 = np.linspace(0, 2, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    m1 = xs2 < 1; m2 = xs2 >= 1
    ax.plot(xs2[m1], (xs2[m1]**2 - 1)/(xs2[m1] - 1), color="#1264a3", lw=2.4)
    ax.plot(xs2[m2], 3*xs2[m2] + 2, color="#b91c1c", lw=2.4)
    ax.plot([1],[2],"o", mfc="white", mec="#1264a3", mew=2, ms=8)
    ax.plot([1],[5],"o", color="#b91c1c", ms=8)
    ax.annotate("limit kiri 2", (0.35, 2.6), fontsize=9, color="#1264a3")
    ax.annotate("limit kanan 5", (1.15, 5.2), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$g(x)$"); ax.set_ylim(0, 9)
    ax.set_title("Limit satu sisi berbeda (2 vs 5): limit dua sisi di x = 1 tidak ada")
    ax.grid(alpha=0.25)
    fig.savefig(out/"limit-satu-sisi.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
