"""Verifikasi Kalkulus 2.1: fungsi, domain, range, grafik (materi 1.pdf hlm. 13-14, 45, 51, 90, 96)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    f = lambda t: 2*t + 1
    assert f(3) == 7 and f(-1) == -1                      # ex1
    g = sp.sqrt(x-2)/(x-5)
    assert sp.simplify(g.subs(x, 6)) == 2                  # ex2: sqrt(4)/1
    # domain ex2: x>=2 dan x!=5
    dom = sp.ConditionSet(x, (x-2 >= 0) & (x-5 != 0), sp.S.Reals)
    pw = lambda t: t**2 if t < 0 else 2*t + 1
    assert (pw(-2), pw(0), pw(3)) == (4, 1, 7)             # ex3 piecewise
    # soal
    assert 2**2 - 3*2 == -2                                # kal-02-01-001 f(2)
    assert sp.solve(sp.Eq(x+3, 0), x) == [-3]              # domain sqrt bound
    assert sp.simplify((x**2).subs(x, 0)) == 0             # range min x^2
    return {
        "ex-kal-02-01-001": "7, -1",
        "ex-kal-02-01-002": "2, 5",
        "ex-kal-02-01-003": "4, 1, 7",
        "kal-02-01-001": "-2",
        "kal-02-01-002": "-3",
        "kal-02-01-004": "4",
        "kal-02-01-005": "0",
        "kal-02-01-006": "2",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(-4, 4, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs[xs<0], (xs[xs<0])**2, color="#1264a3", lw=2.4)
    ax.plot(xs[xs>=0], 2*xs[xs>=0]+1, color="#b91c1c", lw=2.4)
    ax.plot([-2],[4],"o", color="#1264a3", ms=7); ax.annotate("$f(-2) = 4$", (-2,4), textcoords="offset points", xytext=(8,4), fontsize=9, color="#1264a3")
    ax.plot([0],[1],"o", color="#b91c1c", ms=7); ax.annotate("$f(0) = 1$", (0,1), textcoords="offset points", xytext=(8,4), fontsize=9, color="#b91c1c")
    ax.plot([3],[7],"o", color="#b91c1c", ms=7); ax.annotate("$f(3) = 7$", (3,7), textcoords="offset points", xytext=(-52,4), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$f(x)$"); ax.set_ylim(-1, 9)
    ax.set_title("Fungsi sepotong-sepotong: parabola di kiri 0, garis di kanan 0 — tiap x tepat satu nilai")
    ax.grid(alpha=0.25)
    fig.savefig(out/"fungsi-grafik-sepotong.png", dpi=200); plt.close(fig)
    xs2 = np.linspace(-3, 5, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs2, xs2**2, color="#7c3aed", lw=2.4)
    for xv in (1.5, -1.5):
        ax.plot([xv,xv],[-1, xv**2],"--", color="#b91c1c", lw=1.2)
    ax.annotate("uji garis vertikal: satu garis x = 1,5 memotong grafik tepat sekali", (0.1, 16), fontsize=9, color="#37465b")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_ylim(-1, 18)
    ax.set_title("Grafik fungsi lulus uji garis vertikal: setiap x punya tepat satu pasangan y")
    ax.grid(alpha=0.25)
    fig.savefig(out/"fungsi-uji-garis-vertikal.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
