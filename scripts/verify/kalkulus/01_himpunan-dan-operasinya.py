"""Verifikasi Kalkulus 1.1: himpunan dan operasinya (materi 1.pdf hlm. 1-2).

Semua operasi himpunan dihitung ulang dengan set Python dan asas
inklusi-eksklusi diperiksa secara aritmetika eksak.
"""
import argparse, json, sys
from pathlib import Path

def build_results():
    A = {1,2,3,4,5}; B = {4,5,6,7}; S = set(range(1,9))
    assert A | B == {1,2,3,4,5,6,7} and A & B == {4,5}
    assert A - B == {1,2,3} and B - A == {6,7}
    assert A ^ B == {1,2,3,6,7} and S - A == {6,7,8}
    # inklusi-eksklusi contoh ujian: 40 siswa, 25 matematika, 20 fisika, 12 keduanya
    union = 25 + 20 - 12
    assert union == 33 and 40 - union == 7
    results = {
        "ex-kal-01-01-001": f"{len(A|B)}, {len(A&B)}",
        "ex-kal-01-01-002": f"{len(A-B)}, {len(B-A)}, {len(A^B)}, {len(S-A)}",
        "ex-kal-01-01-003": f"{2**3}, {union}, {40-union}",
        "kal-01-01-001": f"{len({2,4,6,8} & {4,8,12})}",
        "kal-01-01-002": f"{2**4}",
        "kal-01-01-004": f"{5+4-2}",
        "kal-01-01-005": f"{len(set(range(1,11)) - {2,4,6,8,10})}",
        "kal-01-01-006": f"{len({1,2,3,4} ^ {3,4,5})}",
    }
    return results

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/kalkulus"
    out.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.675), layout="constrained")
    for ax, mode, title in [(axes[0], "union", "Gabungan A dan B"), (axes[1], "inter", "Irisan A dan B")]:
        if mode == "union":
            ax.add_patch(Circle((0.42,0.5),0.34, color="#1264a3", alpha=0.45))
            ax.add_patch(Circle((0.62,0.5),0.34, color="#b91c1c", alpha=0.45))
        else:
            ax.add_patch(Circle((0.42,0.5),0.34, facecolor="none", edgecolor="#1264a3", lw=2))
            ax.add_patch(Circle((0.62,0.5),0.34, facecolor="none", edgecolor="#b91c1c", lw=2))
            # irisan: arsir dengan lingkaran kecil pendekatan lens
            ax.add_patch(Circle((0.52,0.5),0.20, color="#7c3aed", alpha=0.45))
        ax.text(0.30,0.52,"A\n1,2,3",ha="center",fontsize=9)
        ax.text(0.52,0.52,"4,5",ha="center",fontsize=9, fontweight="bold")
        ax.text(0.74,0.52,"B\n6,7",ha="center",fontsize=9)
        ax.set_xlim(0,1.04); ax.set_ylim(0.08,0.92); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title)
    fig.savefig(out/"himpunan-venn-gabungan-irisan.png", dpi=200); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8.4, 3.675), layout="constrained")
    ax.add_patch(plt.Rectangle((0.03,0.12),0.94,0.76, facecolor="none", edgecolor="#37465b", lw=2))
    ax.add_patch(Circle((0.40,0.5),0.30, color="#1264a3", alpha=0.40))
    ax.add_patch(Circle((0.62,0.5),0.30, facecolor="none", edgecolor="#b91c1c", lw=2))
    ax.text(0.40,0.5,"A",ha="center",fontsize=13, fontweight="bold")
    ax.text(0.86,0.80,"S",fontsize=11, fontweight="bold")
    ax.text(0.86,0.30,"8",fontsize=11)
    ax.text(0.10,0.80,"6, 7 di luar A",fontsize=9)
    ax.set_xlim(0,1); ax.set_ylim(0,1); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("Komplemen A terhadap semesta S = {1,...,8}: A' = {6, 7, 8}")
    fig.savefig(out/"himpunan-venn-komplemen.png", dpi=200); plt.close(fig)
    print(f"charts written to {out}", file=sys.stderr)

def main():
    p = argparse.ArgumentParser(); p.add_argument("--render-charts", action="store_true"); a = p.parse_args()
    if a.render_charts: render_charts()
    print(json.dumps(build_results()))

if __name__ == "__main__":
    main()
