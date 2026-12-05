"""Verifikasi Kalkulus 2.4: fungsi trigonometri (PPT C hlm. 7)."""
import argparse, json, sys
from pathlib import Path
import sympy as sp

def build_results():
    s30, c30 = sp.sin(sp.pi/6), sp.cos(sp.pi/6)
    assert sp.simplify(s30**2 + c30**2) == 1                       # ex1 identitas
    assert sp.tan(sp.pi/4) == 1                                   # ex2
    assert abs(float(sp.sin(sp.pi/3)) - 0.8660) < 5e-5              # ex2 sin60
    lhs = sp.sin(2 * sp.pi/6)
    rhs = 2 * s30 * c30
    assert sp.simplify(lhs - rhs) == 0 and abs(float(lhs) - 0.8660) < 5e-5   # ex3 sin2x
    assert sp.simplify(sp.cos(2*sp.pi/6) - (c30**2 - s30**2)) == 0
    assert float(sp.cos(sp.pi/3)) == 0.5                           # ex3 cos60
    # soal
    assert float(sp.sin(sp.pi/6)) == 0.5
    assert sp.cos(0) == 1
    assert sp.sec(sp.pi/3) == 2
    assert abs(0.6**2 + 0.8**2 - 1) < 1e-12                        # sin=0.6 -> cos=0.8 (Q1)
    return {
        "ex-kal-02-04-001": "1",
        "ex-kal-02-04-002": "1, 0.8660",
        "ex-kal-02-04-003": "0.8660, 0.5",
        "kal-02-04-001": "0.5",
        "kal-02-04-002": "1",
        "kal-02-04-004": "2",
        "kal-02-04-005": "360",
        "kal-02-04-006": "0.8",
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    th = np.deg2rad(50)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    circ = plt.Circle((0,0), 1, fill=False, color="#37465b", lw=1.6)
    ax.add_patch(circ)
    ax.plot([0, np.cos(th)],[0, np.sin(th)], color="#1264a3", lw=2.4)
    ax.plot([np.cos(th), np.cos(th)],[0, np.sin(th)],"--", color="#b91c1c", lw=1.6)
    ax.plot([0, np.cos(th)],[0,0], color="#2e7d32", lw=2.6)
    ax.annotate("$\\cos\\theta$", (np.cos(th)/2, -0.14), fontsize=11, color="#2e7d32", ha="center")
    ax.annotate("$\\sin\\theta$", (np.cos(th)+0.04, np.sin(th)/2), fontsize=11, color="#b91c1c")
    ax.annotate("jari-jari 1", (np.cos(th)/2, np.sin(th)/2 + 0.07), fontsize=9, color="#1264a3")
    ax.annotate("$\\theta$", (0.13, 0.05), fontsize=11)
    ax.axhline(0, color="#9aa7b8", lw=0.8); ax.axvline(0, color="#9aa7b8", lw=0.8)
    ax.set_xlim(-1.25, 1.25); ax.set_ylim(-0.35, 1.15); ax.set_aspect("equal")
    ax.set_title("Lingkaran satuan: cos adalah kaki mendatar, sin adalah kaki tegak, hipotenusa selalu 1")
    fig.savefig(out/"trig-lingkaran-satuan.png", dpi=200); plt.close(fig)
    xs = np.linspace(0, 2*np.pi, 500)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.plot(xs, np.sin(xs), color="#1264a3", lw=2.4, label="$\\sin x$")
    ax.plot(xs, np.cos(xs), color="#b91c1c", lw=2.2, label="$\\cos x$")
    ax.axhline(0, color="#37465b", lw=1); ax.axvline(0, color="#37465b", lw=1)
    ax.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi])
    ax.set_xticklabels(["0", "$\\pi/2$", "$\\pi$", "$3\\pi/2$", "$2\\pi$"])
    ax.set_ylim(-1.3, 1.3); ax.legend(fontsize=9)
    ax.set_title("Sinus dan kosinus: gelombang yang sama digeser seperempat periode — periodik 2 pi, terbatas di antara -1 dan 1")
    ax.grid(alpha=0.25)
    fig.savefig(out/"trig-grafik-sincos.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
