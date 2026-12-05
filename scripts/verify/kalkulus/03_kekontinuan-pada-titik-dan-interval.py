"""Verifikasi Kalkulus 3.3: kekontinuan pada titik dan interval (A20-21, A23-24, A54, A76-77, A41-42, A60, A67, A91, A94)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x, k = sp.symbols("x k", real=True)

def build_results():
    assert sp.limit(x**2, x, 1) == 1 == 1**2                                  # ex1 kontinu
    sol = sp.solve(sp.Eq(2*k + 1, 7), k)                                       # ex2: limit kiri di 2 = nilai kanan
    assert sol == [3], sol
    assert sp.limit(k*x + 1, x, 2, dir="-").subs(k, 3) == 7
    f = x**3 + x - 1
    assert f.subs(x, 0) == -1 and f.subs(x, 1) == 1                            # ex3 IVT
    assert sp.limit((x**2 - 9)/(x - 3), x, 3) == 6                             # soal removable
    assert sp.solve(sp.Eq(1, k*1), k) == [1]                                   # soal parameter x^2 vs kx di 1
    g = x**2 - 2
    assert g.subs(x, 1) == -1 and g.subs(x, 2) == 2                            # soal IVT tanda
    return {
        "ex-kal-03-03-001": "1",
        "ex-kal-03-03-002": "3",
        "ex-kal-03-03-003": "-1, 1",
        "kal-03-03-002": "6",
        "kal-03-03-003": "1",
        "kal-03-03-004": "-1, 2",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    fig, axs = plt.subplots(1, 3, figsize=(8.4, 3.675), layout="constrained")
    xs = np.linspace(-1, 2, 300)
    axs[0].plot(xs[xs<1], (xs[xs<1]**2), color="#1264a3", lw=2); axs[0].plot(xs[xs>=1], xs[xs>=1]+2, color="#1264a3", lw=2)
    axs[0].set_title("loncat:\nlimit kiri != kanan", fontsize=9)
    xs2 = np.linspace(0.2, 2.8, 300); xs2 = xs2[np.abs(xs2-1.5)>0.03]
    axs[1].plot(xs2, 1/(xs2-1.5), color="#b91c1c", lw=2); axs[1].set_ylim(-6, 6)
    axs[1].set_title("tak hingga:\nsatu sisi meledak", fontsize=9)
    xs3 = np.linspace(0, 3, 300); xs3 = xs3[np.abs(xs3-1.5)>0.03]
    axs[2].plot(xs3, (xs3**2-2.25)/(xs3-1.5), color="#2e7d32", lw=2)
    axs[2].plot([1.5],[3],"o", mfc="white", mec="#2e7d32", mew=2, ms=7)
    axs[2].set_title("terhapuskan:\nlubang, limit ada", fontsize=9)
    for ax in axs:
        ax.axhline(0, color="#37465b", lw=0.9); ax.axvline(0, color="#37465b", lw=0.9); ax.grid(alpha=0.25)
    fig.savefig(out/"kontinu-tiga-diskontinuitas.png", dpi=200); plt.close(fig)
    xs4 = np.linspace(-0.2, 1.2, 300)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs4, xs4**3 + xs4 - 1, color="#1264a3", lw=2.4)
    ax.axhline(0, color="#b91c1c", lw=1.4)
    ax.plot([0,1],[-1,1],"o", color="#b91c1c", ms=7)
    ax.annotate("$f(0) = -1$", (0,-1), textcoords="offset points", xytext=(8,-14), fontsize=9, color="#b91c1c")
    ax.annotate("$f(1) = 1$", (1,1), textcoords="offset points", xytext=(-48,6), fontsize=9, color="#b91c1c")
    ax.annotate("akar di antara 0 dan 1 (TNP)", (0.28, 0.25), fontsize=9, color="#37465b")
    ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$f(x) = x^3 + x - 1$"); ax.set_ylim(-1.6, 1.6)
    ax.set_title("Teorema Nilai Pertengahan: grafik kontinu tidak bisa melompati sumbu x")
    ax.grid(alpha=0.25)
    fig.savefig(out/"kontinu-tnp-akar.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
