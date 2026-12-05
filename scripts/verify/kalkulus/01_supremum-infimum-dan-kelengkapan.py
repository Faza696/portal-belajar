"""Verifikasi Kalkulus 1.3: batas, supremum, infimum, kelengkapan (materi 1.pdf hlm. 4-6, 11-12, 64-65, 70)."""
import argparse, json, sys
from fractions import Fraction
from pathlib import Path
import sympy as sp

def build_results():
    # mudah: S={1,2,3,4,5} sup=5 (maksimum), inf=1 (minimum)
    S = {1,2,3,4,5}
    assert max(S) == 5 and min(S) == 1
    # sedang: (0,2): sup 2 bukan anggota, inf 0 bukan anggota; {1/n}: sup 1 anggota, inf 0 bukan
    vals = [Fraction(1,n) for n in range(1, 10000)]
    assert max(vals) == 1 and min(vals) > 0  # inf 0 tidak pernah dicapai
    # ujian: sup {x>0: x^2<2} = sqrt(2)
    r = sp.sqrt(2)
    assert abs(float(r) - 1.41421356) < 1e-8
    # latihan dosen pola: {(n+1)/n}: sup 2 (n=1), inf 1 tidak dicapai
    seq = [Fraction(n+1, n) for n in range(1, 10000)]
    assert max(seq) == 2 and min(seq) > 1
    results = {
        "ex-kal-01-03-001": "5, 1",
        "ex-kal-01-03-002": "2, 0, 1, 0",
        "ex-kal-01-03-003": "1.4142",
        "kal-01-03-001": "9",
        "kal-01-03-002": "0",
        "kal-01-03-004": "1",
        "kal-01-03-005": "1",
    }
    return results

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    # 1: interval (0,2) pada garis bilangan: sup 2 dan inf 0 lingkaran kosong
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot([0,2],[0,0], color="#1264a3", lw=6, solid_capstyle="butt")
    for v, lab, dy in [(0,"inf = 0\n(bukan anggota)", -52),(2,"sup = 2\n(bukan anggota)", 14)]:
        ax.plot([v],[0],"o", ms=13, mfc="white", mec="#b91c1c", mew=2)
        ax.annotate(lab, (v,0), textcoords="offset points", xytext=(0,dy), ha="center", fontsize=9, color="#b91c1c")
    ax.plot([1],[0],"o", color="#1264a3", ms=7)
    ax.annotate("anggota interval, mis. 1", (1,0), textcoords="offset points", xytext=(0,14), ha="center", fontsize=9)
    ax.set_xlim(-0.6,2.6); ax.set_ylim(-0.7,0.7); ax.set_yticks([])
    ax.set_title("Himpunan (0, 2): batas atas terkecil 2 dan batas bawah terbesar 0, keduanya di luar himpunan")
    ax.grid(alpha=0.2, axis="x")
    fig.savefig(out/"supremum-interval-terbuka.png", dpi=200); plt.close(fig)
    # 2: titik 1/n mendekati inf 0 dan (n+1)/n mendekati inf 1
    fig, axes = plt.subplots(2, 1, figsize=(8.4, 3.675), layout="constrained")
    n = np.arange(1, 21)
    axes[0].plot(n, 1/n, "o-", color="#1264a3", ms=4)
    axes[0].axhline(0, color="#b91c1c", ls="--", lw=1.4)
    axes[0].annotate("inf = 0 (tidak pernah dicapai)", (12, 0.02), color="#b91c1c", fontsize=9)
    axes[0].set_ylabel("$1/n$"); axes[0].grid(alpha=0.25)
    axes[0].set_title("Dua barisan batas: anggota himpunan mendekati infimum tanpa pernah menyentuhnya")
    axes[1].plot(n, (n+1)/n, "o-", color="#2e7d32", ms=4)
    axes[1].axhline(1, color="#b91c1c", ls="--", lw=1.4)
    axes[1].annotate("inf = 1 (tidak pernah dicapai); sup = 2 pada n = 1", (8, 1.06), color="#37465b", fontsize=9)
    axes[1].set_ylabel("$(n+1)/n$"); axes[1].set_xlabel("$n$"); axes[1].grid(alpha=0.25)
    fig.savefig(out/"supremum-barisan-batas.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
