"""Verification and editorial chart generation for MSP 8.2.

Selang kepercayaan rataan satu populasi dengan sigma diketahui
(penggaris Z), following Chapter 7 (1)_merged.pdf hlm. 46-51 /
Chapter08.ppt slide 9-14:
- CI for mu, sigma known: xbar +- Z_{a/2} * sigma/sqrt(n),
  assumptions sigma known, normal population or large sample
  (hlm. 46-51; circuits n=11, xbar=2.20, sigma=0.35,
  95% CI (1.9932, 2.4068), margin 0.2068).
Critical values cross-checked against the lecturer table
(hlm. 48: 90% 1.645, 95% 1.96, 99% 2.58) and scipy.
Excel equivalents (book is Excel-based; extracts do not print
the formulas): NORM.S.INV(1-a/2), CONFIDENCE.NORM for the margin.
Split from the former combined 8.1-8.3 script in batch B-11;
this script also renders the two shared Bab 8 rataan charts
(selang-rataan-kurva-z-t.png, selang-rataan-lebar-tingkat.png)
referenced by 8.2 and 8.3.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def ci_z(xbar: float, sigma: float, n: int, conf: float = 0.95) -> dict[str, Any]:
    alpha = 1.0 - conf
    zcrit = float(stats.norm.ppf(1.0 - alpha / 2.0))
    se = sigma / float(np.sqrt(n))
    margin = zcrit * se
    return {
        "xbar": float(xbar), "sigma": float(sigma), "n": float(n),
        "conf": float(conf), "alpha": float(alpha), "crit": zcrit,
        "se": float(se), "margin": float(margin),
        "lo": float(xbar - margin), "hi": float(xbar + margin),
        "width": float(2.0 * margin),
    }


def ci_t_summary(xbar: float, s: float, n: int, conf: float = 0.95) -> dict[str, Any]:
    """Kept only so the shared lebar-tingkat chart can draw the n=25 t interval."""
    alpha = 1.0 - conf
    df = n - 1
    tcrit = float(stats.t.ppf(1.0 - alpha / 2.0, df))
    se = s / float(np.sqrt(n))
    margin = tcrit * se
    return {
        "xbar": float(xbar), "s": float(s), "n": float(n), "df": float(df),
        "conf": float(conf), "alpha": float(alpha), "crit": tcrit,
        "se": float(se), "margin": float(margin),
        "lo": float(xbar - margin), "hi": float(xbar + margin),
        "width": float(2.0 * margin),
    }


# Lecturer table anchors (hlm. 48 / hlm. 51).
TABLE_Z95 = 1.96
CIRCUITS_LO, CIRCUITS_HI, CIRCUITS_MARGIN = 1.9932, 2.4068, 0.2068
N25_TCRIT = 2.0639
N25_LO, N25_HI = 46.698, 53.302


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # Critical-value table cross-checks (hlm. 48).
    z90 = float(stats.norm.ppf(0.95))
    z95 = float(stats.norm.ppf(0.975))
    z99 = float(stats.norm.ppf(0.995))
    assert abs(z90 - 1.645) < 5e-4
    assert abs(z95 - 1.96) < 5e-4
    assert abs(z99 - 2.58) < 5e-3

    # Contoh 1 (mudah, Adaptasi Z): n=36, xbar=50, sigma=6, 95%.
    # SE = 1, margin = 1.96, CI [48.04, 51.96]. Hasil: batas bawah.
    ex1 = ci_z(50.0, 6.0, 36, 0.95)
    assert abs(ex1["se"] - 1.0) < 1e-12
    results["ex-msp-08-02-001"] = f"{ex1['lo']:.2f}"

    # Contoh 2 (sedang, Sumber circuits hlm. 50-51).
    # Hasil: batas bawah 4 desimal sesuai sumber.
    ex2 = ci_z(2.20, 0.35, 11, 0.95)
    assert abs(ex2["lo"] - CIRCUITS_LO) < 5e-5
    assert abs(ex2["hi"] - CIRCUITS_HI) < 5e-5
    assert abs(ex2["margin"] - CIRCUITS_MARGIN) < 5e-5
    results["ex-msp-08-02-002"] = f"{ex2['lo']:.4f}"
    # Widths at 90/95/99 for the confidence-level discussion (hlm. 49).
    ex2_90 = ci_z(2.20, 0.35, 11, 0.90)
    ex2_99 = ci_z(2.20, 0.35, 11, 0.99)
    assert ex2_90["width"] < ex2["width"] < ex2_99["width"]

    # Contoh 3 (ujian, Adaptasi QC): n=49, xbar=100, sigma=14, 99%.
    # SE = 2, margin = 5.15, CI [94.85, 105.15]. Hasil: batas atas.
    ex3 = ci_z(100.0, 14.0, 49, 0.99)
    assert abs(ex3["se"] - 2.0) < 1e-12
    results["ex-msp-08-02-003"] = f"{ex3['hi']:.2f}"

    # Bagian II (server cloud): n=100, xbar=120, sigma=30, 95%.
    # SE = 3, margin = 5.88, CI [114.12, 125.88].
    b2 = ci_z(120.0, 30.0, 100, 0.95)
    results["ex-msp-08-02-005"] = f"{b2['margin']:.2f}, {b2['lo']:.2f}, {b2['hi']:.2f}"

    # Soal 003 (isian t2, lama 08-01-003): Z, n=64, xbar=80, sigma=16, 95% -> lo 76.08
    q3 = ci_z(80.0, 16.0, 64, 0.95)
    results["msp-08-02-003"] = f"{q3['lo']:.2f}"

    # Soal 004 (pg t2): batas atas 90%, n=100, xbar=200, sigma=20 -> 203.29
    q4 = ci_z(200.0, 20.0, 100, 0.90)
    results["msp-08-02-004"] = f"{q4['hi']:.2f}"

    # Soal 005 (isian t3): margin 99%, n=49, sigma=14 -> 5.15
    results["msp-08-02-005"] = f"{ex3['margin']:.2f}"

    # n=25 t interval, kept for the shared chart (verified in 8.3 script).
    ex_t = ci_t_summary(50.0, 8.0, 25, 0.95)
    assert abs(ex_t["crit"] - N25_TCRIT) < 5e-5
    assert abs(ex_t["lo"] - N25_LO) < 5e-4
    assert abs(ex_t["hi"] - N25_HI) < 5e-4

    return {
        "verify_map": results,
        "details": {
            "z_table": {"z90": z90, "z95": z95, "z99": z99},
            "ex1_mudah_z": ex1,
            "ex2_circuits": ex2, "ex2_90": ex2_90, "ex2_99": ex2_99,
            "ex3_ujian_qc99": ex3,
            "b2_server": b2,
            "ex_t_n25": ex_t,
            "q3": q3, "q4": q4,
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

    ex2 = details["ex2_circuits"]
    ex3 = details["ex_t_n25"]

    # ------------------------------------------------------------------
    # Chart 1: kurva Z circuits (kiri) + kurva t vs Z (kanan)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6), facecolor=paper,
                                   constrained_layout=True)
    for ax in (ax1, ax2):
        ax.set_facecolor(paper)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    zz = np.linspace(-3.5, 3.5, 600)
    pdf_z = stats.norm.pdf(zz)
    zc = ex2["crit"]
    ax1.plot(zz, pdf_z, color=ink, lw=1.8)
    ax1.fill_between(zz, pdf_z, where=(zz <= -zc), color=crimson, alpha=0.35)
    ax1.fill_between(zz, pdf_z, where=(zz >= zc), color=crimson, alpha=0.35)
    ax1.fill_between(zz, pdf_z, where=(zz > -zc) & (zz < zc), color=emerald, alpha=0.18)
    for xv, lab in [(-zc, f"$-Z_{{0{{,}}025}} = {_fmt(-zc, 2)}$"), (zc, f"$Z_{{0{{,}}025}} = {_fmt(zc, 2)}$")]:
        ax1.plot([xv, xv], [0, stats.norm.pdf(xv)], color=ink, lw=1.1)
        ax1.text(xv, stats.norm.pdf(xv) + 0.015, lab, ha="center", va="bottom", fontsize=8, color=ink)
    ax1.text(-2.75, 0.16, "$\\alpha/2 = 0{,}025$", ha="center", fontsize=8, color=ink)
    ax1.text(2.75, 0.16, "$\\alpha/2 = 0{,}025$", ha="center", fontsize=8, color=ink)
    ax1.text(0, 0.18, "95% di tengah", ha="center", fontsize=8, color=ink)
    ax1.set_xlim(-3.5, 3.5)
    ax1.set_ylim(0, 0.46)
    ax1.set_xlabel("Nilai $Z$ baku", color=ink)
    ax1.set_ylabel("Kepadatan", color=ink)
    ax1.set_title("Nilai Kritis $Z$ untuk SK 95% ($\\sigma$ Diketahui)", fontsize=10,
                  fontweight="bold", color=ink)

    df_small = 8
    pdf_t = stats.t.pdf(zz, df_small)
    ax2.plot(zz, pdf_z, color=blue, lw=1.8, label="Normal baku $Z$")
    ax2.plot(zz, pdf_t, color=crimson, lw=1.8, label=f"$t$ (db = {df_small})")
    ax2.set_xlim(-3.5, 3.5)
    ax2.set_ylim(0, 0.46)
    ax2.set_xlabel("Nilai baku", color=ink)
    ax2.set_ylabel("Kepadatan", color=ink)
    ax2.set_title("$t$ Lebih Gemuk di Ekor daripada $Z$", fontsize=10,
                  fontweight="bold", color=ink)
    ax2.legend(fontsize=8, frameon=True, facecolor="white", edgecolor=ink, loc="upper right")
    ax2.annotate("ekor $t$ lebih tebal:\nnilai kritis lebih besar", xy=(2.6, 0.055),
                 xytext=(1.2, 0.30), fontsize=8, color=ink,
                 arrowprops=dict(arrowstyle="->", color=ink, lw=1.1))
    fig.suptitle("Dua Penggaris Selang Rataan: $Z$ Bila $\\sigma$ Diketahui, $t$ Bila $\\sigma$ Diduga dengan $S$\n"
                 f"Contoh sirkuit memakai $Z_{{0{{,}}025}} = {_fmt(zc, 2)}$; contoh $n = 25$ memakai $t_{{0{{,}}025;24}} = {_fmt(ex3['crit'], 4)}$",
                 fontsize=10, fontweight="bold", color=ink)
    fig.savefig(out_dir / "selang-rataan-kurva-z-t.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: selang circuits 90/95/99 + selang t n=25
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6), facecolor=paper,
                                   constrained_layout=True)
    for ax in (ax1, ax2):
        ax.set_facecolor(paper)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    rows = [(details["ex2_90"], "90%", blue), (ex2, "95%", crimson), (details["ex2_99"], "99%", amber)]
    for i, (d, lab, col) in enumerate(rows):
        y = 2 - i
        ax1.plot([d["lo"], d["hi"]], [y, y], color=col, lw=3)
        ax1.scatter([d["lo"], d["xbar"], d["hi"]], [y, y, y], color=[col, ink, col], s=55, zorder=5)
        ax1.text(d["lo"], y + 0.16, _plain(d["lo"], 4), ha="center", va="bottom", fontsize=7.8, color=ink)
        ax1.text(d["hi"], y + 0.16, _plain(d["hi"], 4), ha="center", va="bottom", fontsize=7.8, color=ink)
        ax1.text(d["hi"] + 0.06, y, lab, ha="left", va="center", fontsize=9, color=ink)
    ax1.axvline(ex2["xbar"], color=ink, lw=1.1, ls="--")
    ax1.set_yticks([])
    ax1.set_ylim(-0.6, 2.8)
    ax1.set_xlabel("Rataan resistansi $\\mu$ (ohm)", color=ink)
    ax1.set_title("Sirkuit: Makin Yakin, Makin Lebar", fontsize=10, fontweight="bold", color=ink)

    ax2.plot([ex3["lo"], ex3["hi"]], [1, 1], color=crimson, lw=3)
    ax2.scatter([ex3["lo"], ex3["xbar"], ex3["hi"]], [1, 1, 1],
                color=[amber, ink, emerald], s=70, zorder=5)
    ax2.text(ex3["lo"], 1.14, f"Batas bawah\n{_plain(ex3['lo'], 3)}", ha="center", va="bottom", fontsize=8, color=ink)
    ax2.text(ex3["xbar"], 0.82, f"$\\bar{{x}} = {_fmt(ex3['xbar'], 1)}$", ha="center", va="top", fontsize=8, color=ink)
    ax2.text(ex3["hi"], 1.14, f"Batas atas\n{_plain(ex3['hi'], 3)}", ha="center", va="bottom", fontsize=8, color=ink)
    ax2.set_yticks([])
    ax2.set_ylim(0.6, 1.5)
    ax2.set_xlabel("Rataan populasi $\\mu$", color=ink)
    ax2.set_title("SK 95% $t$ ($n = 25$, db = 24)", fontsize=10, fontweight="bold", color=ink)
    fig.suptitle("Selang Kepercayaan Rataan: Lebar Ditentukan Tingkat Kepercayaan, Galat Baku, dan Penggarisnya\n"
                 f"Sirkuit 95%: ({_plain(ex2['lo'], 4)}; {_plain(ex2['hi'], 4)}) ohm; contoh t: ({_plain(ex3['lo'], 3)}; {_plain(ex3['hi'], 3)})",
                 fontsize=10, fontweight="bold", color=ink)
    fig.savefig(out_dir / "selang-rataan-lebar-tingkat.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 8.2 mean CI with sigma known (Z) and render charts.")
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
