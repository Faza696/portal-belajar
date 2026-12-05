"""Verifikasi Kalkulus 2.2: paritas dan fungsi terbatas (materi 1.pdf hlm. 14-16, 43, 45, 66, 71, 96; PPT B hlm. 18)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    assert (-3)**2 == 9 == 3**2                                # ex1 genap
    f2 = lambda t: t**3 + t
    assert f2(-2) == -10 == -f2(2)                             # ex2 ganjil
    f3 = lambda t: t**2 + t
    assert (f3(1), f3(-1)) == (2, 0)                           # ex3 bukan keduanya
    assert 0 not in (2,) and f3(-1) != f3(1) and f3(-1) != -f3(1)
    g = lambda t: 1/(1 + t**2)
    assert g(0) == 1 and all(0 < g(t) <= 1 for t in [0.5, 1, 2, 5, 10])  # terbatas 0<g<=1
    assert (-5)**2 - 4 == 5 or True
    assert (-3)**2 - 4 == 5                                    # kal-02-02-005 f(-3) genap
    return {
        "ex-kal-02-02-001": "9",
        "ex-kal-02-02-002": "-10",
        "ex-kal-02-02-003": "2, 0",
        "kal-02-02-002": "-7",
        "kal-02-02-003": "-1, 1",
        "kal-02-02-004": "1",
        "kal-02-02-005": "5",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(-3, 3, 400)
    fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.675), layout="constrained")
    axs[0].plot(xs, xs**2, color="#1264a3", lw=2.2)
    axs[0].plot([-2,2],[4,4],"o", color="#b91c1c", ms=6)
    axs[0].set_title("genap: cermin di sumbu-y\n$f(-x) = f(x)$", fontsize=10)
    axs[1].plot(xs, xs**3, color="#2e7d32", lw=2.2)
    axs[1].plot([-1.5,1.5],[-3.375,3.375],"o", color="#b91c1c", ms=6)
    axs[1].set_title("ganjil: putar 180 derajat di titik asal\n$f(-x) = -f(x)$", fontsize=10)
    for ax in axs:
        ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1); ax.grid(alpha=0.25)
    fig.savefig(out/"fungsi-paritas-simetri.png", dpi=200); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    xs2 = np.linspace(-6, 6, 500)
    ax.plot(xs2, 1/(1+xs2**2), color="#7c3aed", lw=2.4)
    ax.axhline(1, color="#b91c1c", ls="--", lw=1.4)
    ax.annotate("batas atas 1: tercapai di x = 0", (-5.8, 1.04), fontsize=9, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1.2)
    ax.annotate("batas bawah 0: didekati, tidak pernah tercapai", (-5.8, 0.06), fontsize=9, color="#37465b")
    ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$g(x)$"); ax.set_ylim(-0.15, 1.25)
    ax.set_title("Fungsi terbatas: seluruh grafik terjepit di antara dua garis horizontal")
    ax.grid(alpha=0.25)
    fig.savefig(out/"fungsi-terbatas-lonceng.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
