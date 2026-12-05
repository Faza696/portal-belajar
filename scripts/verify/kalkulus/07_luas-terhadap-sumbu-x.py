"""Verifikasi Kalkulus 7.1: luas terhadap sumbu-x (B02-05)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    assert sp.integrate(x**2, (x, 0, 2)) == sp.Rational(8, 3)                 # ex1
    assert sp.integrate(x - 1, (x, 0, 2)) == 0                                 # ex2 integral bertanda
    area2 = sp.integrate(1 - x, (x, 0, 1)) + sp.integrate(x - 1, (x, 1, 2))
    assert area2 == 1                                                          # ex2 luas sebenarnya
    assert sp.integrate(sp.sin(x), (x, 0, 2*sp.pi)) == 0                       # ex3 bertanda
    area3 = sp.integrate(sp.sin(x), (x, 0, sp.pi)) + sp.integrate(-sp.sin(x), (x, sp.pi, 2*sp.pi))
    assert area3 == 4                                                          # ex3 luas sebenarnya
    assert sp.integrate(x**3, (x, 0, 1)) == sp.Rational(1, 4)                  # soal
    assert sp.integrate(sp.sin(x), (x, 0, sp.pi)) == 2                         # soal
    assert sp.integrate(2*x, (x, 1, 3)) == 8                                   # soal
    return {
        "ex-kal-07-01-001": "8/3",
        "ex-kal-07-01-002": "0, 1",
        "ex-kal-07-01-003": "4",
        "kal-07-01-001": "0.25",
        "kal-07-01-002": "0",
        "kal-07-01-003": "1",
        "kal-07-01-004": "2",
        "kal-07-01-005": "8",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(0, 2, 300)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, xs - 1, color="#1264a3", lw=2.4)
    ax.fill_between(xs[xs<=1], (xs-1)[xs<=1], 0, color="#b91c1c", alpha=0.3)
    ax.fill_between(xs[xs>=1], (xs-1)[xs>=1], 0, color="#2e7d32", alpha=0.3)
    ax.axhline(0, color="#37465b", lw=1.2); ax.axvline(0, color="#37465b", lw=1)
    ax.annotate("di bawah sumbu: integral -1/2", (0.05, -0.75), fontsize=9, color="#b91c1c")
    ax.annotate("di atas sumbu: integral +1/2", (1.15, 0.55), fontsize=9, color="#2e7d32")
    ax.set_xlabel("$x$"); ax.set_ylabel("$x - 1$"); ax.set_ylim(-1.15, 1.15)
    ax.set_title("Integral bertanda nol, luas sebenarnya 1: luas selalu memakai nilai mutlak")
    ax.grid(alpha=0.25)
    fig.savefig(out/"luas-bertanda-vs-luas.png", dpi=200); plt.close(fig)
    xs = np.linspace(0, 2*np.pi, 500)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, np.sin(xs), color="#1264a3", lw=2.4)
    ax.fill_between(xs, np.sin(xs), 0, where=(np.sin(xs) >= 0), color="#2e7d32", alpha=0.3)
    ax.fill_between(xs, np.sin(xs), 0, where=(np.sin(xs) < 0), color="#b91c1c", alpha=0.3)
    ax.axhline(0, color="#37465b", lw=1.2); ax.axvline(0, color="#37465b", lw=1)
    ax.annotate("luas 2", (1.2, 0.45), fontsize=10, color="#2e7d32")
    ax.annotate("luas 2", (4.3, -0.6), fontsize=10, color="#b91c1c")
    ax.set_xlabel("$x$"); ax.set_ylabel("$\\sin x$"); ax.set_ylim(-1.25, 1.25)
    ax.set_title("Satu periode sinus: integral bertanda 0, luas total 4 (dua gundukan simetris)")
    ax.grid(alpha=0.25)
    fig.savefig(out/"luas-sinus-satu-periode.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
