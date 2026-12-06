"""Verification and editorial chart generation for MSP 8.6.

Aplikasi audit, selang satu sisi dan etika (BUAT BARU, batch B-12),
following Chapter 7 (1)_merged.pdf hlm. 71-81 /
Chapter08.ppt slide 34-44:
- Applications in auditing: six advantages of statistical sampling
  (hlm. 71-72).
- Population total amount: point estimate N*Xbar; CI
  N*Xbar +- t_{n-1} * N * (S/sqrt(n)) * sqrt((N-n)/(N-1))
  with finite population correction for sampling without
  replacement (hlm. 73). Lecturer example: N=1000, n=80,
  Xbar=$87.6, S=$22.3, 95% CI ($82,837.52, $92,362.48)
  (hlm. 74-75, table t=1.9905).
- Total difference: D_i = audited value - original value,
  Dbar = mean of D_i; point estimate N*Dbar; CI with S_D
  and the same finite population correction (hlm. 76-77).
- One-sided confidence intervals: upper bound for the proportion
  of items that do not conform with internal controls:
  p + Z*sqrt(p(1-p)/n * (N-n)/(N-1)) (hlm. 78).
- Ethical issues: always report the CI with the point estimate,
  the level of confidence, the sample size, and an interpretation
  (hlm. 79).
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


def fkt(N: int, n: int) -> float:
    """Finite population correction sqrt((N-n)/(N-1))."""
    return math.sqrt((N - n) / (N - 1))


def ci_total(N: int, n: int, xbar: float, S: float, conf: float = 0.95,
             t_table: float | None = None) -> dict[str, Any]:
    t = float(t_table) if t_table is not None else float(
        stats.t.ppf(1.0 - (1.0 - conf) / 2.0, n - 1))
    total = N * xbar
    margin = t * N * (S / math.sqrt(n)) * fkt(N, n)
    return {
        "N": float(N), "n": float(n), "xbar": float(xbar), "S": float(S),
        "conf": float(conf), "t": float(t), "fkt": float(fkt(N, n)),
        "total": float(total), "margin": float(margin),
        "lo": float(total - margin), "hi": float(total + margin),
        "margin_no_fkt": float(t * N * (S / math.sqrt(n))),
    }


def ci_total_diff(N: int, n: int, dbar: float, SD: float,
                  conf: float = 0.95) -> dict[str, Any]:
    t = float(stats.t.ppf(1.0 - (1.0 - conf) / 2.0, n - 1))
    total = N * dbar
    margin = t * N * (SD / math.sqrt(n)) * fkt(N, n)
    return {
        "N": float(N), "n": float(n), "dbar": float(dbar), "SD": float(SD),
        "conf": float(conf), "t": float(t), "fkt": float(fkt(N, n)),
        "total": float(total), "margin": float(margin),
        "lo": float(total - margin), "hi": float(total + margin),
    }


def upper_prop(N: int, n: int, x: int, conf: float = 0.95) -> dict[str, Any]:
    z = float(stats.norm.ppf(conf))  # one-sided: all alpha in one tail
    p = x / n
    se = math.sqrt(p * (1.0 - p) / n * (N - n) / (N - 1))
    return {
        "N": float(N), "n": float(n), "x": float(x), "p": float(p),
        "conf": float(conf), "z": float(z), "se": float(se),
        "upper": float(p + z * se),
        "upper_no_fkt": float(p + z * math.sqrt(p * (1.0 - p) / n)),
        "np": float(n * p), "nq": float(n * (1.0 - p)),
    }


# Lecturer anchors (hlm. 74-75).
LECT_TOTAL, LECT_LO, LECT_HI = 87600.0, 82837.52, 92362.48
LECT_MARGIN = 4762.48
T_TABLE_79 = 1.9905


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # Contoh 1 (mudah, Sumber hlm. 74-75): N=1000, n=80, Xbar=87.6, S=22.3, 95%.
    ex1 = ci_total(1000, 80, 87.6, 22.3, 0.95, t_table=T_TABLE_79)
    assert abs(ex1["total"] - LECT_TOTAL) < 1e-9
    assert abs(ex1["margin"] - LECT_MARGIN) < 0.05
    assert abs(ex1["lo"] - LECT_LO) < 0.05
    assert abs(ex1["hi"] - LECT_HI) < 0.05
    # Exact scipy t gives the same interval within rounding of the table.
    ex1_exact = ci_total(1000, 80, 87.6, 22.3, 0.95)
    assert abs(ex1_exact["lo"] - LECT_LO) < 0.2
    assert abs(ex1_exact["hi"] - LECT_HI) < 0.2
    results["ex-msp-08-06-001"] = f"{ex1['lo']:.2f}"

    # Contoh 2 (sedang, Adaptasi hlm. 76-77): total selisih audit,
    # N=2000, n=100, Dbar=-1.20, S_D=6.50, 95%.
    ex2 = ci_total_diff(2000, 100, -1.20, 6.50, 0.95)
    results["ex-msp-08-06-002"] = f"{ex2['total']:.2f}"

    # Contoh 3 (ujian, Adaptasi hlm. 78): batas atas satu sisi proporsi
    # tidak patuh, N=5000, n=200, 8 tidak patuh -> p=0.04, 95%.
    ex3 = upper_prop(5000, 200, 8, 0.95)
    assert ex3["np"] >= 5 and ex3["nq"] >= 5
    assert ex3["upper"] < ex3["upper_no_fkt"]  # FKT shrinks the bound
    results["ex-msp-08-06-003"] = f"{ex3['upper']:.4f}"

    # Bagian II (audit saldo): N=1200, n=60, Xbar=154.20, S=38.75, 95%.
    b2 = ci_total(1200, 60, 154.20, 38.75, 0.95)
    results["ex-msp-08-06-005"] = f"{b2['total']:.2f}, {b2['lo']:.2f}, {b2['hi']:.2f}"

    # Soal 003 (isian t2): batas atas total dosen hlm. 75 -> 92362.48.
    results["msp-08-06-003"] = f"{ex1['hi']:.2f}"

    # Soal 004 (pg t2 hitungan): FKT pada sensus n=N -> 0.
    fkt_sensus = math.sqrt((1000 - 1000) / (1000 - 1))
    results["msp-08-06-004"] = f"{fkt_sensus:g}"

    # Soal 005 (isian t3): batas atas satu sisi, N=8000, n=250, 15 tidak patuh.
    q5 = upper_prop(8000, 250, 15, 0.95)
    assert q5["np"] >= 5 and q5["nq"] >= 5
    results["msp-08-06-005"] = f"{q5['upper']:.4f}"

    return {
        "verify_map": results,
        "details": {
            "ex1_total": ex1, "ex1_total_exact": ex1_exact,
            "ex2_diff": ex2, "ex3_upper": ex3, "b2_audit": b2, "q5": q5,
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

    ex3 = details["ex3_upper"]
    p, se = ex3["p"], ex3["se"]
    z_one = float(stats.norm.ppf(0.95))
    z_two = float(stats.norm.ppf(0.975))
    upper_one = ex3["upper"]
    lo_two = p - z_two * se
    hi_two = p + z_two * se

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6), facecolor=paper,
                                   constrained_layout=True)
    for ax in (ax1, ax2):
        ax.set_facecolor(paper)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)

    # Panel kiri: sebaran p dengan batas atas satu sisi (seluruh alpha di kanan).
    xs = np.linspace(p - 3.5 * se, p + 3.5 * se, 600)
    pdf = stats.norm.pdf(xs, loc=p, scale=se)
    ax1.plot(xs, pdf, color=ink, lw=1.8)
    ax1.fill_between(xs, pdf, where=(xs >= upper_one), color=crimson, alpha=0.35)
    ax1.fill_between(xs, pdf, where=(xs < upper_one), color=emerald, alpha=0.18)
    ax1.plot([upper_one, upper_one], [0, stats.norm.pdf(upper_one, loc=p, scale=se)], color=ink, lw=1.1)
    ax1.text(upper_one, stats.norm.pdf(upper_one, loc=p, scale=se) + 0.8,
             f"batas atas\n{_plain(upper_one, 4)}", ha="center", va="bottom", fontsize=8, color=ink)
    ax1.axvline(p, color=ink, lw=1.1, ls="--")
    ax1.text(p, stats.norm.pdf(p, loc=p, scale=se) * 0.55,
             f"$p = {_plain(p, 2)}$", ha="center", fontsize=8, color=ink)
    ax1.text(p + 2.6 * se, 2.2, "$\\alpha = 0{,}05$", ha="center", fontsize=8, color=ink)
    ax1.set_xlabel("Proporsi sampel tidak patuh $p$", color=ink)
    ax1.set_ylabel("Kepadatan", color=ink)
    ax1.set_title("Satu Sisi 95%: Seluruh $\\alpha$ di Ekor Kanan", fontsize=10,
                  fontweight="bold", color=ink)

    # Panel kanan: selang dua sisi melawan batas satu sisi pada data yang sama.
    rows = [
        (lo_two, hi_two, f"Dua sisi 95%: ({_plain(lo_two, 4)}; {_plain(hi_two, 4)})", blue),
        (0.0, upper_one, f"Satu sisi 95%: $\\pi \\leq$ {_plain(upper_one, 4)}", crimson),
    ]
    for i, (lo, hi, lab, col) in enumerate(rows):
        y = 1 - i
        ax2.plot([lo, hi], [y, y], color=col, lw=3)
        ax2.scatter([lo, hi], [y, y], color=col, s=55, zorder=5)
        ax2.text((lo + hi) / 2, y + 0.13, lab, ha="center", va="bottom", fontsize=8, color=ink)
    ax2.axvline(p, color=ink, lw=1.1, ls="--")
    ax2.text(p, -0.62, f"$p = {_plain(p, 2)}$", ha="center", va="top", fontsize=8, color=ink)
    ax2.set_yticks([])
    ax2.set_ylim(-0.85, 1.7)
    ax2.set_xlabel("Proporsi populasi tidak patuh $\\pi$", color=ink)
    ax2.set_title("Batas Satu Sisi Lebih Ketat di Sisi yang Dijaga", fontsize=10,
                  fontweight="bold", color=ink)
    fig.suptitle("Selang Satu Sisi untuk Audit: Batas Atas Proporsi Tidak Patuh\n"
                 f"$N = 5.000$, $n = 200$, $p = {_plain(p, 2)}$; satu sisi memakai $Z = 1{{,}}645$, dua sisi memakai $Z = 1{{,}}96$",
                 fontsize=10, fontweight="bold", color=ink)
    fig.savefig(out_dir / "audit-selang-satu-sisi-vs-dua-sisi.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 8.6 auditing applications and render chart.")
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
