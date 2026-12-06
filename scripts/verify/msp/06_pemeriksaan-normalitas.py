"""Verifikasi subbab MSP 6.2: Pemeriksaan Normalitas (QQ-Plot).

Sumber: Chapter 6.pdf hlm. 28-33 (Levine 5e) + blueprint §4 I.5.
Data contoh dibangun deterministik dari kuantil teoretis (tanpa acak):
normal (mu=60, sigma=15), eksponensial (right-skewed), cerminannya
(left-skewed), dan seragam (rectangular) — sesuai pola deck hlm. 32-33.
Kuantil normal dihitung dengan scipy.stats.norm.ppf.
"""
import json
from pathlib import Path

import numpy as np
from scipy.stats import norm

N = 20


def f4(x):
    return f"{float(x):.4f}"


def samples():
    p = (np.arange(1, N + 1) - 0.5) / N
    z = norm.ppf(p)
    normal = 60 + 15 * z
    right = -np.log(1 - p) * 30        # eksponensial rata-rata 30
    left = 120 - right[::-1]           # cermin terurut naik: left-skewed
    rect = 10 + 40 * p                 # seragam 10..50 (rectangular)
    return z, normal, right, left, rect


def verify():
    z, normal, right, left, rect = samples()
    r_normal = np.corrcoef(z, normal)[0, 1]
    r_right = np.corrcoef(z, right)[0, 1]
    r_left = np.corrcoef(z, left)[0, 1]
    r_rect = np.corrcoef(z, rect)[0, 1]
    q1, q3 = np.percentile(normal, [25, 75])
    iqr_ratio = (q3 - q1) / normal.std(ddof=1)
    range_ratio = (normal.max() - normal.min()) / normal.std(ddof=1)
    prop_1sd = np.mean(np.abs(normal - 60) <= 15)
    # Teori: IQR normal = 2*Phi^-1(0,75) = 1,349 sigma (deck membulatkan 1,33)
    iqr_teori = 2 * norm.ppf(0.75)
    return {
        "ex-msp-06-02-001": f4(r_normal),
        "ex-msp-06-02-002": f4(r_right),
        "ex-msp-06-02-003": f4(r_left),
        "ex-msp-06-02-004": f"{f4(iqr_ratio)}, {f4(range_ratio)}",
        "ex-msp-06-02-006": f"{f4(prop_1sd)}, {f4(iqr_teori)}",
        "msp-06-02-003": f4(r_normal),
        "msp-06-02-005": f4(iqr_teori),
        "_r_rect": f4(r_rect),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)
    z, normal, right, left, rect = samples()

    # PNG 1: tiga pola utama (hlm. 32-33)
    fig, axes = plt.subplots(1, 3, figsize=(12, 4), layout="constrained")
    for ax, data, title, c in [
        (axes[0], normal, "Normal: lurus (hlm. 32)", "#2563eb"),
        (axes[1], right, "Right-skewed (hlm. 33)", "#dc2626"),
        (axes[2], left, "Left-skewed (hlm. 33)", "#f59e0b"),
    ]:
        ax.scatter(z, data, color=c)
        coef = np.polyfit(z, data, 1)
        ax.plot(z, np.polyval(coef, z), color="gray", ls="--")
        ax.set_title(title)
        ax.set_xlabel("Kuantil normal baku (Z)")
        ax.set_ylabel("Data terurut (X)")
    fig.savefig(out / "qq-plot-tiga-pola.png", dpi=160)
    plt.close(fig)

    # PNG 2: rectangular vs normal (hlm. 33)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    for ax, data, title, c in [
        (axes[0], normal, "Normal: lurus", "#2563eb"),
        (axes[1], rect, "Rectangular (seragam): melengkung S (hlm. 33)", "#7c3aed"),
    ]:
        ax.scatter(z, data, color=c)
        coef = np.polyfit(z, data, 1)
        ax.plot(z, np.polyval(coef, z), color="gray", ls="--")
        ax.set_title(title)
        ax.set_xlabel("Kuantil normal baku (Z)")
        ax.set_ylabel("Data terurut (X)")
    fig.savefig(out / "qq-plot-rectangular.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
