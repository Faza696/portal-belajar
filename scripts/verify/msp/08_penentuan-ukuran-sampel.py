"""Verification and editorial chart generation for MSP 8.5.

Penentuan ukuran sampel (dipecah dari 8.4 pada batch B-12),
following Chapter 7 (1)_merged.pdf hlm. 64-70 /
Chapter08.ppt slide 27-33:
- Sample size for the mean: n = (Z*sigma/e)^2 from
  e = Z*sigma/sqrt(n) (hlm. 64-65; sigma=45, e=5, 90%:
  n = 219.19 -> 220, hlm. 66; sigma estimated by pilot S if
  unknown, hlm. 67).
- Sample size for the proportion: n = Z^2*pi*(1-pi)/e^2
  (hlm. 68; pi estimated by pilot p or conservatively 0.50;
  pilot p=0.12, e=0.03, 95%: n = 450.74 -> 451, hlm. 69-70).
Sample sizes are always rounded UP (ceiling): rounding down
leaves the achieved margin above the target e (checked below).
Critical values cross-checked against the lecturer table
(90% 1.645, 95% 1.96) and scipy.
Excel equivalents (book is Excel-based; extracts do not print
the formulas): NORM.S.INV(1-a/2), SQRT, ROUNDUP/CEILING.MATH.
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


def n_mean(sigma: float, e: float, conf: float) -> dict[str, Any]:
    z = z_crit(conf)
    raw = (z * sigma / e) ** 2
    n = int(math.ceil(raw))
    # achieved margin at n-1 and n (proves ceiling is required)
    return {
        "sigma": float(sigma), "e": float(e), "conf": float(conf),
        "crit": float(z), "raw": float(raw), "n": float(n),
        "margin_at_n": float(z * sigma / math.sqrt(n)),
        "margin_at_n_minus_1": float(z * sigma / math.sqrt(n - 1)),
    }


def n_prop(pi: float, e: float, conf: float) -> dict[str, Any]:
    z = z_crit(conf)
    raw = z**2 * pi * (1.0 - pi) / e**2
    n = int(math.ceil(raw))
    return {
        "pi": float(pi), "e": float(e), "conf": float(conf),
        "crit": float(z), "raw": float(raw), "n": float(n),
        "margin_at_n": float(z * math.sqrt(pi * (1.0 - pi) / n)),
        "margin_at_n_minus_1": float(z * math.sqrt(pi * (1.0 - pi) / (n - 1))),
    }


# Lecturer anchors.
TABLE_Z90, TABLE_Z95 = 1.645, 1.96
NMEAN_RAW_TABLE, NMEAN_N = 219.19, 220
NPROP_RAW_TABLE, NPROP_N = 450.74, 451


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # Critical-value table cross-checks.
    assert abs(z_crit(0.90) - TABLE_Z90) < 5e-4
    assert abs(z_crit(0.95) - TABLE_Z95) < 5e-4

    # Contoh mudah (Adaptasi): sigma=20, e=4, 95% -> 96.04 -> 97.
    ex_mudah = n_mean(20.0, 4.0, 0.95)
    assert ex_mudah["margin_at_n_minus_1"] > 4.0 >= ex_mudah["margin_at_n"]
    results["ex-msp-08-05-001"] = f"{int(ex_mudah['n'])}"

    # Contoh sedang (Sumber hlm. 66): sigma=45, e=5, 90% -> 220.
    ex_sedang = n_mean(45.0, 5.0, 0.90)
    raw_table = (TABLE_Z90 * 45.0 / 5.0) ** 2
    assert abs(raw_table - NMEAN_RAW_TABLE) < 5e-3
    assert int(ex_sedang["n"]) == NMEAN_N
    # Ceiling proof: n-1 misses the target margin, n meets it.
    assert ex_sedang["margin_at_n_minus_1"] > 5.0 >= ex_sedang["margin_at_n"]
    results["ex-msp-08-05-002"] = f"{int(ex_sedang['n'])}"

    # Contoh ujian (Adaptasi dari hlm. 68-70): proporsi cacat,
    # 95%, e=0.02; pilot 0.12 -> 1015, konservatif 0.50 -> 2401.
    ex_ujian_pilot = n_prop(0.12, 0.02, 0.95)
    ex_ujian_worst = n_prop(0.50, 0.02, 0.95)
    assert ex_ujian_worst["n"] > ex_ujian_pilot["n"]
    assert ex_ujian_worst["margin_at_n_minus_1"] > 0.02 >= ex_ujian_worst["margin_at_n"]
    # Halving e from 0.03 to 0.02 multiplies raw n by (3/2)^2 = 2.25.
    src_pilot = n_prop(0.12, 0.03, 0.95)
    raw_table_p = TABLE_Z95**2 * 0.12 * 0.88 / 0.03**2
    assert abs(raw_table_p - NPROP_RAW_TABLE) < 2e-2
    assert int(src_pilot["n"]) == NPROP_N
    assert abs(ex_ujian_pilot["raw"] / src_pilot["raw"] - 2.25) < 1e-9
    # Worst case at e=0.03 (hlm. 68 conservative pi=0.50): 1068.
    src_worst = n_prop(0.50, 0.03, 0.95)
    assert int(src_worst["n"]) == 1068
    assert src_worst["margin_at_n_minus_1"] > 0.03 >= src_worst["margin_at_n"]
    results["ex-msp-08-05-003"] = f"{int(ex_ujian_worst['n'])}"

    # Bagian II (perencanaan survei QC): e=0.025, 95%; pilot 0.18 -> 908,
    # konservatif 0.50 -> 1537.
    b2_pilot = n_prop(0.18, 0.025, 0.95)
    b2_worst = n_prop(0.50, 0.025, 0.95)
    assert b2_worst["margin_at_n_minus_1"] > 0.025 >= b2_worst["margin_at_n"]
    results["ex-msp-08-05-005"] = f"{int(b2_pilot['n'])}, {int(b2_worst['n'])}"

    # Soal 003 (isian t2): n proporsi pilot 0.30, e=0.05, 95% -> 323.
    q3 = n_prop(0.30, 0.05, 0.95)
    results["msp-08-05-003"] = f"{int(q3['n'])}"

    # Soal 004 (pg t2): n rataan sigma=12, e=3, 95% -> 62.
    q4 = n_mean(12.0, 3.0, 0.95)
    results["msp-08-05-004"] = f"{int(q4['n'])}"

    # Soal 005 (isian t3): n proporsi konservatif 0.50, e=0.04, 95% -> 601.
    q5 = n_prop(0.50, 0.04, 0.95)
    results["msp-08-05-005"] = f"{int(q5['n'])}"

    return {
        "verify_map": results,
        "details": {
            "z_table": {"z90": z_crit(0.90), "z95": z_crit(0.95)},
            "ex_mudah": ex_mudah,
            "ex_sedang": ex_sedang, "ex_sedang_raw_table_z": raw_table,
            "ex_ujian_pilot_e02": ex_ujian_pilot, "ex_ujian_worst_e02": ex_ujian_worst,
            "src_pilot_e03": src_pilot, "src_pilot_raw_table_z": raw_table_p,
            "src_worst_e03": src_worst,
            "b2_pilot": b2_pilot, "b2_worst": b2_worst,
            "q3": q3, "q4": q4, "q5": q5,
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

    # n vs e untuk proporsi (kiri) + rataan sigma=45 (kanan)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6), facecolor=paper,
                                   constrained_layout=True)
    for ax in (ax1, ax2):
        ax.set_facecolor(paper)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    z95 = z_crit(0.95)
    es = np.linspace(0.015, 0.06, 300)
    for pi, lab, col in [(0.12, "pilot $\\pi = 0{,}12$", blue), (0.50, "konservatif $\\pi = 0{,}50$", crimson)]:
        ax1.plot(es, z95**2 * pi * (1 - pi) / es**2, color=col, lw=1.8, label=lab)
    pts = [details["src_pilot_e03"], details["src_worst_e03"],
           details["ex_ujian_pilot_e02"], details["ex_ujian_worst_e02"]]
    for d in pts:
        ax1.scatter([d["e"]], [d["n"]], color=ink, s=45, zorder=5)
        ax1.text(d["e"], d["n"] * 1.12, f"{int(d['n'])}", ha="center", va="bottom", fontsize=8, color=ink)
    ax1.set_yscale("log")
    ax1.set_xlabel("Margin galat $e$ (proporsi)", color=ink)
    ax1.set_ylabel("Ukuran sampel $n$ (skala log)", color=ink)
    ax1.set_title("Proporsi 95%: $n \\propto 1/e^2$", fontsize=10, fontweight="bold", color=ink)
    ax1.legend(fontsize=8, frameon=True, facecolor="white", edgecolor=ink, loc="upper right")

    z90 = z_crit(0.90)
    es2 = np.linspace(2, 10, 300)
    ax2.plot(es2, (z90 * 45.0 / es2) ** 2, color=emerald, lw=1.8)
    ex_sedang = details["ex_sedang"]
    ax2.scatter([ex_sedang["e"]], [ex_sedang["n"]], color=ink, s=50, zorder=5)
    ax2.text(ex_sedang["e"], ex_sedang["n"] * 1.15, f"$e = 5 \\to n = {int(ex_sedang['n'])}$",
             ha="center", va="bottom", fontsize=8.5, color=ink)
    ax2.set_yscale("log")
    ax2.set_xlabel("Margin galat $e$ (satuan $X$)", color=ink)
    ax2.set_ylabel("Ukuran sampel $n$ (skala log)", color=ink)
    ax2.set_title("Rataan 90%, $\\sigma = 45$: $n = (Z\\sigma/e)^2$", fontsize=10,
                  fontweight="bold", color=ink)
    fig.suptitle("Ukuran Sampel dari Margin Galat: Mengecilkan $e$ Membesarkan $n$ Secara Kuadratik\n"
                 f"Proporsi $e = 0{{,}}03$: pilot {int(details['src_pilot_e03']['n'])} melawan konservatif {int(details['src_worst_e03']['n'])}; rataan $e = 5$: {int(ex_sedang['n'])}",
                 fontsize=10, fontweight="bold", color=ink)
    fig.savefig(out_dir / "ukuran-sampel-vs-margin.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 8.5 sample-size determination and render chart.")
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
