"""Verification and editorial chart generation for MSP 8.4.

Selang kepercayaan proporsi satu populasi (penentuan ukuran
sampel dipindah ke 8.5 pada batch B-12; kunci dan grafiknya
kini di 08_penentuan-ukuran-sampel.py), following
Chapter 7 (1)_merged.pdf hlm. 59-63 /
Chapter08.ppt slide 22-26 and Pendugaan parameter.ppt slide 11-15:
- CI for a population proportion pi: p +- Z * sqrt(p(1-p)/n),
  normal approximation for large samples, SE estimated from
  sample data (hlm. 59-61; IRA n=100, p=0.25, 95% CI
  (0.1651, 0.3349) hlm. 62-63; Coca Cola n=40,000, 55%/45%,
  margin 0.004875, Pendugaan parameter.ppt slide 14-15).
Critical values cross-checked against the lecturer table
(90% 1.645, 95% 1.96) and scipy.
Excel equivalents (book is Excel-based; extracts do not print
the formulas): NORM.S.INV(1-a/2), SQRT.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def z_crit(conf: float) -> float:
    return float(stats.norm.ppf(1.0 - (1.0 - conf) / 2.0))


def ci_prop(p: float, n: int, conf: float = 0.95) -> dict[str, Any]:
    z = z_crit(conf)
    se = math.sqrt(p * (1.0 - p) / n)
    margin = z * se
    return {
        "p": float(p), "n": float(n), "conf": float(conf),
        "crit": float(z), "se": float(se), "margin": float(margin),
        "lo": float(p - margin), "hi": float(p + margin),
        "width": float(2.0 * margin),
        "np": float(n * p), "nq": float(n * (1.0 - p)),
    }


# Lecturer anchors.
TABLE_Z90, TABLE_Z95 = 1.645, 1.96
IRA_LO, IRA_HI = 0.1651, 0.3349
COCA_MARGIN = 0.004875
COCA55_LO, COCA55_HI = 0.545125, 0.554875
COCA45_LO, COCA45_HI = 0.445125, 0.454875


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # Critical-value table cross-checks.
    assert abs(z_crit(0.90) - TABLE_Z90) < 5e-4
    assert abs(z_crit(0.95) - TABLE_Z95) < 5e-4

    # Contoh 1 (mudah, Adaptasi): n=400, 120 sukses -> p=0.30, 95%.
    # SE=0.0229, margin=0.0449, CI (0.2551, 0.3449). Hasil: batas bawah.
    ex1 = ci_prop(120 / 400, 400, 0.95)
    assert ex1["np"] >= 5 and ex1["nq"] >= 5
    results["ex-msp-08-04-001"] = f"{ex1['lo']:.4f}"

    # Contoh 2 (sedang, Sumber IRA hlm. 62-63). Hasil: batas bawah.
    ex2 = ci_prop(25 / 100, 100, 0.95)
    assert abs(ex2["lo"] - IRA_LO) < 5e-5
    assert abs(ex2["hi"] - IRA_HI) < 5e-5
    assert ex2["np"] >= 5 and ex2["nq"] >= 5
    results["ex-msp-08-04-002"] = f"{ex2['lo']:.4f}"
    # Coca Cola check (Pendugaan parameter.ppt slide 14-15), 95%.
    coca55 = ci_prop(0.55, 40000, 0.95)
    coca45 = ci_prop(0.45, 40000, 0.95)
    assert abs(coca55["margin"] - COCA_MARGIN) < 5e-7
    assert abs(coca55["lo"] - COCA55_LO) < 5e-7
    assert abs(coca55["hi"] - COCA55_HI) < 5e-7
    assert abs(coca45["lo"] - COCA45_LO) < 5e-7
    assert abs(coca45["hi"] - COCA45_HI) < 5e-7
    # Same SE by symmetry p(1-p); complementary intervals sum to 1.
    assert abs(coca55["se"] - coca45["se"]) < 1e-12
    assert abs(coca55["lo"] + coca45["hi"] - 1.0) < 1e-12

    # Contoh 3 (ujian, Adaptasi QC e-commerce): n=600, 54 cacat -> p=0.09, 95%.
    # SE=0.0117, margin=0.0229, CI (0.0671, 0.1129). Hasil: batas atas.
    ex3_qc = ci_prop(54 / 600, 600, 0.95)
    assert ex3_qc["np"] >= 5 and ex3_qc["nq"] >= 5
    results["ex-msp-08-04-003"] = f"{ex3_qc['hi']:.4f}"

    # Bagian II (survei kepuasan): n=800, 520 puas -> p=0.65, 95%.
    b2 = ci_prop(520 / 800, 800, 0.95)
    assert b2["np"] >= 5 and b2["nq"] >= 5
    results["ex-msp-08-04-005"] = f"{b2['margin']:.4f}, {b2['lo']:.4f}, {b2['hi']:.4f}"

    # Soal 003 (isian t2, lama 08-02-003): batas atas SK proporsi n=250, p=0.40, 95%.
    q3 = ci_prop(0.40, 250, 0.95)
    results["msp-08-04-003"] = f"{q3['hi']:.4f}"

    # Soal 004 (pg t2): batas bawah SK proporsi QC n=600, p=0.09, 95% -> 0.0671.
    results["msp-08-04-004"] = f"{ex3_qc['lo']:.4f}"

    # Soal 005 (isian t3): margin Coca Cola n=40000, p=0.55, 95% -> 0.0049.
    results["msp-08-04-005"] = f"{coca55['margin']:.4f}"

    return {
        "verify_map": results,
        "details": {
            "z_table": {"z90": z_crit(0.90), "z95": z_crit(0.95)},
            "ex1_mudah_prop": ex1,
            "ex2_ira": ex2, "coca55": coca55, "coca45": coca45,
            "ex3_qc": ex3_qc, "b2_survei": b2,
            "q3": q3,
        },
    }


def _fmt(v: float, nd: int = 2) -> str:
    return f"{v:.{nd}f}".replace(".", "{,}")


def _plain(v: float, nd: int = 2) -> str:
    return f"{v:.{nd}f}".replace(".", ",")


def render_charts(details: dict[str, Any]) -> None:
    root = Path(__file__).resolve().parents[3]
    out_dir = root / "content" / "statistika" / "aset-berbayar" / "msp"
    out_dir.mkdir(parents=True, exist_ok=True)

    paper = "#faf8f4"
    ink = "#1e293b"
    emerald = "#0f766e"
    crimson = "#be123c"
    blue = "#2563eb"
    amber = "#b45309"

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": ink,
        "axes.linewidth": 0.9,
    })

    ex2 = details["ex2_ira"]
    coca = details["coca55"]

    # ------------------------------------------------------------------
    # Chart 1: sebaran penarikan p (kiri) + selang IRA vs Coca Cola (kanan)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6), facecolor=paper,
                                   constrained_layout=True)
    for ax in (ax1, ax2):
        ax.set_facecolor(paper)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    p0, se0 = ex2["p"], ex2["se"]
    xs = np.linspace(p0 - 3.5 * se0, p0 + 3.5 * se0, 600)
    pdf = stats.norm.pdf(xs, loc=p0, scale=se0)
    lo, hi = ex2["lo"], ex2["hi"]
    ax1.plot(xs, pdf, color=ink, lw=1.8)
    ax1.fill_between(xs, pdf, where=(xs <= lo), color=crimson, alpha=0.35)
    ax1.fill_between(xs, pdf, where=(xs >= hi), color=crimson, alpha=0.35)
    ax1.fill_between(xs, pdf, where=(xs > lo) & (xs < hi), color=emerald, alpha=0.18)
    for xv, lab in [(lo, _plain(lo, 4)), (hi, _plain(hi, 4))]:
        ax1.plot([xv, xv], [0, stats.norm.pdf(xv, loc=p0, scale=se0)], color=ink, lw=1.1)
        ax1.text(xv, stats.norm.pdf(xv, loc=p0, scale=se0) + 0.35, lab,
                 ha="center", va="bottom", fontsize=8, color=ink)
    ax1.axvline(p0, color=ink, lw=1.1, ls="--")
    ax1.text(p0, stats.norm.pdf(p0, loc=p0, scale=se0) * 0.55,
             f"$p = {_fmt(p0, 2)}$", ha="center", fontsize=8, color=ink)
    ax1.text(p0 - 2.9 * se0, 1.1, "$\\alpha/2 = 0{,}025$", ha="center", fontsize=8, color=ink)
    ax1.text(p0 + 2.9 * se0, 1.1, "$\\alpha/2 = 0{,}025$", ha="center", fontsize=8, color=ink)
    ax1.set_xlabel("Proporsi sampel $p$", color=ink)
    ax1.set_ylabel("Kepadatan", color=ink)
    ax1.set_title("Sebaran $p$ (IRA, $n = 100$): SK 95%", fontsize=10,
                  fontweight="bold", color=ink)

    rows = [(ex2, "IRA ($n = 100$)", crimson), (coca, "Coca Cola ($n = 40.000$)", blue)]
    for i, (d, lab, col) in enumerate(rows):
        y = 1 - i
        ax2.plot([d["lo"], d["hi"]], [y, y], color=col, lw=3)
        ax2.scatter([d["lo"], d["p"], d["hi"]], [y, y, y], color=[col, ink, col], s=55, zorder=5)
        nd = 4 if i == 0 else 6
        if i == 0:
            ax2.text(d["lo"], y + 0.13, _plain(d["lo"], nd), ha="center", va="bottom", fontsize=7.8, color=ink)
            ax2.text(d["hi"], y + 0.13, _plain(d["hi"], nd), ha="center", va="bottom", fontsize=7.8, color=ink)
        else:
            # Interval Coca Cola sangat sempit: label digeser keluar agar tidak bertabrakan.
            ax2.text(d["lo"] - 0.004, y + 0.13, _plain(d["lo"], nd), ha="right", va="bottom", fontsize=7.8, color=ink)
            ax2.text(d["hi"] + 0.004, y + 0.13, _plain(d["hi"], nd), ha="left", va="bottom", fontsize=7.8, color=ink)
        ax2.text(d["p"], y - 0.16, lab, ha="center", va="top", fontsize=8.5, color=ink)
    ax2.set_yticks([])
    ax2.set_ylim(-0.7, 1.7)
    ax2.set_xlabel("Proporsi populasi $\\pi$", color=ink)
    ax2.set_title("Sampel Besar, Selang Jauh Lebih Sempit", fontsize=10, fontweight="bold", color=ink)
    fig.suptitle("Selang Kepercayaan Proporsi: $p \\pm Z\\sqrt{p(1-p)/n}$ dengan Aproksimasi Normal\n"
                 f"IRA 95%: ({_plain(lo, 4)}; {_plain(hi, 4)}); Coca Cola 95%: ({_plain(coca['lo'], 6)}; {_plain(coca['hi'], 6)})",
                 fontsize=10, fontweight="bold", color=ink)
    fig.savefig(out_dir / "selang-proporsi-ira-kurva.png", dpi=160, facecolor=paper)
    plt.close(fig)



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 8.4 proportion intervals and render chart.")
    parser.add_argument("--render-charts", action="store_true")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    out = verify()
    if args.details:
        print(json.dumps(out, indent=2))
    else:
        print(json.dumps(out["verify_map"]))
    if args.render_charts:
        render_charts(out["details"])
