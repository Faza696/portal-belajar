"""Verifikasi subbab MSP 3.1-3.2: ukuran pemusatan dan letak (Chapter 3 hlm. 1-20)."""
import json, math
from fractions import Fraction
from pathlib import Path

def fmt(v):
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else str(float(v))
    return f"{v:g}" if isinstance(v, float) else str(v)

def join(*vals):
    return ", ".join(fmt(v) for v in vals)

def position_value(sorted_data, pos):
    # Aturan dosen (hlm. 13): bulat -> nilai itu; x.5 -> rata-rata dua nilai; lain -> bulatkan ke atas/terdekat
    import math as m
    if float(pos).is_integer():
        return Fraction(sorted_data[int(pos)-1])
    if abs(pos - (int(pos)+0.5)) < 1e-9:
        lo = sorted_data[int(pos)-1]; hi = sorted_data[int(pos)]
        return Fraction(lo+hi, 2)
    return Fraction(sorted_data[int(m.floor(pos+0.5))-1])

def verify():
    # Contoh 1: data slide hlm. 5
    d1=[1,2,3,4,5]; d2=[1,2,3,4,10]
    mean1=Fraction(sum(d1),len(d1)); mean2=Fraction(sum(d2),len(d2))
    med2=Fraction(sorted(d2)[2])
    # Contoh 2: harga rumah hlm. 9 (dalam dolar)
    houses=[100000,100000,300000,500000,2000000]
    h_mean=Fraction(sum(houses),len(houses)); h_med=Fraction(sorted(houses)[2]); h_mode=Fraction(100000)
    # Contoh 3: kuartil hlm. 14
    qd=[11,12,13,16,16,17,18,21,22]; n=len(qd)
    q1=position_value(qd, Fraction(n+1,4)); q2=position_value(qd, Fraction(n+1,2)); q3=position_value(qd, Fraction(3*(n+1),4))
    # Soal
    s1=Fraction(sum([2,4,6,8,10]),5)
    s2=Fraction(15+16,2)
    qd2=[5,7,8,10,12,14,15,18,20]; s3=position_value(qd2, Fraction(10,4))
    rg = math.sqrt((1+Fraction(2,10))*(1+Fraction(-1,10)))-1  # placeholder diganti di bawah
    geo = math.sqrt(1.2*0.9)-1
    s6=position_value(qd, Fraction(80*10,100))
    return {
        "ex-msp-03-01-001": join(mean1, mean2, med2),
        "ex-msp-03-01-002": join(h_mean, h_med, h_mode),
        "ex-msp-03-01-003": join(q1, q2, q3),
        "msp-03-01-001": fmt(s1),
        "msp-03-01-002": fmt(s2),
        "msp-03-01-003": fmt(s3),
        "msp-03-01-004": f"{geo:.4f}",
        "msp-03-01-006": fmt(s6),
        "msp-03-01-007": "3",
        "msp-03-01-008": fmt(position_value(qd, Fraction(5*10,10))),
    }

def render_charts():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1,2, figsize=(9,3.6), layout="constrained")
    for ax, data, title in [(axes[0],[1,2,3,4,5],"Tanpa pencilan"),(axes[1],[1,2,3,4,10],"Satu pencilan (10)")]:
        ax.plot(data,[1]*len(data),"o",color="#245ba8",markersize=9)
        m=sum(data)/len(data); med=sorted(data)[len(data)//2]
        ax.axvline(m,color="#b91c1c",ls="--",label=f"Mean = {m:g}")
        ax.axvline(med,color="#15803d",ls=":",lw=2.5,label=f"Median = {med:g}")
        ax.set_yticks([]); ax.set_title(title); ax.legend(fontsize=8); ax.grid(axis="x",alpha=.3)
    fig.suptitle("Mean tertarik pencilan, median bertahan", fontweight="bold")
    fig.savefig(out/"pemusatan-mean-median-pencilan.png", dpi=160); plt.close(fig)
    houses=[100000,100000,300000,500000,2000000]
    fig, ax = plt.subplots(figsize=(8,3.8), layout="constrained")
    ax.plot(houses,[1]*5,"o",color="#245ba8",markersize=10)
    for x in houses: ax.annotate(f"${x:,}",(x,1),textcoords="offset points",xytext=(0,10),ha="center",fontsize=8)
    ax.axvline(600000,color="#b91c1c",ls="--",label="Mean = $600,000")
    ax.axvline(300000,color="#15803d",ls=":",lw=2.5,label="Median = $300,000")
    ax.set_yticks([]); ax.legend(fontsize=9); ax.grid(axis="x",alpha=.3)
    ax.set_title("Harga rumah (hlm. 9): mean, median, modus = $100,000")
    fig.savefig(out/"pemusatan-harga-rumah.png", dpi=160); plt.close(fig)

if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--render-charts",action="store_true"); a=p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts: render_charts()
