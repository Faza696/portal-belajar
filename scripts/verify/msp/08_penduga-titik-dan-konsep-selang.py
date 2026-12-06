"""Verification and editorial chart generation for MSP 8.1.

Penduga titik, penduga selang, rumus umum selang kepercayaan, dan
tafsir frekuensi jangka panjang tingkat kepercayaan, following
Chapter 7 (1)_merged.pdf hlm. 38-45 / Chapter08.ppt slide 1-8 and
Pendugaan parameter.ppt slide 1-5:
- Point estimate vs interval estimate; general formula
  Point Estimate +- (Critical Value)(Standard Error) (hlm. 41-43).
- Confidence level (1-alpha) with long-run relative-frequency
  interpretation; a specific interval either contains mu or not
  (hlm. 44-45).
- Common critical values (hlm. 48): 90% 1.645, 95% 1.96, 99% 2.58.
- Width trade-offs on the circuits data (hlm. 49-51): widths at
  90/95/99% and the 1/sqrt(n) law (n 11 -> 44 halves the width).
Split from the former combined 8.1-8.3 script in batch B-11.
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


def interval_from_se(center: float, se: float, conf: float) -> dict[str, Any]:
    crit = z_crit(conf)
    margin = crit * se
    return {
        "center": float(center), "se": float(se), "conf": float(conf),
        "crit": float(crit), "margin": float(margin),
        "lo": float(center - margin), "hi": float(center + margin),
        "width": float(2.0 * margin),
    }


def ci_z(xbar: float, sigma: float, n: int, conf: float = 0.95) -> dict[str, Any]:
    se = sigma / float(np.sqrt(n))
    out = interval_from_se(xbar, se, conf)
    out.update({"xbar": float(xbar), "sigma": float(sigma), "n": float(n)})
    return out


# Lecturer table anchors (hlm. 48 / hlm. 51).
CIRCUITS_LO, CIRCUITS_HI, CIRCUITS_MARGIN = 1.9932, 2.4068, 0.2068


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # Critical-value table cross-checks (hlm. 48).
    z90, z95, z99 = z_crit(0.90), z_crit(0.95), z_crit(0.99)
    assert abs(z90 - 1.645) < 5e-4
    assert abs(z95 - 1.96) < 5e-4
    assert abs(z99 - 2.58) < 5e-3

    # Contoh 1 (mudah): circuits data at 90% from xbar and SE.
    # xbar=2.20, SE=0.35/sqrt(11)=0.1055, crit 1.645 -> margin 0.1736.
    ex1 = ci_z(2.20, 0.35, 11, 0.90)
    results["ex-msp-08-01-001"] = f"{ex1['margin']:.4f}"

    # Contoh 2 (sedang): widths of the circuits interval at 90/95/99%.
    ex2_90 = ci_z(2.20, 0.35, 11, 0.90)
    ex2_95 = ci_z(2.20, 0.35, 11, 0.95)
    ex2_99 = ci_z(2.20, 0.35, 11, 0.99)
    assert abs(ex2_95["lo"] - CIRCUITS_LO) < 5e-5
    assert abs(ex2_95["hi"] - CIRCUITS_HI) < 5e-5
    assert abs(ex2_95["margin"] - CIRCUITS_MARGIN) < 5e-5
    assert ex2_90["width"] < ex2_95["width"] < ex2_99["width"]
    results["ex-msp-08-01-002"] = (
        f"{ex2_90['width']:.4f}, {ex2_95['width']:.4f}, {ex2_99['width']:.4f}"
    )

    # Contoh 3 (ujian): quadrupling n (11 -> 44) halves the width.
    ex3 = ci_z(2.20, 0.35, 44, 0.95)
    assert abs(ex3["width"] - ex2_95["width"] / 2.0) < 1e-9
    results["ex-msp-08-01-003"] = f"{ex3['width']:.4f}"

    # Bagian II (QC botol): xbar=502, SE=1.5, 95% -> margin 2.94.
    b2 = interval_from_se(502.0, 1.5, 0.95)
    results["ex-msp-08-01-005"] = f"{b2['margin']:.2f}, {b2['lo']:.2f}, {b2['hi']:.2f}"

    # Soal 003 (isian t2): margin circuits 90% = 0.1736.
    results["msp-08-01-003"] = f"{ex1['margin']:.4f}"

    # Soal 004 (pg t2): width at n=44, 95% = 0.2068 (half of n=11 width).
    results["msp-08-01-004"] = f"{ex3['width']:.4f}"

    # Soal 005 (isian t3, invers): SE=0.4 at n=25; n for SE=0.2 is 100.
    # SE ~ 1/sqrt(n): halving SE needs 4x n. n2 = 25 * (0.4/0.2)^2 = 100.
    n2 = 25 * (0.4 / 0.2) ** 2
    assert abs(n2 - 100.0) < 1e-9
    results["msp-08-01-005"] = f"{int(round(n2))}"

    # Frequentist simulation for the chart (deterministic seed):
    # 100 intervals of n=36 from N(mu=50, sigma=6); count captures.
    rng = np.random.default_rng(20261206)
    mu_true, sigma_true, n_sim = 50.0, 6.0, 36
    xbars = rng.normal(mu_true, sigma_true / math.sqrt(n_sim), size=100)
    se_sim = sigma_true / math.sqrt(n_sim)
    margin_sim = z95 * se_sim
    captures = int(np.sum(np.abs(xbars - mu_true) <= margin_sim))

    return {
        "verify_map": results,
        "details": {
            "z_table": {"z90": z90, "z95": z95, "z99": z99},
            "ex1_mudah_90": ex1,
            "ex2_90": ex2_90, "ex2_95": ex2_95, "ex2_99": ex2_99,
            "ex3_n44": ex3,
            "b2_qc_botol": b2,
            "sim": {
                "mu": mu_true, "xbars": [float(v) for v in xbars],
                "margin": float(margin_sim), "captures": captures,
            },
        },
    }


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

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": ink,
        "axes.linewidth": 0.9,
    })

    sim = details["sim"]
    mu = sim["mu"]
    margin = sim["margin"]
    xbars = sim["xbars"][:25]  # show first 25 intervals

    fig, ax = plt.subplots(figsize=(10.5, 5.2), facecolor=paper,
                           constrained_layout=True)
    ax.set_facecolor(paper)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for i, xb in enumerate(xbars):
        y = len(xbars) - i
        hit = abs(xb - mu) <= margin
        col = emerald if hit else crimson
        ax.plot([xb - margin, xb + margin], [y, y], color=col, lw=2)
        ax.scatter([xb], [y], color=ink, s=28, zorder=5)
    ax.axvline(mu, color=blue, lw=1.6, ls="--")
    ax.text(mu, len(xbars) + 1.2, f"$\\mu$ sebenarnya = {_plain(mu, 0)}",
            ha="center", va="bottom", fontsize=9, color=blue)
    ax.set_yticks([])
    ax.set_ylim(0, len(xbars) + 2.5)
    ax.set_xlabel("Nilai rataan populasi $\\mu$", color=ink)
    ax.set_title("Interpretasi Frekuentis: 25 Selang 95% dari Sampel yang Berbeda\n"
                 "Selang hijau memuat $\\mu$; selang merah meleset (sekitar 5% dalam jangka panjang)",
                 fontsize=10, fontweight="bold", color=ink)
    fig.savefig(out_dir / "selang-interpretasi-frekuentis.png", dpi=160,
                facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Verify MSP 8.1 point/interval estimate concept and render charts.")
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
