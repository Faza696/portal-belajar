"""Verifikasi subbab MSP 3.3-3.5 versi sesi ini: penyebaran dan bentuk (Chapter 3 hlm. 21-40)."""
import json, math, statistics
from fractions import Fraction
from pathlib import Path

def fmt(v):
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else f"{float(v):g}"
    return f"{v:g}" if isinstance(v, float) else str(v)

def verify():
    data = [10,12,14,15,17,18,18,24]
    mean = Fraction(sum(data), len(data))
    ss = sum((Fraction(x)-mean)**2 for x in data)
    var = ss/(len(data)-1)
    sd = math.sqrt(float(var))
    results = {
        # Contoh 1: jangkauan contoh hlm. 22 (13-1) dan IQR contoh hlm. 25 (57-30)
        "ex-msp-03-02-001": f"{13-1}, {57-30}",
        # Contoh 2: data hlm. 29, dihitung ulang persis (jumlah kuadrat simpangan 130)
        "ex-msp-03-02-002": f"{fmt(ss)}, {float(var):.4f}, {sd:.4f}",
        # Contoh 3: CV saham A dan B hlm. 34, z-score SAT hlm. 37
        "ex-msp-03-02-003": f"{fmt(Fraction(5,50)*100)}, {fmt(Fraction(5,100)*100)}, {fmt(Fraction(620-490,100))}",
        "msp-03-02-001": f"{15-3}",
        "msp-03-02-002": f"{57-30}",
        "msp-03-02-003": f"{fmt(Fraction((2-4)**2+(4-4)**2+(6-4)**2, 2))}",
        "msp-03-02-004": "2",
        "msp-03-02-005": f"{fmt(Fraction(5,50)*100)}",
        "msp-03-02-007": f"{fmt(Fraction(190-160,20))}",
        "msp-03-02-008": f"{float(Fraction(ss, len(data))):.4f}",
    }
    # cek silang statistik pustaka
    assert abs(statistics.variance(data) - float(var)) < 1e-12
    assert abs(statistics.pstdev(data)**2 - float(Fraction(ss, len(data)))) < 1e-9
    return results

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)
    # Perbandingan sebaran: tiga kumpulan, mean sama 15.5, sd berbeda (ilustrasi hlm. 30-31)
    sets = {"A: rapat (S kecil)": [14,15,15,16,16,17], "B: sedang": [12,14,15,16,17,19], "C: menyebar (S besar)": [11,12,15,16,20,21]}
    fig, axes = plt.subplots(1,3, figsize=(9,3.4), layout="constrained", sharex=True)
    for ax,(label,vals) in zip(axes, sets.items()):
        ax.plot(vals,[1]*len(vals),"o",color="#245ba8",markersize=8)
        ax.axvline(statistics.mean(vals),color="#b91c1c",ls="--")
        ax.set_yticks([]); ax.set_title(f"{label}\nS = {statistics.stdev(vals):.3f}", fontsize=9); ax.grid(axis="x",alpha=.3)
    fig.suptitle("Mean sama, simpangan baku berbeda", fontweight="bold")
    fig.savefig(out/"penyebaran-banding-sd.png", dpi=160); plt.close(fig)
    # Diagram IQR contoh hlm. 25
    fig, ax = plt.subplots(figsize=(8,3.2), layout="constrained")
    ax.bxp([{"label":"Data contoh","whislo":12,"q1":30,"med":45,"q3":57,"whishi":70,"fliers":[]}], vert=False, patch_artist=True)
    ax.set_xlabel("Nilai"); ax.grid(axis="x",alpha=.3)
    ax.set_title("Ringkasan lima angka contoh hlm. 25: IQR = 57 - 30 = 27")
    fig.savefig(out/"penyebaran-iqr-boxplot.png", dpi=160); plt.close(fig)

if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--render-charts",action="store_true"); a=p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts: render_charts()
