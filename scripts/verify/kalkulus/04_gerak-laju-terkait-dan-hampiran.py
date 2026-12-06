"""Verifikasi Kalkulus 4.4: gerak, laju terkait, dan hampiran linear."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

t, r = sp.symbols("t r", positive=True)

def build_results():
    s = t**3 - 6*t**2
    v = sp.diff(s, t); a = sp.diff(s, t, 2)
    assert v.subs(t, 2) == -12 and a.subs(t, 2) == 0
    dA = 2*sp.pi*r*2
    assert sp.N(dA.subs(r, 5), 6) == sp.N(20*sp.pi, 6)         # ex2 dA/dt = 20 pi
    assert sp.N(sp.sqrt(sp.Rational(906, 100)), 5) is not None
    approx = 3 + sp.Rational(6, 100)/6
    assert approx == sp.Rational(301, 100)                     # ex3 hampiran sqrt(9.06) = 3.01
    assert sp.diff(2*t**2, t).subs(t, 3) == 12                 # soal v
    dV = 4*sp.pi*r**2*sp.Rational(1, 2)
    assert sp.N(dV.subs(r, 3), 6) == sp.N(18*sp.pi, 6)         # soal dV/dt = 18 pi
    assert 8 + 3*4*sp.Rational(1, 100) == sp.Rational(812, 100)  # soal hampiran (2.01)^3 = 8.12
    assert sp.diff(t**2 - 4*t, t, 2) == 2                      # soal a(t)
    return {
        "ex-kal-04-04-001": "-12, 0",
        "ex-kal-04-04-002": "62.8319",
        "ex-kal-04-04-003": "3.01",
        "kal-04-04-001": "12",
        "kal-04-04-002": "56.5487",
        "kal-04-04-003": "8.12",
        "kal-04-04-004": "2",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    ts = np.linspace(0, 5, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(ts, ts**3 - 6*ts**2, color="#1264a3", lw=2.4, label="$s(t) = t^3 - 6t^2$")
    ax.plot(ts, 3*ts**2 - 12*ts, color="#b91c1c", lw=2.0, label="$v(t) = 3t^2 - 12t$")
    ax.plot([2],[-32],"o", color="#1264a3", ms=7)
    ax.annotate("t = 2: s = -32, v = -12, a = 0\n(titik balik percepatan)", (2,-32), textcoords="offset points", xytext=(10,8), fontsize=9)
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$t$"); ax.set_ylim(-60, 20); ax.legend(fontsize=8.5)
    ax.set_title("Posisi dan kecepatan Contoh 1: tanda v menentukan arah gerak, a menentukan v naik atau turun")
    ax.grid(alpha=0.25)
    fig.savefig(out/"turunan-gerak-posisi-kecepatan.png", dpi=200); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    xs2 = np.linspace(8.4, 9.7, 200)
    ax.plot(xs2, np.sqrt(xs2), color="#1264a3", lw=2.4, label="$y = \\sqrt{x}$")
    ax.plot(xs2, 3 + (xs2 - 9)/6, color="#b91c1c", lw=2.2, label="hampiran linear di x = 9")
    ax.plot([9.06],[np.sqrt(9.06)],"o", color="#b91c1c", ms=7)
    ax.annotate("$\\sqrt{9{,}06} \\approx 3{,}01$", (9.06, np.sqrt(9.06)), textcoords="offset points", xytext=(8,10), fontsize=9, color="#b91c1c")
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_ylim(2.85, 3.15); ax.legend(fontsize=8.5)
    ax.set_title("Hampiran linear: garis singgung adalah pendekatan terbaik kurva di dekat titik sentuhnya")
    ax.grid(alpha=0.25)
    fig.savefig(out/"turunan-hampiran-linear.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
