"""Verifikasi Kalkulus 7.2: luas di antara dua kurva (C02-03). Dirombak pada Batch 5:
skrip kini memakai SymPy dan merender dua PNG standar menggantikan SVG inline lama."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x, y = sp.symbols("x y", real=True)

def build_results():
    assert sp.integrate(1 + sp.sqrt(x), (x, 0, 4)) == sp.Rational(28, 3)          # ex1
    assert sp.integrate(2*x - x**2 - x**4, (x, 0, 1)) == sp.Rational(7, 15)       # ex2
    horiz = sp.integrate(1 + sp.Rational(3, 4)*y - sp.Rational(1, 4)*y**2, (y, -1, 4))
    assert horiz == sp.Rational(125, 24)                                          # ex3 irisan horizontal
    assert sp.integrate(2, (x, 0, 2)) == 4                                        # soal 001 selisih konstan
    assert sp.integrate(2*x - x**2, (x, 0, 2)) == sp.Rational(4, 3)               # soal 002
    assert sp.integrate(2 - x - x**2, (x, -2, 1)) == sp.Rational(9, 2)            # soal 003
    assert sp.integrate(x - x**3, (x, 0, 1)) == sp.Rational(1, 4)                 # soal 004 (pengganti duplikat)
    return {
        "ex-kal-07-02-001": "28/3",
        "ex-kal-07-02-002": "7/15",
        "ex-kal-07-02-003": "125/24",
        "kal-07-02-001": "4",
        "kal-07-02-002": "4/3",
        "kal-07-02-003": "9/2",
        "kal-07-02-004": "1/4",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(0, 4, 300)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, 1 + np.sqrt(xs), color="#1264a3", lw=2.4, label="$y = 1 + \\sqrt{x}$")
    ax.plot(xs, np.zeros_like(xs), color="#37465b", lw=1.2)
    ax.fill_between(xs, 0, 1 + np.sqrt(xs), color="#1264a3", alpha=0.25)
    ax.annotate("luas 28/3", (1.6, 1.2), fontsize=10, color="#1264a3")
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_ylim(0, 3.4); ax.legend(fontsize=9)
    ax.set_title("Contoh 1: luas antara kurva dan sumbu x sebagai luas antara dua kurva (kurva kedua adalah y = 0)")
    ax.grid(alpha=0.25)
    fig.savefig(out/"luas-dua-kurva-akar.png", dpi=200); plt.close(fig)
    xs = np.linspace(0, 1, 300)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, 2*xs - xs**2, color="#1264a3", lw=2.4, label="atas: $y = 2x - x^2$")
    ax.plot(xs, xs**4, color="#b91c1c", lw=2.2, label="bawah: $y = x^4$")
    ax.fill_between(xs, xs**4, 2*xs - xs**2, color="#1264a3", alpha=0.22)
    ax.annotate("luas 7/15", (0.45, 0.75), fontsize=10, color="#37465b")
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_ylim(0, 1.6); ax.legend(fontsize=9)
    ax.set_title("Contoh 2: irisan vertikal atas kurang bawah pada setiap x")
    ax.grid(alpha=0.25)
    fig.savefig(out/"luas-dua-kurva-irisan.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
