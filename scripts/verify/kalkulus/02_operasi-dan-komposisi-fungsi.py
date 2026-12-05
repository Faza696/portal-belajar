"""Verifikasi Kalkulus 2.3: operasi dan komposisi fungsi (materi 1.pdf hlm. 16-18, 45, 64, 71-74, 96)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

x = sp.symbols("x", real=True)

def build_results():
    f = lambda t: 2*t + 1
    g = lambda t: t**2
    assert (f(2) + g(2), f(2) * g(2)) == (9, 20)              # ex1
    assert (f(g(3)), g(f(3))) == (19, 49)                     # ex2: tidak komutatif
    fog = sp.sqrt(x - 3)
    assert sp.simplify(fog.subs(x, 7)) == 2                   # ex3 sqrt komposisi
    # soal
    assert 3*1 - 1**2 == 2                                    # (f-g)(1)
    assert (3*2) + 5 == 11                                    # (f∘g)(2), f=x+5, g=3x
    assert 5000 + 200*10 == 7000                              # model biaya C(10)
    assert (2 + 1)**2 == 9                                    # (f∘g)(2), f=x^2, g=x+1
    return {
        "ex-kal-02-03-001": "9, 20",
        "ex-kal-02-03-002": "19, 49",
        "ex-kal-02-03-003": "2, 3",
        "kal-02-03-001": "2",
        "kal-02-03-002": "11",
        "kal-02-03-003": "1",
        "kal-02-03-005": "7000",
        "kal-02-03-006": "9",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    xs = np.linspace(3, 12, 400)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, np.sqrt(xs-3), color="#1264a3", lw=2.4)
    ax.plot([3],[0],"o", color="#b91c1c", ms=8)
    ax.annotate("domain mulai di x = 3: syarat dari g (pergeseran) dan akar", (3,0), textcoords="offset points", xytext=(10,10), fontsize=9, color="#b91c1c")
    ax.plot([7],[2],"o", color="#2e7d32", ms=8)
    ax.annotate("$(f\\circ g)(7) = 2$", (7,2), textcoords="offset points", xytext=(10,6), fontsize=9, color="#2e7d32")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$(f\\circ g)(x) = \\sqrt{x-3}$")
    ax.set_title("Komposisi akar dari fungsi linear: domainnya irisan syarat kedua fungsi")
    ax.grid(alpha=0.25)
    fig.savefig(out/"fungsi-komposisi-akar.png", dpi=200); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    xs2 = np.linspace(-2.5, 2.5, 400)
    ax.plot(xs2, 2*xs2+1, color="#1264a3", lw=2.2, label="$f(x) = 2x + 1$")
    ax.plot(xs2, xs2**2, color="#2e7d32", lw=2.2, label="$g(x) = x^2$")
    ax.plot(xs2, 2*xs2**2+1, color="#b91c1c", lw=2.4, label="$(f\\circ g)(x) = 2x^2 + 1$")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.legend(fontsize=9)
    ax.set_title("Komposisi membangun fungsi baru: keluaran g menjadi masukan f")
    ax.grid(alpha=0.25)
    fig.savefig(out/"fungsi-komposisi-grafik.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
