"""Verifikasi Kalkulus 5.2: monoton, kecekungan, titik belok, sketsa — termasuk kubik UTS asli."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    g = x**2 - 4*x
    assert sp.solve(sp.diff(g, x), x) == [2]                              # ex1 titik balik monoton
    f = x**3 - 6*x**2 + 9*x + 5                                            # KUBIK UTS ASLI
    assert sp.simplify(sp.factor(sp.diff(f, x)) - 3*(x - 3)*(x - 1)) == 0
    assert f.subs(x, 1) == 9 and f.subs(x, 3) == 5                         # maks lokal 9, min lokal 5
    assert sp.solve(sp.diff(f, x, 2), x) == [2] and f.subs(x, 2) == 7      # titik belok (2, 7)
    assert f.subs(x, -4) == -191 and f.subs(x, 5) == 25                    # nilai ujung UTS [-4, 5]
    q = x**4 - 6*x**2
    assert sorted(sp.solve(sp.diff(q, x, 2), x)) == [-1, 1]                # ex3 titik belok
    assert sp.solve(sp.diff(f, x, 2), x) == [2]                            # soal titik belok UTS
    return {
        "ex-kal-05-02-001": "2",
        "ex-kal-05-02-002": "9, 5",
        "ex-kal-05-02-003": "-1, 1",
        "kal-05-02-002": "2",
        "kal-05-02-003": "9",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "public/images/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(-1.5, 4.6, 500)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, xs**3 - 6*xs**2 + 9*xs + 5, color="#1264a3", lw=2.4)
    for xx, lab, dy in [(1, "maks lokal (1, 9)", 10), (3, "min lokal (3, 5)", -18), (2, "belok (2, 7)", 12)]:
        ax.plot([xx],[xx**3 - 6*xx**2 + 9*xx + 5],"o", color="#b91c1c", ms=7)
        ax.annotate(lab, (xx, xx**3 - 6*xx**2 + 9*xx + 5), textcoords="offset points", xytext=(-24, dy), fontsize=8.5, color="#b91c1c")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$f(x)$"); ax.set_ylim(-6, 26)
    ax.set_title("Kubik soal UTS asli: naik, turun, naik — cekung ke bawah lalu ke atas, berbelok di x = 2")
    ax.grid(alpha=0.25)
    fig.savefig(out/"aplikasi-sketsa-kubik-uts.png", dpi=200); plt.close(fig)
    fig, axs = plt.subplots(2, 1, figsize=(8.4, 3.675), layout="constrained", sharex=True)
    xs2 = np.linspace(-1, 4, 400)
    axs[0].plot(xs2, 3*xs2**2 - 12*xs2 + 9, color="#1264a3", lw=2.2)
    axs[0].axhline(0, color="#37465b", lw=1)
    axs[0].set_ylabel("$f'(x)$"); axs[0].set_title("Bagan tanda f' (monoton) dan f'' (kecekungan) untuk kubik yang sama", fontsize=10)
    axs[0].grid(alpha=0.25)
    axs[1].plot(xs2, 6*xs2 - 12, color="#b91c1c", lw=2.2)
    axs[1].axhline(0, color="#37465b", lw=1)
    axs[1].set_ylabel("$f''(x)$"); axs[1].set_xlabel("$x$"); axs[1].grid(alpha=0.25)
    fig.savefig(out/"aplikasi-sketsa-bagan-tanda.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
