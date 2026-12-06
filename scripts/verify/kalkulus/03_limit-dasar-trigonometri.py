"""Verifikasi Kalkulus 3.2: limit dasar trigonometri (E03-04, C08-09)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    assert sp.limit(sp.sin(x)/x, x, 0) == 1
    assert sp.limit(sp.sin(3*x)/(2*x), x, 0) == sp.Rational(3, 2)
    assert sp.limit((sp.tan(x) - sp.sin(x))/x**3, x, 0) == sp.Rational(1, 2)
    assert sp.limit((1 - sp.cos(x))/x, x, 0) == 0
    assert sp.limit(sp.sin(5*x)/x, x, 0) == 5
    assert sp.limit((1 - sp.cos(x))/x**2, x, 0) == sp.Rational(1, 2)
    assert sp.limit(sp.tan(x)/x, x, 0) == 1
    assert sp.limit(sp.sin(x)/(3*x), x, 0) == sp.Rational(1, 3)
    assert sp.limit(sp.sin(2*x)/sp.sin(3*x), x, 0) == sp.Rational(2, 3)
    return {
        "ex-kal-03-02-001": "1",
        "ex-kal-03-02-002": "1.5",
        "ex-kal-03-02-003": "0.5",
        "kal-03-02-001": "5",
        "kal-03-02-002": "0.5",
        "kal-03-02-003": "1",
        "kal-03-02-004": "0.3333",
        "kal-03-02-005": "0.6667",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    t = 0.9
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    circ = plt.Circle((0,0), 1, fill=False, color="#37465b", lw=1.4)
    ax.add_patch(circ)
    ax.plot([0,1],[0,0], color="#37465b", lw=1.4)
    ax.plot([0, np.cos(t)],[0, np.sin(t)], color="#1264a3", lw=2.2)
    ax.plot([np.cos(t), np.cos(t)],[0, np.sin(t)],"--", color="#2e7d32", lw=1.8)
    ax.plot([np.cos(t), 1],[np.sin(t), np.sin(t)/np.cos(t)], color="#b91c1c", lw=1.6)
    ax.plot([1,1],[0, np.tan(t)], color="#b91c1c", lw=2.0)
    ax.annotate("$\\sin t$", (np.cos(t)+0.03, np.sin(t)/2), fontsize=10, color="#2e7d32")
    ax.annotate("$t$ (busur)", (0.55, 0.62), fontsize=10, color="#1264a3")
    ax.annotate("$\\tan t$", (1.03, np.tan(t)/2), fontsize=10, color="#b91c1c")
    ax.set_xlim(-0.15, 1.3); ax.set_ylim(-0.15, 1.35); ax.set_aspect("equal")
    ax.set_title("Pembandingan luas: sin t < t < tan t — bahan bakar Teorema Apit untuk sin t / t")
    fig.savefig(out/"limit-trig-apit-luas.png", dpi=200); plt.close(fig)
    xs = np.linspace(-3, 3, 600); xs = xs[np.abs(xs) > 0.02]
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, np.sin(xs)/xs, color="#1264a3", lw=2.4)
    ax.plot([0],[1],"o", mfc="white", mec="#b91c1c", mew=2, ms=8)
    ax.annotate("lubang di (0, 1): limitnya 1", (0,1), textcoords="offset points", xytext=(12,8), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$\\sin x / x$"); ax.set_ylim(-0.4, 1.2)
    ax.set_title("Grafik sin x / x mendekati 1 dari kedua sisi saat x menuju 0")
    ax.grid(alpha=0.25)
    fig.savefig(out/"limit-trig-sinx-per-x.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
