"""Verifikasi Kalkulus 1.2: struktur dan urutan bilangan real (materi 1.pdf hlm. 3-4, 70)."""
import argparse, json, sys
from fractions import Fraction
from pathlib import Path
import sympy as sp

def build_results():
    # contoh mudah: distributif 3(4+5) = 3*4+3*5 = 27
    assert 3*(4+5) == 3*4 + 3*5 == 27
    # contoh sedang: 2x-3<7 -> x<5 ; -3x<=12 -> x>=-4
    x = sp.symbols("x", real=True)
    assert str(sp.solve_univariate_inequality(2*x-3 < 7, x)) == "x < 5"
    assert str(sp.solve_univariate_inequality(-3*x <= 12, x)) == "-4 <= x"
    # contoh ujian: a<b, c<0 -> ac>bc untuk a=2,b=5,c=-3; titik tengah 1/3,1/2 = 5/12
    assert 2*(-3) == -6 and 5*(-3) == -15 and -6 > -15
    mid = (Fraction(1,3) + Fraction(1,2)) / 2
    assert mid == Fraction(5,12)
    results = {
        "ex-kal-01-02-001": "27",
        "ex-kal-01-02-002": "5, -4",
        "ex-kal-01-02-003": "-6, -15, 5/12",
        "kal-01-02-002": "5/12",
        "kal-01-02-003": "-4",
        "kal-01-02-004": "1/2",
        "kal-01-02-006": "2",
    }
    # soal 004: titik tengah 2/5 dan 3/5
    assert (Fraction(2,5) + Fraction(3,5)) / 2 == Fraction(1,2)
    # soal 006: 5-2x>=1 -> x<=2
    assert str(sp.solve_univariate_inequality(5-2*x >= 1, x)) == "x <= 2"
    # soal 003: -2x<8 -> x>-4
    assert str(sp.solve_univariate_inequality(-2*x < 8, x)) == "-4 < x"
    return results

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    # 1: sarang himpunan bilangan N c Z c Q c R
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    boxes = [(0.02,0.08,0.96,0.84,"#e3f2fd","R: bilangan real (termasuk $\\sqrt{2}$, $\\pi$)"),
             (0.06,0.14,0.72,0.66,"#bbdefb","Q: rasional (pecahan p/q, desimal berhenti/berulang)"),
             (0.10,0.20,0.50,0.50,"#90caf9","Z: bulat (..., -2, -1, 0, 1, 2, ...)"),
             (0.14,0.26,0.30,0.34,"#64b5f6","N: asli (1, 2, 3, ...)")]
    for x0,y0,w,h,c,label in boxes:
        ax.add_patch(plt.Rectangle((x0,y0),w,h, facecolor=c, edgecolor="#37465b", lw=1.2))
        ax.text(x0+0.02, y0+h-0.09, label, fontsize=9, va="top")
    ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    ax.set_title("Sarang himpunan bilangan: N bagian dari Z, Z bagian dari Q, Q bagian dari R")
    fig.savefig(out/"bilangan-sarang-himpunan.png", dpi=200); plt.close(fig)
    # 2: membalik tanda saat mengalikan negatif pada garis bilangan
    fig, axes = plt.subplots(2, 1, figsize=(8.4, 3.675), layout="constrained")
    for ax, pts, title in [(axes[0], [(2,"a = 2"),(5,"b = 5")], "Sebelum dikali -3: a < b pada garis bilangan"),
                            (axes[1], [(-6,"ac = -6"),(-15,"bc = -15")], "Sesudah dikali -3: urutan berbalik, bc < ac")]:
        ax.axhline(0, color="#37465b", lw=1.2)
        for v, lab in pts:
            ax.plot([v],[0],"o", color="#b91c1c", ms=8)
            ax.annotate(lab, (v,0), textcoords="offset points", xytext=(0,10), ha="center", fontsize=9)
        ax.set_xlim(-17,7); ax.set_ylim(-0.6,0.9); ax.set_yticks([]); ax.set_title(title, fontsize=10)
        ax.grid(alpha=0.2, axis="x")
    fig.savefig(out/"bilangan-balik-tanda-negatif.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
