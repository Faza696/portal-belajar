"""Verifikasi Kalkulus 8.3: eksponensial natural dan limit bentuk e (Batch 7)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)
n = sp.symbols("n", positive=True)

def build_results():
    # ex1: d/dx e^(3x) at 0 = 3
    assert sp.diff(sp.exp(3*x), x).subs(x, 0) == 3
    # ex2: lim_{x->0} (1+x)^(1/x) = e
    assert sp.limit((1 + x)**(1/x), x, 0) == sp.E
    assert abs(float(sp.E) - 2.7183) < 5e-5
    # ex3: lim_{x->inf} (1 + 2/x)^x = e^2
    assert sp.limit((1 + 2/x)**x, x, sp.oo) == sp.exp(2)
    assert abs(float(sp.exp(2)) - 7.3891) < 5e-5
    # soal: lim (1 + 1/n)^(2n) = e^2 juga (pola)
    assert sp.limit((1 + 1/n)**(2*n), n, sp.oo) == sp.exp(2)
    # soal: d/dx e^(x^2) at 1 = 2e
    assert abs(float(sp.diff(sp.exp(x**2), x).subs(x, 1)) - 5.4366) < 5e-5
    return {
        "ex-kal-08-03-001": "3",
        "ex-kal-08-03-002": "2.7183",
        "ex-kal-08-03-003": "7.3891",
        "kal-08-03-002": "7.3891",
        "kal-08-03-004": "5.4366",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(0.02, 1.2, 300)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, (1 + xs)**(1/xs), color="#1264a3", lw=2.4, label="$(1 + x)^{1/x}$")
    ax.axhline(np.e, color="#b91c1c", lw=1.6, ls="--", label="$e \\approx 2{,}7183$")
    ax.annotate("menuju e saat x menuju 0", (0.55, 2.62), fontsize=9.5, color="#b91c1c")
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_ylim(2.2, 3.1); ax.legend(fontsize=9)
    ax.set_title("Contoh 2: limit bentuk e — (1 + x)^(1/x) merayap menuju e, bukan menuju 1")
    ax.grid(alpha=0.25)
    fig.savefig(out/"eksponensial-limit-e.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
